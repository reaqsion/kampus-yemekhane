import os

import joblib
from flask import Flask, render_template, request

app = Flask(__name__)

# model onceden egitildi, burada sadece dosyadan okunuyor
klasor = os.path.dirname(os.path.abspath(__file__))
kayit = joblib.load(os.path.join(klasor, "model.joblib"))
model = kayit["model"]
kolonlar = kayit["kolonlar"]

gunler = ["Pzt", "Sal", "Çar", "Per", "Cum"]
kategoriler = ["et", "tavuk", "bakliyat", "sebze"]


def binlik(sayi):
    # 26400 -> 26.400
    yazi = f"{round(sayi):,}"
    return yazi.replace(",", ".")


def tahmin_et(gun, kategori, sinav):
    # egitimdeki kolon sirasiyla 0 ve 1'leri diz
    satir = []
    for kolon in kolonlar:
        if kolon == "sinav_haftasi":
            satir.append(sinav)
        elif kolon == "gun_" + gun:
            satir.append(1)
        elif kolon == "kategori_" + kategori:
            satir.append(1)
        else:
            satir.append(0)
    return model.predict([satir])[0]


def anasayfa():
    gun = request.args.get("gun", "")
    kategori = request.args.get("kategori", "")
    sinav = request.args.get("sinav", "0")

    porsiyon = ""
    if gun in gunler and kategori in kategoriler and sinav in ["0", "1"]:
        porsiyon = binlik(tahmin_et(gun, kategori, int(sinav)))

    return render_template(
        "index.html",
        gunler=gunler,
        kategoriler=kategoriler,
        gun=gun,
        kategori=kategori,
        sinav=sinav,
        porsiyon=porsiyon,
        gunluk=binlik(kayit["gunluk_tasarruf"]),
        donemlik=binlik(kayit["donemlik_tasarruf"]),
    )


app.add_url_rule("/", "anasayfa", anasayfa)
app.add_url_rule("/api/index", "anasayfa", anasayfa)
