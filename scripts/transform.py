import pandas as pd
import logging
import os
from config import PROCESSED_DATA_PATH

def transform_data(data):
    try:
        df = pd.json_normalize(data)

        df = df[['id', 'name', 'username', 'email', 'phone', 'website']]

        # Save processed data
        os.makedirs("data/processed", exist_ok=True)
        df.to_csv(PROCESSED_DATA_PATH, index=False)

        logging.info("Data transformed and saved as CSV")
        return df

    except Exception as e:
        logging.error(f"Error in transformation: {e}")
        return None