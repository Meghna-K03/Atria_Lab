CANDIDATE = {"f1": 0.86, "latency_ms": 180.0}
PROD = {"f1": 0.83, "latency_ms": 150.0}

SCORE_ROWS = [
    {"id": 1, "score": 0.91},
    {"id": 2, "score": 0.40},
    {"id": 3, "score": 0.70},
    {"id": 4, "score": 0.69},
]

def should_promote(candidate, prod, metric, min_delta):
    """True iff candidate[metric] >= prod[metric] + min_delta (False if metric missing)."""
    raise NotImplementedError

def passes_gates(candidate, gates):
    """gates maps metric -> (op, value) with op in {'min','max'}. Return True iff every
    gate holds: 'min' needs value >= bound, 'max' needs value <= bound. Missing metric fails."""
    raise NotImplementedError

def batch_predict(rows, threshold):
    """Return the sorted list of row ids whose score >= threshold."""
    raise NotImplementedError


def should_promote(candidate, prod, metric, min_delta) -> bool:
    """Check whether the candidate meets the required improvement."""
    if metric not in candidate or metric not in prod:
        return False

    return candidate[metric] >= prod[metric] + min_delta


def passes_gates(candidate, gates) -> bool:
    """Check whether the candidate satisfies every metric gate."""
    for metric, (op, limit) in gates.items():
        if metric not in candidate:
            return False

        value = candidate[metric]
        if op == "min" and not (value >= limit):
            return False
        if op == "max" and not (value <= limit):
            return False

    return True


def batch_predict(rows, threshold) -> list[int]:
    """Return qualifying ticket IDs in ascending order."""
    return sorted(row["id"] for row in rows if row["score"] >= threshold)
	
	
candidate = {"f1": 0.86, "latency_ms": 120}
prod = {"f1": 0.83}

print(should_promote(candidate, prod, "f1", 0.02))  # True

gates = {"f1": ("min", 0.85), "latency_ms": ("max", 150)}
print(passes_gates(candidate, gates))  # True

rows = [
    {"id": 105, "score": 0.91},
    {"id": 101, "score": 0.80},
    {"id": 103, "score": 0.72},
]
print(batch_predict(rows, 0.80))  # [101, 105]
