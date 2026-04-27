import pandas as pd
import logging

from config.config import processed_data_path, log_file, logging_level, reports_path

logging.basicConfig(level=logging_level,
                    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
                    handlers=[
                        logging.FileHandler(log_file),
                        logging.StreamHandler()
                    ])

logger=logging.getLogger(__name__)

def validate(df):
    issues=[]
    null_counts= df.isnull().sum()
    for col,count in null_counts.items():
        if count>0:
            logger.warning(f"{count} null values in '{col}'")
            issues.append({"issue":'null_values',"column":col,"count":count})

    neg_prices=df[df["price"]<0]
    if len(neg_prices) >0:
        logger.warning(f"{len(neg_prices)} rows with negative prices")
        issues.append({"issue":"negative_price","column":"price","count":len(neg_prices)})

    neg_qty=df[df["quantity"]<0]
    if len(neg_qty)>0:
        logger.warning(f"{len(neg_qty)} rows with negative quantities")
        issues.append({"issue":"negative quantity","column":"quantity","count": len(neg_qty)})

    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    future_dates=df[df["order_date"] > pd.Timestamp.now()]
    if len(future_dates) >0:
        logger.warning(f"{len(future_dates)} rows with future dates")
        issues.append({"issue":"future_date","column":"order_date","count":len(future_dates)})

    is_valid=len(issues) ==0
    report=pd.DataFrame(issues)
    report.to_csv(f"{reports_path}validation_report.csv", index=False)
    if is_valid:
        logger.info("Validation passed -no issues found")
    else:
        logger.warning(f"Validation found {len(issues)} issue(s) - see validation_report.csv")

    return df,is_valid

if __name__ == "__main__":
    df = pd.read_csv(f"{processed_data_path}cleaned_data.csv")
    validate(df)

