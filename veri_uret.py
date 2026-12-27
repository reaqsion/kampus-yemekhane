# Gercek veri olmadigi icin bir donemlik ornek veri uretiyor.
import random
from datetime import date, timedelta

import pandas as pd

random.seed(42)

baslangic = date(2026, 9, 21)  # pazartesi
hafta_sayisi = 14
sinav_haftalari = [8, 14]  # vize ve final

gunler = ["Pzt", "Sal", "Çar", "Per", "Cum"]

# yemegin adi, kategorisi ve ortalama porsiyonu
yemekler = [
    ["köfte", "et", 2500],
    ["et sote", "et", 2500],
    ["tavuk sote", "tavuk", 2350],
    ["fırın tavuk", "tavuk", 2350],
    ["nohut", "bakliyat", 1950],
    ["kuru fasulye", "bakliyat", 1950],
    ["ıspanak", "sebze", 2000],
    ["türlü", "sebze", 2000],
]

# gune gore artis veya azalis
gun_etkisi = {"Pzt": 100, "Sal": 50, "Çar": 0, "Per": 0, "Cum": -100}
sinav_etkisi = 500

satirlar = []

for hafta in range(1, hafta_sayisi + 1):
    if hafta in sinav_haftalari:
        sinav = 1
    else:
        sinav = 0

    for i in range(5):
        tarih = baslangic + timedelta(days=(hafta - 1) * 7 + i)
        gun = gunler[i]
        yemek = random.choice(yemekler)

        porsiyon = yemek[2]
        porsiyon = porsiyon + gun_etkisi[gun]
        if sinav == 1:
            porsiyon = porsiyon + sinav_etkisi

        # her gun ayni olmasin diye rastgele oynama
        porsiyon = porsiyon + random.randint(-150, 150)

        # 1800 ile 3200 arasinda kalsin
        if porsiyon < 1800:
            porsiyon = 1800
        if porsiyon > 3200:
            porsiyon = 3200

        satirlar.append([tarih, gun, yemek[0], sinav, porsiyon])

veri = pd.DataFrame(satirlar, columns=["tarih", "gun", "menu", "sinav_haftasi", "porsiyon"])
veri.to_csv("yemekhane.csv", index=False)

print("Satır sayısı:", len(veri))
print(veri.head())
