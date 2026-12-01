"""Mini Project 4: Student Report Card Generator

Reads student marks from data/students.csv, calculates totals, averages,
grades, results and ranks, prints a report and saves report_card.csv.
Concepts: CSV files, dictionaries, functions, sorting, f-string formatting.

Run:  python projects/student_report_card.py
"""

import csv
from pathlib import Path

HERE = Path(__file__).parent
INPUT_FILE = HERE / "data" / "students.csv"
OUTPUT_FILE = HERE / "report_card.csv"
SUBJECTS = ["Maths", "Science", "English", "Hindi", "Computer"]
PASS_MARK = 35


def grade(average):
    if average >= 70:
        return "A"
    if average >= 60:
        return "B"
    if average >= 50:
        return "C"
    return "D"


def load_students(path):
    students = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            marks = {subject: int(row[subject]) for subject in SUBJECTS}
            total = sum(marks.values())
            average = round(total / len(SUBJECTS), 1)
            failed = [s for s, m in marks.items() if m < PASS_MARK]
            students.append({
                "roll": row["Roll No"],
                "name": row["Student Name"],
                "class": row["Class"],
                "marks": marks,
                "total": total,
                "average": average,
                "grade": grade(average),
                "result": "Fail" if failed else "Pass",
                "failed_in": ", ".join(failed),
            })
    return students


def add_ranks(students):
    ordered = sorted(students, key=lambda s: s["total"], reverse=True)
    for rank, student in enumerate(ordered, start=1):
        student["rank"] = rank
    return ordered


def print_report(students):
    header = f"{'Rank':<5}{'Roll':<6}{'Name':<17}{'Class':<6}{'Total':>6}{'Avg':>6}  {'Grade':<6}{'Result'}"
    print(header)
    print("-" * len(header))
    for s in students:
        note = f" ({s['failed_in']})" if s["failed_in"] else ""
        print(f"{s['rank']:<5}{s['roll']:<6}{s['name']:<17}{s['class']:<6}"
              f"{s['total']:>6}{s['average']:>6}  {s['grade']:<6}{s['result']}{note}")


def print_summary(students):
    print("\n📊 SUMMARY")
    passed = sum(s["result"] == "Pass" for s in students)
    print(f"Students: {len(students)} | Passed: {passed} | Failed: {len(students) - passed}")
    top = students[0]
    print(f"Topper: {top['name']} ({top['total']} marks, {top['average']}%)")

    print("\nSubject averages and toppers:")
    for subject in SUBJECTS:
        scores = [s["marks"][subject] for s in students]
        best = max(students, key=lambda s: s["marks"][subject])
        print(f"  {subject:<9} avg {sum(scores) / len(scores):5.1f}   top: "
              f"{best['name']} ({best['marks'][subject]})")

    print("\nGrade distribution:")
    for g in "ABCD":
        count = sum(s["grade"] == g for s in students)
        print(f"  {g}: {'█' * count} {count}")

    print("\nClass-wise average total:")
    for cls in sorted({s["class"] for s in students}):
        group = [s["total"] for s in students if s["class"] == cls]
        print(f"  {cls}: {sum(group) / len(group):.1f}")


def save_report(students, path):
    fields = ["rank", "roll", "name", "class"] + SUBJECTS + ["total", "average", "grade", "result"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for s in students:
            row = {k: s[k] for k in ["rank", "roll", "name", "class", "total", "average", "grade", "result"]}
            row.update(s["marks"])
            writer.writerow(row)


def main():
    try:
        students = load_students(INPUT_FILE)
    except FileNotFoundError:
        print(f"Could not find {INPUT_FILE}. Make sure the data folder is next to this script.")
        return
    ranked = add_ranks(students)
    print("🏫 CLASS 10 – HALF-YEARLY REPORT CARD\n")
    print_report(ranked)
    print_summary(ranked)
    save_report(ranked, OUTPUT_FILE)
    print(f"\n💾 Report saved to {OUTPUT_FILE.name}")


if __name__ == "__main__":
    main()
