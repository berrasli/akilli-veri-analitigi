import pandas as pd
from database import get_connection


def setup_database():
    data = pd.read_csv("data/housing.csv")

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS housing_data (
            id SERIAL PRIMARY KEY,
            area FLOAT,
            rooms INTEGER,
            building_age INTEGER,
            floor INTEGER,
            location_score INTEGER,
            has_parking INTEGER,
            has_elevator INTEGER,
            price FLOAT
        );
    """)

    cursor.execute("TRUNCATE TABLE housing_data RESTART IDENTITY;")

    for _, row in data.iterrows():
        cursor.execute("""
            INSERT INTO housing_data 
            (area, rooms, building_age, floor, location_score, has_parking, has_elevator, price)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s);
        """, (
            row["area"],
            row["rooms"],
            row["building_age"],
            row["floor"],
            row["location_score"],
            row["has_parking"],
            row["has_elevator"],
            row["price"]
        ))

    connection.commit()
    cursor.close()
    connection.close()

    print("Veriler PostgreSQL veritabanına başarıyla aktarıldı.")


if __name__ == "__main__":
    setup_database()