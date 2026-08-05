import plotly.express as px
import streamlit as st

import components as ui
from theme.charts import load_charts_theme


def charts_page(df):
    """
    Charts Page.
    """

    # ==========================================================
    # PAGE THEME
    # ==========================================================

    load_charts_theme()

    # ==========================================================
    # PAGE HEADER
    # ==========================================================

    st.title("📊 Charts")
    st.caption(
        "Interactive visualizations of the Hyderabad housing dataset."
    )

    st.divider()

    # ==========================================================
    # PRICE BY LOCATION
    # ==========================================================

    st.subheader("📍 Average Price by Top Locations")

    location_price = (
        df.groupby("location")["price(L)"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    location_price.columns = [
        "Location",
        "Average Price",
    ]

    fig = px.bar(
        location_price,
        x="Average Price",
        y="Location",
        orientation="h",
        text="Average Price",
        color="Average Price",
        title="Top 10 Locations by Average Price",
    )

    fig.update_traces(
        texttemplate="%{text:.1f} L",
        textposition="outside",
    )

    fig.update_layout(
        showlegend=False,
        xaxis_title="Average Price (Lakhs)",
        yaxis_title="",
        yaxis=dict(categoryorder="total ascending"),
        margin=dict(t=50),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.divider()

    # ==========================================================
    # PROPERTY TYPE DISTRIBUTION
    # ==========================================================

    st.subheader("🏠 Property Type Distribution")

    property_count = (
        df["property_type"]
        .value_counts()
        .reset_index()
    )

    property_count.columns = [
        "Property Type",
        "Count",
    ]

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.pie(
            property_count,
            names="Property Type",
            values="Count",
            hole=0.55,
            title="Property Type Distribution",
        )

        fig.update_traces(
            textinfo="percent+label"
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.dataframe(
            property_count,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # BUILDING STATUS DISTRIBUTION
    # ==========================================================

    st.subheader("🏗 Building Status Distribution")

    status_count = (
        df["building_status"]
        .value_counts()
        .reset_index()
    )

    status_count.columns = [
        "Building Status",
        "Count",
    ]

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.bar(
            status_count,
            x="Building Status",
            y="Count",
            text="Count",
            color="Building Status",
            title="Building Status Distribution",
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

    with right:

        st.dataframe(
            status_count,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

        # ==========================================================
    # BHK DISTRIBUTION
    # ==========================================================

    st.subheader("🛏 BHK Distribution")

    bhk_count = (
        df["bhk"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    bhk_count.columns = [
        "BHK",
        "Properties",
    ]

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.bar(
            bhk_count,
            x="BHK",
            y="Properties",
            text="Properties",
            color="BHK",
            title="Properties by BHK",
        )

        fig.update_layout(
            showlegend=False,
            xaxis_title="BHK",
            yaxis_title="Number of Properties",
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
            bhk_count,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # AREA VS PRICE
    # ==========================================================

    st.subheader("📐 Area vs Price")

    fig = px.scatter(
        df,
        x="area_insqft",
        y="price(L)",
        color="property_type",
        hover_data=[
            "location",
            "bhk",
            "building_status",
        ],
        title="Relationship Between Area and Price",
    )

    fig.update_layout(
        xaxis_title="Area (Sq.ft)",
        yaxis_title="Price (Lakhs)",
        margin=dict(t=50),
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
    )

    st.divider()

    # ==========================================================
    # PRICE DISTRIBUTION
    # ==========================================================

    st.subheader("💰 Price Distribution")

    left, right = st.columns([1.3, 1])

    with left:

        fig = px.histogram(
            df,
            x="price(L)",
            nbins=30,
            title="House Price Distribution",
            color_discrete_sequence=["#2563EB"],
        )

        fig.update_layout(
            xaxis_title="Price (Lakhs)",
            yaxis_title="Number of Properties",
            bargap=0.05,
            margin=dict(t=50),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.metric(
            "📉 Minimum Price",
            f"{df['price(L)'].min():.1f} L"
        )

        st.metric(
            "💰 Average Price",
            f"{df['price(L)'].mean():.1f} L"
        )

        st.metric(
            "📈 Maximum Price",
            f"{df['price(L)'].max():.1f} L"
        )

    st.divider()

        # ==========================================================
    # PRICE BY PROPERTY TYPE
    # ==========================================================

    st.subheader("📦 Price by Property Type")

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.box(
            df,
            x="property_type",
            y="price(L)",
            color="property_type",
            title="Price Distribution by Property Type",
        )

        fig.update_layout(
            xaxis_title="Property Type",
            yaxis_title="Price (Lakhs)",
            showlegend=False,
            margin=dict(t=50),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        property_price = (
            df.groupby("property_type")["price(L)"]
            .mean()
            .reset_index()
        )

        property_price.columns = [
            "Property Type",
            "Average Price",
        ]

        st.dataframe(
            property_price,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # AVERAGE AREA BY BHK
    # ==========================================================

    st.subheader("📈 Average Area by BHK")

    avg_area = (
        df.groupby("bhk")["area_insqft"]
        .mean()
        .reset_index()
    )

    avg_area.columns = [
        "BHK",
        "Average Area",
    ]

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.line(
            avg_area,
            x="BHK",
            y="Average Area",
            markers=True,
            title="Average Area by BHK",
        )

        fig.update_layout(
            xaxis_title="BHK",
            yaxis_title="Average Area (Sq.ft)",
            margin=dict(t=50),
        )

        st.plotly_chart(
            fig,
            use_container_width=True,
        )

    with right:

        st.dataframe(
            avg_area,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # TOP LOCATIONS BY PROPERTY COUNT
    # ==========================================================

    st.subheader("📍 Top Locations by Property Count")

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

    left, right = st.columns([1.2, 1])

    with left:

        fig = px.bar(
            top_locations,
            x="Location",
            y="Properties",
            text="Properties",
            color="Properties",
            title="Top 10 Locations",
        )

        fig.update_layout(
            xaxis_title="Location",
            yaxis_title="Number of Properties",
            xaxis_tickangle=-45,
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

    with right:

        st.dataframe(
            top_locations,
            use_container_width=True,
            hide_index=True,
        )

    st.divider()

    # ==========================================================
    # QUICK INSIGHTS
    # ==========================================================

    st.subheader("💡 Quick Insights")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.success(
            f"🏆 Highest Average Price\n\n"
            f"**{location_price.iloc[0]['Location']}**"
        )

    with c2:
        st.info(
            f"🏠 Most Common Property\n\n"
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