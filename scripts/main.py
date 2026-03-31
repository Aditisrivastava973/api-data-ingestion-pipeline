from scripts.extract import fetch_data
from scripts.transform import transform_data
from scripts.validate import validate_data
from scripts.load import load_data
from utils.logger import setup_logger
import logging

def run_pipeline():
    setup_logger()
    logging.info("Pipeline Started")

    data = fetch_data()
    if not data:
        logging.error("No data fetched")
        return

    df = transform_data(data)
    if df is None:
        logging.error("Transformation failed")
        return

    if validate_data(df):
        load_data(df)
    else:
        logging.error("Validation failed")

    logging.info("Pipeline Completed")

if __name__ == "__main__":
    run_pipeline()