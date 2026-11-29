from tspbench.acs import run_acs
from tspbench.distance import load_problem, tour_length
from tspbench.ga import run_ga
from tspbench.instances import BY_NAME, gap
from tspbench.sa import run_sa
from tspbench.search import nn_tour, run_random_two_opt


def execute(name: str, method: str, seed: int, budget: int, params: dict) -> dict:
    _, dist = load_problem(name)
    optimum = BY_NAME[name][3]
    if method == "ga":
        length, tour, evals, _ = run_ga(dist, budget, seed, params["pop"], params["pc"], params["pm"], False)
    elif method == "ga_2opt":
        length, tour, evals, _ = run_ga(dist, budget, seed, params["pop"], params["pc"], params["pm"], True)
    elif method == "sa":
        length, tour, evals, _ = run_sa(dist, budget, seed, params["t0_factor"], params["alpha"], False)
    elif method == "sa_2opt":
        length, tour, evals, _ = run_sa(dist, budget, seed, params["t0_factor"], params["alpha"], True)
    elif method == "acs":
        length, tour, evals, _ = run_acs(dist, budget, seed, params["m"], params["beta"], False)
    elif method == "acs_2opt":
        length, tour, evals, _ = run_acs(dist, budget, seed, params["m"], params["beta"], True)
    elif method == "nn":
        tour = nn_tour(dist)
        length = int(tour_length(tour, dist))
        evals = 1
    elif method == "rand_2opt":
        length, tour, evals = run_random_two_opt(dist, budget, seed)
    else:
        raise ValueError(method)
    length = int(length)
    if int(tour_length(tour, dist)) != length:
        raise RuntimeError("uzunluk uyusmadi")
    if evals > budget:
        raise RuntimeError("hak asildi")
    if sorted(int(city) for city in tour) != list(range(dist.shape[0])):
        raise RuntimeError("tur gecersiz")
    return {"length": length, "evals": int(evals), "gap": gap(length, optimum)}