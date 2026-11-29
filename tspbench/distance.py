import math
from pathlib import Path

import numpy as np
import tsplib95

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT / "data" / "tsplib-mirror"


def nint(value: float) -> int:
    return int(math.floor(value + 0.5))


def euclid(x1, y1, x2, y2) -> int:
    return nint(math.hypot(x1 - x2, y1 - y2))


def att(x1, y1, x2, y2) -> int:
    rij = math.sqrt(((x1 - x2) ** 2 + (y1 - y2) ** 2) / 10.0)
    tij = nint(rij)
    if tij < rij:
        return tij + 1
    return tij


def load_problem(name: str):
    problem = tsplib95.load(str(MIRROR / f"{name}.tsp"))
    nodes = sorted(problem.node_coords)
    kind = problem.edge_weight_type
    n = len(nodes)
    dist = np.zeros((n, n), dtype=np.int32)
    rule = euclid if kind == "EUC_2D" else att
    for i, a in enumerate(nodes):
        x1, y1 = problem.node_coords[a]
        for j in range(i + 1, n):
            b = nodes[j]
            x2, y2 = problem.node_coords[b]
            value = rule(x1, y1, x2, y2)
            dist[i, j] = value
            dist[j, i] = value
    return nodes, dist


def tour_length(tour, dist) -> int:
    tour = np.asarray(tour, dtype=np.int32)
    return int(dist[tour, np.roll(tour, -1)].sum())