"""Global configuration. Secrets come from .env, user preferences live in SQLite."""
import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

APP_NAME = "VEDIC ASTRA"
VERSION = "1.3.0"

DB_PATH = Path(os.getenv("ASTRA_DB", BASE_DIR / "data" / "vedic_astra.db"))
EXPORT_DIR = BASE_DIR / "exports"

PROKERALA_CLIENT_ID = os.getenv("PROKERALA_CLIENT_ID", "")
PROKERALA_CLIENT_SECRET = os.getenv("PROKERALA_CLIENT_SECRET", "")
GEOCODER_USER_AGENT = os.getenv("ASTRA_GEOCODER_UA", "vedic-astra-terminal")

# Defaults follow the blueprint's recommended calculation settings.
DEFAULT_SETTINGS = {
    "provider": os.getenv("ASTRA_PROVIDER", "local"),   # local | prokerala
    "ayanamsa": "lahiri",                               # lahiri | raman | krishnamurti
    "house_system": "whole_sign",
    "dasha_system": "vimshottari",
    "node": "mean",                                     # mean | true (local provider)
    "chart_style": "north",                             # north | south
    "language": "en",                                   # en | hi
    "view_mode": "detailed",                               # quick | detailed
}
