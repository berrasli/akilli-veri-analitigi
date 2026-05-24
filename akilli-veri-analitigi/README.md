# Bulut Tabanlı Akıllı Ev Fiyat Tahmin Uygulaması

Bu proje akıllı veri analitiği ve makine öğrenmesi uygulamasıdır.

Projede Python, Flask ve Scikit-learn kullanılarak konut özelliklerine göre yaklaşık ev fiyatı tahmini yapan basit bir web uygulaması geliştirilmiştir.

## Projenin Amacı

Bu projenin amacı, geçmiş konut verilerinden yararlanarak kullanıcı tarafından girilen ev bilgilerine göre tahmini fiyat sonucu üreten bir makine öğrenmesi uygulaması geliştirmektir.

Kullanıcı web arayüzü üzerinden evin metrekare, oda sayısı, bina yaşı, bulunduğu kat, konum puanı, otopark ve asansör bilgilerini girer. Sistem bu bilgileri eğitilmiş makine öğrenmesi modeline gönderir ve tahmini ev fiyatını ekranda gösterir.

## Kullanılan Teknolojiler

- Python
- Flask
- Pandas
- Scikit-learn
- Joblib
- HTML
- CSS
- GitHub

## Proje Dosya Yapısı

```text
akilli-veri-analitigi/
│
├── app.py
├── train_model.py
├── model.pkl
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── housing.csv
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css