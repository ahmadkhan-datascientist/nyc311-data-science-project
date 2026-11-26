# Name: Ahmad Khan
# Roll Number: REPLACE_WITH_YOUR_ROLL_NUMBER
# Date: 2026-11-26

import pandas as pd
import pytest
from src.cleaning import clean_requests, validate_schema

def sample_data():
    return pd.DataFrame({
        "unique_key": ["1", "1", "2"],
        "created_date": ["2024-01-01 00:00:00", "2024-01-01 00:00:00", "2024-01-02 00:00:00"],
        "closed_date": ["2024-01-01 02:00:00", "2024-01-01 02:00:00", "2024-01-01 23:00:00"],
        "agency": ["NYPD", "NYPD", "  DEP "],
        "agency_name": ["Police", "Police", "Environment"],
        "complaint_type": ["Noise", "Noise", "Water"],
        "descriptor": ["Loud Music", "Loud Music", "Leak"],
        "borough": ["MANHATTAN", "MANHATTAN", "QUEENS"],
        "incident_zip": ["10001", "10001", "11101"],
        "latitude": ["40.7", "40.7", "40.8"],
        "longitude": ["-73.9", "-73.9", "-73.8"],
        "status": ["Closed", "Closed", "Closed"]
    })

def test_cleaning_removes_duplicate_and_negative_duration():
    cleaned, metrics = clean_requests(sample_data())
    assert len(cleaned) == 1
    assert metrics["duplicate_unique_keys_removed"] == 1
    assert metrics["negative_resolution_durations_removed"] == 1
    assert cleaned.iloc[0]["resolution_hours"] == 2

def test_missing_required_column_fails():
    with pytest.raises(ValueError):
        validate_schema(pd.DataFrame({"unique_key": ["1"]}))
