import streamlit as st

import components as ui
from config import (
    DEFAULT_AREA,
    MIN_AREA,
    MAX_AREA,
    AREA_STEP,
    DEFAULT_BHK,
    MIN_BHK,
    MAX_BHK,
)
from theme.prediction import load_prediction_theme
from utils import (
    predict_house_price,
    format_price,
)

def prediction_page(df, model):
    """
    House Price Prediction Page.
    """

    # ==========================================================
    # PAGE THEME
    # ==========================================================

    load_prediction_theme()

    # ==========================================================
    # SESSION STATE
    # ==========================================================

    if "prediction_history" not in st.session_state:
        st.session_state.prediction_history = []

    # ==========================================================
    # PAGE HEADER
    # ==========================================================

    ui.page_header(
    "🏠 House Price Prediction",
    "Enter the property details below to estimate the market price.",
    )

    ui.divider()

    # ==========================================================
    # HOUSE DETAILS
    # ==========================================================

    ui.section_header("🏡 House Details")
    with st.container(border=True):

        locations = sorted(df["location"].unique())
        property_types = sorted(df["property_type"].unique())
        building_statuses = sorted(df["building_status"].unique())

        col1, col2 = st.columns(2)

        with col1:
            location = st.selectbox("📍 Location", locations)

            area = st.number_input(
                "📐 Area (Sq.ft)",
                min_value=MIN_AREA,
                max_value=MAX_AREA,
                value=DEFAULT_AREA,
                step=AREA_STEP,
            )

        with col2:
            property_type = st.selectbox(
                "🏡 Property Type",
                property_types,
            )

            building_status = st.selectbox(
                "🏗 Building Status",
                building_statuses,
            )

    # ==========================================================
    # BHK
    # ==========================================================

    if property_type == "Residential Plot":

        bhk = 0
        ui.info_box("Residential Plot does not require BHK.")

    else:

        bhk = st.number_input(
            "🛏 BHK",
            min_value=MIN_BHK,
            max_value=MAX_BHK,
            value=DEFAULT_BHK,
        )

    ui.divider()

    # ==========================================================
    # BUTTONS
    # ==========================================================

    left, center, right = st.columns([1,2,1])

    with center:

        col1, col2 = st.columns(2)

    with col1:
        predict = st.button(
            "🔍 Predict Price",
            use_container_width=True,
        )

    with col2:
        reset = st.button(
            "🔄 Reset",
            use_container_width=True,
        )
        
    if reset:
        st.rerun()

    if not predict:
        return

    # ==========================================================
    # PREDICTION
    # ==========================================================

    with ui.loading("Predicting House Price..."):

        price = predict_house_price(
            model=model,
            location=location,
            area=area,
            building_status=building_status,
            bhk=bhk,
            property_type=property_type,
        )

    display_price = format_price(price)

    avg_price = df["price(L)"].mean()

    if price < avg_price:
        rating = "⭐⭐⭐⭐⭐"
        status = "🟢 Good Investment"

    elif price <= avg_price * 1.20:
        rating = "⭐⭐⭐⭐"
        status = "🟡 Fair Market Price"

    else:
        rating = "⭐⭐⭐"
        status = "🔴 Premium Property"

    # ==========================================================
    # SAVE PREDICTION HISTORY
    # ==========================================================

    new_prediction = {
        "Location": location,
        "Property Type": property_type,
        "Building Status": building_status,
        "Area (Sq.ft)": area,
        "BHK": bhk,
        "Predicted Price": price,
        "Display Price": display_price,
        "Investment Rating": rating,
        "Status": status,
    }

    history = st.session_state.prediction_history

    # Prevent consecutive duplicate entries
    if not history or history[-1] != new_prediction:
        history.append(new_prediction)

    # ==========================================================
    # RESULT
    # ==========================================================

    ui.divider()

    ui.section_header("💰 Prediction Result")

    with st.container(border=True):

        col1, col2 = st.columns(2)

        with col1:
            ui.metric_card(
                "Estimated House Price",
                display_price,
                "💰",
            )

        with col2:
            ui.metric_card(
                "Investment Rating",
                rating,
                "⭐",
            )

        ui.success_box(status)

    # ==========================================================
    # PROPERTY SUMMARY
    # ==========================================================

    with st.expander("📋 Property Summary", expanded=True):

        ui.property_summary(
            location=location,
            area=area,
            bhk=bhk,
            property_type=property_type,
            building_status=building_status,
            price=display_price,
        )

    # ==========================================================
    # MARKET INSIGHTS
    # ==========================================================

    ui.section_header("📊 Market Insights")

    with st.container(border=True):

        ui.info_box(
            f"""
    Average Property Price: {format_price(avg_price)}

    Your Predicted Price: {display_price}

    The estimated price is compared with the average property price in the dataset.
    """
        )
    

    ui.footer()