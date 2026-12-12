import json

SCHEMA = {"category": "str", "priority": "int", "escalate": "bool"}

GOOD = '{"category": "billing", "priority": 4, "escalate": true}'
BAD_TYPE = '{"category": "billing", "priority": "high", "escalate": true}'
MISSING = '{"category": "billing", "escalate": true}'
MALFORMED = '{"category": "billing", "priority": 4,'

def parse_json(text):
    """Return the parsed dict, or None if text is not valid JSON or not an object."""
    raise NotImplementedError

def validate_output(text, schema):
    """Parse text; if invalid JSON/object return ['invalid_json']. Otherwise return a
    sorted list with 'missing:<field>' for absent fields and 'type:<field>' for wrong
    types. schema maps field -> one of 'str','int','float','bool','list'
    (bool is NOT a valid int/float)."""
    raise NotImplementedError

def backoff_schedule(base, factor, retries, cap):
    """Return [round(min(cap, base*factor**i), 2) for i in range(retries)]."""
    raise NotImplementedError



import json


def _reject_json_constant(value: str) -> None:
    """Reject NaN and Infinity, which are outside the JSON standard."""
    raise ValueError(f"Invalid JSON constant: {value}")


def parse_json(text: str) -> dict | None:
    """Return the parsed JSON object, or None for invalid input."""
    try:
        result = json.loads(text, parse_constant=_reject_json_constant)
    except ValueError:
        return None

    return result if isinstance(result, dict) else None


def validate_output(text: str, schema: dict[str, str]) -> list[str]:
    """Return sorted errors for missing fields and incorrect types."""
    data = parse_json(text)
    if data is None:
        return ["invalid_json"]

    allowed_types = {
        "str": (str,),
        "int": (int,),
        "float": (int, float),
        "bool": (bool,),
        "list": (list,),
    }

    errors = []
    for field, expected_type in schema.items():
        if field not in data:
            errors.append(f"missing:{field}")
        elif type(data[field]) not in allowed_types[expected_type]:
            errors.append(f"type:{field}")

    return sorted(errors)


def backoff_schedule(
    base: float, factor: float, retries: int, cap: float
) -> list[float]:
    """Return one capped delay per retry, rounded to two decimal places."""
    return [round(min(cap, base * factor**i), 2) for i in range(retries)]
	
	
schema = {"category": "str", "priority": "int", "confidence": "float"}

print(validate_output('{"category": "billing", "priority": true}', schema))
# ['missing:confidence', 'type:priority']

print(validate_output("[]", schema))
# ['invalid_json']

print(backoff_schedule(0.5, 2.0, 5, 4.0))
# [0.5, 1.0, 2.0, 4.0, 4.0]
