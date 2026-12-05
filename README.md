# Municipal Revenue Model

This project extracts and validates FY2024 General Fund revenue figures for the City of Pocatello from its Annual Comprehensive Financial Report (ACFR).

## Project files

- `Notebooks/01_revenue_analysis.ipynb` — PDF extraction, validation, and revenue-share analysis.
- `Notebooks/02_historical_revenue_analysis.ipynb` — separate 2015–2024 historical analysis.
- `Data/Raw/pocatello_acfr_2024.pdf` — source ACFR.
- `Data/Processed/pocatello_revenue_2024.csv` — validated revenue data.
- `Data/Processed/pocatello_revenue_by_category_2015_2024.csv` — all-governmental-funds revenue by category.
- `Data/Processed/pocatello_tax_detail_2015_2024.csv` — governmental-activities tax revenue by source.

## Run the analysis

Open the notebook in Jupyter and run its cells in order. The notebook installs its Python dependencies with `%pip`; it expects the project directory layout above and reads the source PDF from `Data/Raw`.

Run the notebooks independently, from top to bottom. The FY2024 notebook extracts and validates General Fund revenue (modified accrual basis, ACFR page 34), assigns ACFR-aligned categories, exports the processed CSV, and plots revenue shares.

The historical notebook keeps two distinct ACFR series separate:

- Page 171: Governmental Activities tax revenues by source (accrual basis; source amounts are expressed in thousands).
- Page 173: Governmental Funds revenues by category (modified accrual basis; source amounts are in dollars).

These historical series have different scopes and accounting bases from the FY2024 General Fund analysis; do not treat them as one directly comparable series.

## Source

City of Pocatello, FY2024 Annual Comprehensive Financial Report, page 34.
