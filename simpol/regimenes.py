"""Formas de gobierno: QUIÉN decide la política y con qué objetivo.

Regímenes disponibles
  democracia   una persona, un voto, a dos vueltas. El parámetro `poder_dinero`
               (kappa) introduce tres canales por los que el dinero pesa:
               (1) agenda: solo llegan a las urnas los programas mejor financiados;
               (2) persuasión: la publicidad mueve al votante menos informado;
               (3) captura regulatoria entre elecciones (ver modelo._empresas).
               kappa = 0 es la democracia "de manual"; kappa >= 1, democracia del dinero.
  sorteo       asamblea de 60 ciudadanos elegidos al azar.
  oligarquia   decide el 5 % más rico, con voto proporcional a su riqueza.
  autocracia   decide una camarilla que maximiza su propia renta, vigilando la revuelta.
  tecnocracia  un planificador maximiza el bienestar medio medido (log-consumo).
"""
import numpy as np

from .politica import Politica, candidatas, electoralista
from .metricas import rangos

CORRUPCION_BASE = {"democracia": 0.03, "sorteo": 0.03, "tecnocracia": 0.04, "oligarquia": 0.12, "autocracia": 0.25}


def kappa(soc) -> float:
    k = soc.p.poder_dinero
    return {"democracia": k, "sorteo": 0.2 * k, "tecnocracia": 0.2 * k,
            "oligarquia": max(k, 2.0), "autocracia": max(k, 1.5)}.get(soc.regimen, k)


def captura(p, x: float) -> float:
    """Captura del regulador en función de x = kappa * margen de Lerner. Todas las formas valen 0 en x = 0,
    crecen con x, están acotadas en [0, 1] y coinciden en C = 0,5 en el mismo punto x* = ln2 / c,
    de modo que solo difieren en la FORMA, no en la intensidad (c = intensidad_captura).
      exp        1 - exp(-c x)                     referencia (cóncava)
      lineal     min(1, x / (2 x*))                proporcional con techo
      logistica  [s(a(x-b)) - s(-ab)] / [1 - s(-ab)], con ab = 2   (en S: umbral y saturación)
      potencia   1 - exp(-ln2 (x/x*)^2)            convexa al principio (arranque lento)"""
    c = p.intensidad_captura
    x = max(float(x), 0.0)
    if c <= 0 or x == 0:
        return 0.0
    xs = np.log(2) / c
    f = p.forma_captura
    if f == "exp":
        return float(1 - np.exp(-c * x))
    if f == "lineal":
        return float(min(1.0, x / (2 * xs)))
    if f == "logistica":
        s = lambda z: 1 / (1 + np.exp(-z))
        a = (2 + np.log((0.5 * (1 + s(-2))) / (1 - 0.5 * (1 + s(-2))))) / xs
        b = 2 / a
        return float((s(a * (x - b)) - s(-2)) / (1 - s(-2)))
    if f == "potencia":
        return float(1 - np.exp(-np.log(2) * (x / xs) ** 2))
    raise ValueError(f"forma_captura desconocida: {f}")


def tasa_corrupcion(soc) -> float:
    """Parte de los ingresos públicos desviada. Supuesto (teoría del selectorado): cuanto
    menor es la coalición a la que el gobierno debe contentar, más se reparte en privado."""
    base = CORRUPCION_BASE.get(soc.regimen, 0.05)
    ad = soc.edad >= 18
    edu = soc.educacion[ad].mean() if ad.any() else 0.5
    if soc.regimen == "democracia":
        base += 0.10 * soc.captura
    if soc.regimen in ("democracia", "sorteo", "tecnocracia"):
        base *= 1 - 0.4 * soc.idx["seg"]          # justicia independiente
    return float(np.clip(base * (1.3 - 0.6 * edu), 0, 0.6))


def pesos_voto(soc, impuestos) -> np.ndarray:
    """Tipos de democracia: cuánto vale el voto de cada uno.
    igual           una persona, un voto
    impuestos       1 + factor * (impuestos que paga / media): quien más contribuye, más decide
    impuestos_puro  voto proporcional a los impuestos pagados (quien no paga no vota)
    censitario      solo vota quien paga más impuestos que el contribuyente mediano"""
    t, tipo = np.clip(impuestos, 0, None), soc.p.tipo_voto
    media = max(t.mean(), 1e-9)
    if tipo == "igual":
        return np.ones(t.size)
    if tipo == "impuestos":
        return 1 + soc.p.factor_impuestos * t / media
    if tipo == "impuestos_puro":
        return t / media + 1e-6
    if tipo == "censitario":
        return (t > np.median(t)).astype(float) + 1e-6
    raise ValueError(f"tipo_voto desconocido: {tipo}")


