"""Pruebas ampliadas de la auditoría: python tests/test_ampliado.py  (guarda tests/registro_pruebas.txt)"""
import os, sys, io, time, contextlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from simpol import Sociedad, Parametros, ARQUETIPOS
from simpol import regimenes
from simpol.politica import candidatas, mutar
from simpol.metricas import hhi


def test_captura_nula_sin_dinero():
    for forma in ("exp", "lineal", "logistica", "potencia"):
        p = Parametros(forma_captura=forma)
        assert regimenes.captura(p, 0.0) == 0.0
        xs = np.linspace(0, 2, 400); c = np.array([regimenes.captura(p, x) for x in xs])
        assert (c >= 0).all() and (c <= 1 + 1e-12).all() and (np.diff(c) >= -1e-12).all(), forma
        assert abs(regimenes.captura(p, np.log(2) / 8) - 0.5) < 1e-9, forma      # mismo punto medio en todas
        s = Sociedad(Parametros(poder_dinero=0.0, forma_captura=forma, semilla=1, n_inicial=300)); h = s.simular(40)
        assert max(f["captura"] for f in h) == 0.0, forma


def test_cuotas_de_mercado_suman_uno():
    for k in (0.0, 2.0):
        s = Sociedad(Parametros(poder_dinero=k, semilla=2, n_inicial=300))
        for _ in range(60):
            s.paso()
            assert abs(s.emp_cuota.sum() - 1) < 1e-9 and (s.emp_cuota > 0).all()
            assert abs(s.ultimo["hhi"] - hhi(s.emp_cuota)) < 0.2 and 0 < s.ultimo["hhi"] <= 1


def test_presupuesto_normalizado():
    rng = np.random.default_rng(0)
    for base in ARQUETIPOS.values():
        for c in candidatas(base, rng, extendido=True, deuda=True) + [mutar(base, rng, 3.0)]:
            g = c.gasto_transferencias + c.gasto_educacion + c.gasto_sanidad + c.gasto_infra + c.gasto_seguridad
            assert abs(g - 1) < 1e-9 and min(c.gasto_transferencias, c.gasto_educacion, c.gasto_sanidad, c.gasto_infra, c.gasto_seguridad) >= 0
            assert 0 <= c.irpf_nivel <= 0.7 and 0 <= c.imp_capital <= 0.8 and 0 <= c.antimonopolio <= 1 and 0 <= c.deficit <= 0.08


def test_canales_independientes():
    base = dict(poder_dinero=2.0, semilla=3, n_inicial=300)
    # sin captura no hay captura; con los dos canales electorales apagados la elección coincide siempre con la mayoría
    s = Sociedad(Parametros(**base, canal_captura=False)); h = s.simular(40)
    assert max(f["captura"] for f in h) == 0.0
    s = Sociedad(Parametros(**base, canal_agenda=False, canal_persuasion=False)); h = s.simular(40)
    assert all(f["congruencia"] == 1.0 for f in h if f["congruencia"] == f["congruencia"])
    assert max(f["captura"] for f in h) > 0
    # OJO (revisión H01): con los tres apagados kappa NO queda anulado; sigue la ruta de voz (test_ruta_de_voz)


def test_ruta_de_voz():
    """Cuarta ruta de kappa: voz -> confianza -> participación. Sigue activa con los tres interruptores apagados."""
    off = dict(canal_agenda=False, canal_persuasion=False, canal_captura=False)
    a = Sociedad(Parametros(poder_dinero=2.0, semilla=3, n_inicial=300, **off)); b = Sociedad(Parametros(poder_dinero=0.0, semilla=3, n_inicial=300))
    va, vb = regimenes.voz(a), regimenes.voz(b)
    assert (va <= vb + 1e-12).all() and va.mean() < vb.mean() - 0.3          # con kappa=2 casi todos tienen menos voz
    assert abs(va.max() - vb.max()) < 0.05                                    # salvo la cima de la riqueza
    ha, hb = a.simular(30), b.simular(30)
    assert max(f["captura"] for f in ha) == 0.0                               # los interruptores sí apagan lo suyo
    assert all(f["congruencia"] == 1.0 for f in ha if f["congruencia"] == f["congruencia"])
    assert ha[1]["confianza"] < hb[1]["confianza"] and ha[-1]["confianza"] < hb[-1]["confianza"] - 0.02   # pero la confianza diverge


