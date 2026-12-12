# Görsel Veri Temsili ve Piksel Sanatı (PPM Formatında Görsel Üretici)

**Ders:** BLM101 - Bilgisayar Mühendisliğine Giriş  
**Ad Soyad:** Melisa Nisa Tuncer  
**Öğrenci Numarası:** 26360859041  
**GitHub Repo:** BLM101_26360859041_MelisaNisaTuncer  

## Proje Hakkında
Bu proje, BLM101 dersi kapsamında geliştirilmiştir. Kullanıcıdan alınan görsel boyutları, desen seçimi ve RGB renk değerlerine göre metin tabanlı `.ppm` (`P3`) formatında resim dosyası (`resim.ppm`) üreten bir Python uygulamasıdır.

## Gereksinimler ve Çalıştırma
* **Python Sürümü:** Python 3.x (Harici kütüphane gerektirmez, yalnızca standart Python fonksiyonları kullanılmıştır.)
* **Çalıştırma Adımları:**
  1. Repoyu bilgisayarınıza klonlayın veya indirin.
  2. Terminal veya komut istemini proje dizininde açın.
  3. Kaynak kodu çalıştırın:
     ```bash
     python kaynak/pixel_art_generator.py
     ```
  4. Konsoldaki adımları takip ederek genişlik, yükseklik, desen seçimi (`1`, `2` veya `3`) ve `R,G,B` formatında iki renk değeri girin.

## Algoritma ve Kod Yapısı
* **Kullanılan Fonksiyonlar:**
  * `sayi_al(mesaj)`: Kullanıcıdan `0`'dan büyük geçerli bir tam sayı alana kadar döngüyle girdi isteyen ve `ValueError` durumlarını yakalayan fonksiyon.
  * `renk_al(mesaj)`: Virgülle ayrılmış `R,G,B` değerlerini okuyup `0-255` aralığında tam sayı `(r, g, b)` demeti (tuple) olarak döndüren fonksiyon.
  * `satranc_deseni(genislik, yukseklik, renk1, renk2)`: `(satir + sutun) % 2 == 0` koşuluna göre iki rengi dönüşümlü yerleştirerek piksel matrisi oluşturan fonksiyon.
  * `cizgili_desen(genislik, yukseklik, renk1, renk2)`: `satir % 2 == 0` koşuluna göre yatay satırları iki farklı renkle boyayan fonksiyon.
  * `gradyan_deseni(genislik, yukseklik, renk1, renk2)`: Sütun konumuna göre hesaplanan `oran` (`sutun / (genislik - 1)`, genişlik `1` ise `0`) üzerinden `renk1` ile `renk2` arasında doğrusal renk geçişi üreten fonksiyon.
  * `ppm_kaydet(dosya_adi, genislik, yukseklik, pikseller)`: `P3`, `genislik yukseklik` ve `255` başlık satırlarını yazdıktan sonra iç içe döngülerle tüm piksellerin `R G B` değerlerini dosyaya kaydeden fonksiyon.
  * `main()`: Kullanıcıdan girdileri alan, seçilen desene göre ilgili fonksiyonu çağıran ve sonucu `resim.ppm` dosyasına kaydeden ana akış fonksiyonu.
* **Çalışma Mantığı:**
  1. Görselin genişlik ve yükseklik değerleri `sayi_al` ile pozitif tam sayı olarak alınır.
  2. Kullanıcıdan desen seçimi (`1- Satranç Tahtası`, `2- Yatay Çizgiler`, `3- Gradyan`) ve iki adet RGB rengi alınır.
  3. Seçilen desene göre `yukseklik` x `genislik` boyutunda `(r, g, b)` değerlerinden oluşan iki boyutlu piksel listesi üretilir.
  4. `ppm_kaydet` fonksiyonu bu listeyi ASCII tabanlı `P3` PPM formatında `resim.ppm` dosyasına yazar.
