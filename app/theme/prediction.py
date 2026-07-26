import streamlit as st


def load_prediction_theme():
    """
    Prediction page styles.
    """

    st.markdown(
        """
        <style>

        /* ===========================
           Prediction Form
        =========================== */

        .prediction-card{

            background:white;

            padding:25px;

            border-radius:16px;

            border:1px solid #E5E7EB;

            box-shadow:0 2px 8px rgba(0,0,0,0.05);

            margin-bottom:20px;
        }

        /* ===========================
           Result Card
        =========================== */

        .result-card{

            background:linear-gradient(135deg,#2563EB,#1D4ED8);

            color:white;

            padding:30px;

            border-radius:18px;

            text-align:center;

            margin-top:20px;

            margin-bottom:20px;
        }

        .result-price{

            font-size:38px;

            font-weight:700;

            margin:15px 0;
        }

        /* ===========================
           Summary Card
        =========================== */

        .summary-card{

            background:#F8FAFC;

            border:1px solid #E2E8F0;

            border-radius:14px;

            padding:20px;

            margin-top:15px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )