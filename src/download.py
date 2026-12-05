"""Download Netflix's public Top 10 data and load it with pandas.

Run from the repo root:
    python -m src.download            # download files that are missing
    python -m src.download --refresh  # download again, overwriting
"""

import argparse
from pathlib import Path

import pandas as pd
import requests

from src.config import NETFLIX_BASE_URL, NETFLIX_FILES, RAW_DIR

TIMEOUT_SECONDS = 60
CHUNK_SIZE = 1024 * 1024  # write the file in 1 MB pieces


def download_file(url: str, destination: Path) -> Path:
    """Download `url` to `destination` and return the path.

    The file is first written to a temporary ".part" file and renamed
    only when the download finished, so a broken connection never
    leaves a half-written file that looks complete.
    """
    destination.parent.mkdir(parents=True, exist_ok=True)
    temp_path = destination.with_name(destination.name + ".part")

    with requests.get(url, stream=True, timeout=TIMEOUT_SECONDS) as response:
        response.raise_for_status()  # turn 404, 500 ... into an exception
        with open(temp_path, "wb") as file:
            for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
                file.write(chunk)

    temp_path.replace(destination)
    return destination


def download_netflix_data(refresh: bool = False) -> dict[str, Path]:
    """Download every Netflix file into data/raw/.

    Files that already exist are skipped unless `refresh` is True.
    Returns a dict of short name -> local path.
    """
    paths = {}
    for name, file_name in NETFLIX_FILES.items():
        destination = RAW_DIR / file_name
        if refresh or not destination.exists():
            print(f"Downloading {file_name} ...")
            download_file(f"{NETFLIX_BASE_URL}/{file_name}", destination)
        else:
            print(f"{file_name} is already downloaded, skipping.")
        paths[name] = destination
    return paths


def load_netflix(name: str) -> pd.DataFrame:
    """Return one Netflix table ("countries" or "global") as a DataFrame.

    EAFP style: try to read the local copy first, and download only if
    the file is not there yet.
    """
    try:
        file_name = NETFLIX_FILES[name]
    except KeyError:
        valid = ", ".join(NETFLIX_FILES)
        raise ValueError(f"Unknown dataset {name!r}, choose one of: {valid}") from None

    path = RAW_DIR / file_name
    try:
        return pd.read_csv(path, sep="\t", parse_dates=["week"])
    except FileNotFoundError:
        print(f"{file_name} not found locally, downloading it.")
        download_file(f"{NETFLIX_BASE_URL}/{file_name}", path)
        return pd.read_csv(path, sep="\t", parse_dates=["week"])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--refresh",
        action="store_true",
        help="download again even if the files already exist",
    )
    args = parser.parse_args()

    try:
        paths = download_netflix_data(refresh=args.refresh)
    except requests.RequestException as error:
        raise SystemExit(f"Download failed: {error}")

    for name, path in paths.items():
        size_mb = path.stat().st_size / 1_000_000
        print(f"{name:>10}: {path} ({size_mb:.1f} MB)")


if __name__ == "__main__":
    main()
