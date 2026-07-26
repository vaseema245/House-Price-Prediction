import streamlit as st


def load_dashboard_theme():
    """
    Dashboard page styles.
    """

    st.markdown(
        """
        <style>

        /* ===========================
           KPI Cards
        =========================== */

        .dashboard-card{

            background:white;

            border:1px solid #E5E7EB;

            border-radius:16px;

            padding:22px;

            margin-bottom:20px;

            box-shadow:0 2px 8px rgba(0,0,0,0.05);
        }

        /* ===========================
           Chart Container
        =========================== */

        .chart-card{

            background:white;

            border-radius:16px;

            border:1px solid #E5E7EB;

            padding:20px;

            margin-top:15px;

            margin-bottom:20px;
        }

        /* ===========================
           Dashboard Title
        =========================== */

        .dashboard-title{

            font-size:30px;

            font-weight:700;

            color:#111827;

            margin-bottom:15px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )