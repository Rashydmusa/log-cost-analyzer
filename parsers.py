import csv

def read_logs(filename):
    logs = []
    malformed = 0

    with open(filename, "r") as file:
        for line in file:
            try:
                date, time, level, service, message = line.strip().split(" ", 4)

                logs.append({
                    "date": date,
                    "time": time,
                    "level": level,
                    "service": service,
                    "message": message
                })

            except ValueError:
                malformed += 1

    return logs, malformed


def read_billing(filename):
    billing = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])
            billing.append(row)

    return billing
