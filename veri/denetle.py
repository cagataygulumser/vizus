"""Rehber dosyalarını yayımlamadan önce denetler. Hata varsa çıkış kodu 1 olur.

Kullanım: python3 veri/denetle.py [önceki_klasör]
Önceki klasör verilirse kayıt sayısının %5'ten fazla düşmediği de kontrol edilir.
"""
import re, sys, os

DOSYALAR = ["rehberverisi-hamoptik.txt", "rehberverisi-hamgoz.txt"]
TEL = re.compile(r"^(0\d{3} \d{3} \d{2} \d{2}|444 \d{1,2} ?\d{2}( ?\d{2})?|0850 \d{3} \d{2} \d{2}|\+?[\d ]{7,})$")
WEB = re.compile(r"^https?://\S+$")


def oku(yol):
    iller, kayitlar, hatalar = [], [], []
    il = None
    for no, satir in enumerate(open(yol, encoding="utf-8").read().split("\n"), 1):
        if not satir:
            continue
        p = satir.split("¦")
        if satir.startswith("@"):
            if len(p) != 4:
                hatalar.append(f"{no}: il satırı 4 alan olmalı"); continue
            ad, plaka, boylam, enlem = p[0][1:], p[1], p[2], p[3]
            try:
                pl, bo, en = int(plaka), float(boylam), float(enlem)
                if not (1 <= pl <= 81): hatalar.append(f"{no}: plaka 1-81 dışında")
                if not (25 <= bo <= 45 and 35 <= en <= 43): hatalar.append(f"{no}: koordinat Türkiye dışında")
            except ValueError:
                hatalar.append(f"{no}: plaka/koordinat sayı değil")
            il = ad; iller.append((ad, plaka))
        else:
            if len(p) != 6:
                hatalar.append(f"{no}: kayıt satırı 6 alan olmalı"); continue
            if il is None:
                hatalar.append(f"{no}: il başlığından önce kayıt"); continue
            ad, ilce, tur, adres, tel, web = p
            if not ad.strip(): hatalar.append(f"{no}: ad boş")
            if tel and not TEL.match(tel): hatalar.append(f"{no}: telefon biçimi şüpheli: {tel}")
            if web and not WEB.match(web): hatalar.append(f"{no}: web adresi biçimi: {web}")
            kayitlar.append((il, ad.strip().casefold(), ilce.strip().casefold()))
    if len({a for a, _ in iller}) != len(iller): hatalar.append("aynı il iki kez var")
    if len({p for _, p in iller}) != len(iller): hatalar.append("aynı plaka iki kez var")
    gorulen = set()
    for k in kayitlar:
        if k in gorulen: hatalar.append(f"yinelenen kayıt: {k[1]} ({k[0]}/{k[2]})")
        gorulen.add(k)
    return iller, kayitlar, hatalar


def main():
    kok = os.path.dirname(os.path.abspath(__file__))
    onceki = sys.argv[1] if len(sys.argv) > 1 else None
    sorun = False
    for ad in DOSYALAR:
        iller, kayitlar, hatalar = oku(os.path.join(kok, ad))
        print(f"{ad}: {len(iller)} il, {len(kayitlar)} kayıt")
        if onceki and os.path.exists(os.path.join(onceki, ad)):
            eil, ekay, _ = oku(os.path.join(onceki, ad))
            if len(iller) < len(eil): hatalar.append(f"il sayısı azaldı: {len(eil)} → {len(iller)}")
            if len(kayitlar) < len(ekay) * 0.95: hatalar.append(f"kayıt sayısı %5'ten fazla düştü: {len(ekay)} → {len(kayitlar)}")
            print(f"  önceki: {len(eil)} il, {len(ekay)} kayıt; fark {len(kayitlar) - len(ekay):+d}")
        for h in hatalar:
            print("  HATA", h); sorun = True
    sys.exit(1 if sorun else 0)


if __name__ == "__main__":
    main()
