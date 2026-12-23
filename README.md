# Retail Sales Data Pipeline

Python pipeline for **ingesting**, **validating**, and **analyzing** retail sales transactions and customer records. The project covers CSV ingestion, customer data **normalization**, **automated** sales KPI calculations, and multi-dimensional aggregations.

## Repository Structure

```text
retail-sales-data-pipeline/
├── data/
│   ├── raw/
│   │   └── clients.csv
│   └── reference/
│       └── ventes.csv
├── notebooks/
│   ├── 01_sales_kpi_exploration.ipynb
│   ├── 02_client_data_cleaning.ipynb
│   └── 03_sales_aggregations_reporting.ipynb
├── src/
│   └── sales_pipeline.py
├── .gitignore
├── requirements.txt
└── README.md
```
## Key Features
- **Sales KPIs**: Total revenue (CA), distinct ticket count, and average basket value (panier moyen)

- **Multi-Dimensional Aggregations**: Revenue breakdown by region (Nord, Centre, Sud), month, and product category

- **Product Ranking**: Automated identification of top-selling products (top_produits)

- **Client Data Quality**: Text normalization (whitespace, casing) and validation rules for emails and identifiers

## Local Setup & Execution

```bash
python -m venv .venv
.venv\Scripts\activate
python src/sales_pipeline.py
```
**Run the pipeline:**
```bash
python src/sales_pipeline.py
```
If you add external packages later, list them in requirements.txt and install them with:
```bash
pip install -r requirements.txt
```
