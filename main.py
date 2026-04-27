import logging
import json
from datetime import datetime
from config.config import logging_level, log_file, run_metadata_path

from scripts.ingest import ingest
from scripts.clean import clean
from scripts.validate import validate
from scripts.transform import transform
from scripts.load import load

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])

logger = logging.getLogger(__name__)


def run_pipeline():
    start_time = datetime.now()
    metadata = {"start_time": str(start_time), "steps": {}}

    try:
        # Step 1: Ingest
        logger.info("Step 1: Ingesting data...")
        df = ingest()
        metadata["steps"]["ingest"] = {"rows": len(df), "status": "success"}

        # Step 2: Clean
        logger.info("Step 2: Cleaning data...")
        df = clean(df)
        metadata["steps"]["clean"] = {"rows": len(df), "status": "success"}

        # Step 3: Validate
        logger.info("Step 3: Validating data...")
        df, is_valid = validate(df)
        metadata["steps"]["validate"] = {"is_valid": is_valid, "status": "success"}

        # Step 4: Transform
        logger.info("Step 4: Transforming data...")
        df = transform(df)
        metadata["steps"]["transform"] = {"rows": len(df), "status": "success"}

        # Step 5: Load
        logger.info("Step 5: Loading into PostgreSQL...")
        load(df)
        metadata["steps"]["load"] = {"rows": len(df), "status": "success"}

        logger.info("Pipeline completed successfully!")

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")
        metadata["error"] = str(e)

    # Save run metadata
    end_time = datetime.now()
    metadata["end_time"] = str(end_time)
    metadata["duration_seconds"] = (end_time - start_time).total_seconds()

    metadata_file = f"{run_metadata_path}run_{start_time.strftime('%Y%m%d_%H%M%S')}.json"
    with open(metadata_file, "w") as f:
        json.dump(metadata, f, indent=4)

    logger.info(f"Run metadata saved to {metadata_file}")


if __name__ == "__main__":
    run_pipeline()
