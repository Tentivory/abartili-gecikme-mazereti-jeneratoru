#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Gecikme Mazereti Jeneratörü
Gerçekten çalışır. Gerçekten absürt.
"""

import random
import sys

MAZERETLER = [
    "Yolda bir güvercin bana 'neden varız?' diye sordu, 45 dakika felsefe yaptık.",
    "Alarm çaldı ama telefonum kendi başına yurt dışına kaçmış, peşinden gittim.",
    "Kahve makinesi isyan etti, barış görüşmeleri yaptık.",
    "Asansör katlar arasında takıldı, içinden bir şarkı söyledi, eşlik ettim.",
    "Hava o kadar güzeldi ki zaman durdu. Bilim bunu henüz açıklayamadı.",
    "Komşunun kedisi bana 'bugün işe gitme' diye miyavladı, dinledim.",
    "Ayakkabılarım birbirleriyle kavga etti, barıştırmak zorunda kaldım.",
    "Trafikte bir UFO gördüm, fotoğraf çektim ama flaş patladı, kaçtılar.",
    "Kahvaltıda ekmek kendini kesti, ben sadece izledim.",
    "Saat geriye gitti, ben de geriye gittim, şimdi buradayım."
]

def mazeret_uret(isim="dostum"):
    mazeret = random.choice(MAZERETLER)
    return f"Merhaba {isim}, gecikme mazeretim: {mazeret}"

if __name__ == "__main__":
    print("=== Abartılı Gecikme Mazereti Jeneratörü ===")
    print("İsim gir (veya Enter'a bas): ", end="")
    try:
        isim = input().strip() or "dostum"
    except:
        isim = "dostum"
    print(mazeret_uret(isim))
    print("\nİşte bu kadar. Daha fazlasını isteme, bu zaten yeterince abartılı.")
    # Gizli siyasi not: Bazen sistemler de gecikir, ama bunu kimse sormasın.
