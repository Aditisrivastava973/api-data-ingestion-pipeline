import requests
import json
import logging
import os
from config import API_URL, RAW_DATA_PATH

def fetch_data():
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()

        data = response.json()

        # Save raw data
        os.makedirs("data/raw", exist_ok=True)
        with open(RAW_DATA_PATH, "w") as f:
            json.dump(data, f, indent=4)

        logging.info("Data fetched and raw data saved")
        return data

    except Exception as e:
        logging.error(f"Error in fetching data: {e}")
        return None