# Assumptions, limitations, intended use and risks

## Cleaning assumptions
- A request identifier should identify one record; duplicate `unique_key` rows are reduced to the first occurrence and counted.
- Unparseable creation timestamps are not usable and are removed.
- A negative resolution duration is invalid and removed.
- Missing closure timestamps cannot produce a supervised target and are excluded from the regression dataset.
- Missing predictor values are retained where possible and imputed inside the training pipeline.
- Coordinates outside latitude [-90, 90] or longitude [-180, 180] are treated as invalid and set to missing.
- Resolution-time outliers are measured and visualized; they are not silently deleted or capped.

## Modelling assumptions
- A chronological 80/20 split is used to approximate predicting later requests from earlier records.
- `closed_date` is excluded from predictors because it directly determines the target.
- Only features available at request creation should be used. Confirm that agency and status values in the source are genuinely available at prediction time; remove any field that is assigned only after processing begins.
- Cross-validation is performed on the training portion only.

## Limitations and risks
- The extract is a bounded sample, not the full 311 dataset.
- The source is updated and may revise historical values; a later download may differ.
- The sample includes only requests with a recorded closure, creating selection bias relative to all submitted requests.
- Resolution time can depend on factors absent from the data, including workload, staffing, weather, complexity, and operational policy.
- A historical model may perform differently across agencies, boroughs, request types, and time periods.
- Predictions should not be treated as official service commitments or used to deny, delay, or prioritize individual public services without appropriate review.

## Intended use
Educational demonstration of reproducible data processing and tabular regression. Not an operational decision system.
