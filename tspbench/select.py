import numpy as np


def mean_ranks(matrix: np.ndarray) -> np.ndarray:
    n_cfg, n_inst = matrix.shape
    totals = np.zeros(n_cfg, dtype=float)
    for column in range(n_inst):
        order = np.argsort(matrix[:, column], kind="mergesort")
        start = 0
        while start < n_cfg:
            end = start
            while end + 1 < n_cfg and matrix[order[end + 1], column] == matrix[order[start], column]:
                end += 1
            average = (start + 1 + end + 1) / 2.0
            for cursor in range(start, end + 1):
                totals[order[cursor]] += average
            start = end + 1
    return totals / n_inst


def choose_winner(matrix: np.ndarray) -> int:
    ranks = mean_ranks(matrix)
    overall = matrix.mean(axis=1)
    order = sorted(range(matrix.shape[0]), key=lambda index: (ranks[index], overall[index]))
    return int(order[0])