"""Vector de política pública y catálogo de programas ("plataformas").

Una Politica es todo lo que un gobierno puede decidir en el modelo: impuestos,
reparto del gasto, política antimonopolio, ritmo de extracción de recursos y
grado de propiedad estatal. Los regímenes (regimenes.py) solo se diferencian
en QUIÉN elige la Politica y con qué objetivo.
"""
from dataclasses import dataclass, replace, asdict, fields
import numpy as np


@dataclass
class Politica:
    nombre: str = "statu_quo"
    # --- impuestos ---
    irpf_nivel: float = 0.25        # tipo medio que paga la renta laboral mediana
    irpf_prog: float = 0.15         # progresividad: tipo_i = nivel*(renta_i/mediana)^prog
    imp_capital: float = 0.20       # tipo plano sobre rentas del capital, beneficios y rentas de recursos
    imp_patrimonio: float = 0.0     # tipo anual sobre la riqueza que excede la exención
    exencion_patrimonio: float = 3.0  # exención, en múltiplos de la riqueza media
    iva: float = 0.10               # impuesto al consumo (regresivo)
    imp_sucesiones: float = 0.10    # sobre herencias por encima de 1x riqueza media
    regalia: float = 0.30           # parte de la renta de recursos naturales que se queda el Estado
    # --- regulación ---
    antimonopolio: float = 0.5      # 0 = nada, 1 = troceo agresivo de empresas dominantes
    extraccion: float = 1.0         # multiplicador del ritmo de extracción de recursos
    propiedad_estatal: float = 0.0  # fracción del capital productivo colectivizada
    compresion_salarial: float = 0.0  # 0 = salario de mercado, 1 = salario igual para todos
    # --- reparto del gasto (se normaliza a 1) ---
    gasto_transferencias: float = 0.25
    gasto_educacion: float = 0.20
    gasto_sanidad: float = 0.20
    gasto_infra: float = 0.20
    gasto_seguridad: float = 0.15
    # --- estado de bienestar (solo actúan con Parametros.estado_bienestar=True) ---
    edad_jubilacion: float = 67.0   # a partir de esta edad no se trabaja
    pension: float = 0.0            # pensión pública, en múltiplos del salario neto mediano
    subsidio_inactividad: float = 0.0  # prestación a quien está en edad de trabajar y no trabaja (ídem)
    deficit: float = 0.0            # déficit TOTAL buscado (intereses incluidos), como parte del PIB (solo con deuda_publica=True)

    def normalizada(self) -> "Politica":
        g = np.array([self.gasto_transferencias, self.gasto_educacion, self.gasto_sanidad,
                      self.gasto_infra, self.gasto_seguridad], dtype=float)
        g = np.clip(g, 0.0, None)
        g = g / g.sum() if g.sum() > 0 else np.full(5, 0.2)
        c = lambda v, a, b: float(min(max(v, a), b))
        return replace(
            self,
            irpf_nivel=c(self.irpf_nivel, 0.0, 0.7), irpf_prog=c(self.irpf_prog, -0.3, 0.8),
            imp_capital=c(self.imp_capital, 0.0, 0.8), imp_patrimonio=c(self.imp_patrimonio, 0.0, 0.08),
            iva=c(self.iva, 0.0, 0.35), imp_sucesiones=c(self.imp_sucesiones, 0.0, 0.9),
            regalia=c(self.regalia, 0.0, 1.0), antimonopolio=c(self.antimonopolio, 0.0, 1.0),
            extraccion=c(self.extraccion, 0.2, 2.5), propiedad_estatal=c(self.propiedad_estatal, 0.0, 1.0),
            compresion_salarial=c(self.compresion_salarial, 0.0, 0.95),
            gasto_transferencias=float(g[0]), gasto_educacion=float(g[1]), gasto_sanidad=float(g[2]),
            gasto_infra=float(g[3]), gasto_seguridad=float(g[4]),
            edad_jubilacion=c(self.edad_jubilacion, 55, 75), pension=c(self.pension, 0.0, 1.0),
            subsidio_inactividad=c(self.subsidio_inactividad, 0.0, 0.9), deficit=c(self.deficit, 0.0, 0.08),
        )

    def como_dict(self):
        return asdict(self)


CAMPOS_NUMERICOS = [f.name for f in fields(Politica) if f.name not in ("nombre", "exencion_patrimonio")]

