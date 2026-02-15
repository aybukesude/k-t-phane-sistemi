class Kitap:
    def __init__(self, ad, yazar, yil):
        self.ad = ad
        self.yazar = yazar
        self.yil = yil

    def __str__(self):
        return f"{self.ad} - {self.yazar} ({self.yil})"


class Kutuphane:
    def __init__(self):
        self.kitaplar = []

    def kitap_ekle(self, kitap):
        self.kitaplar.append(kitap)
        print(f"\n'{kitap.ad}' adlı kitap başarıyla kütüphaneye eklendi.")

    def kitap_sil(self, ad):
        for kitap in self.kitaplar:
            if kitap.ad.lower() == ad.lower():
                self.kitaplar.remove(kitap)
                print(f"\n'{ad}' başarıyla silindi.")
                return
        print(f"\n'{ad}' kütüphanede bulunamadı.")

    def kitap_bul_isim(self, ad):
        bulunan_kitaplar = []
        for kitap in self.kitaplar:
            if ad.lower() in kitap.ad.lower():
                bulunan_kitaplar.append(kitap)
        if bulunan_kitaplar:
            print("\nBulunan kitaplar:")
            for kitap in bulunan_kitaplar:
                print(f"- {kitap}")
        else:
            print(f"\n'{ad}' adında bir kitap bulunamadı.")

    def kitap_bul_yazar(self, yazar):
        bulunan_kitaplar = []
        for kitap in self.kitaplar:
            if yazar.lower() in kitap.yazar.lower():
                bulunan_kitaplar.append(kitap)
        if bulunan_kitaplar:
            print("\nBu yazara ait bulunan kitaplar:")
            for kitap in bulunan_kitaplar:
                print(f"- {kitap}")
        else:
            print(f"\n'{yazar}' adlı yazara ait bir kitap bulunamadı.")

    def kitaplari_listele(self):
        if self.kitaplar:
            print("\nKütüphanedeki kitaplar:")
            for kitap in self.kitaplar:
                print(f"Kitap Adı: {kitap.ad}, Yazar: {kitap.yazar}, Yayın Yılı: {kitap.yil}")
        else:
            print("\nKütüphane şu anda boş.")


def main():
    kutuphane = Kutuphane()

    print("Program başladı!")

    while True:
        secim = input("\n--- Kütüphane Yönetim Sistemi ---\n1. Kitap Ekle\n2. Kitap Sil\n3. Kitap Ara (İsim ile)\n4. Kitap Ara (Yazar ile)\n5. Tüm Kitapları Listele\n6. Çıkış\nLütfen bir işlem seçin (1-6): ")

        if secim == "1":
            ad = input("Kitap adı: ")
            yazar = input("Yazar: ")
            yil = input("Yayın yılı: ")
            yeni_kitap = Kitap(ad, yazar, yil)
            kutuphane.kitap_ekle(yeni_kitap)

        elif secim == "2":
            ad = input("Silmek istediğiniz kitabın adı: ")
            kutuphane.kitap_sil(ad)

        elif secim == "3":
            ad = input("Aramak istediğiniz kitabın adı: ")
            kutuphane.kitap_bul_isim(ad)

        elif secim == "4":
            yazar = input("Aramak istediğiniz yazarın adı: ")
            kutuphane.kitap_bul_yazar(yazar)

        elif secim == "5":
            kutuphane.kitaplari_listele()

        elif secim == "6":
            print("\nKütüphane Yönetim Sisteminden çıkılıyor...")
            break

        else:
            print("\nGeçersiz seçim! Lütfen 1 ile 6 arasında bir sayı girin.")



main()
