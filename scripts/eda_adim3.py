"""Adım 3 keşifsel analiz. Algoritma çalıştırmaz.

Mesafe, TSPLIB95 nint kuralıyla hesaplanır ve tsplib95 ile örneklenerek doğrulanır.
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import tsplib95

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT / "data" / "tsplib-mirror"
OUT = ROOT / "eda"
OUT.mkdir(parents=True, exist_ok=True)

# Ön kayıtlı bölme ve optimumlar. Bu betik bölmeyi değiştirmez.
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


def nint(x: np.ndarray) -> np.ndarray:
    return np.floor(x + 0.5).astype(np.int64)


def pairwise_euc_2d(xy: np.ndarray) -> np.ndarray:
    diff = xy[:, None, :] - xy[None, :, :]
    dist = np.sqrt(np.sum(diff * diff, axis=-1))
    return nint(dist)


def pairwise_att(xy: np.ndarray) -> np.ndarray:
    diff = xy[:, None, :] - xy[None, :, :]
    rij = np.sqrt(np.sum(diff * diff, axis=-1) / 10.0)
    tij = nint(rij)
    return np.where(tij < rij, tij + 1, tij).astype(np.int64)


def load_solutions(path: Path) -> dict[str, int]:
    found = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if ":" not in line:
            continue
        name, rest = line.split(":", 1)
        token = rest.strip().split()[0]
        found[name.strip()] = int(token)
    return found


def mad_outlier_count(values: np.ndarray) -> int:
    med = np.median(values)
    mad = np.median(np.abs(values - med))
    if mad == 0:
        return int(np.sum(values != med))
    score = 0.6745 * (values - med) / mad
    return int(np.sum(np.abs(score) > 3.5))


def main() -> None:
    solutions = load_solutions(MIRROR / "solutions")
    rows = []
    coord_cache = {}

    for name, role, stratum, optimum in INSTANCES:
        path = MIRROR / f"{name}.tsp"
        problem = tsplib95.load(str(path))
        nodes = list(problem.get_nodes())
        coords = np.array([problem.node_coords[i] for i in nodes], dtype=float)
        expected_ids = set(range(1, problem.dimension + 1))
        missing = sorted(expected_ids - set(nodes))
        dup_coord = int(coords.shape[0] - np.unique(np.round(coords, 6), axis=0).shape[0])

        if problem.edge_weight_type == "EUC_2D":
            dist = pairwise_euc_2d(coords)
        elif problem.edge_weight_type == "ATT":
            dist = pairwise_att(coords)
        else:
            raise SystemExit(f"Beklenmeyen mesafe tipi: {name} {problem.edge_weight_type}")

        iu = np.triu_indices(dist.shape[0], k=1)
        edges = dist[iu]
        np.fill_diagonal(dist, np.iinfo(np.int64).max)
        nn = dist.min(axis=1)
        q1, q3 = np.percentile(nn, [25, 75])
        isolated = int(np.sum(nn > q3 + 1.5 * (q3 - q1)))

        rng = np.random.default_rng(0)
        sample_n = min(400, edges.size)
        pick = rng.choice(edges.size, size=sample_n, replace=False)
        ii, jj = iu[0][pick], iu[1][pick]
        mismatches = 0
        asym = 0
        for a, b in zip(ii, jj):
            u, v = nodes[int(a)], nodes[int(b)]
            w_uv = int(problem.get_weight(u, v))
            w_vu = int(problem.get_weight(v, u))
            if w_uv != int(dist[int(a), int(b)]):
                mismatches += 1
            if w_uv != w_vu:
                asym += 1

        file_opt = solutions.get(name)
        rows.append(
            {
                "ornek": name,
                "rol": role,
                "katman": stratum,
                "n": int(problem.dimension),
                "okunan_dugum": len(nodes),
                "eksik_kimlik": len(missing),
                "mesafe_tipi": problem.edge_weight_type,
                "tip": problem.type,
                "yinelenen_koordinat": dup_coord,
                "koordinat_aykiri_x": mad_outlier_count(coords[:, 0]),
                "koordinat_aykiri_y": mad_outlier_count(coords[:, 1]),
                "izole_dugum": isolated,
                "x_min": float(coords[:, 0].min()),
                "x_max": float(coords[:, 0].max()),
                "y_min": float(coords[:, 1].min()),
                "y_max": float(coords[:, 1].max()),
                "kenar_min": int(edges.min()),
                "kenar_medyan": float(np.median(edges)),
                "kenar_ortalama": float(edges.mean()),
                "kenar_std": float(edges.std()),
                "kenar_max": int(edges.max()),
                "nn_medyan": float(np.median(nn)),
                "simetri_ihlali_ornek": asym,
                "mesafe_uyusmazlik_ornek": mismatches,
                "optimum_onkayit": optimum,
                "optimum_solutions": file_opt if file_opt is not None else "",
                "optimum_uyumu": file_opt == optimum,
            }
        )
        coord_cache[name] = coords
        print(f"{name}: n={problem.dimension} {problem.edge_weight_type} uyusmazlik={mismatches} simetri={asym}")

    csv_path = OUT / "tablo_ornekler.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    plot_sizes(rows)
    plot_coords(coord_cache)
    plot_edges(rows)
    print(f"yazildi: {csv_path}")


def plot_sizes(rows: list[dict]) -> None:
    ordered = sorted(rows, key=lambda r: r["n"])
    labels = [r["ornek"] for r in ordered]
    values = [r["n"] for r in ordered]
    colors = ["#1f4e79" if r["rol"] == "test" else "#c47b2b" for r in ordered]
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.bar(labels, values, color=colors)
    ax.set_ylabel("Düğüm sayısı")
    ax.set_xlabel("Örnek")
    ax.set_title("Kilitli örneklerin boyutu")
    ax.tick_params(axis="x", rotation=60)
    ax.legend(
        handles=[
            plt.Rectangle((0, 0), 1, 1, color="#1f4e79", label="Test"),
            plt.Rectangle((0, 0), 1, 1, color="#c47b2b", label="Ayarlama"),
        ],
        frameon=False,
    )
    fig.tight_layout()
    fig.savefig(OUT / "sekil_boyut.png", dpi=160)
    plt.close(fig)


def plot_coords(cache: dict[str, np.ndarray]) -> None:
    names = ["eil51", "kroA100", "tsp225", "pcb442", "pr1002", "att532"]
    fig, axes = plt.subplots(2, 3, figsize=(10, 6.4))
    for ax, name in zip(axes.ravel(), names):
        xy = cache[name]
        ax.scatter(xy[:, 0], xy[:, 1], s=8, c="#1f4e79", linewidths=0)
        ax.set_title(name)
        ax.set_aspect("equal", adjustable="datalim")
        ax.tick_params(labelsize=7)
    fig.suptitle("Şehir koordinatları")
    fig.tight_layout()
    fig.savefig(OUT / "sekil_koordinatlar.png", dpi=160)
    plt.close(fig)


def plot_edges(rows: list[dict]) -> None:
    # Kenar dağılımı yeniden okunmaz; özet tablo medyan-çeyrek vermez.
    # Histogram için üç örneğin matrisini tekrar kurmak ucuzdur.
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for name, color in [("eil51", "#1f4e79"), ("pcb442", "#2e7d4f"), ("pr1002", "#c47b2b")]:
        problem = tsplib95.load(str(MIRROR / f"{name}.tsp"))
        nodes = list(problem.get_nodes())
        coords = np.array([problem.node_coords[i] for i in nodes], dtype=float)
        edges = pairwise_euc_2d(coords)
        iu = np.triu_indices(len(nodes), k=1)
        vals = edges[iu].astype(float)
        vals = vals / np.median(vals)
        ax.hist(vals, bins=40, density=True, histtype="step", linewidth=1.6, label=name, color=color)
    ax.set_xlabel("Kenar uzunluğu / medyan")
    ax.set_ylabel("Yoğunluk")
    ax.set_title("Kenar uzunluğu dağılımı, medyana bölünmüş")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(OUT / "sekil_kenar.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    main()