# Programas arquetípicos. Son puntos de partida del debate político del modelo,
# no juicios: los nombres describen el contenido del vector, nada más.
ARQUETIPOS = {
    "socialdemocrata": Politica("socialdemocrata", 0.34, 0.25, 0.30, 0.010, 3.0, 0.15, 0.30, 0.60, 0.8, 0.8, 0.0, 0.0,
                                0.35, 0.20, 0.20, 0.15, 0.10),
    "liberal": Politica("liberal", 0.18, 0.05, 0.15, 0.0, 3.0, 0.10, 0.05, 0.20, 0.5, 1.0, 0.0, 0.0,
                        0.10, 0.25, 0.20, 0.25, 0.20),
    "estado_minimo": Politica("estado_minimo", 0.06, 0.0, 0.05, 0.0, 3.0, 0.05, 0.0, 0.05, 0.0, 1.3, 0.0, 0.0,
                              0.0, 0.05, 0.05, 0.10, 0.80),
    "pro_capital": Politica("pro_capital", 0.22, -0.10, 0.05, 0.0, 3.0, 0.20, 0.0, 0.05, 0.05, 1.5, 0.0, 0.0,
                            0.10, 0.15, 0.15, 0.30, 0.30),
    "redistributivo": Politica("redistributivo", 0.30, 0.40, 0.45, 0.030, 2.0, 0.05, 0.50, 0.90, 0.6, 1.6, 0.0, 0.0,
                               0.60, 0.10, 0.15, 0.05, 0.10),
    "conservacionista": Politica("conservacionista", 0.28, 0.15, 0.25, 0.005, 3.0, 0.12, 0.20, 0.70, 0.6, 0.4, 0.0, 0.0,
                                 0.20, 0.25, 0.20, 0.25, 0.10),
    "colectivista": Politica("colectivista", 0.20, 0.10, 0.50, 0.020, 1.0, 0.10, 0.80, 1.00, 0.0, 1.2, 0.9, 0.7,
                             0.25, 0.25, 0.20, 0.15, 0.15),
}
ARQUETIPOS = {k: v.normalizada() for k, v in ARQUETIPOS.items()}


def mutar(pol: Politica, rng: np.random.Generator, escala: float = 1.0, nombre: str = "reforma",
          extendido: bool = False, deuda: bool = False) -> Politica:
    """Reforma incremental: pequeña perturbación aleatoria de la política vigente."""
    d = pol.como_dict()
    sig = {"irpf_nivel": 0.04, "irpf_prog": 0.06, "imp_capital": 0.05, "imp_patrimonio": 0.006, "iva": 0.03,
           "imp_sucesiones": 0.08, "regalia": 0.10, "antimonopolio": 0.12, "extraccion": 0.15,
           "propiedad_estatal": 0.03, "compresion_salarial": 0.03}
    for k, s in sig.items():
        d[k] = d[k] + rng.normal(0, s * escala)
    for k in ("gasto_transferencias", "gasto_educacion", "gasto_sanidad", "gasto_infra", "gasto_seguridad"):
        d[k] = d[k] * np.exp(rng.normal(0, 0.25 * escala))
    if extendido:
        d["edad_jubilacion"] += rng.normal(0, 1.5 * escala)
        d["pension"] += rng.normal(0, 0.08 * escala)
        d["subsidio_inactividad"] += rng.normal(0, 0.06 * escala)
    if deuda:
        d["deficit"] += rng.normal(0, 0.01 * escala)
    d["nombre"] = nombre
    return Politica(**d).normalizada()


# Con estado de bienestar, cada programa tipo trae su postura sobre jubilación, pensiones y subsidios
BIENESTAR = {"socialdemocrata": (65, 0.55, 0.35), "liberal": (67, 0.30, 0.10), "estado_minimo": (70, 0.0, 0.0),
             "pro_capital": (68, 0.20, 0.0), "redistributivo": (62, 0.75, 0.55), "conservacionista": (66, 0.45, 0.20),
             "colectivista": (62, 0.55, 0.25)}


DEFICIT = {"socialdemocrata": 0.02, "liberal": 0.01, "estado_minimo": 0.0, "pro_capital": 0.02,
           "redistributivo": 0.05, "conservacionista": 0.01, "colectivista": 0.03}


def electoralista(pol: Politica, deuda: bool = False) -> Politica:
    """Programa de compra de votos: más prestaciones hoy, pagadas recortando la inversión
    (infraestructura y educación), cuyo coste solo ve el votante que mira al futuro."""
    if deuda:   # con deuda no hace falta recortar nada hoy: se paga con déficit
        return replace(pol, nombre="electoralista", subsidio_inactividad=pol.subsidio_inactividad + 0.10,
                       pension=pol.pension + 0.10, edad_jubilacion=pol.edad_jubilacion - 1.0,
                       gasto_transferencias=pol.gasto_transferencias * 1.3, deficit=pol.deficit + 0.03).normalizada()
    return replace(pol, nombre="electoralista", subsidio_inactividad=pol.subsidio_inactividad + 0.10,
                   pension=pol.pension + 0.10, edad_jubilacion=pol.edad_jubilacion - 1.0,
                   gasto_transferencias=pol.gasto_transferencias * 1.3,
                   gasto_infra=pol.gasto_infra * 0.5, gasto_educacion=pol.gasto_educacion * 0.6).normalizada()


def candidatas(pol: Politica, rng: np.random.Generator, n_reformas: int = 5, extendido: bool = False,
               deuda: bool = False):
    """Menú de programas sobre el que decide cada régimen."""
    lista = [replace(pol, nombre="statu_quo")]
    lista += [mutar(pol, rng, 1.0, f"reforma_{i+1}", extendido, deuda) for i in range(n_reformas)]
    if extendido:
        lista += [replace(v, edad_jubilacion=BIENESTAR[k][0], pension=BIENESTAR[k][1],
                          subsidio_inactividad=BIENESTAR[k][2]) for k, v in ARQUETIPOS.items()]
    else:
        lista += list(ARQUETIPOS.values())
    if deuda:
        lista = [lista[0]] + lista[1:1 + n_reformas] + [replace(v, deficit=DEFICIT[v.nombre]) for v in lista[1 + n_reformas:]]
    return lista
