"""
==========================================================
Hyderabad House Price Prediction
Main Application
==========================================================
"""

import streamlit as st

from config import (
    PAGE_TITLE,
    PAGE_ICON,
    LAYOUT,
    SIDEBAR_STATE,
)

from utils import (
    load_dataset,
    load_model,
)

from frontend import show_app


# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="Hyderabad House Price Prediction",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==========================================================
# LOAD DATA
# ==========================================================
try:
    dataset = load_dataset()

except Exception as e:
    st.error(e)
    st.stop()

try:
    model = load_model()

except Exception as e:
    st.error(e)
    st.stop()

# ==========================================================
# SESSION STATE
# ==========================================================

if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

# ==========================================================
# START APPLICATION
# ==========================================================

show_app(dataset, model)