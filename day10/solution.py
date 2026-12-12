SAMPLE_RUNS = [
    {"run_id": 1, "params": {"C": 0.1}, "metrics": {"f1": 0.71, "loss": 0.44}},
    {"run_id": 2, "params": {"C": 1.0}, "metrics": {"f1": 0.83, "loss": 0.30}},
    {"run_id": 3, "params": {"C": 2.0}, "metrics": {"f1": 0.83, "loss": 0.25}},
    {"run_id": 4, "params": {"C": 5.0}, "metrics": {"loss": 0.22}},
]

def record_run(store, params, metrics):
    """Append a run (run_id = len(store)+1) with copies of params/metrics; return run_id."""
    raise NotImplementedError

def best_run(store, metric, mode="max"):
    """Return run_id of the run optimizing `metric` (mode 'max' or 'min'),
    breaking ties by smallest run_id. Return -1 if no run has the metric."""
    raise NotImplementedError

def get_metric(store, run_id, metric):
    """Return round(metric value, 2) for run_id, or None if the run is absent."""
    raise NotImplementedError




SupportIQ lab solution — A Minimal Experiment Run Store

from copy import deepcopy


def record_run(store, params, metrics) -> int:
    """Append a run and return its new ID."""
    run_id = len(store) + 1
    store.append({
        "run_id": run_id,
        "params": deepcopy(params),
        "metrics": deepcopy(metrics),
    })
    return run_id


def best_run(store, metric, mode="max") -> int:
    """Return the best run ID, using the smallest ID to break ties."""
    if mode not in ("max", "min"):
        raise ValueError("mode must be 'max' or 'min'")

    direction = -1 if mode == "max" else 1
    candidates = (
        (direction * run["metrics"][metric], run["run_id"])
        for run in store
        if metric in run["metrics"]
    )
    return min(candidates, default=(0, -1))[1]


def get_metric(store, run_id, metric) -> float | None:
    """Return a run's metric rounded to two decimals, if available."""
    for run in store:
        if run["run_id"] == run_id:
            value = run["metrics"].get(metric)
            return None if value is None else round(float(value), 2)
    return None
	
store = []
params = {"max_depth": 5}
metrics = {"f1": 0.81, "loss": 0.246}

assert record_run(store, params, metrics) == 1
assert record_run(store, {"max_depth": 10}, {"f1": 0.83, "loss": 0.19}) == 2
assert record_run(store, {"max_depth": 15}, {"f1": 0.83}) == 3

params["max_depth"] = 99
metrics["f1"] = 0.99
assert store[0]["params"]["max_depth"] == 5
assert get_metric(store, 1, "f1") == 0.81

assert best_run(store, "f1") == 2                # Run 2 wins the tie.
assert best_run(store, "loss", mode="min") == 2  # Run 3 has no loss.
assert best_run(store, "accuracy") == -1

assert get_metric(store, 1, "loss") == 0.25
assert get_metric(store, 3, "loss") is None
assert get_metric(store, 99, "f1") is None
