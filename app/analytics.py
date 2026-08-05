import plotly.express as px
import streamlit as st

import components as ui
from theme.analytics import load_analytics_theme
from utils import format_price


def analytics_page(df):
    """
    Analytics Page.
    """

    # ==========================================================
    # PAGE THEME
    # ==========================================================

    load_analytics_theme()

    # ==========================================================
    # PAGE HEADER
    # ==========================================================

    st.title("📈 Analytics")
    st.caption(
        "Explore statistical insights from the Hyderabad housing dataset."
    )

    st.divider()

    # ==========================================================
    # DATASET OVERVIEW
    # ==========================================================

    st.subheader("📋 Dataset Overview")

    total_rows = df.shape[0]
    total_columns = df.shape[1]
    memory = df.memory_usage(deep=True).sum() / 1024

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "📄 Rows",
            f"{total_rows:,}",
        )

    with c2:
        st.metric(
            "🗂 Columns",
            total_columns,
        )

    with c3:
        st.metric(
            "💾 Memory Usage",
            f"{memory:.1f} KB",
        )

    st.divider()

    # ==========================================================
    # SUMMARY STATISTICS
    # ==========================================================

    st.subheader("📊 Summary Statistics")

    numeric_df = df.select_dtypes(include="number")

    st.dataframe(
        numeric_df.describe().T,
        use_container_width=True,
    )

    st.divider()

    # ==========================================================
    # MISSING VALUES
    # ==========================================================

    st.subheader("❌ Missing Values")

    missing = (
        df.isnull()
        .sum()
        .reset_index()
    )

    missing.columns = [
        "Column",
        "Missing Values",
    ]

    fig = px.bar(
        missing,
        x="Column",
        y="Missing Values",
        text="Missing Values",
        color="Missing Values",
        title="Missing Values by Column",
    )

    fig.update_layout(
        showlegend=False,
        margin=dict(t=50),
    )

    fig.update_traces(
        textposition="outside",
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.divider()

        # ==========================================================
    # CORRELATION ANALYSIS
    # ==========================================================

    st.subheader("🔗 Correlation Analysis")

    correlation = numeric_df.corr(
        numeric_only=True
    )

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="Blues",
        title="Correlation Matrix",
    )

    fig.update_layout(
        margin=dict(t=50),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.divider()

    # ==========================================================
    # PRICE STATISTICS
    # ==========================================================

    st.subheader("💰 Price Statistics")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "📉 Minimum Price",
            format_price(df["price(L)"].min()),
        )

    with c2:
        st.metric(
            "💰 Average Price",
            format_price(df["price(L)"].mean()),
        )

    with c3:
        st.metric(
            "📈 Maximum Price",
            format_price(df["price(L)"].max()),
        )

    st.divider()

    # ==========================================================
    # PROPERTY TYPE ANALYSIS
    # ==========================================================

    st.subheader("🏡 Property Type Analysis")

    property_stats = (
        df.groupby("property_type")
        .agg(
            Properties=("property_type", "count"),
            Average_Price=("price(L)", "mean"),
            Average_Area=("area_insqft", "mean"),
        )
        .reset_index()
    )

    property_stats.columns = [
        "Property Type",
        "Properties",
        "Average Price",
        "Average Area",
    ]

    left, right = st.columns([1, 1])

    with left:

        fig = px.bar(
            property_stats,
            x="Property Type",
            y="Average Price",
            color="Property Type",
            text="Average Price",
            title="Average Price by Property Type",
        )

        fig.update_layout(
            showlegend=False,
            margin=dict(t=50),
        )

        fig.update_traces(
            texttemplate="%{text:.1f} L",
            textposition="outside",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.dataframe(
            property_stats,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # LOCATION ANALYSIS
    # ==========================================================

    st.subheader("📍 Top Locations")

    location_stats = (
        df.groupby("location")
        .agg(
            Properties=("location", "count"),
            Average_Price=("price(L)", "mean"),
        )
        .sort_values(
            "Properties",
            ascending=False,
        )
        .head(10)
        .reset_index()
    )

    location_stats.columns = [
        "Location",
        "Properties",
        "Average Price",
    ]

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.bar(
            location_stats,
            x="Properties",
            y="Location",
            orientation="h",
            color="Properties",
            text="Properties",
            title="Top 10 Locations",
        )

        fig.update_layout(
            showlegend=False,
            yaxis=dict(
                categoryorder="total ascending"
            ),
            margin=dict(t=50),
        )

        fig.update_traces(
            textposition="outside",
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.dataframe(
            location_stats,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()


        # ==========================================================
    # BHK ANALYSIS
    # ==========================================================

    st.subheader("🛏 BHK Analysis")

    bhk_stats = (
        df.groupby("bhk")
        .agg(
            Properties=("bhk", "count"),
            Average_Price=("price(L)", "mean"),
            Average_Area=("area_insqft", "mean"),
        )
        .reset_index()
        .sort_values("bhk")
    )

    bhk_stats.columns = [
        "BHK",
        "Properties",
        "Average Price",
        "Average Area",
    ]

    left, right = st.columns([1.1, 1])

    with left:

        fig = px.bar(
            bhk_stats,
            x="BHK",
            y="Properties",
            text="Properties",
            color="BHK",
            title="Properties by BHK",
        )

        fig.update_layout(
            showlegend=False,
            margin=dict(t=50),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.dataframe(
            bhk_stats,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # AREA ANALYSIS
    # ==========================================================

    st.subheader("📐 Area Analysis")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "📉 Minimum Area",
            f"{df['area_insqft'].min():,.0f} Sq.ft",
        )

    with c2:
        st.metric(
            "📐 Average Area",
            f"{df['area_insqft'].mean():,.0f} Sq.ft",
        )

    with c3:
        st.metric(
            "📈 Maximum Area",
            f"{df['area_insqft'].max():,.0f} Sq.ft",
        )

    st.divider()

    # ==========================================================
    # RAW DATASET
    # ==========================================================

    st.subheader("📄 Raw Dataset")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # ==========================================================
    # DOWNLOAD DATASET
    # ==========================================================

    st.subheader("📥 Download Dataset")

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Dataset (CSV)",
        data=csv,
        file_name="hyderabad_house_prices.csv",
        mime="text/csv",
        use_container_width=True,
    )

    st.divider()

    # ==========================================================
    # QUICK INSIGHTS
    # ==========================================================

    st.subheader("💡 Quick Insights")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.success(
            f"🏆 Most Popular Location\n\n"
            f"**{df['location'].mode()[0]}**"
        )

    with c2:
        st.info(
            f"🏡 Most Common Property Type\n\n"
            f"**{df['property_type'].mode()[0]}**"
        )

    with c3:
        st.warning(
            f"🛏 Most Common BHK\n\n"
            f"**{int(df['bhk'].mode()[0])} BHK**"
        )

    st.divider()

    # ==========================================================
    # FOOTER
    # ==========================================================

    ui.footer()

