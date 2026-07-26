"""
==========================================================
Application Configuration
==========================================================
"""

from pathlib import Path

# ==========================================================
# PROJECT PATHS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "Hyderbad_House_price.csv"

MODEL_PATH = BASE_DIR / "models" / "best_model.pkl"

# ==========================================================
# APPLICATION
# ==========================================================

APP_NAME = "Hyderabad House Price Prediction"

APP_VERSION = "2.0"

PAGE_TITLE = APP_NAME

PAGE_ICON = "🏠"

LAYOUT = "wide"

SIDEBAR_STATE = "expanded"

# ==========================================================
# THEME
# ==========================================================

PRIMARY_COLOR = "#2563EB"

SECONDARY_COLOR = "#1E40AF"

BACKGROUND_COLOR = "#F5F7FA"

CARD_COLOR = "#FFFFFF"

TEXT_COLOR = "#1F2937"

SUBTEXT_COLOR = "#6B7280"

BORDER_COLOR = "#E5E7EB"

# ==========================================================
# PREDICTION DEFAULTS
# ==========================================================

DEFAULT_AREA = 1000

MIN_AREA = 100

MAX_AREA = 10000

AREA_STEP = 50

DEFAULT_BHK = 3

MIN_BHK = 1

MAX_BHK = 10

# ==========================================================
# DASHBOARD
# ==========================================================

TOP_LOCATIONS = 10

# ==========================================================
# FOOTER
# ==========================================================

FOOTER_TEXT = (
    "© 2026 Hyderabad House Price Prediction | "
    "Built with Streamlit & Machine Learning"
)