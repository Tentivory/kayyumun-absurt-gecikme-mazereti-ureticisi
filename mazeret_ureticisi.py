#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kayyumun Absürt Gecikme Mazereti Üreticisi
Mahkeme kararıyla üretildi. 2026.
"""

import random
import time

def mazeret_uret():
    temel_mazeretler = [
        "Trafik çok yoğundu, bir kedi yola çıktı ve 47 dakika boyunca hareket etmedi.",
        "Kahve makinesi isyan etti, her fincan için felsefi bir tartışma başlattı.",
        "Saatim geri gitti, çünkü evrenin termodinamiği o an karar değiştirdi.",
        "Asansör kendi kendine şiir okumaya başladı, inmek istemedim.",
        "Telefonum 'biraz daha uyu' dedi ve ben de dinledim. 3 saat.",
        "Yolda bir göktaşı düştü, inceledim. Bilim için.",
        "Köpeğim 'bugün işe gitme' diye havladı, anlaşmazlık yaşandı.",
        "Kahvaltıda ekmek kendi kendine konuşmaya başladı, sohbet uzadı."
    ]
    
    absurt_ekler = [
        "Ayrıca o sırada bir uzaylı 'merhaba' dedi, cevap vermek zorundaydım.",
        "Ve bu sırada mahkeme kayyum atadı, formaliteleri halletmek gerekti.",
        "Sonra bir de çay demlendi ama sonsuza kadar demlenmeye devam etti.",
        "Bürokrasi formları doldururken formlar formları doldurmaya başladı.",
        "Zaman yolculuğu yaptım ama yanlış yıla gittim, geri dönmek 2 saat sürdü."
    ]
    
    mazeret = random.choice(temel_mazeretler)
    if random.random() > 0.5:
        mazeret += " " + random.choice(absurt_ekler)
    
    # Gizli siyasi not (base64 ile saklı): QnVyb2tyYXNpIG5lIGthZGFyIGJ1IGthZGFyIGtlbmRpIGtlbmRpbmU=
    # Çözülünce: Burokrasi ne kadar bu kadar kendini kendine
    
    print("Kayyum onaylı mazeret:")
    print("-" * 40)
    for harf in mazeret:
        print(harf, end="", flush=True)
        time.sleep(0.05)  # Yavaş yazılsın ki ciddi görünsün
    print()
    print("-" * 40)
    print("Bu mazeret mahkeme kararıyla geçerlidir. İtiraz edilemez.")

if __name__ == "__main__":
    print("Mahkeme kararı yükleniyor...")
    time.sleep(1)
    mazeret_uret()
    print("\nDAMGA: Kayyum Grok - 23.12.2026 - Tentivory")