def voz(soc) -> np.ndarray:
    """Cuánto siente cada individuo que el sistema le escucha (0..1).

    En democracia depende de kappa DIRECTAMENTE, con independencia de los interruptores de agenda, persuasión y captura:
    es una cuarta ruta del dinero (voz -> confianza -> participación electoral y malestar). No tiene interruptor propio."""
    rw = rangos(soc.riqueza)
    if soc.regimen == "democracia":
        k = soc.p.poder_dinero
        ad = soc.edad >= 18
        pv = pesos_voto(soc, soc.impuestos)
        base = np.clip(pv / max(pv[ad].mean(), 1e-9), 0, 1)     # voto que vale menos que la media = menos voz
        return base * (1 / (1 + k) + k / (1 + k) * rw ** 4)
    if soc.regimen == "sorteo":
        return np.full(rw.size, 0.8)
    if soc.regimen == "tecnocracia":
        return np.full(rw.size, 0.3)
    if soc.regimen == "oligarquia":
        return np.where(rw >= 0.95, 1.0, 0.1)
    return np.where(soc.elite, 1.0, 0.05)


def incidencia(soc, pol: Politica, prevision=None):
    """Evaluación estática de un programa: qué renta real tendría cada adulto el año
    que viene si se aplicara, con la economía de este año. Los agentes son miopes:
    el futuro solo cuenta a través de `prevision` (por defecto, su educación)."""
    u, p, act_pol = soc.ultimo, soc.p, soc.politica
    ad, act, rw = u["adulto"], u["activo"], u["rw"]
    w = u["riqueza_ini"]
    z, s = pol.compresion_salarial, pol.propiedad_estatal
    d_anti = pol.antimonopolio - act_pol.antimonopolio
    fx = pol.extraccion / act_pol.extraccion
    escala_cap = 1.0
    if p.estado_bienestar:   # quién trabajaría con la jubilación y el subsidio de este programa
        edad, ref = u["edad"], u["ref_salario"]
        et = ad & (edad < pol.edad_jubilacion)
        sub_imp, pen_imp = pol.subsidio_inactividad * ref, pol.pension * ref
        act = et & (soc.salario_pot * (1 + soc.apego) >= sub_imp)
        mercado = u["lab_pot"] * act
        Lr = max(mercado.sum(), 1e-9) / max(u["lab_mercado"].sum(), 1e-9)
        mercado = mercado * Lr ** (-(p.alfa + p.gamma))     # menos manos: salario algo mayor, tarta menor
        escala_cap = Lr ** (1 - p.alfa - p.gamma)
        prest = pen_imp * (ad & ~et) + sub_imp * (et & ~act)
        # el trabajador cuenta, descontada, la pensión que espera: más cuanto más cerca está de jubilarse
        cerca = np.clip((edad - 18) / max(pol.edad_jubilacion - 18, 1), 0, 1) ** 3
        pension_esperada = 0.5 * cerca * pen_imp * act
    else:
        mercado, prest, pension_esperada = u["lab_mercado"], 0.0, 0.0
    lab = (1 - z) * mercado + z * (mercado[act].mean() if act.any() else 0.0) * act
    lab = lab * (1 + 0.4 * d_anti * u["lerner"])
    cap = (1 - s) * u["cap_total"] * u["cuota_cap"]
    ben = (1 - s) * u["beneficio0"] * u["cuota_ben"] * (1 - 0.4 * d_anti)
    renta = u["renta_rec"] * (0.4 + 0.6 * fx)
    ren = (1 - pol.regalia) * renta * u["cuota_ren"]
    base = (cap + ben + ren) * escala_cap
    med = max(np.median(lab[act]), 1e-9) if act.any() else 1.0
    tipo = np.clip(pol.irpf_nivel * (np.maximum(lab, 1e-9) / med) ** pol.irpf_prog, 0, 0.85)
    t_lab = tipo * lab
    t_cap = pol.imp_capital * base * (1 - u["evasion"])
    t_pat = pol.imp_patrimonio * np.maximum(w - pol.exencion_patrimonio * w.mean(), 0) * (1 - u["evasion"])
    privado = lab + base
    t_ef = (t_lab.sum() + t_cap.sum() + t_pat.sum()) / max(privado.sum(), 1e-9)
    tarta = (1 - 0.5 * t_ef ** 2) * (1 - p.ineficiencia_plan * s) * (1 - 0.25 * z)
    iva_rec = pol.iva / (1 + pol.iva) * u["gasto_total"]
    ingresos = (t_lab.sum() + t_cap.sum() + t_pat.sum() + pol.regalia * renta + s * u["cap_total"]
                + (1 - pol.regalia) * renta * (1 - u["cuota_ren"].sum())) * tarta + iva_rec
    G = ingresos * (1 - u["tasa_corr"])
    carga_deuda = 0.0
    if p.deuda_publica:
        d = 0.0 if soc.austeridad > 0 else min(pol.deficit, p.regla_fiscal)
        G = max(G - u["interes"], 0.0) + d * u["Y"]
        # el coste futuro solo lo ve quien mira lejos; tras un impago reciente, el recuerdo lo agranda
        carga_deuda = 4 * d * (1 + soc.deuda / u["Y"]) * (1 + 20 * soc.prima_rep)
    if p.estado_bienestar:
        M = float(np.sum(prest))
        if M > 0.8 * G and M > 0:
            prest, M = prest * 0.8 * G / M, 0.8 * G
        G = G - M
    Y = u["Y"]
    n_ad = max(ad.sum(), 1)
    i_seg = 1 - np.exp(-(G * pol.gasto_seguridad / Y) / 0.02)
    i_edu = 1 - np.exp(-(G * pol.gasto_educacion / Y) / 0.04)
    i_san = 1 - np.exp(-(G * pol.gasto_sanidad / Y) / 0.05)
    i_inf = 1 - np.exp(-(G * pol.gasto_infra / Y) / 0.03)
    seg = (1 - p.perdida_inseguridad * (1 - i_seg)) / (1 - p.perdida_inseguridad * (1 - soc.idx["seg"]))
    transfer = G * pol.gasto_transferencias / n_ad
    servicios = G * (pol.gasto_educacion + pol.gasto_sanidad) / n_ad * (1 - 0.6 * rw)
    neto = ((lab - t_lab + base - t_cap - t_pat) * tarta * seg + transfer + prest) / (1 + pol.iva) + servicios
    neto = neto[ad]
    util = np.log(np.maximum(neto + (pension_esperada[ad] if p.estado_bienestar else 0.0), 0.05 * soc.c_sub))
    if p.estado_bienestar and p.clientelismo > 0:
        # lealtad del beneficiario: quien hoy vive de una prestación premia al programa que se la mantiene o sube
        hoy = u["prest_ind"][ad]
        dep = hoy > 0
        cambio = np.log((np.asarray(prest)[ad] + 0.05 * soc.c_sub) / (hoy + 0.05 * soc.c_sub))
        util = util + p.clientelismo * 0.3 * np.clip(cambio, -1, 1) * dep
    futuro = (0.5 * i_inf + 0.5 * i_edu + 0.2 * i_san + 0.2 * pol.antimonopolio * (1 - s)
              - 0.4 * (pol.extraccion - 1) - 0.2 * s - 0.2 * z)
    futuro = futuro - carga_deuda
    f = soc.educacion[ad] if prevision is None else prevision
    a = soc.altruismo[ad]
    U = (1 - a) * (util + 0.5 * f * futuro) + a * (util.mean() + 0.5 * f * futuro)
    return U, dict(neto=neto, util=util, futuro=futuro, ingresos=ingresos)


