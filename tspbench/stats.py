import numpy as np
from scipy.stats import friedmanchisquare
from scipy.stats import wilcoxon

def holm(pvalues, alpha: float = 0.05) -> list[bool]:
    order = np.argsort(pvalues)
    reject = [False] * len(pvalues)
    m = len(pvalues)
    for rank, index in enumerate(order):
        if pvalues[index] < alpha / (m - rank):
            reject[index] = True
        else:
            break
    return reject


def a12(left, right) -> float:
    left = np.asarray(left, dtype=float)
    right = np.asarray(right, dtype=float)
    wins = np.sum(left < right)
    ties = np.sum(left == right)
    return float((wins + 0.5 * ties) / len(left))


def bootstrap_ci(diff) -> tuple[float, float]:
    diff = np.asarray(diff, dtype=float)
    rng = np.random.Generator(np.random.PCG64(20261127))
    draw = rng.integers(0, len(diff), size=(10_000, len(diff)))
    means = diff[draw].mean(axis=1)
    low, high = np.percentile(means, [2.5, 97.5])
    return float(low), float(high)


def friedman_p(matrix) -> float:
    matrix = np.asarray(matrix, dtype=float)
    if matrix.shape[1] < 2 or np.all(matrix == matrix[:, :1]):
        return 1.0
    with np.errstate(divide="ignore", invalid="ignore"):
        result = friedmanchisquare(*[matrix[:, column] for column in range(matrix.shape[1])])
    p = float(result.pvalue)
    if not np.isfinite(p):
        return 1.0
    return p



def family2(matrix) -> list[dict]:
    matrix = np.asarray(matrix, dtype=float)
    pairs = ((0, 3), (1, 4), (2, 5))
    rows = []
    pvalues = []
    for left, right in pairs:
        diff = matrix[:, right] - matrix[:, left]
        if np.all(diff == 0):
            rows.append({"p": None, "note": "fark yok", "median_diff": 0.0, "a12": 0.5})
            pvalues.append(1.0)
            continue
        result = wilcoxon(matrix[:, left], matrix[:, right], alternative="two-sided", zero_method="wilcox")
        effect = a12(matrix[:, left], matrix[:, right])
        rows.append(
            {
                "p": float(result.pvalue),
                "note": "",
                "median_diff": float(np.median(diff)),
                "a12": effect,
            }
        )
        pvalues.append(float(result.pvalue))
    decisions = holm(pvalues)
    for row, decision in zip(rows, decisions):
        row["holm_reject"] = bool(decision) if row["note"] != "fark yok" else False
    return rows


def family1(matrix):
    matrix = np.asarray(matrix, dtype=float)
    p = friedman_p(matrix)
    if not p < 0.05:
        return p, []
    pairs = [(i, j) for i in range(matrix.shape[1]) for j in range(i + 1, matrix.shape[1])]
    rows = []
    pvalues = []
    for left, right in pairs:
        diff = matrix[:, left] - matrix[:, right]
        if np.all(diff == 0):
            rows.append({"left": left, "right": right, "p": None, "note": "fark yok", "median_diff": 0.0, "a12": 0.5})
            pvalues.append(1.0)
            continue
        result = wilcoxon(matrix[:, left], matrix[:, right], alternative="two-sided", zero_method="wilcox")
        rows.append(
            {
                "left": left,
                "right": right,
                "p": float(result.pvalue),
                "note": "",
                "median_diff": float(np.median(diff)),
                "a12": a12(matrix[:, left], matrix[:, right]),
            }
        )
        pvalues.append(float(result.pvalue))
    decisions = holm(pvalues)
    for row, decision in zip(rows, decisions):
        row["holm_reject"] = bool(decision) if row["note"] != "fark yok" else False
    return p, rows