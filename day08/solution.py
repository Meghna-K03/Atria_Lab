def null_rate(rows, field):
    """Return the fraction of rows where field is None or an empty string."""
    if not rows:
        return 0.0

    missing_count = 0
    for row in rows:
        value = row.get(field)
        if value is None or value == "":
            missing_count += 1

    return round(missing_count / len(rows), 2)


def is_fresh(rows, now_ts, max_age_sec):
    """Check whether the newest row is within the allowed age."""
    if not rows:
        return False

    latest_ts = max(row["ts"] for row in rows)
    return now_ts - latest_ts <= max_age_sec


def schema_drift(old_rows, new_rows):
    """Return sorted lists of added and removed column names."""
    old_columns = {column for row in old_rows for column in row}
    new_columns = {column for row in new_rows for column in row}

    added = sorted(new_columns - old_columns)
    removed = sorted(old_columns - new_columns)
    return added, removed
	
assert null_rate([{"category": ""}, {"category": "billing"}, {}], "category") == 0.67
assert null_rate([], "category") == 0.0

assert is_fresh([{"ts": 100}, {"ts": 110}], now_ts=120, max_age_sec=10)
assert not is_fresh([{"ts": 109}], now_ts=120, max_age_sec=10)
assert not is_fresh([], now_ts=120, max_age_sec=10)

assert schema_drift(
    [{"id": 1, "category": "billing"}, {"id": 2, "legacy": True}],
    [{"id": 3, "category": "billing"}, {"id": 4, "sentiment": "neutral"}],
) == (["sentiment"], ["legacy"])
