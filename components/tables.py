import streamlit as st


def render_data_table(df):

    st.subheader("📋 Data Procurement")

    st.dataframe(
        df,
        use_container_width=True,
        height=500,
        hide_index=True
    )