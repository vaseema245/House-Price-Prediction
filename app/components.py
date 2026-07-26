"""
==========================================================
Reusable UI Components
==========================================================
"""

import streamlit as st

from config import FOOTER_TEXT


# ==========================================================
# PAGE HEADER
# ==========================================================

def page_header(title, subtitle=""):
    st.title(title)

    if subtitle:
        st.caption(subtitle)

    st.divider()


# ==========================================================
# SECTION HEADER
# ==========================================================

def section_header(title):
    st.subheader(title)


# ==========================================================
# DIVIDER
# ==========================================================

def divider():
    st.divider()


# ==========================================================
# METRIC CARD
# ==========================================================

def metric_card(label, value, delta=None):
    st.metric(
        label=label,
        value=value,
        delta=delta
    )


# ==========================================================
# INFO BOX
# ==========================================================

def info_box(message):
    st.info(message)


# ==========================================================
# SUCCESS BOX
# ==========================================================

def success_box(message):
    st.success(message)


# ==========================================================
# WARNING BOX
# ==========================================================

def warning_box(message):
    st.warning(message)


# ==========================================================
# ERROR BOX
# ==========================================================

def error_box(message):
    st.error(message)


# ==========================================================
# PROPERTY SUMMARY
# ==========================================================

def property_summary(
    location,
    area,
    bhk,
    property_type,
    building_status,
    price,
):
    st.markdown("### 🏡 Property Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.write(f"**Location:** {location}")
        st.write(f"**Area:** {area:,} sq.ft")
        st.write(f"**BHK:** {bhk}")

    with col2:
        st.write(f"**Property Type:** {property_type}")
        st.write(f"**Building Status:** {building_status}")
        st.write(f"**Estimated Price:** {price}")


# ==========================================================
# LOADING MESSAGE
# ==========================================================

def loading(message="Loading..."):
    return st.spinner(message)


# ==========================================================
# FOOTER
# ==========================================================

def footer():
    st.divider()

    st.markdown(
        f"""
        <div style="text-align:center;
                    color:gray;
                    padding-top:10px;">
            {FOOTER_TEXT}
        </div>
        """,
        unsafe_allow_html=True,
    )