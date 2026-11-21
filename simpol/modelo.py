"""Sociedad artificial: individuos, empresas, recursos naturales y Estado.

Paso de tiempo = 1 año. Todo está vectorizado con numpy: cada atributo de los
individuos es un array. Cada supuesto es un parámetro de `Parametros`; ninguno
es una verdad: el libro debe enseñar qué pasa cuando se cambian.
"""
from dataclasses import dataclass, field, asdict
import numpy as np

from .politica import Politica, ARQUETIPOS
from .metricas import gini, cuota_top, hhi, rangos
from . import regimenes


@dataclass
class Parametros:
    # --- población ---
    n_inicial: int = 800            # adultos al empezar
    poblacion_max: int = 6000       # tope técnico
    sigma_habilidad: float = 0.50   # dispersión del talento innato (lognormal)
    herencia_habilidad: float = 0.35  # cuánto del talento se hereda (0 = nada)
    desigualdad_inicial: float = 0.9  # dispersión lognormal de la riqueza inicial
    altruismo_medio: float = 0.25   # peso medio del bienestar ajeno al votar (0..1)
    educacion_inicial: float = 0.45
    fecundidad: float = 1.12        # hijos por adulto (asexual); ~1 = reemplazo
    # --- economía ---
    alfa: float = 0.33              # peso del capital en la producción
    gamma: float = 0.06             # peso del recurso renovable (tierra/ecosistema)
    depreciacion: float = 0.05
    elasticidad_trabajo: float = 0.30  # respuesta del esfuerzo al tipo marginal
    ventaja_riqueza: float = 0.06   # el capital grande rinde más (wealth-attained advantage)
    prima_educacion: float = 1.0    # productividad = talento*(1+prima*educación)
    crecimiento_ptf: float = 0.020  # crecimiento máximo anual de la productividad
    subsistencia_rel: float = 0.30  # consumo de subsistencia / renta per cápita inicial
    # --- empresas y monopolio ---
    n_empresas: int = 40
    rendimientos_escala: float = 0.5  # 0 = Gibrat puro; >0 = el grande crece más (efectos de red)
    elasticidad_demanda: float = 2.0  # margen (Lerner) = HHI / elasticidad
    entrada_base: float = 2.0       # nuevas empresas por año sin barreras
    # --- recursos ---
    abundancia_minerales: float = 1.0  # 1 => renta mineral ~5 % del PIB inicial
    regeneracion: float = 0.04      # crecimiento logístico del recurso renovable
    extraccion_renovable: float = 0.02
    extraccion_mineral: float = 0.012
    propiedad_recursos: str = "concentrada"  # concentrada | comunal | estatal
    mal_holandes: float = 0.5       # freno de la PTF por dependencia de rentas minerales
    # --- Estado y política ---
    regimen: str = "democracia"
    poder_dinero: float = 0.0       # kappa: 0 = el dinero no pesa; >1 = plutocracia de facto
    estado_bienestar: bool = False  # True: se votan edad de jubilación, pensión y subsidio de inactividad
    deuda_publica: bool = False     # True: el Estado puede gastar más de lo que ingresa y se vota el déficit
    regla_fiscal: float = 0.08      # déficit máximo permitido (0 = presupuesto equilibrado por ley)
    coste_impago: float = 0.10      # caída del PIB el año siguiente a un impago (se disipa un 25 % anual)
    perdida_bancaria: float = 0.10  # parte del ahorro de TODOS que se pierde en la crisis bancaria del impago
    limite_deuda: float = 1.5       # deuda/PIB a partir de la cual nadie presta: impago
    clientelismo: float = 0.0       # compra de votos: 0 = nadie la intenta; >0 = el gobierno ofrece un programa
                                    # electoralista y los beneficiarios premian a quien mantiene su prestación
    plataforma_electoral: object = None  # None: el programa electoralista entra en el menú si clientelismo > 0 (comportamiento
                                    # original); True/False lo fuerza, para separar lealtad y menú (revisión N01)
    restriccion_credito: bool = False  # True: la educación privada depende de lo que la familia puede pagar
    coste_educacion: float = 1.5    # renta (en medianas) con la que una familia costea sola toda la educación
    # --- constantes políticas (antes fijas en el código; los valores por defecto son los originales) ---
    intensidad_captura: float = 8.0   # c en la función de captura
    forma_captura: str = "exp"        # exp | lineal | logistica | potencia (ver regimenes.captura)
    fuerza_persuasion: float = 0.35   # utilidad que añade la publicidad al votante sin formación
    tasa_donacion: float = 0.01       # parte de su riqueza que dona el decil más rico
    agenda_dureza: float = 2.0        # programas en la papeleta = techo(n / (1 + dureza*kappa))
    donacion_beneficios: float = 0.0  # parte del beneficio de monopolio que los dueños donan (0 = original)
    menu_desregulador: bool = False   # True: se ofrece además el statu quo sin política antimonopolio
    canal_agenda: bool = True       # los tres canales del dinero se pueden apagar por separado
    canal_persuasion: bool = True
    canal_captura: bool = True
    tipo_voto: str = "igual"        # igual | impuestos (1 + factor*impuestos/media) | impuestos_puro | censitario
    factor_impuestos: float = 1.0   # peso de los impuestos pagados en el voto (tipo_voto="impuestos")
    # --- mundo abierto (solo actúan dentro de un Mundo, ver mundo.py) ---
    movilidad_capital: float = 1.0  # 0 = el capital no puede salir
    apertura_inmigracion: float = 1.0  # 0 = frontera cerrada
    legislatura: int = 4
    politica_inicial: str = "liberal"
    politica_fija: bool = False     # True: el régimen no cambia la política (estado mínimo, plan)
    evasion_max: float = 0.5
    perdida_inseguridad: float = 0.20  # caída del PIB sin gasto en seguridad/justicia
    ineficiencia_plan: float = 0.15    # pérdida de PIB con propiedad 100 % estatal (supuesto discutible)
    umbral_revuelta: float = 0.35
    permitir_revolucion: bool = True
    # --- decisión con LLM (opcional) ---
    decisor_llm: object = None      # ver simpol/llm.py
    semilla: int = 0


