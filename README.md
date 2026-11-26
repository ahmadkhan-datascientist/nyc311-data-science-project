# NYC 311 Service Request Analysis and Resolution Time Prediction

## Project status
This is a reproducible project starter for the university assignment. It contains the project structure, data extraction, data-quality analysis, SQLite analysis, a leakage-aware regression workflow, tests, and Part C artifacts.

**Important:** Results are generated only after running the pipeline. No dataset statistics beyond the official source metadata are invented here. The dataset is updated daily, so row counts, missingness, model scores, and charts must be taken from your own run.

## Dataset
- Source: NYC Open Data, *311 Service Requests from 2020 to Present*
- Official page: https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9
- Socrata resource ID: `erm2-nwe9`
- Source metadata checked: 26 November 2026
- Official page reports approximately 23.3 million rows and 44 columns; this is the source's full-dataset metadata, not the size of our local extract.
- This project downloads up to 50,000 records from the public API, with year filters and fields selected for analysis, allocating a similar maximum number of rows to each year.
- Check the dataset's current terms/licence on the official portal before submission and record the exact wording in `docs/schema.md`.

## Prediction task
Estimate request resolution time in hours from information available when a request is created. The target is calculated as `(closed_date - created_date)` in hours. `closed_date` is never used as a model feature. Rows without a valid closure timestamp or with a negative duration are excluded from the supervised-learning dataset and counted in the quality report.

This is an offline historical prediction exercise, not a live operational service-level guarantee. The target is known only after closure, so this model cannot be used to predict already-closed records.

## Setup
Python 3.10+ is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
From the repository root:

```bash
python -m src.run_pipeline
```

The command downloads a year-stratified raw extract (up to 50,000 rows across 2020–2026) if it is not already present, creates cleaned data and reports, saves figures, runs a SQLite query, trains and compares regression models, and saves the selected model pipeline.

To score a CSV of new rows (same source feature columns; no closed date required):

```bash
python predict.py data/new_requests.csv --output outputs/reports/predictions.csv
```

The saved model is produced by the pipeline. For reproducibility, the raw extract is not overwritten. Delete `data/raw/nyc311_raw.csv` only if you intentionally want to download a fresh snapshot.

## Tests
```bash
python -m pytest -q
```

## Repository contents
- `data/raw/`: immutable downloaded source extract
- `data/cleaned/`: cleaned analysis/model data
- `src/`: extraction, cleaning, validation, analysis, SQL, and modelling code
- `tests/`: unit tests
- `outputs/figures/`: saved plots
- `outputs/reports/`: quality metrics, summaries, model comparison and predictions
- `models/`: serialized fitted pipeline
- `sql/`: query used for SQLite analysis
- `docs/`: schema, assumptions, proposal, and Part C notes
- `.github/`: CI workflow and review templates

## AI/tool disclosure
ChatGPT was used as a learning and debugging aid to help plan the project structure and explain implementation concepts. The student must inspect, run, understand, verify, and be able to explain every submitted line. Any additional tools used (including Python, GitHub, and dataset/API access) should be recorded accurately before submission.

## Student details to complete
- Student name: Ahmad Khan
- Roll number: REPLACE_WITH_YOUR_ROLL_NUMBER
- Date: 26 November 2026

## Before submission
1. Replace the roll-number placeholder in every `.py` file.
2. Run the pipeline and tests on your computer.
3. Inspect the actual schema and update `docs/schema.md` with the observed values and the current official licence/terms.
4. Read every generated chart/table and write the findings in your own words.
5. Check the TA's dataset approval and deadline/extension status.
6. Commit your own work in meaningful Git commits. Do not claim that unrun code or ungenerated outputs are completed.
