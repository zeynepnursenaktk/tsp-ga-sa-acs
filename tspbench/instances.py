INSTANCES = [
    ("eil51", "test", "kucuk", 426),
    ("berlin52", "test", "kucuk", 7542),
    ("st70", "test", "kucuk", 675),
    ("kroA100", "test", "kucuk", 21282),
    ("ch150", "test", "orta", 6528),
    ("tsp225", "test", "orta", 3916),
    ("a280", "test", "orta", 2579),
    ("pcb442", "test", "orta", 50778),
    ("rat783", "test", "buyuk", 8806),
    ("pr1002", "test", "buyuk", 259045),
    ("eil76", "ayarlama", "kucuk", 538),
    ("kroB100", "ayarlama", "kucuk", 22141),
    ("lin105", "ayarlama", "orta", 14379),
    ("pr152", "ayarlama", "orta", 73682),
    ("att532", "ayarlama", "buyuk", 27686),
]

TEST = [row for row in INSTANCES if row[1] == "test"]
TUNE = [row for row in INSTANCES if row[1] == "ayarlama"]
BY_NAME = {row[0]: row for row in INSTANCES}

GA_GRID = [
    {"pop": pop, "pc": pc, "pm": pm}
    for pop in (40, 80)
    for pc in (0.8, 1.0)
    for pm in (0.02, 0.1)
]
SA_GRID = [
    {"t0_factor": t0, "alpha": alpha}
    for t0 in (0.05, 0.2)
    for alpha in (0.99, 0.995)
]
ACS_GRID = [
    {"m": m, "beta": beta}
    for m in (10, 20)
    for beta in (2.0, 5.0)
]

METHODS = ("ga", "sa", "acs", "ga_2opt", "sa_2opt", "acs_2opt")


def gap(length: int, optimum: int) -> float:
    return 100.0 * (length - optimum) / optimum