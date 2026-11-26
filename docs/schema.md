# Raw data schema

Source: NYC Open Data, 311 Service Requests from 2020 to Present  
Resource ID: `erm2-nwe9`  
Official URL: https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9

The API extract requests these fields. Types below are expected interpretations, not a substitute for inspecting the downloaded file. Complete the observed type, unit, missing count, and allowed values after running the extractor.

| API field | Intended meaning | Expected type | Unit / notes |
|---|---|---|---|
| unique_key | Request identifier | string | Unique key |
| created_date | Request creation timestamp | datetime | Source timestamp |
| closed_date | Request closure timestamp | datetime | Used only to derive target |
| agency | Responding agency acronym | category/string | Values from source |
| agency_name | Responding agency name | category/string | Values from source |
| complaint_type | Problem category (API field name) | category/string | Portal display label may say Problem |
| descriptor | Problem detail | category/string | Portal display label may say Problem Detail |
| borough | Borough | category/string | Source values |
| incident_zip | Incident ZIP code | string | Preserve leading zeros |
| latitude | Latitude | float | Degrees |
| longitude | Longitude | float | Degrees |
| status | Request status | category/string | Source values |

## Required inspection to complete
After downloading, record `df.shape`, `df.dtypes`, `df.isna().sum()`, duplicate `unique_key` count, and `nunique()` for categorical columns. Record actual observed values and the portal's current licence/terms here. Do not invent these values.
