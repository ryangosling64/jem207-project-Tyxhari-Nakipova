"""Project-wide paths and URLs, kept in one place."""

from pathlib import Path

# Folder that contains this file is src/, its parent is the repo root.
# Building paths from here means the code works on any computer and
# from any working directory (no "C:\Users\..." paths).
PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
FIGURES_DIR = PROJECT_ROOT / "reports" / "figures"

NETFLIX_BASE_URL = "https://www.netflix.com/tudum/top10/data"

# Short name -> file name on Netflix's server.
NETFLIX_FILES = {
    "countries": "all-weeks-countries.tsv",
    "global": "all-weeks-global.tsv",
}
