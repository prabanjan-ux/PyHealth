from packaging.version import Version

def get_status(current,latest):
    current_version = Version(current)
    latest_version = Version(latest)

    if current_version<latest_version:
        return "Outdated"

    elif current_version == latest_version:
        return "Up-to-Date"

    return "Ahead"

