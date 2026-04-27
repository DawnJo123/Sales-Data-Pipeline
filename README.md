# Sales Data Pipeline

An end-to-end data pipeline that ingests raw sales data, cleans and validates it, transforms it into business insights, and loads it into PostgreSQL.

## Pipeline Flow

```
Raw CSV -> Ingest -> Clean -> Validate -> Transform -> Load (PostgreSQL)
```

## Project Structure

```
Sales_data_pipeline/
├── config/
│   └── config.py              # Loads environment variables
├── scripts/
│   ├── generate_data.py       # Generates messy test data
│   ├── ingest.py              # Reads raw CSV, basic formatting
│   ├── clean.py               # Removes duplicates, fixes types
│   ├── validate.py            # Checks for nulls, negative prices, bad dates
│   ├── transform.py           # Calculates revenue, aggregations
│   └── load.py                # Creates DB and loads into PostgreSQL
├── tests/
├── data/
│   ├── raw/                   # Raw input data
│   └── processed/             # Staged, cleaned, transformed data
├── outputs/
│   ├── reports/               # Aggregation reports (CSV)
│   └── run_metadata/          # Per-run metadata (JSON)
├── main.py                    # Pipeline orchestrator
├── .env                       # Environment variables (not in git)
├── requirements.txt
└── README.md
```

## Setup

### Prerequisites

- Python 3.10+
- PostgreSQL running on localhost

### Installation

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd Sales_data_pipeline
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root:
   ```
   DB_DRIVER=postgresql
   DB_HOST=localhost
   DB_PORT=5433
   DB_USERNAME=postgres
   DB_PASSWORD=your_password
   DB_NAME=sales_data_pipeline

   RAW_DATA_PATH=data/raw/
   PROCESSED_DATA_PATH=data/processed/
   REPORTS_PATH=outputs/reports/
   RUN_METADATA_PATH=outputs/run_metadata/

   LOGGING_LEVEL=INFO
   LOG_FILE=outputs/pipeline.log
   ```

4. Download the dataset from Kaggle and place it in the `data/raw/` folder:
   - Dataset: [Sample Sales Data](https://www.kaggle.com/datasets/kyanyoga/sample-sales-data)
   - Download `sales_data_sample.csv` and save it to `data/raw/sales_data_sample.csv`

## Usage

### Generate test data

Reads the Kaggle dataset, selects relevant columns, and injects messy records (nulls, duplicates, negative prices, invalid dates):

```bash
python -m scripts.generate_data
```

### Run the full pipeline

```bash
python -m main
```

### Run individual steps

```bash
python -m scripts.ingest
python -m scripts.clean
python -m scripts.validate
python -m scripts.transform
python -m scripts.load
```

## Pipeline Steps

| Step | Script | Description |
|------|--------|-------------|
| Ingest | `ingest.py` | Reads raw CSV, strips whitespace, saves to staging |
| Clean | `clean.py` | Removes duplicates, drops null order_ids, fixes data types |
| Validate | `validate.py` | Checks for nulls, negative prices, future dates. Generates validation report |
| Transform | `transform.py` | Drops invalid rows, calculates total_price, creates monthly/product/customer aggregations |
| Load | `load.py` | Creates PostgreSQL database if needed, loads data into `sales_orders` table |

## Reports Generated

- `monthly_sales.csv` - Revenue by month
- `product_sales.csv` - Revenue by product line
- `top_customers.csv` - Revenue by customer (sorted descending)
- `validation_report.csv` - Data quality issues found

## Data Quality Checks

The pipeline detects and reports:
- Null values in critical columns
- Negative prices
- Negative quantities
- Future dates

## Tech Stack

- **Python** - Core language
- **Pandas** - Data manipulation
- **PostgreSQL** - Data storage
- **SQLAlchemy / psycopg2** - Database connectivity
- **python-dotenv** - Environment configuration
