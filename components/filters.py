import streamlit as st
import pandas as pd


def render_filters(df, columns):

    filtered_df = df.copy()

    # ========================================================
    # COLUMN NAMES
    # ========================================================

    supplier_column = columns["supplier"]
    date_column = columns["date"]
    origin_column = columns["origin"]
    material_column = columns["material"]

    # ========================================================
    # FILTER HEADER
    # ========================================================

    st.subheader("🔎 Filters")

    col1, col2, col3, col4 = st.columns(4)

    # ========================================================
    # DATE FILTER
    # ========================================================

    with col1:

        if date_column:

            min_date = filtered_df[date_column].min()
            max_date = filtered_df[date_column].max()

            if pd.notna(min_date) and pd.notna(max_date):

                date_range = st.date_input(
                    "Tanggal PR",
                    value=(
                        min_date.date(),
                        max_date.date()
                    ),
                    min_value=min_date.date(),
                    max_value=max_date.date()
                )

                if len(date_range) == 2:

                    start_date = pd.Timestamp(
                        date_range[0]
                    )

                    end_date = (
                        pd.Timestamp(date_range[1])
                        + pd.Timedelta(days=1)
                    )

                    filtered_df = filtered_df[
                        (
                            filtered_df[date_column]
                            >= start_date
                        )
                        &
                        (
                            filtered_df[date_column]
                            < end_date
                        )
                    ]

    # ========================================================
    # JENIS BAHAN BAKU
    # ========================================================

    with col2:

        if material_column:

            materials = sorted(
                filtered_df[material_column]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_materials = st.multiselect(
                "Jenis Bahan Baku",
                options=materials,
                placeholder="Pilih jenis bahan baku"
            )

            if selected_materials:

                filtered_df = filtered_df[
                    filtered_df[material_column]
                    .astype(str)
                    .isin(selected_materials)
                ]

    # ========================================================
    # ORIGIN
    # ========================================================

    with col3:

        if origin_column:

            origins = sorted(
                filtered_df[origin_column]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_origins = st.multiselect(
                "Origin",
                options=origins,
                placeholder="Pilih origin"
            )

            if selected_origins:

                filtered_df = filtered_df[
                    filtered_df[origin_column]
                    .astype(str)
                    .isin(selected_origins)
                ]

    # ========================================================
    # NAMA SUPPLIER
    # ========================================================

    with col4:

        if supplier_column:

            suppliers = sorted(
                filtered_df[supplier_column]
                .dropna()
                .astype(str)
                .unique()
                .tolist()
            )

            selected_suppliers = st.multiselect(
                "Nama Supplier",
                options=suppliers,
                placeholder="Pilih supplier"
            )

            if selected_suppliers:

                filtered_df = filtered_df[
                    filtered_df[supplier_column]
                    .astype(str)
                    .isin(selected_suppliers)
                ]

    return filtered_df