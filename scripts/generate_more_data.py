"""
Generate synthetic student performance data and expand data/student_data.csv.
This script:
 - backs up the original CSV to data/student_data_backup.csv
 - reads the existing rows (keeps them)
 - generates N synthetic rows reproducibly
 - writes the expanded CSV (overwrites original)

Usage: python3 scripts/generate_more_data.py
"""
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "student_data.csv"
BACKUP_PATH = ROOT / "data" / "student_data_backup.csv"

random.seed(42)
NUM_NEW = 190  # will result in roughly 200 rows total (existing + new)

# helper to clamp and format
def clamp(v, lo, hi):
    return max(lo, min(hi, v))

existing_rows = []
header = None
if DATA_PATH.exists():
    with DATA_PATH.open("r", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)
        if len(rows) >= 1:
            header = rows[0]
            existing_rows = rows[1:]

# backup original
if DATA_PATH.exists():
    DATA_PATH.replace(BACKUP_PATH)

out_rows = [header] if header else [["attendance","study_hours","motivation","previous_grade","final_grade"]]
# put back original rows
for r in existing_rows:
    out_rows.append(r)

# generate synthetic rows
for i in range(NUM_NEW):
    # sample latent student traits
    attendance = round(clamp(random.normalvariate(0.75, 0.12), 0.2, 1.0), 2)
    study_hours = round(clamp(random.normalvariate(2.5, 1.2), 0.0, 8.0), 1)
    motivation = int(clamp(round(random.normalvariate(6.0, 2.0)), 1, 10))
    previous_grade = int(clamp(round(random.normalvariate(70, 12)), 30, 98))
    # simple generative model for final grade
    final = (
        0.45 * previous_grade
        + 15 * attendance
        + 2.5 * study_hours
        + 0.8 * motivation
        + random.normalvariate(0, 4)
    )
    final_grade = int(clamp(round(final), 0, 100))
    out_rows.append([
        f"{attendance}",
        f"{study_hours}",
        f"{motivation}",
        f"{previous_grade}",
        f"{final_grade}",
    ])

# write expanded CSV
with DATA_PATH.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(out_rows)

print(f"Wrote expanded CSV with {len(out_rows)-1} rows to: {DATA_PATH}")
print(f"Original backed up to: {BACKUP_PATH}")
