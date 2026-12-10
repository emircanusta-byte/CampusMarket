urunler = [
    ["Kahve", 45, 20],
    ["Sandvic", 75, 15],
    ["Su", 10, 50],
    ["Cikolata", 30, 4],
]

for urun in urunler:
    print(urun[0], urun[1], urun[2], "adet")
    if urun[2] < 5:
        print("Kritik stok")


def satis_yap():
    ad = input("Ürün adı: ")
    adet = int(input("Satış miktarı: "))

    for urun in urunler:
        if urun[0].lower() == ad.lower():
            if 0 < adet <= urun[2]:
                urun[2] -= adet
                return adet * urun[1]

            print("Geçersiz miktar veya yetersiz stok!")
            return 0

    print("Ürün bulunamadı!")
    return 0


gelir = satis_yap()
print("Satış tutarı:", gelir)

def rapor_olustur():
    with open("rapor.txt", "w", encoding="utf-8") as dosya:
        dosya.write("MARKET SATIS RAPORU\n")
        for urun in urunler:
            dosya.write(f"{urun[0]}: {urun[2]} adet kaldi\n")
            dosya.write(f"Toplam gelir: {toplam_gelir} TL")
        print("Rapor olusturuldu.")
        rapor_olustur()
