# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""Run the complete data extraction, quality, analysis, and ML workflow."""
import pandas as pd
from .config import RAW_FILE, CLEAN_FILE, CLEAN_DIR
from .extract import download_raw
from .cleaning import clean_requests
from .analysis import run_analysis
from .modeling import train_models

def main():
    raw_path = download_raw()
    raw = pd.read_csv(raw_path, low_memory=False)
    cleaned, metrics = clean_requests(raw)
    CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(CLEAN_FILE, index=False)
    run_analysis(cleaned, metrics)
    train_models(cleaned)
    print(f"Pipeline completed. Cleaned data: {CLEAN_FILE}")

if __name__ == "__main__":
    main()
