import sys
import json
import csv

from tabulate import tabulate
from parsers import read_logs, read_billing
from report import analyze_logs, analyze_billing


def main():
    if len(sys.argv) != 3:
        print("Usage: python main.py app.log billing.csv")
        sys.exit(1)

    log_file = sys.argv[1]
    billing_file = sys.argv[2]

    try:
        logs, malformed = read_logs(log_file)
        billing = read_billing(billing_file)

        log_report = analyze_logs(logs)
        billing_report = analyze_billing(billing)

        print("\nLOG ANALYSIS")
        print(tabulate(log_report, headers="keys", tablefmt="grid"))

        print("\nBILLING ANALYSIS")

        display_billing = []

        for team in billing_report:
            display_billing.append({
                "Team": team["team"],
                "Total cost": f'{team["total_cost"]:.2f}',
                "Total budget": f'{team["total_budget"]:.2f}',
                "Over budget?": "Yes" if team["over_budget"] else "No"
            })

        print(tabulate(display_billing, headers="keys", tablefmt="grid"))

        print(f"\nMalformed log lines skipped: {malformed}")

        output = {
            "services": log_report,
            "teams": billing_report,
            "malformed_lines": malformed
        }

        with open("report.json", "w") as file:
            json.dump(output, file, indent=4)

        with open("report.csv", "w", newline="") as file:
            fields = ["team", "total_cost", "total_budget", "over_budget"]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(billing_report)

        print("\nReports saved successfully.")

    except FileNotFoundError as error:
        print(f"Error: Input file not found: {error.filename}")
        sys.exit(1)


if __name__ == "__main__":
    main()
