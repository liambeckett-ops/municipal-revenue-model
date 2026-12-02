# Municipal Revenue Model

This project extracts and validates FY2024 General Fund revenue figures for the City of Pocatello from its Annual Comprehensive Financial Report (ACFR).

## Project files

- `Notebooks/01_revenue_analysis.ipynb` — PDF extraction, validation, and revenue-share analysis.
- `Data/Raw/pocatello_acfr_2024.pdf` — source ACFR.
- `Data/Processed/pocatello_revenue_2024.csv` — validated revenue data.

## Run the analysis

Open the notebook in Jupyter and run its cells in order. The notebook installs its Python dependencies with `%pip`; it expects the project directory layout above and reads the source PDF from `Data/Raw`.

The extracted revenue values are checked against the reported variance in the ACFR. The notebook exports the processed CSV and plots each revenue source's share of actual General Fund revenue.

## Source

City of Pocatello, FY2024 Annual Comprehensive Financial Report, page 34.