def test_plataforma_electoral_separable():
    """N01: la plataforma electoralista se puede activar sin lealtad y la lealtad sin plataforma; por defecto no cambia nada."""
    W = dict(estado_bienestar=True, restriccion_credito=True, semilla=5, n_inicial=300)
    def fin(**k): return Sociedad(Parametros(**W, **k)).simular(40)[-1]["pib"]
    assert fin(clientelismo=3.0) == fin(clientelismo=3.0, plataforma_electoral=True)        # comportamiento original intacto
    assert fin() == fin(plataforma_electoral=False)
    def menu(**k):
        import simpol.regimenes as R
        vistos = []; orig = R.electoralista; R.electoralista = lambda *a, **kw: (vistos.append(1), orig(*a, **kw))[1]
        try: Sociedad(Parametros(**W, **k)).simular(8)          # dos elecciones
        finally: R.electoralista = orig
        return len(vistos)
    assert menu(clientelismo=0.0, plataforma_electoral=True) == 2 and menu(clientelismo=3.0, plataforma_electoral=False) == 0
    assert menu(clientelismo=3.0) == 2 and menu() == 0


def test_deuda():
    s = Sociedad(Parametros(estado_bienestar=True, deuda_publica=True, clientelismo=3.0, crecimiento_ptf=0.004, semilla=4, n_inicial=300))
    previa = 0.0
    for _ in range(120):
        imp = s.impagos; s.paso(); u = s.ultimo
        assert s.deuda >= -1e-9
        if s.impagos == imp:      # sin impago: la deuda sube exactamente el déficit TOTAL d·Y (el gasto ya descuenta los intereses)
            assert abs(s.deuda - previa - u["deficit_real"]) < 1e-6 * max(1, s.deuda)
            # identidad presupuestaria: gasto = ingresos - fuga - intereses + déficit total (salvo truncamiento en cero)
            neto = u["ingresos"] - u["fuga"] - u["interes"]
            if neto > 0: assert abs(u["G_total"] - (neto + u["deficit_real"])) < 1e-6 * max(1, u["G_total"])
            assert u["prestaciones"] <= 0.8 * u["G_total"] + 1e-6
        else:                      # con impago: quita del 60 %
            assert abs(s.deuda - 0.4 * previa) < 1e-6 * max(1, previa)
        assert u["deficit_real"] <= 0.08 * u["Y"] + 1e-9
        previa = s.deuda
    # sin el interruptor no hay deuda aunque el programa pida déficit
    s = Sociedad(Parametros(estado_bienestar=True, semilla=4, n_inicial=300)); s.simular(30)
    assert s.deuda == 0.0 and s.impagos == 0
    # la regla fiscal limita el déficit
    s = Sociedad(Parametros(estado_bienestar=True, deuda_publica=True, regla_fiscal=0.01, clientelismo=3.0, semilla=4, n_inicial=300))
    for _ in range(60):
        s.paso(); assert s.ultimo["deficit_real"] <= 0.01 * s.ultimo["Y"] + 1e-9


def test_reproducible_con_semilla():
    for extra in (dict(), dict(poder_dinero=2.0), dict(estado_bienestar=True, deuda_publica=True, clientelismo=1.0), dict(regimen="autocracia")):
        a = Sociedad(Parametros(semilla=7, n_inicial=300, **extra)).simular(50)
        b = Sociedad(Parametros(semilla=7, n_inicial=300, **extra)).simular(50)
        assert all(x["pib"] == y["pib"] and x["gini_riqueza"] == y["gini_riqueza"] for x, y in zip(a, b)), extra
    c = Sociedad(Parametros(semilla=8, n_inicial=300)).simular(50)
    assert c[-1]["pib"] != a[-1]["pib"]


