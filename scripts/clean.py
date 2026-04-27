import pandas as pd
import logging
from config.config import processed_data_path, logging_level,log_file

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])

logger=logging.getLogger(__name__)

def clean(df):
    
    rows_before=len(df)

    df= df.drop_duplicates()
    logger.info(f"Removed {rows_before-len(df)} duplicate rows")

    df=df.dropna(subset=["order_id"])

    df["quantity"]=pd.to_numeric(df["quantity"], errors='coerce')
    df["price"]=pd.to_numeric(df["price"], errors='coerce')
    df["order_date"]= pd.to_datetime(df["order_date"],errors='coerce',format="mixed")

    df=df.dropna(subset=["quantity", "price", "order_date"])

    df["quantity"] = df["quantity"].astype(int)

    df.to_csv(f"{processed_data_path}cleaned_data.csv", index=False)

    logger.info(f"Cleaning completed:{rows_before} -> {len(df)} rows({rows_before-len(df)} removed)")

    return df

if __name__=="__main__":
    df =pd.read_csv(f"{processed_data_path}staged_data.csv")
    clean()