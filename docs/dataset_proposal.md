# Dataset Proposal: NYC 311 Service Requests

**Student:** Ahmad Khan  
**Roll number:** REPLACE_WITH_YOUR_ROLL_NUMBER  
**Date:** 26 November 2026

## Source and purpose
The proposed dataset is *311 Service Requests from 2020 to Present*, published through NYC Open Data. Each record represents a service request that can be directed to a specific city agency. The official dataset page is https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9 and the Socrata resource identifier is `erm2-nwe9`.

The official portal metadata checked on 26 November 2026 reports approximately 23.3 million rows and 44 columns. This project will download a bounded extract of up to 50,000 records created from 1 January 2024 onward, with a non-null closure date, using the public API. The exact number of downloaded records and columns will be recorded after extraction rather than assumed in advance.

## Data fields and quality suitability
The selected extract requests an identifier, creation and closure timestamps, agency details, problem category and descriptor, borough, ZIP code, coordinates, and status. These provide text, categorical, numerical, and date/time fields. The raw extract will be inspected for missing values, duplicate identifiers, invalid timestamps, inconsistent text formatting, and invalid geographic coordinates.

## Proposed prediction target
The proposed regression target is resolution time in hours, calculated from the difference between the closure timestamp and creation timestamp. The intended analytical question is whether request information available at creation time can help estimate historical resolution time. The closure timestamp is used only to calculate the target and is excluded from model inputs to prevent target leakage.

## Licence and approval
The dataset is publicly accessible through NYC Open Data. The student must verify and quote the current official terms/licence shown by the portal before final submission. Dataset approval from the TA is still required before treating this proposal as accepted.
