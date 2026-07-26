import streamlit as st


def load_common_theme():
    """
    Load global application styles.
    """

    st.markdown(
        """
        <style>

        /* =========================
           Main App
        ========================= */

        .stApp{
            background:#F8FAFC;
            color:#1F2937;
        }

        /* =========================
           Typography
        ========================= */

        h1,h2,h3,h4,h5,h6{
            color:#111827;
            font-weight:700;
        }

        p,label,span{
            font-size:15px;
        }

        /* =========================
           Buttons
        ========================= */

        .stButton>button{

            width:100%;

            border-radius:10px;

            border:none;

            padding:12px;

            font-weight:600;

            transition:0.3s;
        }

        .stButton>button:hover{

            transform:translateY(-2px);
        }

        /* =========================
           Inputs
        ========================= */

        .stSelectbox,
        .stNumberInput,
        .stTextInput{

            margin-bottom:10px;
        }

        /* =========================
           Metric Cards
        ========================= */

        div[data-testid="metric-container"]{

            border-radius:14px;

            border:1px solid #E5E7EB;

            padding:18px;

            background:white;

            box-shadow:0 2px 8px rgba(0,0,0,0.05);
        }

        /* =========================
           Tables
        ========================= */

        .stDataFrame{

            border-radius:12px;
        }

        /* =========================
           Expander
        ========================= */

        .streamlit-expanderHeader{

            font-weight:600;
        }

        /* =========================
           Scrollbar
        ========================= */

        ::-webkit-scrollbar{

            width:8px;
        }

        ::-webkit-scrollbar-thumb{

            background:#CBD5E1;

            border-radius:20px;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )