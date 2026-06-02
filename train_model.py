import pandas as pd
import joblib

from database import get_connection

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


connection = get_connection()

query = """
SELECT 
    area,
    rooms,
    building_age,
    floor,
    location_score,
    has_parking,
    has_elevator,
    price
FROM housing_data;
"""

data = pd.read_sql_query(query, connection)

connection.close()

print("PostgreSQL üzerinden okunan veri setinin ilk 5 satırı:")
print(data.head())

X = data[[
    "area",
    "rooms",
    "building_age",
    "floor",
    "location_score",
    "has_parking",
    "has_elevator"
]]

y = data["price"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel başarı sonuçları:")
print(f"Ortalama Mutlak Hata (MAE): {mae:,.2f} TL")
print(f"R2 Skoru: {r2:.2f}")

joblib.dump(model, "model.pkl")

print("\nModel PostgreSQL verisi kullanılarak eğitildi ve model.pkl dosyasına kaydedildi.")