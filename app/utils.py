"""
==========================================================
Utility Functions
==========================================================
"""

import joblib
import numpy as np
import pandas as pd

from config import DATA_PATH, MODEL_PATH


# ==========================================================
# DATASET
# ==========================================================

# ==========================================================
# PROPERTY TYPE EXTRACTION
# ==========================================================

def extract_property_type(title):
    """
    Extract property type from title.
    """

    title = str(title).lower()

    if "residential plot" in title:
        return "Residential Plot"
    elif "independent house" in title:
        return "Independent House"
    elif "independent floor" in title:
        return "Independent Floor"
    elif "studio apartment" in title:
        return "Studio Apartment"
    elif "apartment" in title:
        return "Apartment"
    elif "villa" in title:
        return "Villa"
    else:
        return "Other"

# ==========================================================
# DATASET
# ==========================================================

def load_dataset():
    """
    Load dataset and perform the same feature engineering
    used during model training.
    """

    try:

        df = pd.read_csv(DATA_PATH)

        # Remove unwanted column
        if "Unnamed: 0" in df.columns:
            df.drop(columns=["Unnamed: 0"], inplace=True)

        # Clean column names
        df.columns = df.columns.str.strip()

        # -----------------------------
        # BHK Feature
        # -----------------------------
        df["bhk"] = (
            df["title"]
            .astype(str)
            .str.extract(r"(\d+)")
        )

        df["bhk"] = df["bhk"].fillna(0).astype(int)

        # -----------------------------
        # Property Type Feature
        # -----------------------------
        df["property_type"] = df["title"].apply(extract_property_type)

        # -----------------------------
        # Drop columns not used
        # -----------------------------
        if "title" in df.columns:
            df.drop(columns=["title"], inplace=True)

        if "rate_persqft" in df.columns:
            df.drop(columns=["rate_persqft"], inplace=True)

        # ==========================================================
        # LOCATION CLEANING
        # ==========================================================

        # Remove extra spaces
        df["location"] = (
            df["location"]
            .astype(str)
            .str.strip()
        )

        # Standardize location names
        df["location"] = df["location"].replace({
            "financial District": "Financial District",
            "raidurgam": "Raidurgam",
            "muthangi": "Muthangi",
            "gachibowli": "Gachibowli",
            "kondapur": "Kondapur",
            "miyapur": "Miyapur",
            "kompally": "Kompally",
            "uppal": "Uppal",
            "lb nagar": "LB Nagar",
        })

        # Remove locations outside Hyderabad
        exclude_locations = [
            "Alair",
            "Amangal",
            "Aroor",
            "BB Nagar",
            "Hyderabad Warangal Hwy",
            "Hyderabad Warangal Bhopalpatnam Highway",
            "Warangal Highway Aler",
            "Warangal highway",
            "Whitefield",
            "Wangapalli",
            "Yacharam",
            "Yacharam Mandal",
            "Yadagirigutta",
            "Zaheerabad",
        ]

        df = df[~df["location"].isin(exclude_locations)]

        return df

    except Exception as e:
        raise Exception(f"Unable to load dataset:\n{e}")


# ==========================================================
# MODEL
# ==========================================================

def load_model():
    """
    Load trained ML model.
    """

    try:
        model = joblib.load(MODEL_PATH)
        return model

    except Exception as e:
        raise Exception(f"Unable to load model:\n{e}")


# ==========================================================
# HOUSE PRICE PREDICTION
# ==========================================================

def predict_house_price(
    model,
    location,
    area,
    building_status,
    bhk,
    property_type,
):
    """
    Predict house price.
    """

    input_df = pd.DataFrame(
        {
            "location": [location],
            "area_insqft": [area],
            "building_status": [building_status],
            "bhk": [bhk],
            "property_type": [property_type],
        }
    )

    prediction = model.predict(input_df)

    # Reverse log1p transformation
    prediction = np.expm1(prediction[0])

    return float(prediction)


# ==========================================================
# PRICE FORMATTER
# ==========================================================

def format_price(price):
    """
    Display price in Lakhs or Crores.
    """

    if price >= 100:
        return f"₹ {price / 100:.2f} Crore"

    return f"₹ {price:.2f} Lakhs"


# ==========================================================
# DATA HELPERS
# ==========================================================

def get_unique_locations(df):
    """
    Return sorted locations.
    """
    return sorted(df["location"].dropna().unique())


def get_property_types(df):
    """
    Return property types.
    """
    return sorted(df["property_type"].dropna().unique())


def get_building_status(df):
    """
    Return building status values.
    """
    return sorted(df["building_status"].dropna().unique())