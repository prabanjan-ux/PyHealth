import re


def parse_requirements(file_path):
    packages = []

    pattern = re.compile(
        r"^([A-Za-z0-9_\-]+)\s*([><=!~]+)?\s*([^\s,;#]+)?"
    )

    with open(file_path, "r") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            match = pattern.match(line)

            if not match:
                print(f"[WARNING] Skipping unrecognized line: {line}")
                continue

            name = match.group(1).strip()
            operator = match.group(2)
            version = match.group(3)

            if version is None:
                print(
                    f"[WARNING] '{name}' has no version pinned. "
                    f"Will check latest on PyPI."
                )

            packages.append({
                "name": name,
                "version": version or "unpinned",
                "operator": operator or "unpinned"
            })

    return packages