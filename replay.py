"""Regenerate the column "Questionnaire Completion Time (seconds)" of pone.0343432.s002.xlsx.

max(round(600 + 180 * z), 300), z = NumPy legacy standard normals after np.random.seed(42), one per sheet row.
Writes compare.csv, prints the Methods' summary statistics, exits 1 on any mismatch.
usage: python replay.py
"""
import csv
import sys

import numpy as np

rows = list(csv.DictReader(open("completion_time.csv")))
np.random.seed(42)
raw = 600 + 180 * np.random.normal(size=len(rows))
gen = np.maximum(np.round(raw), 300)

pub = np.array([float(r["completion_time_s"]) for r in rows])
with open("compare.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["sheet_row", "number", "published", "generated", "diff", "draw_before_floor"])
    for r, p, g, x in zip(rows, pub, gen, raw):
        w.writerow([r["sheet_row"], r["number"], r["completion_time_s"], int(g),
                    "0" if p == g else f"{p - g:.2e}", f"{x:.6f}"])

n_ok = int((pub == gen).sum())
print(f"draws below 300 raised to 300: {int((np.round(raw) < 300).sum())}; rows equal to 300: {int((pub == 300).sum())}")
print(f"published: M = {pub.mean():.2f}, SD = {pub.std(ddof=1):.2f}, Min = {pub.min():.0f}, "
      f"Max = {pub.max():.0f}, Median = {np.median(pub):.0f}")
print(f"{n_ok} of {len(rows)} published cells reproduced exactly (1 column x {len(rows)} rows)")
sys.exit(0 if n_ok == len(rows) else 1)
