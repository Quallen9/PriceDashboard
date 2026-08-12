import streamlit as st


def render_metrics(
    df,
    price_column
):

    if df.empty:
        st.warning("Tidak ada data.")
        return

    average_price = df[price_column].mean()
    minimum_price = df[price_column].min()
    maximum_price = df[price_column].max()

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Average Price",
            f"Rp {average_price:,.0f}"
        )

    with col2:

        st.metric(
            "Minimum Price",
            f"Rp {minimum_price:,.0f}"
        )

    with col3:

        st.metric(
            "Maximum Price",
            f"Rp {maximum_price:,.0f}"
        )