from collections import defaultdict


def analyze_logs(logs):
    results = defaultdict(lambda: {"ERROR": 0, "WARNING": 0})

    for log in logs:
        level = log["level"]
        service = log["service"]

        if level in ["ERROR", "WARNING"]:
            results[service][level] += 1

    report = []

    for service, counts in results.items():
        report.append({
            "service": service,
            "ERROR": counts["ERROR"],
            "WARNING": counts["WARNING"]
        })

    report.sort(
        key=lambda x: (x["ERROR"], x["WARNING"]),
        reverse=True
    )

    return report


def analyze_billing(billing):
    teams = {}

    for row in billing:
        team = row["team"]

        if team not in teams:
            teams[team] = {
                "team": team,
                "total_cost": 0,
                "total_budget": 0
            }

        teams[team]["total_cost"] += row["cost"]
        teams[team]["total_budget"] += row["budget"]

    report = []

    for team in teams.values():
        team["total_cost"] = round(team["total_cost"], 2)
        team["total_budget"] = round(team["total_budget"], 2)
        team["over_budget"] = (
            team["total_cost"] > team["total_budget"]
        )

        report.append(team)

    return report
