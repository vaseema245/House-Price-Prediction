import streamlit as st


def load_analytics_theme():
    """
    Analytics page styles.
    """

    st.markdown(
        """
        <style>

        /* ===========================
           Analytics Cards
        =========================== */

        .analytics-card{

            background:white;

            border-radius:16px;

            border:1px solid #E5E7EB;

            padding:20px;

            margin-bottom:20px;
        }

        /* ===========================
           Statistics Section
        =========================== */

        .stats-card{

            background:#F8FAFC;

            border-radius:14px;

            border:1px solid #E2E8F0;

            padding:20px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )