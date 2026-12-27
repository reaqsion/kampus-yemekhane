import joblib
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split

BIRIM_MALIYET = 120  # tahmini birim maliyet (TL)
MEVCUT_ISRAF = 300   # su an gunde ortalama cope giden porsiyon

# 1) veriyi oku
veri = pd.read_csv("yemekhane.csv")

# 2) menuyu kategoriye cevir
kategoriler = {
    "köfte": "et",
    "et sote": "et",
    "tavuk sote": "tavuk",
    "fırın tavuk": "tavuk",
    "nohut": "bakliyat",
    "kuru fasulye": "bakliyat",
    "ıspanak": "sebze",
    "türlü": "sebze",
}
veri["kategori"] = veri["menu"].map(kategoriler)

# 3) gun ve kategori icin one-hot
X = veri[["gun", "kategori", "sinav_haftasi"]]
X = pd.get_dummies(X, columns=["gun", "kategori"], dtype=int)
y = veri["porsiyon"]

# 4) egitim ve test olarak ayir
X_egitim, X_test, y_egitim, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5) modeli egit
model = LinearRegression()
model.fit(X_egitim.values, y_egitim)

# 6) basarisina bak
tahmin = model.predict(X_test.values)
mae = mean_absolute_error(y_test, tahmin)
rmse = mean_squared_error(y_test, tahmin) ** 0.5

print("MAE :", round(mae, 1), "porsiyon")
print("RMSE:", round(rmse, 1), "porsiyon")

# 7) tasarruf hesabi
gun_sayisi = len(veri)
gunluk_tasarruf = (MEVCUT_ISRAF - mae) * BIRIM_MALIYET
donemlik_tasarruf = gunluk_tasarruf * gun_sayisi

print("Şu anki israf  :", MEVCUT_ISRAF, "porsiyon/gün")
print("Modelle israf  :", round(mae, 1), "porsiyon/gün")
print("Günlük tasarruf:", round(gunluk_tasarruf), "TL")
print("Dönemlik tasarruf (" + str(gun_sayisi) + " gün):", round(donemlik_tasarruf), "TL")

# 8) web sayfasi kullansin diye kaydet
kayit = {
    "model": model,
    "kolonlar": list(X.columns),
    "gunluk_tasarruf": gunluk_tasarruf,
    "donemlik_tasarruf": donemlik_tasarruf,
}
joblib.dump(kayit, "api/model.joblib")
print("Model kaydedildi.")
