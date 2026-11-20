"""Pruebas de coherencia: python -m pytest -q  (o  python tests/test_basico.py)"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from simpol import Sociedad, Parametros, ARQUETIPOS
from simpol.metricas import gini, hhi, cuota_top
from simpol.llm import DecisorLLM, LLMSimulado
from simpol.escenarios import EXPERIMENTOS, parametros


def test_metricas():
    assert abs(gini(np.ones(100))) < 1e-9
    assert gini(np.r_[np.zeros(99), 1.0]) > 0.98
    assert abs(hhi([0.5, 0.5]) - 0.5) < 1e-9 and hhi([1.0]) == 1.0
    assert abs(cuota_top(np.ones(100), 0.1) - 0.1) < 1e-9


def test_reproducible():
    a = Sociedad(Parametros(semilla=3, n_inicial=300)).simular(40)
    b = Sociedad(Parametros(semilla=3, n_inicial=300)).simular(40)
    assert a[-1]["pib"] == b[-1]["pib"] and a[-1]["gini_riqueza"] == b[-1]["gini_riqueza"]


def test_contabilidad_y_rangos():
    for reg in ("democracia", "sorteo", "tecnocracia", "oligarquia", "autocracia"):
        s = Sociedad(Parametros(regimen=reg, poder_dinero=1.0, semilla=1, n_inicial=300))
        for fila in s.simular(60):
            assert np.isfinite(fila["pib"]) and fila["pib"] > 0
            for k in ("gini_riqueza", "top1_riqueza", "hhi", "confianza", "pobreza", "corrupcion", "captura"):
                assert -1e-9 <= fila[k] <= 1 + 1e-9, (reg, k, fila[k])
            assert 0 <= fila["presion_fiscal"] < 1.2
        assert (s.riqueza >= 0).all() and abs(s.emp_cuota.sum() - 1) < 1e-9
        assert (np.diff(s.uid) > 0).all()            # los identificadores siguen ordenados
        assert s.cuota_recurso.sum() <= 1 + 1e-9


def test_gasto_normalizado():
    for p in ARQUETIPOS.values():
        g = p.gasto_transferencias + p.gasto_educacion + p.gasto_sanidad + p.gasto_infra + p.gasto_seguridad
        assert abs(g - 1) < 1e-9


def test_todos_los_escenarios_arrancan():
    for exp in EXPERIMENTOS.values():
        for cambios in exp.values():
            Sociedad(parametros(cambios, 0, n_inicial=200)).simular(12)


def test_capa_llm_simulada():
    d = DecisorLLM(LLMSimulado())
    s = Sociedad(Parametros(regimen="democracia", poder_dinero=1.0, decisor_llm=d, semilla=2, n_inicial=300))
    s.simular(20)
    assert d.llamadas >= 8 and len(d.testimonios) > 0
    assert not any(e["evento"] == "llm_error" for e in s.eventos), s.eventos


if __name__ == "__main__":
    for n, f in list(globals().items()):
        if n.startswith("test_"):
            f(); print("ok", n)
