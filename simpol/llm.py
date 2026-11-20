"""Capa opcional de agentes con LLM (ciudadanos y estrategas políticos).

El modelo base decide con reglas (rápido, reproducible, miles de simulaciones).
Esta capa añade, una vez por elección y con UNA o DOS llamadas al LLM:

  * proponer(): un "estratega" LLM lee el estado del país y redacta programas
    nuevos (vectores de política) que compiten con los del menú.
  * votar(): un grupo de discusión de personas sintéticas (una por decil de
    riqueza, con su renta, edad, estudios y confianza) lee los programas y elige.
    Su elección desplaza las preferencias de todo su decil.
  * las razones que dan quedan en `self.testimonios`: material narrativo para el libro.
  * OJO: no es solo narrativa. `proponer` añade programas al menú y `votar` modifica las utilidades de cada decil.
    Desactivada en todos los experimentos del artículo.

Uso:
    from simpol.llm import DecisorLLM, cliente_anthropic
    p = Parametros(regimen="democracia", poder_dinero=1.5,
                   decisor_llm=DecisorLLM(cliente_anthropic()))

AVISO: lo que opina un LLM no es una encuesta. Sirve para dar voz y verosimilitud
a los agentes, no como prueba empírica. Compárese siempre con la versión de reglas.
"""
import json, os, re, urllib.request
import numpy as np

from .politica import Politica, CAMPOS_NUMERICOS
from .metricas import rangos


def cliente_anthropic(modelo=None, max_tokens=2000):
    """Devuelve f(prompt)->texto usando la API de Anthropic (pip install anthropic; ANTHROPIC_API_KEY)."""
    import anthropic
    cli = anthropic.Anthropic()
    modelo = modelo or os.environ.get("SIMPOL_MODELO", "claude-haiku-5-5")

    def f(prompt):
        r = cli.messages.create(model=modelo, max_tokens=max_tokens, messages=[{"role": "user", "content": prompt}])
        return r.content[0].text
    return f