class Sociedad:
    def __init__(self, p: Parametros):
        self.p = p
        self.rng = np.random.default_rng(p.semilla)
        r = self.rng
        n = p.n_inicial
        self.t = 0
        self.regimen = p.regimen
        self.politica = ARQUETIPOS[p.politica_inicial] if isinstance(p.politica_inicial, str) else p.politica_inicial
        self.politica = self.politica.normalizada()
        # --- individuos ---
        self.uid = np.arange(n)
        self._sig_uid = n
        self.padre = np.full(n, -1)
        self.habilidad = r.lognormal(-p.sigma_habilidad ** 2 / 2, p.sigma_habilidad, n)
        self.educacion = np.clip(r.normal(p.educacion_inicial, 0.2, n), 0, 1)
        self.edad = r.integers(18, 70, n).astype(float)
        self.ruido_vida = r.normal(0, 6, n)
        self.ahorro = r.beta(2, 4, n)
        self.altruismo = np.clip(r.beta(2, 2, n) * 2 * p.altruismo_medio, 0, 1)
        self.riesgo = r.beta(2, 5, n)
        self.confianza = np.full(n, 0.6)
        self.rango_origen = np.full(n, np.nan)
        self.elite = np.zeros(n, bool)
        self.riqueza = r.lognormal(0, p.desigualdad_inicial, n)
        self.cuota_recurso = np.zeros(n)
        self.cuota_recurso_estado = 0.0
        self.impuestos = np.zeros(n)      # impuestos directos pagados el último año
        # apego al trabajo: con apego a, se trabaja mientras el salario neto supere subsidio/(1+a)
        self.apego = r.random(n) if p.estado_bienestar else np.zeros(n)
        self.salario_pot = np.full(n, np.inf)   # salario neto que cada uno cree que ganaría trabajando
        self.ref_salario = 0.0                  # salario neto mediano del año anterior
        self.deuda, self.austeridad, self.impagos = 0.0, 0, 0
        self.crisis, self.prima_rep = 0.0, 0.0   # recesión tras un impago y prima por mala reputación
        # posición exterior (la gestiona Mundo): capital de residentes fuera, capital extranjero dentro
        self.k_salida = self.k_entrada = self.renta_exterior = self.pago_exterior = 0.0
        self.precio_mineral = 1.0
        self.saldo_migratorio = 0
        self.nombre = p.regimen
        # --- macro ---
        self.A = 1.0
        self.Rr_cap = float(n)
        self.Rr = 0.9 * self.Rr_cap
        self.idx = {"edu": 0.5, "san": 0.5, "infra": 0.5, "seg": 0.6}
        self.captura = 0.0
        self.iva_pendiente = 0.0
        self.tipo_marginal = np.full(n, 0.2)
        self.consumo = np.ones(n)
        self.historial, self.eventos = [], []
        # calibrar escala: K/Y ~ 3 y renta mineral ~5 % * abundancia
        L = (self.habilidad * (1 + p.prima_educacion * self.educacion) * self._activo()).sum()
        R = p.extraccion_renovable * self.Rr
        K = 3.0 * L  # tanteo
        for _ in range(30):
            Y = L ** (1 - p.alfa - p.gamma) * K ** p.alfa * R ** p.gamma
            K = 3.0 * Y
        self.riqueza *= K / self.riqueza.sum()
        self.y0_pc = Y / n
        self.c_sub = p.subsistencia_rel * self.y0_pc
        self.Rn = 0.05 * Y * p.abundancia_minerales / p.extraccion_mineral  # precio del mineral = 1
        self.Rn0 = max(self.Rn, 1e-9)
        # derechos sobre los recursos
        if p.propiedad_recursos == "estatal":
            self.cuota_recurso_estado = 1.0
        elif p.propiedad_recursos == "concentrada":
            top = np.argsort(self.riqueza)[-max(2, n // 50):]
            self.cuota_recurso[top] = self.riqueza[top] / self.riqueza[top].sum()
        # empresas: cuota de mercado y dueño (uid; -1 = Estado)
        self.emp_cuota = r.dirichlet(np.full(p.n_empresas, 8.0))
        quintil = np.argsort(self.riqueza)[-n // 5:]
        self.emp_dueno = self.uid[r.choice(quintil, p.n_empresas)]
        if self.regimen == "autocracia":
            self._nueva_camarilla()
        self.ultimo = None
        self.malestar, self.congruencia = 0.0, np.nan
        self._muertes_privacion, self._edad_muerte = 0, np.nan

    # ------------------------------------------------------------------ utilidades
    def _activo(self):
        return (self.edad >= 18) & (self.edad < 67)

    def _adulto(self):
        return self.edad >= 18

    def _idx_de_uid(self, uids):
        """Índice actual de cada uid (los uid están siempre ordenados); -1 si ya no vive."""
        uids = np.asarray(uids)
        pos = np.searchsorted(self.uid, uids)
        pos = np.clip(pos, 0, self.uid.size - 1)
        return np.where(self.uid[pos] == uids, pos, -1)

    def _nueva_camarilla(self, lider=None):
        ad = np.where(self._adulto())[0]
        self.elite[:] = False
        k = max(3, ad.size // 50)
        self.elite[ad[np.argsort(self.riqueza[ad])[-k:]]] = True
        if lider is not None:
            self.elite[lider] = True

    # ------------------------------------------------------------------ economía
    def _economia(self):
        p, pol, r = self.p, self.politica, self.rng
        n = self.uid.size
        adulto = self._adulto()
        s, z = pol.propiedad_estatal, pol.compresion_salarial
        if p.estado_bienestar:
            edad_trab = adulto & (self.edad < pol.edad_jubilacion)
            sub_imp, pen_imp = pol.subsidio_inactividad * self.ref_salario, pol.pension * self.ref_salario
            # trabaja quien gana más trabajando que cobrando el subsidio (con su apego al trabajo)
            activo = edad_trab & (self.salario_pot * (1 + self.apego) >= sub_imp)
        else:
            edad_trab = activo = self._activo()
            sub_imp = pen_imp = 0.0
        prod = self.habilidad * (1 + p.prima_educacion * self.educacion)
        incentivo = np.clip((1 - z) * (1 - self.tipo_marginal), 0.02, 1.0)
        esfuerzo = incentivo ** p.elasticidad_trabajo
        trabajo = prod * esfuerzo * activo
        L = max(trabajo.sum(), 1e-9)
        K_res = max(self.riqueza.sum(), 1e-9)
        self.k_salida = min(self.k_salida, 0.8 * K_res)
        # la deuda pública la compran los ahorradores del país: ese ahorro deja de ser capital productivo
        K = max(K_res - self.k_salida + self.k_entrada - min(self.deuda, 0.7 * K_res), 1e-9)
        # recursos: el renovable entra en la producción; el mineral es un sector de rentas
        ext_r = min(pol.extraccion * p.extraccion_renovable, 0.5) * self.Rr
        ext_n = min(pol.extraccion * p.extraccion_mineral, 0.5) * self.Rn
        Y_pot = self.A * L ** (1 - p.alfa - p.gamma) * K ** p.alfa * max(ext_r, 1e-9) ** p.gamma
        # pérdidas: inseguridad, monopolio (peso muerto), planificación, corrupción
        H = hhi(self.emp_cuota)
        lerner = min(H / p.elasticidad_demanda, 0.5) * (1 - s)
        peso_muerto = 0.5 * p.elasticidad_demanda * lerner ** 2
        tasa_corr = regimenes.tasa_corrupcion(self)
        perdida = ((1 - p.perdida_inseguridad * (1 - self.idx["seg"])) * (1 - peso_muerto)
                   * (1 - p.ineficiencia_plan * s) * (1 - 0.3 * tasa_corr) * (1 - self.crisis))
        self.crisis *= 0.75
        self.prima_rep *= 0.98
        Y_nucleo = Y_pot * perdida
        Y_mineral = ext_n * self.precio_mineral * self.A ** 0.7   # el mineral se revaloriza con la economía
        Y = Y_nucleo + Y_mineral
        # --- reparto primario ---
        renta_rec = p.gamma * Y_nucleo + Y_mineral
        beneficio = lerner * (Y_nucleo - p.gamma * Y_nucleo)
        resto = Y_nucleo - p.gamma * Y_nucleo - beneficio
        cap_total = p.alfa / (1 - p.gamma) * resto
        lab_total = resto - cap_total
        n_act = max(activo.sum(), 1)
        lab = (1 - z) * lab_total * trabajo / L + z * lab_total / n_act * activo
        w = np.clip(self.riqueza, 0, None)
        pesos = w ** (1 + p.ventaja_riqueza)
        # el capital extranjero cobra su parte, paga el impuesto local y se la lleva
        parte_ext = self.k_entrada / K
        self.pago_exterior = (1 - s) * cap_total * parte_ext * (1 - pol.imp_capital)
        ingreso_estado = s * cap_total + (1 - s) * cap_total * parte_ext * pol.imp_capital
        # intereses de la deuda: tipo base + prima de riesgo que crece con la deuda; los cobran los tenedores
        tipo_deuda = 0.02 + self.prima_rep + 0.05 * max(self.deuda / Y - 0.6, 0.0)
        interes = tipo_deuda * self.deuda
        cap = ((1 - s) * cap_total * (1 - parte_ext) + self.renta_exterior + interes) * pesos / max(pesos.sum(), 1e-9)
        # beneficios de monopolio a los dueños
        cuota_ben = np.zeros(n)
        idx_d = self._idx_de_uid(self.emp_dueno)
        vivos = idx_d >= 0
        np.add.at(cuota_ben, idx_d[vivos], self.emp_cuota[vivos])
        ben = beneficio * cuota_ben
        ingreso_estado += beneficio * self.emp_cuota[~vivos].sum()
        # rentas de recursos
        regalias = pol.regalia * renta_rec
        privada = renta_rec - regalias
        if p.propiedad_recursos == "comunal":
            cuota_ren = adulto / max(adulto.sum(), 1)
        else:
            cuota_ren = self.cuota_recurso
        ren = privada * cuota_ren
        ingreso_estado += privada * (1 - cuota_ren.sum())
        # --- impuestos ---
        rw = rangos(w)
        mediana = np.median(lab[activo]) if activo.any() else 1.0
        tipo = np.clip(pol.irpf_nivel * (np.maximum(lab, 1e-9) / max(mediana, 1e-9)) ** pol.irpf_prog, 0, 0.85)
        t_lab = tipo * lab
        self.tipo_marginal = np.clip(tipo * (1 + pol.irpf_prog), 0, 0.95)
        evasion = np.clip(p.evasion_max * rw ** 3 * (1 - self.idx["seg"]) * (1 + self.captura), 0, 0.9)
        base_cap = cap + ben + ren
        t_cap = pol.imp_capital * base_cap * (1 - evasion)
        base_pat = np.maximum(w - pol.exencion_patrimonio * w.mean(), 0)
        t_pat = pol.imp_patrimonio * base_pat * (1 - evasion)
        self.impuestos = t_lab + t_cap + t_pat
        lab_pot = lab_total * prod * esfuerzo / L * adulto          # lo que ganaría cada adulto si trabajara
        tipo_pot = np.clip(pol.irpf_nivel * (np.maximum(lab_pot, 1e-9) / max(mediana, 1e-9)) ** pol.irpf_prog, 0, 0.85)
        self.salario_pot = lab_pot * (1 - tipo_pot)
        self.ref_salario = float(np.median((lab - t_lab)[activo])) if activo.any() else 0.0
        ingresos = t_lab.sum() + t_cap.sum() + t_pat.sum() + regalias + ingreso_estado + self.iva_pendiente + self._herencias_estado
        self._herencias_estado = 0.0
        fuga = tasa_corr * ingresos
        deficit_real = 0.0
        if p.deuda_publica:
            if self.austeridad > 0:
                self.austeridad -= 1
            else:
                deficit_real = min(pol.deficit, p.regla_fiscal) * Y
            if self.deuda / Y > p.limite_deuda or interes > 0.4 * ingresos:      # impago
                quita = 0.6 * self.deuda
                w = np.clip(w - quita * pesos / max(pesos.sum(), 1e-9), 0, None)   # pierden los tenedores
                self.deuda -= quita
                self.austeridad, deficit_real = 10, 0.0
                self.confianza *= 0.8
                # el impago no lo pagan solo los tenedores: crisis bancaria, recesión y peor crédito futuro
                w = w * (1 - p.perdida_bancaria)
                self.crisis = p.coste_impago
                self.prima_rep += 0.02
                self.impagos += 1
                self.eventos.append({"anio": self.t, "evento": "impago"})
            self.deuda += deficit_real
        G = max(ingresos - fuga - interes, 0.0) + deficit_real
        # prestaciones: gasto obligatorio que se paga antes de repartir el resto del presupuesto
        pension = pen_imp * (adulto & ~edad_trab)
        subsidio = sub_imp * (edad_trab & ~activo)
        M = pension.sum() + subsidio.sum()
        if M > 0.8 * G and M > 0:
            pension, subsidio = pension * 0.8 * G / M, subsidio * 0.8 * G / M
            M = 0.8 * G
        G_total, G = G, G - M
        g_tr, g_ed, g_sa, g_in, g_se = (G * x for x in (pol.gasto_transferencias, pol.gasto_educacion,
                                                         pol.gasto_sanidad, pol.gasto_infra, pol.gasto_seguridad))
        self.idx = {"edu": 1 - np.exp(-(g_ed / Y) / 0.04), "san": 1 - np.exp(-(g_sa / Y) / 0.05),
                    "infra": 1 - np.exp(-(g_in / Y) / 0.03), "seg": 1 - np.exp(-(g_se / Y) / 0.02)}
        transfer = g_tr / max(adulto.sum(), 1) * adulto
        # la corrupción va a la camarilla (autocracia) o al 1 % mejor conectado
        if self.regimen == "autocracia" and self.elite.any():
            benef = self.elite & adulto
        else:
            benef = (rw >= 0.99) & adulto
        if not benef.any():
            benef = adulto
        botin = fuga * benef * w / max((benef * w).sum(), 1e-9)
        # --- consumo y ahorro ---
        neto = lab - t_lab + base_cap - t_cap - t_pat + transfer + botin + pension + subsidio
        prop_ahorro = np.clip(self.ahorro + 0.3 * rw, 0, 0.9)
        deseado = self.c_sub + (1 - prop_ahorro) * np.maximum(neto - self.c_sub, 0) + 0.03 * w
        gasto = np.clip(np.minimum(deseado, neto + w), 0, None) * adulto
        consumo_real = gasto / (1 + pol.iva)
        self.iva_pendiente = (gasto - consumo_real).sum()
        self.riqueza = np.clip(w * (1 - p.depreciacion) + neto - gasto, 0, None)  # el menor ahorra todo
        consumo_prev = self.consumo
        self.consumo = consumo_real
        # --- recursos ---
        self.Rr = max(self.Rr + p.regeneracion * self.Rr * (1 - self.Rr / self.Rr_cap) - ext_r, 1e-6)
        self.Rn = max(self.Rn - ext_n, 0.0)
        # --- productividad: educación, infraestructura y competencia la empujan ---
        innov = 0.4 * self.educacion[adulto].mean() + 0.3 * self.idx["infra"] + 0.3 * (1 - H) * (1 - 0.5 * s)
        dep = Y_mineral / Y
        self.A *= 1 + p.crecimiento_ptf * (0.2 + 0.8 * innov) * (1 - p.mal_holandes * dep)
        self.ultimo = dict(Y=Y, Y_mineral=Y_mineral, lab=lab, base_cap=base_cap, neto=neto, t_lab=t_lab,
                           activo=activo, adulto=adulto, rw=rw, hhi=H, lerner=lerner, ingresos=ingresos,
                           fuga=fuga, tasa_corr=tasa_corr, G=G, consumo_prev=consumo_prev,
                           renta_rec=renta_rec, beneficio=beneficio, ingreso_estado=ingreso_estado,
                           cap_total=cap_total, evasion=evasion, riqueza_ini=w,
                           lab_mercado=lab_total * trabajo / L, cuota_cap=pesos / max(pesos.sum(), 1e-9),
                           beneficio0=min(H / p.elasticidad_demanda, 0.5) * Y_nucleo * (1 - p.gamma),
                           cuota_ben=cuota_ben, cuota_ren=cuota_ren, gasto_total=gasto.sum(),
                           edad=self.edad.copy(), lab_pot=lab_pot, edad_trab=edad_trab, prest_ind=pension + subsidio, interes=interes, deficit_real=deficit_real, prestaciones=M, G_total=G_total,
                           ref_salario=self.ref_salario, K=K, K_res=K_res, cap_privado=(1 - s) * cap_total, impuestos=self.impuestos)

    _herencias_estado = 0.0

    # ------------------------------------------------------------------ empresas
    def _empresas(self):
        p, pol, r = self.p, self.politica, self.rng
        c = self.emp_cuota
        F = c.size
        # captura regulatoria: el dinero compra indulgencia del regulador
        self.captura = regimenes.captura(p, regimenes.kappa(self) * self.ultimo["lerner"]) * p.canal_captura
        # crecimiento: Gibrat + ventaja del grande
        c = c * np.exp(0.02 * p.rendimientos_escala * np.clip(c * F - 1, -1, 5) + r.normal(0, 0.08, F))
        c /= c.sum()
        vivas = c > 0.1 / p.n_empresas
        c, dueno = c[vivas], self.emp_dueno[vivas]
        # entrada: frenada por la concentración que el regulador tolera y por la propiedad estatal
        anti = pol.antimonopolio * (1 - self.captura) * np.sqrt(self.idx["seg"])
        barrera = np.clip(hhi(c) * 3 * (1 - anti) + self.captura * 0.5, 0, 0.95)
        n_ent = r.poisson(p.entrada_base * (1 - barrera) * (1 - pol.propiedad_estatal))
        ad = np.where(self._adulto())[0]
        if n_ent > 0 and ad.size:
            pe = self.riesgo[ad] * np.sqrt(self.riqueza[ad] + 1e-9) * (0.5 + self.educacion[ad])
            nuevos = r.choice(ad, n_ent, p=pe / pe.sum())
            c = np.concatenate([c, np.full(n_ent, 0.5 / p.n_empresas)])
            dueno = np.concatenate([dueno, self.uid[nuevos]])
        # antimonopolio: trocea a quien pase del tope
        if anti > 0.05 and ad.size:
            tope = 0.6 - 0.5 * anti
            for i in np.where(c / c.sum() > tope)[0]:
                exceso = c[i] - tope * c.sum()
                c[i] -= exceso
                c = np.concatenate([c, [exceso / 2, exceso / 2]])
                dueno = np.concatenate([dueno, self.uid[r.choice(ad, 2)]])
        self.emp_cuota, self.emp_dueno = c / c.sum(), dueno

    # ------------------------------------------------------------------ demografía
    def _demografia(self):
        p, pol, r = self.p, self.politica, self.rng
        n = self.uid.size
        self.edad += 1
        adulto = self.edad >= 18
        rw = rangos(self.riqueza)
        # mayoría de edad: la educación depende de la escuela pública y de la cuna
        nuevos = (self.edad == 18)
        if nuevos.any():
            ip = self._idx_de_uid(self.padre[nuevos])
            cuna = np.where(ip >= 0, rw[np.clip(ip, 0, n - 1)], rw[nuevos])
            self.rango_origen[nuevos] = cuna
            pub = self.idx["edu"]
            # hasta su primer año de ingresos, viven como su hogar de origen
            self.consumo[nuevos] = np.where(ip >= 0, self.consumo[np.clip(ip, 0, n - 1)], np.median(self.consumo[self.ultimo["adulto"]]))
            if p.restriccion_credito:
                # lo que la familia puede pagar: su renta neta (transferencias incluidas) frente al coste
                un, uad = self.ultimo["neto"], self.ultimo["adulto"]
                med = max(np.median(un[uad]), 1e-9)
                renta_hogar = np.where(ip >= 0, un[np.clip(ip, 0, n - 1)], med)
                puede = np.clip(renta_hogar / (p.coste_educacion * med), 0, 1)
                privada = 0.10 * cuna + 0.30 * puede
            else:
                privada = 0.40 * cuna
            self.educacion[nuevos] = np.clip(0.10 + 0.55 * pub + privada * (1 - 0.6 * pub)
                                             + r.normal(0, 0.10, nuevos.sum()), 0, 1)
        # muertes: vejez (la sanidad pública alarga la vida de todos; sin ella, solo la del rico) y privación
        vida = 58 + 22 * self.idx["san"] + 8 * rw * (1 - self.idx["san"]) + self.ruido_vida
        era_adulto = self.ultimo["adulto"]   # los que cumplen 18 hoy aún no han tenido ingresos
        privacion = np.clip(1 - self.consumo / self.c_sub, 0, 1) * era_adulto
        muere = (self.edad > vida) | (r.random(n) < 0.25 * privacion)
        # los menores de padres en la miseria también mueren más
        ip_all = self._idx_de_uid(self.padre)
        priv_padre = np.where(ip_all >= 0, privacion[np.clip(ip_all, 0, n - 1)], 0.0)
        muere |= (~adulto) & (r.random(n) < 0.10 * priv_padre)
        self._muertes_privacion = int((muere & adulto & (self.edad <= vida)).sum())
        self._edad_muerte = float(self.edad[muere & adulto].mean()) if (muere & adulto).any() else np.nan
        # nacimientos (antes de retirar a los muertos)
        fertil = (self.edad >= 22) & (self.edad <= 40) & ~muere
        prob = (p.fecundidad / 19) * np.clip(self.consumo / self.c_sub, 0.3, 1.2) * (1.25 - 0.5 * self.educacion)
        if n >= p.poblacion_max:
            prob = prob * 0
        padres = np.where(fertil & (r.random(n) < prob))[0]
        # herencias
        est_extra = 0.0
        media_w = self.riqueza.mean()
        idx_emp = self._idx_de_uid(self.emp_dueno)
        for i in np.where(muere)[0]:
            hs = np.where((self.padre == self.uid[i]) & ~muere)[0]
            w = self.riqueza[i]
            imp = pol.imp_sucesiones * max(w - media_w, 0) * (1 - self.ultimo["evasion"][i])
            est_extra += imp
            w -= imp
            mias = np.where(idx_emp == i)[0]
            if hs.size == 0 and self.padre[i] >= 0:      # sin hijos: heredan los hermanos
                hs = np.where((self.padre == self.padre[i]) & ~muere)[0]
            if hs.size == 0:                             # sin familia: un pariente lejano (adulto al azar)
                vivos_ad = np.where(adulto & ~muere)[0]
                if vivos_ad.size:
                    hs = r.choice(vivos_ad, 1)
            if hs.size:
                self.riqueza[hs] += w / hs.size
                self.cuota_recurso[hs] += self.cuota_recurso[i] / hs.size
                self.elite[hs] |= self.elite[i]
                self.emp_dueno[mias] = self.uid[hs[0]]
            else:
                est_extra += w
        self._herencias_estado += est_extra
        # retirar muertos y añadir recién nacidos
        k = padres.size
        viv = ~muere
        hab_h = np.exp(p.herencia_habilidad * np.log(self.habilidad[padres])
                       + r.normal(-p.sigma_habilidad ** 2 / 2 * (1 - p.herencia_habilidad),
                                  p.sigma_habilidad * np.sqrt(1 - p.herencia_habilidad ** 2), k))
        def junta(a, nuevos_v):
            return np.concatenate([a[viv], nuevos_v])
        uid_h = np.arange(self._sig_uid, self._sig_uid + k)
        self._sig_uid += k
        padre_uid = self.uid[padres]
        self.tipo_marginal = junta(self.tipo_marginal, np.full(k, 0.2))
        self.consumo = junta(self.consumo, np.full(k, self.c_sub))
        self.padre = junta(self.padre, padre_uid)
        self.habilidad = junta(self.habilidad, hab_h)
        self.educacion = junta(self.educacion, np.zeros(k))
        self.edad = junta(self.edad, np.zeros(k))
        self.ruido_vida = junta(self.ruido_vida, r.normal(0, 6, k))
        self.ahorro = junta(self.ahorro, np.clip(0.5 * self.ahorro[padres] + 0.5 * r.beta(2, 4, k), 0, 1))
        self.altruismo = junta(self.altruismo, np.clip(0.5 * self.altruismo[padres] + r.beta(2, 2, k) * p.altruismo_medio, 0, 1))
        self.riesgo = junta(self.riesgo, r.beta(2, 5, k))
        self.confianza = junta(self.confianza, self.confianza[padres])
        self.rango_origen = junta(self.rango_origen, np.full(k, np.nan))
        self.elite = junta(self.elite, self.elite[padres])
        self.riqueza = junta(self.riqueza, np.zeros(k))
        self.impuestos = junta(self.impuestos, np.zeros(k))
        self.apego = junta(self.apego, r.random(k) if p.estado_bienestar else np.zeros(k))
        self.salario_pot = junta(self.salario_pot, np.full(k, np.inf))
        self.cuota_recurso = junta(self.cuota_recurso, np.zeros(k))
        self.uid = junta(self.uid, uid_h)

    # ------------------------------------------------------------------ migración (la usa Mundo)
    CAMPOS = ["padre", "habilidad", "educacion", "edad", "ruido_vida", "ahorro", "altruismo", "riesgo", "confianza",
              "rango_origen", "elite", "riqueza", "cuota_recurso", "impuestos", "tipo_marginal", "consumo", "apego", "salario_pot"]

    def emigrar(self, mascara):
        """Saca a los individuos marcados y devuelve sus atributos (se llevan su riqueza)."""
        fuera = {c: getattr(self, c)[mascara].copy() for c in self.CAMPOS}
        for c in self.CAMPOS + ["uid"]:
            setattr(self, c, getattr(self, c)[~mascara])
        self.saldo_migratorio -= int(mascara.sum())
        return fuera

    def inmigrar(self, d):
        k = d["edad"].size
        if k == 0:
            return
        d = dict(d)
        d["padre"] = np.full(k, -1); d["elite"] = np.zeros(k, bool); d["cuota_recurso"] = np.zeros(k)
        d["confianza"] = np.full(k, 0.6); d["consumo"] = np.full(k, max(np.median(self.consumo[self._adulto()]), self.c_sub))
        for c in self.CAMPOS:
            setattr(self, c, np.concatenate([getattr(self, c), d[c]]))
        self.uid = np.concatenate([self.uid, np.arange(self._sig_uid, self._sig_uid + k)])
        self._sig_uid += k
        self.saldo_migratorio += k

    # ------------------------------------------------------------------ legitimidad y revuelta
    def _legitimidad(self):
        p, u = self.p, self.ultimo
        ad = self._adulto()
        n = self.uid.size
        # (los arrays cambian de tamaño con la demografía; el crecimiento se mide en agregado)
        crec = np.log(max(self.consumo[ad].mean(), 1e-9) / max(u["consumo_prev"][u["consumo_prev"] > 0].mean() if (u["consumo_prev"] > 0).any() else 1e-9, 1e-9))
        holgura = np.clip(self.consumo / (2 * self.c_sub), 0, 1)       # ¿llego a fin de mes?
        relativa = np.clip(self.consumo / max(np.median(self.consumo[ad]), 1e-9), 0, 1.5) / 1.5
        voz = regimenes.voz(self)                                       # ¿cuenta mi voto?
        senal = 0.30 * holgura + 0.20 * relativa + 0.25 * voz + 0.25 * np.clip(0.5 + 8 * crec, 0, 1) - 1.2 * u["tasa_corr"]
        self.confianza = np.clip(0.85 * self.confianza + 0.15 * senal, 0, 1)
        # privación absoluta (no llego a subsistir) o relativa (vivo con menos de la mitad que el ciudadano mediano)
        pobre = (self.consumo < 1.2 * self.c_sub) | (self.consumo < 0.5 * np.median(self.consumo[ad]))
        malestar = float(((1 - self.confianza) * np.where(pobre, 1.0, 0.5))[ad].mean())
        represion = 0.25 * self.idx["seg"] if self.regimen in ("autocracia", "oligarquia") else 0.0
        self.malestar = malestar
        exceso = malestar - represion - p.umbral_revuelta
        if p.permitir_revolucion and exceso > 0 and self.rng.random() < min(1.0, 4 * exceso):
            self._revolucion()

    def _revolucion(self):
        r = self.rng
        ad = np.where(self._adulto())[0]
        antes = self.regimen
        self.riqueza *= 0.85                                  # destrucción
        rw = rangos(self.riqueza)
        top = rw >= 0.99
        botin = 0.5 * self.riqueza[top].sum()
        self.riqueza[top] *= 0.5
        self.riqueza[ad] += botin / ad.size                   # expropiación repartida
        if self.p.propiedad_recursos != "comunal":
            self.cuota_recurso *= 0.5
            self.cuota_recurso_estado = 1 - self.cuota_recurso.sum()
        # ¿qué sale de la revolución? Con población educada, más probable una democracia
        if r.random() < self.educacion[ad].mean() * (1.4 if antes != "democracia" else 0.6):
            self.regimen = "democracia"
        else:
            self.regimen = "autocracia"
            self._nueva_camarilla(lider=r.choice(ad))
        self.p.politica_fija = False          # la revolución rompe las reglas fijas
        self.confianza[:] = 0.6
        self.eventos.append({"anio": self.t, "evento": "revolucion", "de": antes, "a": self.regimen})

    # ------------------------------------------------------------------ bucle
    def paso(self):
        self.t += 1
        self._economia()
        if not self.p.politica_fija and self.t % self.p.legislatura == 0:
            nueva, info = regimenes.decidir(self)
            if nueva.nombre != "statu_quo":
                self.eventos.append({"anio": self.t, "evento": "cambio_politica", "programa": nueva.nombre, **info})
            self.politica = nueva
        self._empresas()
        self._demografia()
        self._legitimidad()
        self._registrar()

    def _registrar(self):
        u, pol = self.ultimo, self.politica
        ad = self._adulto()
        w, c = self.riqueza[ad], self.consumo[ad]
        m = ad & (self.edad >= 30) & (self.edad < 60) & ~np.isnan(self.rango_origen)
        mov = np.nan
        if m.sum() > 30:
            mov = float(np.corrcoef(self.rango_origen[m], rangos(self.riqueza[m]))[0, 1])
        self.historial.append(dict(
            anio=self.t, regimen=self.regimen, programa=pol.nombre,
            poblacion=int(self.uid.size), adultos=int(ad.sum()),
            pib=u["Y"], pib_pc=u["Y"] / self.uid.size, ptf=self.A,
            consumo_medio=float(c.mean()), consumo_mediano=float(np.median(c)),
            bienestar=float(np.log(np.maximum(c, 1e-3 * self.c_sub) / self.c_sub).mean()),
            gini_riqueza=gini(w), gini_consumo=gini(c),
            top1_riqueza=cuota_top(w, 0.01), top10_riqueza=cuota_top(w, 0.10),
            pobreza=float((c < self.c_sub).mean()), pobreza_relativa=float((c < 0.5 * np.median(c)).mean()),
            congruencia=self.congruencia,
            hhi=u["hhi"], margen_monopolio=u["lerner"], n_empresas=int(self.emp_cuota.size),
            captura=float(self.captura),
            recurso_renovable=self.Rr / self.Rr_cap, recurso_mineral=self.Rn / self.Rn0,
            renta_mineral_pib=u["Y_mineral"] / u["Y"],
            salario_mediano=float(np.median(u["lab"][u["activo"]])) if u["activo"].any() else 0.0,
            tasa_ahorro=float(1 - u["gasto_total"] / max(u["neto"][u["adulto"]].sum(), 1e-9)),
            crisis=self.crisis, deuda_pib=self.deuda / u["Y"], deficit_pib=u["deficit_real"] / u["Y"],
            interes_ingresos=u["interes"] / max(u["ingresos"], 1e-9), impagos=self.impagos,
            gasto_publico_pib=u["G_total"] / u["Y"], prestaciones_pib=u["prestaciones"] / u["Y"],
            tasa_actividad=float(u["activo"].sum() / max(u["adulto"].sum(), 1)),
            inactivos_con_subsidio=float((u["edad_trab"] & ~u["activo"]).sum() / max(u["adulto"].sum(), 1)),
            jubilados=float((u["adulto"] & ~u["edad_trab"]).sum() / max(u["adulto"].sum(), 1)),
            edad_jubilacion=pol.edad_jubilacion, pension=pol.pension, subsidio_inactividad=pol.subsidio_inactividad,
            fuga_capital=self.k_salida / u["K_res"], capital_extranjero=self.k_entrada / u["K"],
            saldo_migratorio=self.saldo_migratorio / self.p.n_inicial,
            presion_fiscal=u["ingresos"] / u["Y"], corrupcion=u["tasa_corr"],
            confianza=float(self.confianza[ad].mean()), malestar=float(self.malestar),
            herencia_posicion=mov, educacion=float(self.educacion[ad].mean()),
            muertes_privacion=self._muertes_privacion, edad_muerte=self._edad_muerte,
            irpf_nivel=pol.irpf_nivel, irpf_prog=pol.irpf_prog, imp_capital=pol.imp_capital,
            imp_patrimonio=pol.imp_patrimonio, iva=pol.iva, imp_sucesiones=pol.imp_sucesiones,
            regalia=pol.regalia, antimonopolio=pol.antimonopolio, extraccion=pol.extraccion,
            gasto_transferencias=pol.gasto_transferencias, gasto_educacion=pol.gasto_educacion, gasto_infra=pol.gasto_infra,
            gasto_seguridad=pol.gasto_seguridad,
        ))

    def simular(self, anios: int):
        for _ in range(anios):
            if self._adulto().sum() < 20:
                self.eventos.append({"anio": self.t, "evento": "colapso_demografico"})
                break
            self.paso()
        return self.historial
