import math

import numpy as np

from tspbench.distance import tour_length
from tspbench.ga import invert
from tspbench.search import two_opt


def inversion_delta(tour, dist, i: int, j: int) -> int:
    tour = np.asarray(tour)
    n = int(tour.size)
    if (j + 1) % n == i:
        return 0
    a = int(tour[(i - 1) % n])
    b = int(tour[i])
    c = int(tour[j])
    d = int(tour[(j + 1) % n])
    return int(dist[a, c] + dist[b, d] - dist[a, b] - dist[c, d])


def run_sa(dist, budget: int, seed: int, t0_factor: float, alpha: float, two_opt_on: bool = False):
    rng = np.random.Generator(np.random.PCG64(seed))
    n = int(dist.shape[0])
    tour = rng.permutation(n).astype(np.int32)
    length = int(tour_length(tour, dist))
    best_len = length
    best_tour = tour.copy()
    temperature = float(t0_factor) * float(length)
    evals = 1
    since = 0
    two_used = 0
    while evals < budget:
        i, j = sorted(int(x) for x in rng.choice(n, size=2, replace=True))
        if i == j:
            if i < n - 1:
                j = i + 1
            else:
                i, j = n - 2, n - 1
        delta = inversion_delta(tour, dist, i, j)
        evals += 1
        since += 1
        if delta < 0 or rng.random() < math.exp(-delta / temperature):
            tour = invert(tour, i, j)
            length += delta
            if length < best_len:
                best_len = length
                best_tour = tour.copy()
            if two_opt_on and evals < budget:
                length, used, _, tour = two_opt(tour, dist, budget - evals)
                used = int(used)
                evals += used
                two_used += used
                if length < best_len:
                    best_len = int(length)
                    best_tour = tour.copy()
        if since >= n:
            temperature *= alpha
            since = 0
    return best_len, best_tour, evals, two_used