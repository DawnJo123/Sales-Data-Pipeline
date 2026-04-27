import pandas as pd
import logging
import psycopg2
from sqlalchemy import create_engine

from config.config import logging_level,log_file, processed_data_path, db_host, db_port, db_username, db_password, db_name

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])

logger=logging.getLogger(__name__)

def load(df):
    conn = psycopg2.connect(host=db_host, port=db_port, user=db_username, password=db_password, dbname="postgres")
    conn.autocommit = True
    cursor = conn.cursor()

    cursor.execute(f"SELECT 1 FROM pg_database WHERE datname = '{db_name}'")
    if not cursor.fetchone():
        cursor.execute(f"CREATE DATABASE {db_name}")
        logger.info(f"Database '{db_name}' created")
    else:
        logger.info(f"Database '{db_name}' already exists")

    cursor.close()
    conn.close()

    engine = create_engine(f"postgresql://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}")

    if "month" in df.columns:
        df = df.drop(columns=["month"])

    df.to_sql("sales_orders", engine, if_exists="replace", index=False)

    logger.info(f"Loaded {len(df)} rows into 'sales_orders' table")
    return df

if __name__=="__main__":
    df=pd.read_csv(f"{processed_data_path}transformed_data.csv")
    load(df)