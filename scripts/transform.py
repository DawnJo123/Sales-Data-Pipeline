import pandas as pd
import logging
from config.config import log_file, logging_level,processed_data_path, reports_path

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])

logger=logging.getLogger(__name__)

def transform(df):
    rows_before=len(df)

    df=df.dropna(subset=["customer_id","product","quantity","price","order_date"])
    df=df[df["price"]>0]

    df["total_price"]=df["quantity"] * df["price"]

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

    df["month"] = df["order_date"].dt.to_period("M")
    monthly_sales = df.groupby("month")["total_price"].sum().reset_index()
    monthly_sales.columns = ["month", "total_revenue"]
    monthly_sales.to_csv(f"{reports_path}monthly_sales.csv", index=False)

    product_sales = df.groupby("product")["total_price"].sum().reset_index()
    product_sales.columns = ["product", "total_revenue"]
    product_sales.to_csv(f"{reports_path}product_sales.csv", index=False)

    top_customers = df.groupby("customer_id")["total_price"].sum().reset_index()
    top_customers.columns = ["customer_id", "total_revenue"]
    top_customers = top_customers.sort_values("total_revenue", ascending=False)
    top_customers.to_csv(f"{reports_path}top_customers.csv", index=False)

    df.to_csv(f"{processed_data_path}transformed_data.csv", index=False)

    logger.info(f"Transform complete: {rows_before} -> {len(df)} rows")
    logger.info(f"Total revenue: ${df['total_price'].sum():,.2f}")
    logger.info(f"Reports saved to {reports_path}")

    return df

if __name__=="__main__":
    df=pd.read_csv(f"{processed_data_path}cleaned_data.csv")
    transform(df)
