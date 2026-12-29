"""" Download the UCI DEFAULT CREDIT CARD CLIENTS dataset into data/raw"""

from pathlib import Path
import urllib.request
import zipfile

import pandas as pd

DATASET_URL = "https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip"
RAW_DIR = Path("data/raw")
XLS_NAME = "default of credit card clients.xls"

def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    xls_path = RAW_DIR / XLS_NAME

    if xls_path.exists():
        print("already present")
        return

    download_path, _ = urllib.request.urlretrieve(DATASET_URL, RAW_DIR / "dataset.zip")
    with zipfile.ZipFile(download_path) as z:
        z.extractall(RAW_DIR)

    Path(download_path).unlink()

    # UCI xls has a title row above the real headers, so header=1 skips it
    df = pd.read_excel(xls_path, header=1)
    print(f"{XLS_NAME}: {len(df)} rows")

if __name__ == "__main__":
    main()

