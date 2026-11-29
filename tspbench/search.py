import numpy as np
from tspbench.distance import tour_length


def two_opt(tour, dist, budget: int):
    tour = np.array(tour, dtype=np.int32, copy=True)
    n = int(tour.size)
    length = int(dist[tour, np.roll(tour, -1)].sum())
    evals = 0
    while evals < budget:
        improved = False
        for i in range(n - 1):
            j_last = (n - 2) if i == 0 else (n - 1)
            for j in range(i + 2, j_last + 1):
                if evals >= budget:
                    return length, evals, False, tour
                a, b = int(tour[i]), int(tour[(i + 1) % n])
                c, d = int(tour[j]), int(tour[(j + 1) % n])
                delta = int(dist[a, c] + dist[b, d] - dist[a, b] - dist[c, d])
                evals += 1
                if delta < 0:
                    left, right = i + 1, j
                    while left < right:
                        tour[left], tour[right] = tour[right], tour[left]
                        left += 1
                        right -= 1
                    length += delta
                    improved = True
                    break
            if improved:
                break
        if not improved:
            return length, evals, True, tour
    return length, evals, False, tour



def nn_tour(dist) -> np.ndarray:
    n = int(dist.shape[0])
    tour = np.empty(n, dtype=np.int32)
    visited = np.zeros(n, dtype=bool)
    tour[0] = 0
    visited[0] = True
    for step in range(1, n):
        cur = int(tour[step - 1])
        best = -1
        best_d = 10**18
        for j in range(n):
            if visited[j]:
                continue
            dij = int(dist[cur, j])
            if dij < best_d:
                best_d = dij
                best = j
        tour[step] = best
        visited[best] = True
    return tour

def run_random_two_opt(dist, budget: int, seed: int):
    rng = np.random.Generator(np.random.PCG64(seed))
    n = int(dist.shape[0])
    tour = rng.permutation(n).astype(np.int32)
    length = int(tour_length(tour, dist))
    evals = 1
    if evals < budget:
        length, used, _, tour = two_opt(tour, dist, budget - evals)
        evals += int(used)
    return length, tour, evals   