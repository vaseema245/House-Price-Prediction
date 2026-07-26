from pathlib import Path
import streamlit as st


def home_page(df):

    # ---------------- HERO ---------------- #

    left, right = st.columns([1.2, 1], gap="large")

    with left:
        st.caption("🏡 DATA SCIENCE PROJECT")

        st.title("Hyderabad House Price Prediction")

        st.subheader("Using Data Science")

        st.write(
            """
Predict residential property prices in Hyderabad using
Data Science techniques, statistical analysis and
interactive visualizations.
"""
        )

        st.info("👈 Use the navigation menu on the left to explore the Prediction, Dashboard, Analytics, and Charts pages.")

    with right:

        img = Path(__file__).parent / "assets" / "hero_house.jpg"

        if img.exists():
            st.image(img, use_container_width=True)

    st.divider()

    # ---------------- FEATURES ---------------- #

    st.subheader("✨ Key Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            """
🏠 **Price Prediction**

Predict house prices accurately.
"""
        )

    with col2:
        st.info(
            """
📊 **Dashboard**

View property statistics.
"""
        )

    with col3:
        st.info(
            """
📈 **Analytics**

Interactive charts and insights.
"""
        )

    col4, col5, col6 = st.columns(3)

    with col4:
        st.info(
            """
📍 **Locations**

Analyze Hyderabad locations.
"""
        )

    with col5:
        st.info(
            """
🏗 **Property Types**

Apartment, Villa & Plot.
"""
        )

    with col6:
        st.info(
            """
⚡ **Fast Prediction**

Instant price estimation.
"""
        )

    st.divider()

    # ---------------- BUILT WITH ---------------- #

    st.subheader("🛠 Built With")

    c1, c2, c3, c4, c5, c6 = st.columns(6)

    c1.success("Python")
    c2.success("Pandas")
    c3.success("NumPy")
    c4.success("Scikit-Learn")
    c5.success("Plotly")
    c6.success("Streamlit")

    st.divider()

    # ---------------- PROJECT OVERVIEW ---------------- #

    st.subheader("📊 Project Overview")

    a, b, c, d = st.columns(4)

    a.metric("Locations", df["location"].nunique())
    b.metric("Properties", len(df))
    c.metric("Max BHK", int(df["bhk"].max()))
    d.metric("Average Price", f"{df['price(L)'].mean():.1f} L")

    st.divider()

    st.caption("© 2026 Hyderabad House Price Prediction | Data Science Project")