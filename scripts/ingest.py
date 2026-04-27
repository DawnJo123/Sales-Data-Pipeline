import pandas as pd
import logging
from config.config import raw_data_path, logging_level, log_file, processed_data_path

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])

logger=logging.getLogger(__name__)


def ingest():
    df= pd.read_csv(f"{raw_data_path}sales_data.csv")

    for col in df.select_dtypes(include="object").columns:
        df[col]=df[col].str.strip()

    df.to_csv(f"{processed_data_path}staged_data.csv",index=False)

    logger.info(f"Ingested {len(df)} rows")
    return df

if __name__=="__main__":
    ingest()