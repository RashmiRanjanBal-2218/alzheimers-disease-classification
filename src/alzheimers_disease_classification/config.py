"""Project settings. Every other file imports its paths from here."""
from pathlib import Path

# WHY: build paths from this file's location, so the project runs on any computer
ROOT = Path(__file__).resolve().parents[2]
RAW_DATA = ROOT / "data" / "raw" / "alzheimers_disease_data.csv"

# WHY: name the target once, so a typo can't creep in later
TARGET = "Diagnosis"

# WHY: same seed = same random split = results anyone can reproduce
RANDOM_STATE = 42