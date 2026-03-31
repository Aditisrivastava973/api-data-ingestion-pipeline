import mysql.connector
import logging
from config import DB_CONFIG

def load_data(df):
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        for _, row in df.iterrows():
            cursor.execute("""
                INSERT INTO users (id, name, username, email, phone, website)
                VALUES (%s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    name=VALUES(name),
                    username=VALUES(username),
                    email=VALUES(email),
                    phone=VALUES(phone),
                    website=VALUES(website)
            """, tuple(row))

        conn.commit()
        cursor.close()
        conn.close()

        logging.info("Data loaded into MySQL successfully")

    except Exception as e:
        logging.error(f"Error loading data: {e}")