def test_resultados_originales_intactos():
    """Los valores por defecto reproducen E1 (semillas 0-2 de kappa = 0 y 2) con cuatro decimales."""
    ref = {0.0: [58.7931, 53.4009, 71.9704], 2.0: [40.3529, 23.3591, 16.7192]}
    for k, vals in ref.items():
        for sd, v in enumerate(vals):
            h = Sociedad(Parametros(poder_dinero=k, semilla=sd)).simular(200)
            assert abs(np.mean([f["consumo_mediano"] for f in h[-20:]]) - v) < 1e-4, (k, sd)


def test_regimenes_y_reglas_de_decision():
    # oligarquía: solo cuenta el 5 % más rico; autocracia: hay camarilla y corrupción alta; sorteo y tecnocracia no usan dinero
    s = Sociedad(Parametros(regimen="autocracia", semilla=5, n_inicial=300)); s.simular(20)
    assert s.elite.any() and s.ultimo["tasa_corr"] > 0.15
    s = Sociedad(Parametros(regimen="democracia", semilla=5, n_inicial=300)); s.simular(20)
    assert s.ultimo["tasa_corr"] < 0.06
    v = regimenes.voz(Sociedad(Parametros(regimen="oligarquia", semilla=5, n_inicial=300)))
    assert abs((v == 1.0).mean() - 0.05) < 0.02
    for tipo in ("igual", "impuestos", "impuestos_puro", "censitario"):
        soc = Sociedad(Parametros(tipo_voto=tipo, semilla=5, n_inicial=300)); soc.simular(8)
        pv = regimenes.pesos_voto(soc, soc.impuestos)
        assert (pv >= 0).all() and pv.size == soc.uid.size
        if tipo == "igual": assert (pv == 1).all()
        if tipo == "censitario": assert abs((pv > 0.5).mean() - 0.5) < 0.1
    try:
        Sociedad(Parametros(regimen="inexistente", n_inicial=200)).simular(6); raise AssertionError("debía fallar")
    except ValueError:
        pass


def test_consistencia_de_indicadores():
    s = Sociedad(Parametros(poder_dinero=1.0, semilla=6, n_inicial=300))
    for _ in range(60):
        pol_s = s.politica.propiedad_estatal        # política vigente al producir este año
        s.paso(); u, f = s.ultimo, s.historial[-1]
        ad = u["adulto"]
        # reparto primario: trabajo + capital + beneficios + rentas = PIB (el Estado no posee capital sin colectivización)
        primario = u["lab"].sum() + u["cap_total"] + u["beneficio"] + u["renta_rec"]
        assert abs(primario - u["Y"]) < 1e-6 * u["Y"], (primario, u["Y"])
        assert 0 <= f["tasa_ahorro"] < 1 and f["consumo_mediano"] > 0 and f["top1_riqueza"] <= f["top10_riqueza"] <= 1
        assert 0 <= f["margen_monopolio"] <= 0.5 and abs(f["margen_monopolio"] - min(f["hhi"] / s.p.elasticidad_demanda, 0.5) * (1 - pol_s)) < 1e-9
        assert u["gasto_total"] <= (u["neto"][ad].sum() + u["riqueza_ini"][ad].sum()) * (1 + 1e-9)


if __name__ == "__main__":
    buf = []
    t0 = time.time(); fallos = 0
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            t = time.time()
            try:
                f(); buf.append(f"ok     {n}  ({time.time() - t:.1f} s)")
            except Exception as e:
                fallos += 1; buf.append(f"FALLO  {n}: {type(e).__name__}: {e}")
            print(buf[-1], flush=True)
    buf.append(f"-- {fallos} fallos, {time.time() - t0:.0f} s, {time.strftime('%Y-%m-%d %H:%M')}")
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "registro_pruebas.txt"), "w").write("\n".join(buf) + "\n")
    print(buf[-1]); sys.exit(1 if fallos else 0)
