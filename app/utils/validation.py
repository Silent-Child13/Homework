from datetime import date

REQUIRED_FIELDS = ["name", "description", "technologies", "start_date"]


def parse_project_input(data):
    """Validate and parse raw project input dict."""
    missing = [f for f in REQUIRED_FIELDS if not data.get(f)]
    if missing:
        return None, f"Missing required fields: {', '.join(missing)}"

    try:
        start_date = date.fromisoformat(data["start_date"])
    except ValueError:
        return None, "start_date must be a valid date in YYYY-MM-DD format"

    end_date = None
    if data.get("end_date"):
        try:
            end_date = date.fromisoformat(data["end_date"])
        except ValueError:
            return None, "end_date must be a valid date in YYYY-MM-DD format"

        if end_date < start_date:
            return None, "end_date cannot be before start_date"

    return {
        "name": data["name"].strip(),
        "description": data["description"].strip(),
        "technologies": data["technologies"].strip(),
        "start_date": start_date,
        "end_date": end_date,
    }, None
