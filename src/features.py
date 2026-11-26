# Name: Ahmad Khan
# Roll Number: TRN-2026-003585
# Date: 2026-11-26

"""Feature construction for prediction using information available at request creation."""
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin

class RequestFeatureBuilder(BaseEstimator, TransformerMixin):
    """Create calendar features and select fields known at request creation."""
    def fit(self, X, y=None):
        return self

    def transform(self, X):
        frame = X.copy()
        created = pd.to_datetime(frame["created_date"], errors="coerce", utc=True)
        frame["created_year"] = created.dt.year
        frame["created_month"] = created.dt.month
        frame["created_dayofweek"] = created.dt.dayofweek
        frame["created_hour"] = created.dt.hour
        selected = [
            "agency", "complaint_type", "descriptor", "borough", "incident_zip",
            "latitude", "longitude", "created_year", "created_month",
            "created_dayofweek", "created_hour"
        ]
        result = frame[selected].copy()
        for col in ["agency", "complaint_type", "descriptor", "borough", "incident_zip"]:
            result[col] = result[col].astype(object).where(result[col].notna(), float("nan"))
        return result
