# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""Generate summaries and figures from cleaned NYC 311 records."""
import json
import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from .config import FIGURE_DIR, REPORT_DIR, DB_FILE
from .cleaning import REQUIRED_COLUMNS

def run_analysis(df: pd.DataFrame, metrics: dict) -> None:
    """Write summaries, figures, SQLite output, and quality metrics."""
    FIGURE_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    summary = df.groupby("borough", dropna=False).agg(
        request_count=("unique_key", "count"),
        median_resolution_hours=("resolution_hours", "median")
    ).reset_index()
    summary.to_csv(REPORT_DIR / "borough_summary.csv", index=False)

    df["created_month"] = df["created_date"].dt.to_period("M").astype(str)
    monthly = df.groupby("created_month").size().rename("request_count").reset_index()
    monthly.to_csv(REPORT_DIR / "monthly_requests.csv", index=False)

    plt.figure(figsize=(11, 6))
    top = df["complaint_type"].fillna("Unknown").value_counts().head(12).sort_values()
    top.plot(kind="barh")
    plt.title("Top 12 NYC 311 Problem Categories")
    plt.xlabel("Number of service requests (records)")
    plt.ylabel("Problem category")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "top_problem_categories.png", dpi=150)
    plt.close()

    plt.figure(figsize=(11, 6))
    monthly.plot(x="created_month", y="request_count", kind="line", legend=False)
    plt.title("Monthly NYC 311 Service Requests")
    plt.xlabel("Request creation month")
    plt.ylabel("Number of service requests (records)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "monthly_requests.png", dpi=150)
    plt.close()

    plot_data = df.loc[df["resolution_hours"].between(0, df["resolution_hours"].quantile(0.95))]
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=plot_data, x="resolution_hours")
    plt.title("Resolution Time Distribution (up to 95th percentile)")
    plt.xlabel("Resolution time (hours)")
    plt.ylabel("Service requests")
    plt.tight_layout()
    plt.savefig(FIGURE_DIR / "resolution_time_boxplot.png", dpi=150)
    plt.close()

    # SQLite: answer which borough has the largest number of recorded requests.
    with sqlite3.connect(DB_FILE) as conn:
        df.to_sql("service_requests", conn, if_exists="replace", index=False)
        sql = """
        SELECT COALESCE(borough, 'Unknown') AS borough,
               COUNT(*) AS request_count,
               ROUND(AVG(resolution_hours), 2) AS mean_resolution_hours
        FROM service_requests
        GROUP BY COALESCE(borough, 'Unknown')
        ORDER BY request_count DESC;
        """
        result = pd.read_sql_query(sql, conn)
    result.to_csv(REPORT_DIR / "sqlite_borough_results.csv", index=False)
    (REPORT_DIR / "sqlite_query.sql").write_text(sql.strip() + "\n", encoding="utf-8")

    metrics["missing_percentage_before"] = (
        metrics["missing_cells_before"] / (metrics["rows_before"] * len(REQUIRED_COLUMNS)) * 100
        if metrics["rows_before"] else 0.0
    )
    metrics["missing_percentage_after"] = (
        metrics["missing_cells_after"] / (metrics["rows_after"] * (len(df.columns))) * 100
        if metrics["rows_after"] else 0.0
    )
    (REPORT_DIR / "data_quality_metrics.json").write_text(
        json.dumps(metrics, indent=2), encoding="utf-8"
    )
