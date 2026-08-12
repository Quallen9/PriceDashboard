from pathlib import Path

import pandas as pd


# ============================================================
# DATA PATH
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"

DATA_FILE = DATA_DIR / "price_data.csv"


# ============================================================
# LOAD DATA
# ============================================================

def load_price_data():

    if not DATA_FILE.exists():

        raise FileNotFoundError(
            f"File data tidak ditemukan:\n{DATA_FILE}"
        )

    df = pd.read_csv(
        DATA_FILE
    )

    return df