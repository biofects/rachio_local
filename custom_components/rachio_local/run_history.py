"""Controller attributes derived from the latest poll."""


def attributes(records, identifier):
    """Keep false and zero values, omit unavailable fields."""
    record = next((r for r in records if r.get("id") == identifier), {})
    fields = {
        "enabled": "enabled",
        "summary": "summary",
        "cycleSoak": "cycle_soak",
        "totalDuration": "total_duration",
        "lastWateredDate": "last_watered_ms",
    }
    return {name: record[key] for key, name in fields.items()
            if record.get(key) is not None}


def observe_run(history, running, now):
    """Store the first poll of each observed run, including after restarts."""
    result = dict(history)
    if running and not result.get("observed_running"):
        result["last_observed_run"] = now.isoformat()
    result["observed_running"] = running
    return result