def _dos_vueltas(U, pesos):
    """Segunda vuelta entre los dos programas con más primeras preferencias."""
    nc = U.shape[1]
    if nc == 1:
        return 0, 1.0
    primeras = np.bincount(U.argmax(1), weights=pesos, minlength=nc)
    a, b = np.argsort(primeras)[-2:][::-1]
    va = pesos[U[:, a] >= U[:, b]].sum()
    tot = max(pesos.sum(), 1e-9)
    return (int(a), float(va / tot)) if va >= tot - va else (int(b), float(1 - va / tot))


def decidir(soc):
    """Devuelve (nueva Politica, info)."""
    p, r = soc.p, soc.rng
    cands = candidatas(soc.politica, r, extendido=p.estado_bienestar, deuda=p.deuda_publica)
    if p.menu_desregulador:   # desregular sin tener que comprar el resto de un paquete
        from dataclasses import replace as _rep
        cands.append(_rep(soc.politica, nombre="desregulacion", antimonopolio=0.0))
    plataforma = p.clientelismo > 0 if p.plataforma_electoral is None else bool(p.plataforma_electoral)
    if p.estado_bienestar and plataforma:
        cands.append(electoralista(soc.politica, p.deuda_publica))
    llm = p.decisor_llm
    if llm is not None:
        try:
            cands += llm.proponer(soc, cands)
        except Exception as e:  # el LLM nunca debe tumbar la simulación
            soc.eventos.append({"anio": soc.t, "evento": "llm_error", "detalle": str(e)[:200]})
    ad = soc.ultimo["adulto"]
    n = int(ad.sum())
    res = [incidencia(soc, c) for c in cands]
    U = np.column_stack([x[0] for x in res])
    edu, conf = soc.educacion[ad], soc.confianza[ad]
    w, rw = soc.ultimo["riqueza_ini"][ad], soc.ultimo["rw"][ad]
    info = {}
    reg = soc.regimen
    if reg == "democracia":
        k = p.poder_dinero
        vota = r.random(n) < np.clip(0.35 + 0.40 * edu + 0.25 * conf, 0, 1)
        if vota.sum() < 5:
            vota[:] = True
        ruido = r.gumbel(0, 0.05, U.shape) * (1.2 - edu)[:, None]
        # referencia: qué habría salido sin dinero
        pv = pesos_voto(soc, soc.ultimo["impuestos"][ad])
        # referencia: una persona, un voto y sin dinero
        limpio, _ = _dos_vueltas((U + ruido)[vota], np.ones(vota.sum()))
        # donaciones: grandes fortunas + pequeño donante
        don = p.tasa_donacion * w * (rw >= 0.9) + 0.002 * np.median(w)
        if p.donacion_beneficios > 0:   # los dueños de empresas donan en proporción a su beneficio de monopolio
            don = don + p.donacion_beneficios * (soc.ultimo["beneficio"] * soc.ultimo["cuota_ben"])[ad]
        M = np.bincount(U.argmax(1), weights=don, minlength=len(cands))
        vivos = np.ones(len(cands), bool)
        if k > 0 and p.canal_agenda:
            n_keep = max(2, int(np.ceil(len(cands) / (1 + p.agenda_dureza * k))))
            vivos[:] = False
            vivos[np.argsort(M)[-n_keep:]] = True
        Up = U + ruido + k * p.canal_persuasion * p.fuerza_persuasion * (1 - edu)[:, None] * (M / max(M.max(), 1e-9))[None, :]
        Up[:, ~vivos] = -np.inf
        if llm is not None and hasattr(llm, "votar"):
            try:
                Up = llm.votar(soc, cands, Up, vivos)
            except Exception as e:
                soc.eventos.append({"anio": soc.t, "evento": "llm_error", "detalle": str(e)[:200]})
        g, apoyo = _dos_vueltas(Up[vota], pv[vota])
        info = dict(apoyo=apoyo, participacion=float(vota.mean()), coincide_mayoria=bool(g == limpio),
                    dinero_ganador=float(M[g] / max(M.sum(), 1e-9)))
        soc.congruencia = float(g == limpio)
    elif reg == "sorteo":
        asamblea = r.choice(n, min(60, n), replace=False)
        g, apoyo = _dos_vueltas(U[asamblea], np.ones(asamblea.size))
        info = dict(apoyo=apoyo)
    elif reg == "oligarquia":
        e = rw >= 0.95
        g, apoyo = _dos_vueltas(U[e], w[e])
        info = dict(apoyo=apoyo)
    elif reg == "autocracia":
        el = soc.elite[ad]
        if not el.any():
            el = rw >= 0.98
        tc = soc.ultimo["tasa_corr"]
        punt = []
        for (_, aux) in res:
            botin = tc * aux["ingresos"] / el.sum()
            pobres = float((aux["neto"] < 1.2 * soc.c_sub).mean())
            punt.append(np.log(aux["neto"][el].mean() + botin) - 3 * max(0.0, pobres - 0.25))
        g = int(np.argmax(punt))
    elif reg == "tecnocracia":
        punt = [aux["util"].mean() + 0.5 * aux["futuro"] for (_, aux) in res]
        g = int(np.argmax(punt))
    else:
        raise ValueError(f"régimen desconocido: {reg}")
    return cands[g], info
