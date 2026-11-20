"""Varios países con regímenes distintos que comparten un mundo.

Cada año, después de que cada país dé su paso, se mueven tres cosas:

  * CAPITAL. Los ahorradores de cada país comparan el rendimiento neto de su
    capital en casa con el que obtendrían fuera (rendimiento bruto, menos el
    impuesto al capital del país de destino, menos un descuento por corrupción
    y malestar social) y desplazan parte hacia el mejor destino. El capital
    que sale produce, paga salarios e impuestos allí donde se instala.
  * PERSONAS. Los adultos jóvenes comparan lo que consume alguien como ellos
    aquí y fuera; si la diferencia supera el coste de emigrar, parte se marcha
    con su formación y su riqueza (fuga de cerebros incluida).
  * MINERALES. Hay un precio mundial único: sube cuando la economía mundial
    crece más deprisa que la extracción.

`movilidad_capital` y `apertura_inmigracion` de cada país regulan los flujos.
"""
import numpy as np
from .modelo import Sociedad, Parametros


class Mundo:
    def __init__(self, paises: dict, semilla: int = 0, coste_emigrar: float = 0.35,
                 tasa_migracion: float = 0.02, tasa_capital: float = 0.5):
        """paises: {nombre: dict de cambios sobre Parametros}"""
        self.rng = np.random.default_rng(10_000 + semilla)
        self.nombres = list(paises)
        self.paises = []
        for i, (n, cambios) in enumerate(paises.items()):
            s = Sociedad(Parametros(**{**cambios, "semilla": semilla * 100 + i}))
            s.nombre = n
            self.paises.append(s)
        k = len(self.paises)
        self.inv = np.zeros((k, k))        # inv[i, j] = capital de residentes de i instalado en j
        self.migr = np.zeros((k, k), int)  # migr[i, j] = personas que han ido de i a j (acumulado)
        self.coste, self.tasa_m, self.tasa_k = coste_emigrar, tasa_migracion, tasa_capital
        self._ref_precio = None
        self.sesgo_local = 0.01

    def paso(self):
        P, k = self.paises, len(self.paises)
        for s in P:
            if s._adulto().sum() >= 20:
                s.paso()
        u = [s.ultimo for s in P]
        # ---------------- capital
        bruto = np.array([x["cap_privado"] / x["K"] for x in u])                        # rendimiento bruto
        riesgo = np.array([0.5 * x["tasa_corr"] + 0.05 * s.malestar for x, s in zip(u, P)])
        fuera = np.array([b * (1 - s.politica.imp_capital) * (1 - r) for b, s, r in zip(bruto, P, riesgo)])
        casa = np.array([b * (1 - s.politica.imp_capital * (1 - x["evasion"].mean())) - s.politica.imp_patrimonio
                         for b, s, x in zip(bruto, P, u)])
        for i, s in enumerate(P):
            alt = fuera.copy(); alt[i] = -np.inf
            j = int(np.argmax(alt))
            brecha = alt[j] - casa[i] - self.sesgo_local     # invertir lejos tiene un coste
            self.inv[i] *= 0.98                               # las posiciones viejas se van deshaciendo
            kres = u[i]["K_res"]
            if brecha > 0:
                self.inv[i, j] += min(self.tasa_k * brecha * 10, 0.05) * kres * s.p.movilidad_capital
            for d in range(k):                                    # repatriación si ya no compensa
                if d != i and fuera[d] < casa[i]:
                    self.inv[i, d] *= 0.9
            tot = self.inv[i].sum()
            if tot > 0.8 * kres:
                self.inv[i] *= 0.8 * kres / tot
        for i, s in enumerate(P):
            s.k_salida = float(self.inv[i].sum())
            s.k_entrada = float(self.inv[:, i].sum())
        pagos = np.array([s.pago_exterior for s in P])
        for i, s in enumerate(P):
            # lo que cobran los residentes de i por su capital en cada j (reparto proporcional)
            s.renta_exterior = float(sum(pagos[j] * self.inv[i, j] / max(self.inv[:, j].sum(), 1e-9)
                                         for j in range(k) if j != i))
        # ---------------- personas
        cmed = np.array([np.median(s.consumo[s._adulto()]) if s._adulto().any() else 0 for s in P])
        for i, s in enumerate(P):
            alt = cmed * np.array([q.p.apertura_inmigracion for q in P]); alt[i] = 0
            j = int(np.argmax(alt))
            if alt[j] <= 0 or s._adulto().sum() < 50 or P[j].uid.size >= P[j].p.poblacion_max:
                continue
            joven = (s.edad >= 18) & (s.edad <= 40)
            # cada cual compara su propio consumo con el del ciudadano mediano de destino
            ganancia = np.log(np.maximum(cmed[j], 1e-9) / np.maximum(s.consumo, 0.2 * s.c_sub)) - self.coste
            prob = self.tasa_m * P[j].p.apertura_inmigracion * np.clip(ganancia, 0, 2) * joven
            se_va = self.rng.random(s.uid.size) < prob
            if se_va.any():
                P[j].inmigrar(s.emigrar(se_va))
                self.migr[i, j] += int(se_va.sum())
        # ---------------- precio mundial del mineral
        demanda = sum(x["Y"] - x["Y_mineral"] for x in u)
        oferta = sum(x["Y_mineral"] / max(s.precio_mineral * s.A ** 0.7, 1e-9) for x, s in zip(u, P))
        if oferta > 0:
            ratio = demanda / oferta
            self._ref_precio = self._ref_precio or ratio
            precio = float(np.clip((ratio / self._ref_precio) ** 0.3, 0.3, 5))
            for s in P:
                s.precio_mineral = precio

    def simular(self, anios: int):
        for _ in range(anios):
            self.paso()
        return {s.nombre: s.historial for s in self.paises}
