# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""Score a CSV of new NYC 311 requests with the saved regression pipeline."""
import argparse
from pathlib import Path
import pandas as pd
import joblib
from src.config import MODEL_FILE

REQUIRED = [
    "unique_key", "created_date", "agency", "agency_name", "complaint_type",
    "descriptor", "borough", "incident_zip", "latitude", "longitude", "status"
]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_csv", help="CSV containing unseen request rows")
    parser.add_argument("--output", default="outputs/reports/predictions.csv")
    args = parser.parse_args()

    frame = pd.read_csv(args.input_csv, low_memory=False)
    missing = sorted(set(REQUIRED) - set(frame.columns))
    if missing:
        raise ValueError(f"Input CSV is missing required columns: {missing}")
    model = joblib.load(MODEL_FILE)
    result = frame.copy()
    result["predicted_resolution_hours"] = model.predict(frame)
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(output, index=False)
    print(f"Saved predictions to {output}")

if __name__ == "__main__":
    main()
