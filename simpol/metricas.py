"""Indicadores de desigualdad y concentración."""
import numpy as np


def gini(x) -> float:
    x = np.sort(np.clip(np.asarray(x, dtype=float), 0, None))
    n = x.size
    if n == 0 or x.sum() <= 0:
        return 0.0
    i = np.arange(1, n + 1)
    return float((2 * (i * x).sum() / (n * x.sum())) - (n + 1) / n)


def cuota_top(x, q: float) -> float:
    """Parte del total en manos de la fracción q más rica (q=0.01 -> 1 %)."""
    x = np.sort(np.clip(np.asarray(x, dtype=float), 0, None))
    if x.size == 0 or x.sum() <= 0:
        return 0.0
    k = max(1, int(round(x.size * q)))
    return float(x[-k:].sum() / x.sum())


def hhi(cuotas) -> float:
    """Índice de Herfindahl-Hirschman con cuotas en tanto por uno (1 = monopolio)."""
    c = np.asarray(cuotas, dtype=float)
    if c.size == 0 or c.sum() <= 0:
        return 1.0
    c = c / c.sum()
    return float((c ** 2).sum())


def rangos(x) -> np.ndarray:
    """Rango normalizado 0..1 (0 = el más pobre)."""
    x = np.asarray(x, dtype=float)
    if x.size <= 1:
        return np.zeros_like(x)
    return np.argsort(np.argsort(x)) / (x.size - 1)
