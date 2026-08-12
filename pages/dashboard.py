import streamlit as st

from services.data_loader import load_price_data
from services.data_processor import (
    detect_columns,
    clean_data
)

from components.filters import render_filters
from components.tables import render_data_table
from components.charts import create_price_line_chart


def render_dashboard():

    # ========================================================
    # HEADER
    # ========================================================

    st.title("📊 Price Dashboard")

    st.write(
        "Monitor, analyze, and visualize procurement data."
    )

    # ========================================================
    # LOAD DATA
    # ========================================================

    try:

        df = load_price_data()

    except FileNotFoundError as error:

        st.error(str(error))
        st.stop()

    except Exception as error:

        st.error(
            f"Gagal membaca data: {error}"
        )

        st.stop()

    # ========================================================
    # DETECT COLUMNS
    # ========================================================

    columns = detect_columns(df)

    # ========================================================
    # CLEAN DATA
    # ========================================================

    df = clean_data(
        df,
        columns
    )

    # ========================================================
    # VALIDATE REQUIRED COLUMNS
    # ========================================================

    required_columns = {
        "Nama Supplier": columns["supplier"],
        "Tanggal PR": columns["date"],
        "Origin": columns["origin"],
        "Jenis Bahan Baku": columns["material"]
    }

    missing_columns = [
        name
        for name, column in required_columns.items()
        if column is None
    ]

    if missing_columns:

        st.error(
            "Kolom berikut tidak ditemukan:"
        )

        for column in missing_columns:

            st.write(
                f"• {column}"
            )

        st.write(
            "Kolom yang tersedia:"
        )

        st.write(
            list(df.columns)
        )

        st.stop()

    # ========================================================
    # FILTER
    # ========================================================

    df_filtered = render_filters(
        df,
        columns
    )

    # ========================================================
    # EMPTY DATA
    # ========================================================

    if df_filtered.empty:

        st.warning(
            "Tidak ada data yang sesuai dengan filter."
        )

        st.stop()

    # ========================================================
    # SUMMARY
    # ========================================================

    st.divider()

    st.subheader("📌 Summary")

    col1, col2, col3, col4 = st.columns(4)

    # --------------------------------------------------------
    # TOTAL PR
    # --------------------------------------------------------

    with col1:

        st.metric(
            "Total PR",
            f"{len(df_filtered):,}"
        )

    # --------------------------------------------------------
    # TOTAL SUPPLIER
    # --------------------------------------------------------

    with col2:

        total_supplier = (
            df_filtered[
                columns["supplier"]
            ]
            .nunique()
        )

        st.metric(
            "Total Supplier",
            f"{total_supplier:,}"
        )

    # --------------------------------------------------------
    # TOTAL ORIGIN
    # --------------------------------------------------------

    with col3:

        total_origin = (
            df_filtered[
                columns["origin"]
            ]
            .nunique()
        )

        st.metric(
            "Total Origin",
            f"{total_origin:,}"
        )

    # --------------------------------------------------------
    # TOTAL MATERIAL
    # --------------------------------------------------------

    with col4:

        total_material = (
            df_filtered[
                columns["material"]
            ]
            .nunique()
        )

        st.metric(
            "Jenis Bahan Baku",
            f"{total_material:,}"
        )

    # ========================================================
    # PRICE TREND
    # ========================================================

    if columns.get("price"):

        st.divider()

        chart_title, chart_option = st.columns(
            [5, 1]
        )

        with chart_title:

            st.subheader("📈 Price Trend")

        with chart_option:

            show_labels = st.toggle(
                "Show Values",
                value=False
            )

        price_chart = create_price_line_chart(
            df_filtered,
            columns["date"],
            columns["price"],
            show_labels=show_labels
        )

        st.plotly_chart(
            price_chart,
            use_container_width=True
        )

    # ========================================================
    # DATA TABLE
    # ========================================================

    st.divider()

    st.subheader("📋 Procurement Data")

    render_data_table(
        df_filtered
    )