from dotenv import load_dotenv
import os

load_dotenv()

db_driver=os.getenv("DB_DRIVER")
db_host=os.getenv("DB_HOST")
db_port=os.getenv("DB_PORT")
db_username=os.getenv("DB_USERNAME")
db_password=os.getenv("DB_PASSWORD")
db_name=os.getenv("DB_NAME")

raw_data_path=os.getenv("RAW_DATA_PATH")
processed_data_path=os.getenv("PROCESSED_DATA_PATH")
reports_path=os.getenv("REPORTS_PATH")
run_metadata_path=os.getenv("RUN_METADATA_PATH")

logging_level=os.getenv("LOGGING_LEVEL")
log_file=os.getenv("LOG_FILE")