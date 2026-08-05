import pandas as pd
import plotly.express as px
import streamlit as st

import components as ui
from theme.dashboard import load_dashboard_theme
from utils import format_price


def dashboard_page(df):
    """
    Dashboard Page
    """

    load_dashboard_theme()

    # ======================================================
    # HEADER
    # ======================================================

    st.title("📊 Dashboard")
    st.caption(
        "Explore Hyderabad housing market insights using interactive analytics."
    )

    st.divider()

    # ======================================================
    # KPI SECTION
    # ======================================================

    total_properties = len(df)
    average_price = df["price(L)"].mean()
    average_area = df["area_insqft"].mean()
    total_locations = df["location"].nunique()

    st.subheader("📈 Market Overview")

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric(
            "🏠 Properties",
            f"{total_properties:,}",
        )

    with c2:
        st.metric(
            "💰 Average Price",
            format_price(average_price),
        )

    with c3:
        st.metric(
            "📐 Average Area",
            f"{average_area:,.0f} Sq.ft",
        )

    with c4:
        st.metric(
            "📍 Locations",
            total_locations,
        )

    st.divider()

    # ======================================================
    # PROPERTY OVERVIEW
    # ======================================================

    st.subheader("🏡 Property Overview")

    left, right = st.columns(2)

    with left:

        property_df = (
            df["property_type"]
            .value_counts()
            .reset_index()
        )

        property_df.columns = [
            "Property Type",
            "Count",
        ]

        fig = px.bar(
            property_df,
            x="Property Type",
            y="Count",
            text="Count",
            title="Property Type Distribution",
            color="Property Type",
        )

        fig.update_layout(
            showlegend=False,
            title_x=0.25,
            margin=dict(t=50, b=20),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        status_df = (
            df["building_status"]
            .value_counts()
            .reset_index()
        )

        status_df.columns = [
            "Building Status",
            "Count",
        ]

        fig = px.pie(
            status_df,
            names="Building Status",
            values="Count",
            hole=0.55,
            title="Building Status Distribution",
        )

        fig.update_traces(
            textinfo="percent+label"
        )

        fig.update_layout(
            title_x=0.2,
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    st.divider()

        # ======================================================
    # LOCATION ANALYSIS
    # ======================================================

    st.subheader("📍 Top 10 Locations")

    top_locations = (
        df["location"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    top_locations.columns = [
        "Location",
        "Properties",
    ]

    fig = px.bar(
        top_locations,
        x="Properties",
        y="Location",
        orientation="h",
        text="Properties",
        color="Properties",
        title="Top Locations by Number of Properties",
    )

    fig.update_layout(
        showlegend=False,
        yaxis=dict(categoryorder="total ascending"),
        margin=dict(t=50),
    )

    fig.update_traces(
        textposition="outside"
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.divider()

    # ======================================================
    # PRICE ANALYSIS
    # ======================================================

    st.subheader("💰 Price Analysis")

    left, right = st.columns(2)

    with left:

        avg_price = (
            df.groupby("property_type")["price(L)"]
            .mean()
            .reset_index()
        )

        avg_price.columns = [
            "Property Type",
            "Average Price",
        ]

        fig = px.bar(
            avg_price,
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

        fig = px.box(
            df,
            x="property_type",
            y="price(L)",
            color="property_type",
            title="Price Distribution by Property Type",
        )

        fig.update_layout(
            showlegend=False,
            margin=dict(t=50),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    st.divider()

    # ======================================================
    # OVERALL PRICE DISTRIBUTION
    # ======================================================

    st.subheader("📉 Overall Price Distribution")

    fig = px.histogram(
        df,
        x="price(L)",
        nbins=30,
        color_discrete_sequence=["#2563EB"],
        title="Distribution of House Prices",
    )

    fig.update_layout(
        bargap=0.05,
        margin=dict(t=50),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.divider()

        # ======================================================
    # PREDICTION HISTORY
    # ======================================================

    st.subheader("📈 Prediction History")

    history = st.session_state.get(
        "prediction_history",
        []
    )

    if history:

        history_df = pd.DataFrame(history)

        history_df["Prediction No"] = range(
            1,
            len(history_df) + 1
        )

        fig = px.line(
            history_df,
            x="Prediction No",
            y="Predicted Price",
            markers=True,
            title="Prediction Trend",
        )

        fig.update_layout(
            margin=dict(t=50),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    else:

        st.info("No predictions available yet.")

    st.divider()

    # ======================================================
    # RECENT PREDICTIONS
    # ======================================================

    st.subheader("🕒 Recent Predictions")

    if history:

        display_df = pd.DataFrame(history)

        if "Predicted Price" in display_df.columns:
            display_df = display_df.drop(
                columns=["Predicted Price"]
            )

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
        )

    else:

        st.info("Prediction history is empty.")

    st.divider()

    # ======================================================
    # DATASET SUMMARY
    # ======================================================

    st.subheader("📋 Dataset Summary")

    left, right = st.columns(2)

    with left:

        st.metric(
            "📉 Minimum Price",
            format_price(df["price(L)"].min())
        )

        st.metric(
            "📈 Maximum Price",
            format_price(df["price(L)"].max())
        )

    with right:

        st.metric(
            "🛏 Average BHK",
            f"{df['bhk'].mean():.1f}"
        )

        st.metric(
            "📐 Average Area",
            f"{df['area_insqft'].mean():,.0f} Sq.ft"
        )

    st.divider()

    # ======================================================
    # QUICK INSIGHTS
    # ======================================================

    st.subheader("💡 Quick Insights")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.success(
            f"🏆 Most Popular Location\n\n"
            f"**{df['location'].mode()[0]}**"
        )

    with c2:
        st.info(
            f"🏠 Most Common Property\n\n"
            f"**{df['property_type'].mode()[0]}**"
        )

    with c3:
        st.warning(
            f"🏗 Most Common Status\n\n"
            f"**{df['building_status'].mode()[0]}**"
        )

    st.divider()

    ui.footer()