def cliente_openrouter(modelo="anthropic/claude-haiku-5.5", max_tokens=2000):
    """Devuelve f(prompt)->texto usando OpenRouter (OPENROUTER_API_KEY). Sin dependencias."""
    clave = os.environ["OPENROUTER_API_KEY"]

    def f(prompt):
        cuerpo = json.dumps({"model": modelo, "max_tokens": max_tokens,
                             "messages": [{"role": "user", "content": prompt}]}).encode()
        req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=cuerpo,
                                     headers={"Authorization": f"Bearer {clave}", "Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.load(r)["choices"][0]["message"]["content"]
    return f


def _json(texto):
    m = re.search(r"(\[.*\]|\{.*\})", texto, re.S)
    if not m:
        raise ValueError("el LLM no devolvió JSON")
    return json.loads(m.group(1))


def _resumen_pais(soc):
    u, ad = soc.ultimo, soc.ultimo["adulto"]
    w = u["riqueza_ini"][ad]
    orden = np.sort(w)
    return (f"Año {soc.t}. Régimen: {soc.regimen}. Población {soc.uid.size}. "
            f"PIB por habitante {u['Y'] / soc.uid.size:.1f} (subsistencia = {soc.c_sub:.1f}). "
            f"El 1 % más rico posee el {100 * orden[-max(1, w.size // 100):].sum() / max(w.sum(), 1e-9):.0f} % de la riqueza. "
            f"Concentración empresarial HHI {u['hhi']:.2f}. Corrupción {100 * u['tasa_corr']:.0f} % de los ingresos públicos. "
            f"Recurso renovable al {100 * soc.Rr / soc.Rr_cap:.0f} %; minerales al {100 * soc.Rn / soc.Rn0:.0f} %. "
            f"Confianza media {soc.confianza[ad].mean():.2f}.")


def _ficha(pol):
    return {k: round(getattr(pol, k), 3) for k in CAMPOS_NUMERICOS}


class DecisorLLM:
    def __init__(self, llamar, n_propuestas=2, peso_grupo=0.4, idioma="español"):
        self.llamar, self.n_propuestas, self.peso, self.idioma = llamar, n_propuestas, peso_grupo, idioma
        self.testimonios = []      # [{anio, decil, perfil, programa, razon}]
        self.llamadas = 0

    # ---- estratega: redacta programas nuevos
    def proponer(self, soc, cands):
        if self.n_propuestas <= 0:
            return []
        prompt = (
            f"Eres estratega político en un país simulado. {_resumen_pais(soc)}\n"
            f"Política vigente: {json.dumps(_ficha(soc.politica))}\n"
            "Significado de los campos: irpf_nivel (tipo que paga la renta mediana), irpf_prog (progresividad, -0.3..0.8), "
            "imp_capital, imp_patrimonio (anual, 0..0.08), iva, imp_sucesiones, regalia (parte de la renta de recursos para "
            "el Estado), antimonopolio (0..1), extraccion (ritmo, 1 = normal), propiedad_estatal (0..1), compresion_salarial "
            "(0..1) y cinco gasto_* (reparto del presupuesto).\n"
            f"Redacta {self.n_propuestas} programas distintos que puedan ganar apoyo. Responde SOLO con una lista JSON de "
            'objetos con esos mismos campos más "nombre" (corto, sin espacios).')
        self.llamadas += 1
        datos = _json(self.llamar(prompt))
        out = []
        for i, d in enumerate(datos[: self.n_propuestas]):
            base = soc.politica.como_dict()
            base.update({k: float(d[k]) for k in CAMPOS_NUMERICOS if k in d and isinstance(d[k], (int, float))})
            base["nombre"] = "llm_" + re.sub(r"\W+", "_", str(d.get("nombre", i)))[:24]
            out.append(Politica(**base).normalizada())
        return out

    # ---- grupo de discusión: una persona por decil de riqueza
    def votar(self, soc, cands, Up, vivos):
        ad = soc.ultimo["adulto"]
        idx = np.where(ad)[0]
        rw = rangos(soc.ultimo["riqueza_ini"][ad])
        decil = np.minimum((rw * 10).astype(int), 9)
        personas = []
        for dcl in range(10):
            m = np.where(decil == dcl)[0]
            if m.size == 0:
                continue
            j = idx[soc.rng.choice(m)]
            personas.append(dict(
                decil=dcl + 1, edad=int(soc.edad[j]), estudios=round(float(soc.educacion[j]), 2),
                renta_neta=round(float(soc.ultimo["neto"][j]), 1), riqueza=round(float(soc.riqueza[j]), 1),
                confianza_en_el_sistema=round(float(soc.confianza[j]), 2),
                es_empresario=bool(soc.ultimo["cuota_ben"][j] > 0)))
        menu = {c.nombre: _ficha(c) for c, v in zip(cands, vivos) if v}
        prompt = (
            f"Simulación de unas elecciones. {_resumen_pais(soc)}\n"
            f"Programas en liza: {json.dumps(menu)}\n"
            f"Votantes (uno por decil de riqueza, 1 = más pobre): {json.dumps(personas)}\n"
            "Ponte en la piel de cada votante, con sus intereses, su información limitada y sus sesgos, y di a qué "
            f"programa vota y por qué, en primera persona y en una frase en {self.idioma}. Responde SOLO con una lista "
            'JSON: [{"decil": 1, "programa": "...", "razon": "..."}, ...]')
        self.llamadas += 1
        nombres = [c.nombre for c in cands]
        Up = Up.copy()
        for v in _json(self.llamar(prompt)):
            if v.get("programa") in nombres and vivos[nombres.index(v["programa"])]:
                dcl = int(v["decil"]) - 1
                Up[decil == dcl, nombres.index(v["programa"])] += self.peso
                perfil = next((q for q in personas if q["decil"] == dcl + 1), None)
                self.testimonios.append(dict(anio=soc.t, decil=dcl + 1, perfil=perfil,
                                             programa=v["programa"], razon=str(v.get("razon", ""))[:400]))
        return Up


class LLMSimulado:
    """Sustituto sin red para pruebas: el pobre vota al primer programa y el rico al último."""
    def __call__(self, prompt):
        if "estratega" in prompt:
            return json.dumps([{"nombre": "prueba", "irpf_nivel": 0.3, "gasto_educacion": 0.4}])
        menu = json.loads(re.search(r"Programas en liza: (\{.*\})\nVotantes", prompt, re.S).group(1))
        ns = list(menu)
        return "Aquí va: " + json.dumps([{"decil": d, "programa": ns[0] if d <= 5 else ns[-1], "razon": "me conviene"}
                                         for d in range(1, 11)])
