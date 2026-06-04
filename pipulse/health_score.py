def calculate_health_score(package):

    score = 100

    score -= package["vulnerability_count"] * 5

    if package["status"] == "Outdated":
        score -= 15

    if package["activity"] == "STALE":
        score -= 10

    elif package["activity"] == "ABANDONED":
        score -= 30

    stars = package["stars"]

    if isinstance(stars, int):

        if stars >= 50000:
            score += 10

        elif stars >= 10000:
            score += 5

    return max(0, min(score, 100))