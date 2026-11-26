# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""Cleaning and validation functions for the NYC 311 extract."""
import numpy as np
import pandas as pd

REQUIRED_COLUMNS = [
    "unique_key", "created_date", "closed_date", "agency", "agency_name",
    "complaint_type", "descriptor", "borough", "incident_zip",
    "latitude", "longitude", "status"
]

def validate_schema(df: pd.DataFrame) -> None:
    """Raise ValueError when required source columns are absent."""
    missing = sorted(set(REQUIRED_COLUMNS) - set(df.columns))
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

def clean_requests(raw: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Return a cleaned copy and measured data-quality metrics."""
    validate_schema(raw)
    df = raw.copy()
    before_rows = len(df)
    missing_before = int(df.isna().sum().sum())

    for col in ["created_date", "closed_date"]:
        df[col] = pd.to_datetime(df[col], errors="coerce", utc=True)

    for col in ["agency", "agency_name", "complaint_type", "descriptor",
                "borough", "status", "incident_zip"]:
        df[col] = df[col].astype("string").str.strip()
        df[col] = df[col].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    for col in ["latitude", "longitude"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    duplicate_rows = int(df.duplicated(subset=["unique_key"]).sum())
    df = df.drop_duplicates(subset=["unique_key"], keep="first")

    invalid_created = int(df["created_date"].isna().sum())
    df = df.dropna(subset=["unique_key", "created_date"])

    duration_hours = (
        (df["closed_date"] - df["created_date"]).dt.total_seconds() / 3600
    )
    negative_duration = int((duration_hours < 0).sum())
    df["resolution_hours"] = duration_hours
    # A missing or negative target cannot be used for supervised regression.
    missing_target = int(df["resolution_hours"].isna().sum())
    df = df.loc[df["resolution_hours"].notna() & (df["resolution_hours"] >= 0)].copy()

    # Keep numeric coordinates only when they fall within valid geographic ranges.
    invalid_lat = df["latitude"].notna() & ~df["latitude"].between(-90, 90)
    invalid_lon = df["longitude"].notna() & ~df["longitude"].between(-180, 180)
    invalid_coordinates = int((invalid_lat | invalid_lon).sum())
    df.loc[invalid_lat, "latitude"] = np.nan
    df.loc[invalid_lon, "longitude"] = np.nan

    metrics = {
        "rows_before": int(before_rows),
        "rows_after": int(len(df)),
        "duplicate_unique_keys_removed": duplicate_rows,
        "invalid_created_dates_removed": invalid_created,
        "negative_resolution_durations_removed": negative_duration,
        "missing_resolution_targets_removed": missing_target,
        "invalid_coordinate_rows_flagged": invalid_coordinates,
        "missing_cells_before": missing_before,
        "missing_cells_after": int(df.isna().sum().sum()),
        "retained_row_rate": float(len(df) / before_rows) if before_rows else 0.0,
    }
    return df, metrics
