import numpy as np
import pandas as pd
import random
import logging

from config.config import raw_data_path, logging_level, log_file

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])
logger=logging.getLogger(__name__)

def main():
    df=pd.read_csv(f"{raw_data_path}sales_data_sample.csv", encoding="latin1")

    df=df[["ORDERNUMBER", "CUSTOMERNAME", "PRODUCTLINE", "QUANTITYORDERED", "PRICEEACH", "ORDERDATE"]]
    df.columns= ["order_id", "customer_id", "product", "quantity", "price", "order_date"]

    logger.info(f"Original dataset: {len(df)} rows")

    #Inject bad data
    null_rows=pd.DataFrame({
        "order_id": range(99901,99921),
        "customer_id": [None] *10 + ["Test Customer"] * 10,
        "product":["Motorcycles"]*10 + [None]*10,
        "quantity":[random.randint(1,50) for _ in range(20)],
        "price": [round(random.uniform(20,100), 2) for _ in range(20)],
        "order_date":["3/15/2004 0:00"]*20
    }) 

    #duplicate
    duplicate_rows=df.sample(n=15, random_state=42)

    #negative prices
    negative_prices_row=pd.DataFrame({
        "order_id":range(99921,99936),
        "customer_id":[f"Bad Customer {i}" for i in range(15)],
        "product":["Classic Cars"]*15,
        "quantity": [random.randint(1,30) for _ in range(15)],
        "price":[round(random.uniform(-100,-1),2) for _ in range(15)],
        "order_date": ["6/10/2004 0:00"] *15
    })

    #invalid dates
    invalid_date_rows = pd.DataFrame({
        "order_id": range(99936, 99946),
        "customer_id": [f"Date Customer {i}" for i in range(10)],
        "product": ["Trains"] * 10,
        "quantity": [random.randint(1, 20) for _ in range(10)],
        "price": [round(random.uniform(20, 80), 2) for _ in range(10)],
        "order_date": ["99/99/9999", "0/0/0000", "13/32/2024", "abc", "", 
                       "99/99/9999", "0/0/0000", "13/32/2024", "abc", ""]
    })

    #final df
    df=pd.concat([df, null_rows,duplicate_rows,negative_prices_row, invalid_date_rows], ignore_index=True)

    df=df.sample(frac=1, random_state=42).reset_index(drop=True)

    output_path=f"{raw_data_path}sales_data.csv"
    df.to_csv(output_path, index=False)

    logger.info(f"Generated dataset: {len(df)} rows")
    logger.info(f"Injected: 20 null rows,15 duplicates, 15 negative prices, 10 invalid dates")
    logger.info(f"Saved to {output_path}")

if __name__=="__main__":
    main()

