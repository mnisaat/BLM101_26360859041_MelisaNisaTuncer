# PIXEL ART GENERATOR
# PPM (P3) formatinda metin tabanli gorsel olusturma projesi

def sayi_al(mesaj):
    # Kullanicidan sifirdan buyuk gecerli bir tam sayi alir
    while True:
        try:
            sayi = int(input(mesaj))
            if sayi > 0:
                return sayi
            else:
                print("Lutfen sifirdan buyuk bir sayi girin.")
        except ValueError:
            # Giris tam sayiya donusturulemezse kullaniciyi uyarip tekrar sorar
            print("Lutfen gecerli bir tam sayi girin.")


def renk_al(mesaj):
    # Kullanicidan "R,G,B" biciminde 0-255 araliginda renk degerleri alir
    while True:
        try:
            degerler = input(mesaj)
            renk = degerler.split(",")

            # Tam olarak 3 kanal (Red, Green, Blue) girilmis olmali
            if len(renk) != 3:
                print("Uc deger girmelisiniz: R,G,B")
                continue

            r = int(renk[0].strip())
            g = int(renk[1].strip())
            b = int(renk[2].strip())

            # Her kanal 0 ile 255 arasindaysa RGB demeti olarak dondurur
            if 0 <= r <= 255 and 0 <= g <= 255 and 0 <= b <= 255:
                return (r, g, b)

            print("RGB degerleri 0 ile 255 arasinda olmali.")
        except ValueError:
            print("Lutfen RGB degerlerini sayi olarak girin.")


def satranc_deseni(genislik, yukseklik, renk1, renk2):
    # Satir ve sutun indekslerinin toplaminin tek/cift olmasina gore satranc deseni uretir
    pikseller = []
    for satir in range(yukseklik):
        satir_pikselleri = []
        for sutun in range(genislik):
            if (satir + sutun) % 2 == 0:
                satir_pikselleri.append(renk1)
            else:
                satir_pikselleri.append(renk2)
        pikseller.append(satir_pikselleri)
    return pikseller


def cizgili_desen(genislik, yukseklik, renk1, renk2):
    # Cift satirlar icin renk1, tek satirlar icin renk2 kullanarak yatay cizgiler olusturur
    pikseller = []
    for satir in range(yukseklik):
        satir_pikselleri = []
        for sutun in range(genislik):
            if satir % 2 == 0:
                satir_pikselleri.append(renk1)
            else:
                satir_pikselleri.append(renk2)
        pikseller.append(satir_pikselleri)
    return pikseller


def gradyan_deseni(genislik, yukseklik, renk1, renk2):
    # Soldan saga dogru renk1 degerinden renk2 degerine kademeli gecis (gradyan) uretir
    pikseller = []
    for satir in range(yukseklik):
        satir_pikselleri = []
        for sutun in range(genislik):
            # Genislik 1 ise sifira bolme hatasini onlemek icin oran 0 alinir
            if genislik == 1:
                oran = 0
            else:
                oran = sutun / (genislik - 1)

            # Her RGB kanalini oran kadar ileri tasiyip tam sayiya cevirir
            r = int(renk1[0] + (renk2[0] - renk1[0]) * oran)
            g = int(renk1[1] + (renk2[1] - renk1[1]) * oran)
            b = int(renk1[2] + (renk2[2] - renk1[2]) * oran)
            satir_pikselleri.append((r, g, b))
        pikseller.append(satir_pikselleri)
    return pikseller


def ppm_kaydet(dosya_adi, genislik, yukseklik, pikseller):
    # P3 baslik bilgilerini ve tum piksellerin RGB degerlerini .ppm dosyasina yazar
    with open(dosya_adi, "w", encoding="utf-8") as dosya:
        dosya.write("P3\n")
        dosya.write(str(genislik) + " " + str(yukseklik) + "\n")
        dosya.write("255\n")

        for satir in pikseller:
            for piksel in satir:
                dosya.write(
                    str(piksel[0]) + " " +
                    str(piksel[1]) + " " +
                    str(piksel[2]) + "\n"
                )


def main():
    # Kullanicidan boyut, desen ve renk bilgilerini alip .ppm dosyasini olusturur
    print("=== PIXEL ART GENERATOR ===")
    genislik = sayi_al("Gorselin genisligini girin: ")
    yukseklik = sayi_al("Gorselin yuksekligini girin: ")

    print("\nDesen Secenekleri:")
    print("1 - Satranc Tahtasi")
    print("2 - Yatay Cizgiler")
    print("3 - Gradyan")

    secim = input("Desen seciminizi yapin: ")
    if secim not in ["1", "2", "3"]:
        print("Gecersiz secim!")
        return

    renk1 = renk_al("Birinci rengi girin (R,G,B): ")
    renk2 = renk_al("Ikinci rengi girin (R,G,B): ")

    # Secilen desene gore piksel matrisini olusturur
    if secim == "1":
        pikseller = satranc_deseni(genislik, yukseklik, renk1, renk2)
    elif secim == "2":
        pikseller = cizgili_desen(genislik, yukseklik, renk1, renk2)
    else:
        pikseller = gradyan_deseni(genislik, yukseklik, renk1, renk2)

    ppm_kaydet("resim.ppm", genislik, yukseklik, pikseller)
    print("\nGorsel basariyla olusturuldu!")
    print("Dosya adi: resim.ppm")


if __name__ == "__main__":
    main()
