"""
rename_xlsx.py

Renames all .xlsx files inside L2Nx/Team y folders by replacing
underscores with spaces in the filename.

e.g. 24046513_Srijan_Shrestha.xlsx -> 24046513 Srijan Shrestha.xlsx

Usage:
    python rename_xlsx.py
"""

import os

BASE_DIR = r"C:\Users\jpaud_m424j9w\Videos\Marks"

renamed = 0
for entry in os.scandir(BASE_DIR):
    if not entry.is_dir() or not entry.name.startswith("L2N"):
        continue
    for team in os.scandir(entry.path):
        if not team.is_dir():
            continue
        for f in os.scandir(team.path):
            if f.is_file() and f.name.lower().endswith(".xlsx") and "_" in f.name:
                new_name = f.name.replace("_", " ")
                os.rename(f.path, os.path.join(team.path, new_name))
                print(f"  [OK] {f.name} -> {new_name}")
                renamed += 1

print(f"\nDone. Renamed {renamed} file(s).")
