import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def config_name(family: str, params: dict) -> str:
    if family in ("ga", "ga_2opt"):
        return f"pop{params['pop']}_pc{params['pc']}_pm{params['pm']}"
    if family in ("sa", "sa_2opt"):
        return f"t{params['t0_factor']}_a{params['alpha']}"
    if family in ("acs", "acs_2opt"):
        return f"m{params['m']}_b{params['beta']}"
    if family == "nn":
        return "nn"
    if family == "rand_2opt":
        return "rand"
    raise ValueError(family)


def task_path(task: dict) -> Path:
    label = config_name(task["family"], task["params"])
    return ROOT / "runs" / task["phase"] / task["family"] / label / task["instance"] / f"seed_{task['seed']}.json"


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(payload), encoding="utf-8")
    temporary.replace(path)


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def valid_result(path: Path) -> bool:
    if not path.exists():
        return False
    try:
        data = read_json(path)
    except json.JSONDecodeError:
        return False
    return "gap" in data and "evals" in data