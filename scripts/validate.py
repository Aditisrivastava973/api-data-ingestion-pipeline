import logging

def validate_data(df):
    try:
        if df is None or df.empty:
            raise ValueError("Dataset is empty")

        if df.isnull().sum().sum() > 0:
            raise ValueError("Null values found")

        if df.duplicated().sum() > 0:
            raise ValueError("Duplicate records found")

        if not df['email'].str.contains('@').all():
            raise ValueError("Invalid email format")

        logging.info("Data validation passed")
        return True

    except Exception as e:
        logging.error(f"Validation failed: {e}")
        return False