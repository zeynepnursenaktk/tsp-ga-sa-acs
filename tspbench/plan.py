import numpy as np
from tspbench.select import choose_winner
from tspbench.execute import execute
from tspbench.distance import load_problem
from tspbench.instances import ACS_GRID, GA_GRID, SA_GRID, TUNE
from tspbench.select import mean_ranks
from tspbench.instances import METHODS, TEST


def tuning_tasks() -> list[dict]:
    counts = {name: len(load_problem(name)[0]) for name, _, _, _ in TUNE}
    grids = {"ga": GA_GRID, "sa": SA_GRID, "acs": ACS_GRID}
    tasks = []
    for family, grid in grids.items():
        for params in grid:
            for name, _, _, _ in TUNE:
                for seed in range(1000, 1005):
                    tasks.append(
                        {
                            "phase": "tune",
                            "family": family,
                            "instance": name,
                            "seed": seed,
                            "budget": 200 * counts[name],
                            "params": dict(params),
                            "two_opt": False,
                        }
                    )
    return tasks




def run_task(task: dict) -> dict:
    result = execute(task["instance"], task["family"], task["seed"], task["budget"], task["params"])
    return {
        "phase": task["phase"],
        "family": task["family"],
        "instance": task["instance"],
        "seed": task["seed"],
        "budget": task["budget"],
        "params": task["params"],
        "two_opt": task["two_opt"],
        "length": result["length"],
        "evals": result["evals"],
        "gap": result["gap"],
    }



def mean_gap(rows: list[dict]) -> float:
    if len(rows) != 5:
        raise RuntimeError("hucre 5 tohum ister")
    seeds = sorted(row["seed"] for row in rows)
    if seeds != [1000, 1001, 1002, 1003, 1004]:
        raise RuntimeError("tohumlar 1000-1004 olmali")
    if len({(row["family"], row["instance"], tuple(sorted(row["params"].items()))) for row in rows}) != 1:
        raise RuntimeError("hucre karisik")
    return sum(row["gap"] for row in rows) / 5




def family_matrix(rows: list[dict], grid: list[dict], instance_names: list[str]) -> np.ndarray:
    matrix = []
    for params in grid:
        line = []
        for name in instance_names:
            cell = [row for row in rows if row["params"] == params and row["instance"] == name]
            line.append(mean_gap(cell))
        matrix.append(line)
    return np.asarray(matrix, dtype=float)



def frozen_from(rows: list[dict]) -> dict:
    names = [item[0] for item in TUNE]
    grids = {"ga": GA_GRID, "sa": SA_GRID, "acs": ACS_GRID}
    chosen = {}
    for family, grid in grids.items():
        own = [row for row in rows if row["family"] == family]
        table = family_matrix(own, grid, names)
        index = choose_winner(table)
        chosen[family] = {
            "params": grid[index],
            "mean_rank": float(mean_ranks(table)[index]),
            "mean_gap": float(table[index].mean()),
        }
    return chosen


from tspbench.store import read_json, task_path, valid_result, write_json


def run_saved(task: dict) -> dict:
    path = task_path(task)
    if valid_result(path):
        row = read_json(path)
        row["skipped"] = True
        return row
    row = run_task(task)
    write_json(path, row)
    row = dict(row)
    row["skipped"] = False
    return row


def run_pending(tasks: list[dict]) -> list[dict]:
    return [run_saved(task) for task in tasks]


def saved_rows(tasks: list[dict]) -> tuple[list[dict], int]:
    rows = []
    missing = 0
    for task in tasks:
        path = task_path(task)
        if valid_result(path):
            rows.append(read_json(path))
        else:
            missing += 1
    return rows, missing


def require_frozen(tasks: list[dict]) -> dict:
    rows, missing = saved_rows(tasks)
    if missing != 0:
        raise RuntimeError(f"eksik {missing}")
    return frozen_from(rows)




def test_tasks() -> list[dict]:
    counts = {name: len(load_problem(name)[0]) for name, _, _, _ in TEST}
    tasks = []
    for name, _, _, _ in TEST:
        budget = 500 * counts[name]
        for method in METHODS:
            for seed in range(30):
                tasks.append(
                    {
                        "phase": "test",
                        "family": method,
                        "instance": name,
                        "seed": seed,
                        "budget": budget,
                        "params": {},
                        "two_opt": method.endswith("2opt"),
                    }
                )
        tasks.append(
            {
                "phase": "test",
                "family": "nn",
                "instance": name,
                "seed": 0,
                "budget": 1,
                "params": {},
                "two_opt": False,
            }
        )
        for seed in range(30):
            tasks.append(
                {
                    "phase": "test",
                    "family": "rand_2opt",
                    "instance": name,
                    "seed": seed,
                    "budget": budget,
                    "params": {},
                    "two_opt": True,
                }
            )
    return tasks


def assign_params(tasks: list[dict], frozen: dict) -> list[dict]:
    assigned = []
    for task in tasks:
        row = dict(task)
        family = row["family"]
        if family in ("ga", "ga_2opt"):
            row["params"] = dict(frozen["ga"]["params"])
        elif family in ("sa", "sa_2opt"):
            row["params"] = dict(frozen["sa"]["params"])
        elif family in ("acs", "acs_2opt"):
            row["params"] = dict(frozen["acs"]["params"])
        elif family in ("nn", "rand_2opt"):
            row["params"] = {}
        else:
            raise ValueError(family)
        assigned.append(row)
    return assigned


def tuning_progress() -> dict[str, tuple[int, int]]:
    done = {}
    for task in tuning_tasks():
        finished, missing = done.setdefault(task["family"], [0, 0])
        if valid_result(task_path(task)):
            done[task["family"]][0] = finished + 1
        else:
            done[task["family"]][1] = missing + 1
    return {family: (counts[0], counts[1]) for family, counts in done.items()}