import streamlit as st


def load_charts_theme():
    """
    Charts page styles.
    """

    st.markdown(
        """
        <style>

        /* ===========================
           Chart Container
        =========================== */

        .chart-container{

            background:white;

            border-radius:16px;

            border:1px solid #E5E7EB;

            padding:20px;

            margin-bottom:20px;

            box-shadow:0 2px 8px rgba(0,0,0,0.05);
        }

        </style>
        """,
        unsafe_allow_html=True,
    )