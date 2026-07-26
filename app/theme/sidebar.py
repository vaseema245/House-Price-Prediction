import streamlit as st


def load_sidebar_theme():
    """
    Load sidebar styles.
    """

    st.markdown(
        """
        <style>

        /* ==========================================
           SIDEBAR
        ========================================== */

        section[data-testid="stSidebar"]{

            background:#FFFFFF;

            border-right:1px solid #E5E7EB;
        }

        section[data-testid="stSidebar"] .block-container{

            padding-top:1rem;
        }

        /* ==========================================
           SIDEBAR TITLE
        ========================================== */

        .sidebar-title{

            text-align:center;

            font-size:26px;

            font-weight:700;

            color:#2563EB;

            margin-bottom:5px;
        }

        .sidebar-subtitle{

            text-align:center;

            color:#6B7280;

            font-size:14px;

            margin-bottom:25px;
        }

        /* ==========================================
           RADIO BUTTONS
        ========================================== */

        div[role="radiogroup"]{

            gap:8px;
        }

        div[role="radiogroup"] label{

            border-radius:10px;

            padding:8px;

            transition:0.25s;
        }

        div[role="radiogroup"] label:hover{

            background:#EFF6FF;
        }

        /* ==========================================
           FOOTER
        ========================================== */

        .sidebar-footer{

            text-align:center;

            margin-top:30px;

            font-size:13px;

            color:#9CA3AF;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )