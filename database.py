import os
import psycopg2


def get_connection():
    connection = psycopg2.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        database=os.environ.get("DB_NAME", "housing_db"),
        user=os.environ.get("DB_USER", "housing_user"),
        password=os.environ.get("DB_PASSWORD", "123456"),
        port=os.environ.get("DB_PORT", "5432")
    )

    return connection