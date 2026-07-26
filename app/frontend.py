"""
==========================================================
Frontend
==========================================================
"""

import streamlit as st

from config import APP_NAME, APP_VERSION

from home import home_page
from prediction import prediction_page
from dashboard import dashboard_page
from analytics import analytics_page
from charts import charts_page


# ==========================================================
# APPLICATION
# ==========================================================

def show_app(df, model):
    """
    Main application frontend.
    """

    # ======================================================
    # SIDEBAR HEADER
    # ======================================================

    with st.sidebar:

        st.title("🏠 House Price Prediction")

        st.caption("Data Science Project")

        st.divider()

        page = st.radio(
            "Navigation",
            (
                "🏡 Home",
                "🏠 Prediction",
                "📊 Dashboard",
                "📈 Analytics",
                "📉 Charts",
            ),
        )

        
    # ======================================================
    # SIDEBAR FOOTER
    # ======================================================

    st.sidebar.markdown(
        f"""
        <div class="sidebar-footer">
            Version {APP_VERSION}
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ======================================================
    # PAGE ROUTING
    # ======================================================

    if page == "🏡 Home":

        home_page(df)

    elif page == "🏠 Prediction":

        prediction_page(df, model)

    elif page == "📊 Dashboard":

        dashboard_page(df)

    elif page == "📈 Analytics":

        analytics_page(df)

    elif page == "📉 Charts":

        charts_page(df)