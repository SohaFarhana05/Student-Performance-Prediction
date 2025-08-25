"""
Convert UCI Student Performance data to simplified CSV used in this project.
Produces: data/student_data_ucised.csv

Mapping decisions:
- attendance: derived from 'absences' as 1 - absences/20 clamped to [0.2, 1.0]
- study_hours: mapped from 'studytime' (1-4) to hours with small noise
- motivation: synthetic from studytime and activities
- previous_grade: use G2
- final_grade: use G3

Usage: run after downloading and extracting the UCI files into the data folder.
"""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT_FILE = DATA_DIR / "student_data_ucised.csv"

random.seed(0)

def attendance_from_absences(absences):
    try:
        a = float(absences)
    except:
        a = 0.0
    att = 1.0 - (a / 20.0)
    att = max(0.2, min(1.0, att))
    return round(att, 2)

def study_hours_from_studytime(st):
    # studytime: 1 (<2h), 2(2-5h),3(5-10h),4(>10h)
    mapping = {"1": 1.0, "2": 3.5, "3": 7.5, "4": 12.0}
    s = mapping.get(str(st), 2.5)
    s = max(0.0, s + random.normalvariate(0, 1.0))
    return round(s, 1)

def motivation_from_row(studytime, activities):
    base = int(studytime) * 2
    act = 1 if activities.strip().lower() == "yes" else 0
    mot = base + act + int(random.normalvariate(0, 1.5))
    mot = max(1, min(10, mot))
    return mot

# read both student-mat.csv and student-por.csv if present
rows_out = []
for fname in ("student-mat.csv", "student-por.csv"):
    fpath = DATA_DIR / fname
    if not fpath.exists():
        continue
    with fpath.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=';')
        for r in reader:
            # some rows may have non-numeric G3; guard
            try:
                g3 = int(r.get("G3", 0))
                g2 = int(r.get("G2", 0))
            except:
                continue
            absences = r.get("absences", "0")
            attendance = attendance_from_absences(absences)
            study_hours = study_hours_from_studytime(r.get("studytime", "2"))
            motivation = motivation_from_row(r.get("studytime", "2"), r.get("activities", "no"))
            previous_grade = g2
            final_grade = g3
            rows_out.append({
                "attendance": attendance,
                "study_hours": study_hours,
                "motivation": motivation,
                "previous_grade": previous_grade,
                "final_grade": final_grade,
            })

# write output CSV
with OUT_FILE.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["attendance","study_hours","motivation","previous_grade","final_grade"])
    writer.writeheader()
    for r in rows_out:
        writer.writerow(r)

print(f"Wrote {len(rows_out)} rows to: {OUT_FILE}")
