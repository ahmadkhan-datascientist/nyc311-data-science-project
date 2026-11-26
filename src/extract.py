# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26
"""Download a bounded, year-stratified extract from the official NYC Open Data API."""
from pathlib import Path
import requests
from .config import RAW_FILE, MAX_ROWS

RESOURCE_URL = "https://data.cityofnewyork.us/resource/erm2-nwe9.csv"
FIELDS = [
    "unique_key", "created_date", "closed_date", "agency", "agency_name",
    "complaint_type", "descriptor", "borough", "incident_zip",
    "latitude", "longitude", "status"
]

def download_raw(path: Path = RAW_FILE, limit: int = MAX_ROWS) -> Path:
    """Download a bounded sample across calendar years; preserve the saved raw extract."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        return path

    # Allocate a similar maximum number of rows to each year to retain time coverage.
    years = range(2020, 2027)
    per_year = max(1, int(limit) // len(years))
    chunks = []
    for year in years:
        params = {
            "$select": ",".join(FIELDS),
            "$where": (
                f"created_date >= '{year}-01-01T00:00:00' "
                f"AND created_date < '{year + 1}-01-01T00:00:00' "
                "AND closed_date IS NOT NULL"
            ),
            "$order": "created_date ASC, unique_key ASC",
            "$limit": per_year,
        }
        response = requests.get(RESOURCE_URL, params=params, timeout=180)
        response.raise_for_status()
        if response.text.strip():
            chunks.append(response.text)

    if not chunks:
        raise ValueError("The NYC Open Data API returned no rows for the selected years.")

    # Keep the first CSV header and append the data rows from later yearly extracts.
    lines = [chunks[0].rstrip()]
    for chunk in chunks[1:]:
        chunk_lines = chunk.splitlines()
        if len(chunk_lines) > 1:
            lines.extend(chunk_lines[1:])
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path
