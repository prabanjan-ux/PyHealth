from datetime import datetime, timezone


def get_activity_status(updated_at):

    updated = datetime.fromisoformat(
        updated_at.replace("Z", "+00:00")
    )

    days = (
        datetime.now(timezone.utc) - updated
    ).days

    if days <= 90:
        return "ACTIVE"

    elif days <= 365:
        return "STALE"

    return "ABANDONED"