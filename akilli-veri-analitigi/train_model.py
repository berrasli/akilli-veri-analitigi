# train_model.py
# Bu dosyanın görevi:
# 1) CSV veri setini okumak
# 2) Makine öğrenmesi modelini eğitmek
# 3) Eğitilen modeli model.pkl olarak kaydetmek
# 4) Modelin başarısını basit metriklerle göstermek

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score


# 1. Veri setini okuyoruz.
# housing.csv dosyasında ev özellikleri ve fiyat bilgisi bulunur.
data = pd.read_csv("data/housing.csv")

print("Veri setinin ilk 5 satırı:")
print(data.head())

print("\nVeri setindeki kolonlar:")
print(data.columns)


# 2. X ve y değişkenlerini ayırıyoruz.
# X: Modele verilen giriş değerleri yani evin özellikleri.
# y: Modelin tahmin etmeye çalıştığı hedef değer yani ev fiyatı.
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


# 3. Veriyi eğitim ve test olarak ayırıyoruz.
# Eğitim verisi: Modelin öğrenmesi için kullanılır.
# Test verisi: Modelin daha önce görmediği verilerle denenmesi için kullanılır.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# 4. Modeli oluşturuyoruz.
# Linear Regression, sayısal tahmin problemleri için kullanılan basit bir modeldir.
model = LinearRegression()


# 5. Modeli eğitiyoruz.
# fit() fonksiyonu modelin X_train ile y_train arasındaki ilişkiyi öğrenmesini sağlar.
model.fit(X_train, y_train)


# 6. Test verisi üzerinde tahmin yapıyoruz.
predictions = model.predict(X_test)


# 7. Model başarısını ölçüyoruz.
# MAE: Ortalama mutlak hata. Tahminlerin gerçek değerden ortalama ne kadar saptığını gösterir.
# R2: Modelin veriyi açıklama başarısını gösterir. 1'e yaklaştıkça daha iyidir.
mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nModel başarı sonuçları:")
print(f"Ortalama Mutlak Hata (MAE): {mae:,.2f} TL")
print(f"R2 Skoru: {r2:.2f}")


# 8. Eğitilen modeli kaydediyoruz.
# Böylece Flask uygulaması modeli yeniden eğitmeden doğrudan kullanabilir.
joblib.dump(model, "model.pkl")

print("\nModel başarıyla model.pkl dosyasına kaydedildi.")