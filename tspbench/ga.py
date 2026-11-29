import numpy as np
from tspbench.distance import tour_length


def ox(parent1, parent2, a: int, b: int) -> np.ndarray:
    p1 = np.asarray(parent1, dtype=np.int32)
    p2 = np.asarray(parent2, dtype=np.int32)
    n = int(p1.size)
    child = np.empty(n, dtype=np.int32)
    child[a : b + 1] = p1[a : b + 1]
    used = np.zeros(n, dtype=bool)
    for city in child[a : b + 1]:
        used[int(city)] = True
    slot = (b + 1) % n
    for step in range(n):
        city = int(p2[(b + 1 + step) % n])
        if used[city]:
            continue
        child[slot] = city
        used[city] = True
        slot = (slot + 1) % n
        if a <= slot <= b:
            slot = (b + 1) % n
    return child




def invert(tour, i: int, j: int) -> np.ndarray:
    tour = np.array(tour, dtype=np.int32, copy=True)
    tour[i : j + 1] = tour[i : j + 1][::-1]
    return tour


def tournament(rng, lengths) -> int:
    picks = rng.choice(len(lengths), size=3, replace=False)
    best = int(picks[0])
    for raw in picks[1:]:
        idx = int(raw)
        if lengths[idx] < lengths[best] or (lengths[idx] == lengths[best] and idx < best):
            best = idx
    return best


def run_ga(dist, budget: int, seed: int, pop: int, pc: float, pm: float, two_opt_on: bool = False):
    from tspbench.search import two_opt

    rng = np.random.Generator(np.random.PCG64(seed))
    n = int(dist.shape[0])
    population = np.empty((pop, n), dtype=np.int32)
    lengths = np.empty(pop, dtype=np.int64)
    evals = 0
    two_used = 0
    for i in range(pop):
        population[i] = rng.permutation(n)
        lengths[i] = tour_length(population[i], dist)
        evals += 1
    best_i = int(np.argmin(lengths))
    best_len = int(lengths[best_i])
    best_tour = population[best_i].copy()
    while evals < budget:
        new_pop = np.empty_like(population)
        new_len = np.empty_like(lengths)
        new_pop[0] = population[best_i]
        new_len[0] = lengths[best_i]
        made = 1
        while made < pop and evals < budget:
            first = tournament(rng, lengths)
            second = tournament(rng, lengths)
            if rng.random() < pc:
                a, b = sorted(int(x) for x in rng.choice(n, size=2, replace=False))
                child = ox(population[first], population[second], a, b)
            else:
                child = population[first].copy()
            if rng.random() < pm:
                i, j = sorted(int(x) for x in rng.choice(n, size=2, replace=False))
                child = invert(child, i, j)
            new_len[made] = tour_length(child, dist)
            evals += 1
            if two_opt_on and evals < budget:
                child_length, used, _, child = two_opt(child, dist, budget - evals)
                used = int(used)
                evals += used
                two_used += used
                new_len[made] = child_length
            new_pop[made] = child
            if new_len[made] < best_len:
                best_len = int(new_len[made])
                best_tour = child.copy()
            made += 1
        population = new_pop
        lengths = new_len
        best_i = int(np.argmin(lengths[:made]))
        if made < pop:
            break
    return best_len, best_tour, evals, two_used