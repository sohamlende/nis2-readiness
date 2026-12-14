import csv

SCORE = {"Yes": 2, "Partial": 1, "No": 0}
FUNCTIONS = {"GV": "Govern", "ID": "Identify", "PR": "Protect",
             "DE": "Detect", "RS": "Respond", "RC": "Recover"}


def load_controls(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def function_scores(controls):
    totals = {}
    for c in controls:
        fn = c["csf_function"]
        got, max_points = totals.get(fn, (0, 0))
        totals[fn] = (got + SCORE[c["status"]], max_points + 2)
    return {fn: round(got / max_points * 100) for fn, (got, max_points) in totals.items()}


def rating(pct):
    if pct >= 80:
        return "Good"
    if pct >= 50:
        return "Needs work"
    return "High risk"


def main():
    controls = load_controls("controls.csv")
    scores = function_scores(controls)
    overall = round(sum(SCORE[c["status"]] for c in controls) / (len(controls) * 2) * 100)

    print("NIS2 readiness by NIST CSF 2.0 function")
    print("-" * 40)
    for code, name in FUNCTIONS.items():
        print(f"{name:<10} {scores[code]:>3}%  {rating(scores[code])}")
    print("-" * 40)
    print(f"{'Overall':<10} {overall:>3}%  {rating(overall)}")

    gaps = [c for c in controls if c["status"] != "Yes"]
    gaps.sort(key=lambda c: SCORE[c["status"]])

    with open("gap_report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "control", "csf_function", "nis2_area", "status", "priority"])
        for c in gaps:
            priority = "High" if c["status"] == "No" else "Medium"
            writer.writerow([c["id"], c["control"], FUNCTIONS[c["csf_function"]],
                             c["nis2_area"], c["status"], priority])

    high = sum(1 for c in gaps if c["status"] == "No")
    print(f"\n{len(gaps)} gaps found ({high} high priority). Saved to gap_report.csv")


if __name__ == "__main__":
    main()