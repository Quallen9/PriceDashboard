import pandas as pd


def find_column(columns, keywords):

    for column in columns:

        column_name = str(column).lower().strip()

        for keyword in keywords:

            if keyword in column_name:
                return column

    return None


def detect_columns(df):

    supplier_column = find_column(
        df.columns,
        [
            "nama suplier",
            "nama supplier",
            "supplier",
            "suplier"
        ]
    )

    date_column = find_column(
        df.columns,
        [
            "tanggal pr",
            "tanggal_pr",
            "pr date",
            "date"
        ]
    )

    origin_column = find_column(
        df.columns,
        [
            "origin",
            "asal"
        ]
    )

    material_column = find_column(
        df.columns,
        [
            "jenis bahan baku",
            "bahan baku",
            "material",
            "jenis material"
        ]
    )

    price_column = find_column(
        df.columns,
        [
            "harga",
            "price",
            "unit price",
            "harga per unit",
            "price per unit"
        ]
    )

    return {
        "supplier": supplier_column,
        "date": date_column,
        "origin": origin_column,
        "material": material_column,
        "price": price_column
    }

def clean_data(df, columns):

    df = df.copy()

    # ========================================================
    # CLEAN COLUMN NAMES
    # ========================================================

    df.columns = [
        str(column).strip()
        for column in df.columns
    ]

    # ========================================================
    # DATE
    # ========================================================

    date_column = columns["date"]

    if date_column:

        df[date_column] = pd.to_datetime(
            df[date_column],
            errors="coerce"
        )

    # ========================================================
    # TEXT COLUMNS
    # ========================================================

    text_columns = [
        columns["supplier"],
        columns["origin"],
        columns["material"]
    ]

    for column in text_columns:

        if column:

            df[column] = (
                df[column]
                .astype(str)
                .str.strip()
            )

    return df