"""Download and load Our World in Data charts."""

import pandas as pd

from src.config import OWID_BASE_URL, OWID_CHARTS, RAW_DIR
from src.download import download_file


def load_owid(name: str) -> pd.DataFrame:
    """Return one OWID chart as a DataFrame, downloading it if missing."""
    slug = OWID_CHARTS[name]
    path = RAW_DIR / f"{slug}.csv"
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"Downloading {slug} ...")
        download_file(f"{OWID_BASE_URL}/{slug}.csv", path)
        return pd.read_csv(path)