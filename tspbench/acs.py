import numpy as np

from tspbench.distance import tour_length
from tspbench.search import nn_tour, two_opt
from numba import njit


@njit(cache=True)
def construct_ant(pher, heur, dist, q0, start, qs, us):
    n = dist.shape[0]
    tour = np.empty(n, dtype=np.int32)
    visited = np.zeros(n, dtype=np.bool_)
    tour[0] = start
    visited[start] = True
    for step in range(1, n):
        cur = tour[step - 1]
        chosen = -1
        for j in range(n):
            if (not visited[j]) and dist[cur, j] == 0:
                chosen = j
                break
        if chosen < 0 and qs[step] <= q0:
            best_val = -1.0
            for j in range(n):
                if not visited[j]:
                    val = pher[cur, j] * heur[cur, j]
                    if val > best_val:
                        best_val = val
                        chosen = j
        elif chosen < 0:
            total = 0.0
            for j in range(n):
                if not visited[j]:
                    total += pher[cur, j] * heur[cur, j]
            if total <= 0.0:
                for j in range(n):
                    if not visited[j]:
                        chosen = j
                        break
            else:
                target = us[step] * total
                acc = 0.0
                for j in range(n):
                    if not visited[j]:
                        acc += pher[cur, j] * heur[cur, j]
                        if acc >= target:
                            chosen = j
                            break
                if chosen < 0:
                    for j in range(n - 1, -1, -1):
                        if not visited[j]:
                            chosen = j
                            break
        tour[step] = chosen
        visited[chosen] = True
    return tour


def local_pheromone(pher, tour, xi, tau0) -> None:
    tour = np.asarray(tour, dtype=np.int32)
    n = int(tour.size)
    keep = 1.0 - xi
    add = xi * tau0
    for i in range(n):
        a = int(tour[i])
        b = int(tour[(i + 1) % n])
        value = keep * pher[a, b] + add
        pher[a, b] = value
        pher[b, a] = value


def global_pheromone(pher, tour, rho, length) -> None:
    tour = np.asarray(tour, dtype=np.int32)
    n = int(tour.size)
    keep = 1.0 - rho
    add = rho / float(length)
    for i in range(n):
        a = int(tour[i])
        b = int(tour[(i + 1) % n])
        value = keep * pher[a, b] + add
        pher[a, b] = value
        pher[b, a] = value


def run_acs(dist, budget: int, seed: int, m: int, beta: float, two_opt_on: bool = False):
    rng = np.random.Generator(np.random.PCG64(seed))
    n = int(dist.shape[0])
    nn_length = int(tour_length(nn_tour(dist), dist))
    tau0 = 1.0 / (n * max(nn_length, 1))
    pher = np.full((n, n), tau0, dtype=np.float64)
    eta = np.zeros((n, n), dtype=np.float64)
    positive = dist > 0
    eta[positive] = 1.0 / dist[positive]
    heur = np.power(eta, float(beta))
    evals = 0
    two_used = 0
    best_len = None
    best_tour = None
    while evals < budget:
        built = 0
        while built < m and evals < budget:
            start = int(rng.integers(0, n))
            qs = rng.random(n)
            us = rng.random(n)
            tour = construct_ant(pher, heur, dist, 0.9, start, qs, us)
            local_pheromone(pher, tour, 0.1, tau0)
            length = int(tour_length(tour, dist))
            evals += 1
            built += 1
            if two_opt_on and evals < budget:
                length, used, _, tour = two_opt(tour, dist, budget - evals)
                used = int(used)
                evals += used
                two_used += used
            if best_len is None or length < best_len:
                best_len = length
                best_tour = tour.copy()
        if built == m:
            global_pheromone(pher, best_tour, 0.1, best_len)
    return best_len, best_tour, evals, two_used