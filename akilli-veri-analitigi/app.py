from flask import Flask, render_template, request
import joblib
import pandas as pd


app = Flask(__name__)

# Eğitilmiş makine öğrenmesi modelini yüklüyoruz.
model = joblib.load("model.pkl")


@app.route("/", methods=["GET", "POST"])
def index():
    prediction_text = None

    # Form değerlerini saklamak için bir sözlük oluşturuyoruz.
    # Sayfa ilk açıldığında alanlar boş gelsin diye başlangıç değerlerini boş veriyoruz.
    form_data = {
        "area": "",
        "rooms": "",
        "building_age": "",
        "floor": "",
        "location_score": "",
        "has_parking": "1",
        "has_elevator": "1"
    }

    if request.method == "POST":
        # Kullanıcının formda girdiği değerleri alıyoruz.
        form_data["area"] = request.form["area"]
        form_data["rooms"] = request.form["rooms"]
        form_data["building_age"] = request.form["building_age"]
        form_data["floor"] = request.form["floor"]
        form_data["location_score"] = request.form["location_score"]
        form_data["has_parking"] = request.form["has_parking"]
        form_data["has_elevator"] = request.form["has_elevator"]

        # Model sayısal veri istediği için string gelen değerleri sayıya çeviriyoruz.
        area = float(form_data["area"])
        rooms = int(form_data["rooms"])
        building_age = int(form_data["building_age"])
        floor = int(form_data["floor"])
        location_score = int(form_data["location_score"])
        has_parking = int(form_data["has_parking"])
        has_elevator = int(form_data["has_elevator"])

        # Modelin beklediği kolon yapısına uygun veri hazırlıyoruz.
        input_data = pd.DataFrame([{
            "area": area,
            "rooms": rooms,
            "building_age": building_age,
            "floor": floor,
            "location_score": location_score,
            "has_parking": has_parking,
            "has_elevator": has_elevator
        }])

        # Tahmin yapıyoruz.
        predicted_price = model.predict(input_data)[0]

        # Sonucu okunabilir hale getiriyoruz.
        prediction_text = f"Tahmini Ev Fiyatı: {predicted_price:,.0f} TL"

    return render_template(
        "index.html",
        prediction_text=prediction_text,
        form_data=form_data
    )


if __name__ == "__main__":
    app.run(debug=True)