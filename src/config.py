# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
CLEAN_DIR = ROOT / "data" / "cleaned"
FIGURE_DIR = ROOT / "outputs" / "figures"
REPORT_DIR = ROOT / "outputs" / "reports"
MODEL_DIR = ROOT / "models"

RAW_FILE = RAW_DIR / "nyc311_raw.csv"
CLEAN_FILE = CLEAN_DIR / "nyc311_cleaned.csv"
DB_FILE = REPORT_DIR / "nyc311_analysis.sqlite"
MODEL_FILE = MODEL_DIR / "resolution_time_pipeline.joblib"

# A bounded extract makes the project practical on a student laptop.
# The API order is deterministic for the selected date range.
MAX_ROWS = 50_000
START_DATE = "2024-01-01T00:00:00"
