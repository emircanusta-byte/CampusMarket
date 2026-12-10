urunler = [
    ["Kahve", 45, 20],
    ["Sandvic", 75, 15],
    ["Su", 10, 50],
    ["Cikolata", 30, 4],
]

toplam_gelir = 0


def urunleri_listele():
    for urun in urunler:
        print(f"{urun[0]} - {urun[1]} TL - {urun[2]} adet")
        if urun[2] < 5:
            print("Kritik stok")


def satis_yap():
    global toplam_gelir

    ad = input("Ürün adı: ")

    try:
        adet = int(input("Satış miktarı: "))
    except ValueError:
        print("Geçersiz satış miktarı!")
        return 0

    for urun in urunler:
        if urun[0].lower() == ad.lower():
            if 0 < adet <= urun[2]:
                urun[2] -= adet
                satis_tutari = adet * urun[1]
                toplam_gelir += satis_tutari
                print("Satış başarılı.")
                return satis_tutari

            print("Geçersiz miktar veya yetersiz stok!")
            return 0

    print("Ürün bulunamadı!")
    return 0


def rapor_olustur():
    with open("rapor.txt", "w", encoding="utf-8") as dosya:
        dosya.write("MARKET SATIS RAPORU\n\n")

        for urun in urunler:
            dosya.write(f"{urun[0]}: {urun[2]} adet kaldi\n")

        dosya.write(f"\nToplam gelir: {toplam_gelir} TL\n")

    print("Rapor olusturuldu.")


urunleri_listele()

gelir = satis_yap()
print("Satış tutarı:", gelir)

rapor_olustur()
