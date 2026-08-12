import plotly.express as px


def create_price_line_chart(
    df,
    date_column,
    price_column,
    show_labels=False
):

    chart_data = df[
        [
            date_column,
            price_column
        ]
    ].copy()

    chart_data = chart_data.dropna()

    chart_data = (
        chart_data
        .groupby(
            date_column,
            as_index=False
        )[price_column]
        .mean()
        .sort_values(date_column)
    )

    # ========================================================
    # CREATE CHART
    # ========================================================

    fig = px.line(
        chart_data,
        x=date_column,
        y=price_column,
        markers=True
    )

    # ========================================================
    # DATA LABEL
    # ========================================================

    if show_labels:

        fig.update_traces(
            text=chart_data[price_column],
            textposition="top center",
            mode="lines+markers+text"
        )

    else:

        fig.update_traces(
            mode="lines+markers"
        )

    # ========================================================
    # LAYOUT
    # ========================================================

    fig.update_layout(
        title="Price Trend",
        xaxis_title="Tanggal PR",
        yaxis_title="Harga",
        hovermode="x unified"
    )

    return fig