import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime, timedelta

# Hastane Sınıfı
class Hastane:
    def __init__(self, adi):
        self.adi = adi
        self.rezervasyonlar = []
        self.doktorlar = []
        self.hastalar = []

    def getRezervasyonlar(self):
        return self.rezervasyonlar

    def getDoktorlar(self):
        return self.doktorlar

    def getHastalar(self):
        return self.hastalar

    def rezervasyonEkle(self, hasta, doktor, tarih):
        self.rezervasyonlar.append((hasta, doktor, tarih))

    def doktorEkle(self, doktor):
        self.doktorlar.append(doktor)

    def hastaEkle(self, hasta):
        self.hastalar.append(hasta)


# Doktor Sınıfı
class Doktor:
    def __init__(self, isim, soyad, uzmanlik, email, sifre):
        self.isim = isim
        self.soyad = soyad
        self.uzmanlik = uzmanlik
        self.email = email
        self.sifre = sifre  # Şifre özelliği eklendi
        self.calisma_saatleri = "09:00-17:00"
        self.telefon = "N/A"

    def getIsim(self):
        return self.isim

    def getSoyad(self):
        return self.soyad

    def getCalismaSaatleri(self):
        return self.calisma_saatleri

    def setCalismaSaatleri(self, saatler):
        self.calisma_saatleri = saatler

# Hasta Sınıfı
class Hasta:
    def __init__(self, isim, soyad, email, sifre):
        self.isim = isim
        self.soyad = soyad
        self.email = email
        self.sifre = sifre

    def getIsim(self):
        return self.isim

    def getSoyad(self):
        return self.soyad

# Yönetici Sınıfı
class Yonetici:
    def __init__(self, email, sifre):
        self.email = email
        self.sifre = sifre

    def getEmail(self):
        return self.email
# Kullanıcı Paneli Sınıfı
class KullaniciPaneli:
    def __init__(self, hastane):
        self.hastane = hastane
        self.window = tk.Tk()
        self.window.title("Kullanıcı Girişi")
        self.window.geometry("400x400")
        self.kullanici_turu = None
        self.yonetici = Yonetici("yonetici@gmail.com", "123")

        self.giris_ekrani()

    def giris_ekrani(self):
        """Kullanıcı giriş ekranı."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Kullanıcı Türü Seçin:", font=("Arial", 12)).pack(pady=10)

        tk.Button(self.window, text="Hasta", command=lambda: self.kullanici_turu_sec("hasta"), font=("Arial", 12)).pack(pady=5)
        tk.Button(self.window, text="Doktor", command=lambda: self.kullanici_turu_sec("doktor"), font=("Arial", 12)).pack(pady=5)
        tk.Button(self.window, text="Yönetici", command=lambda: self.kullanici_turu_sec("yonetici"),font=("Arial", 12)).pack(pady=5)
    def kullanici_turu_sec(self, tur):
        self.kullanici_turu = tur
        if tur == "hasta":
            self.hasta_giris_ekrani()
        elif tur == "doktor":
            self.doktor_giris_ekrani()
        elif tur == "yonetici":
            self.yonetici_giris_ekrani()

    def hasta_giris_ekrani(self):
        """Hasta giriş ekranı."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Hasta Giriş", font=("Arial", 12)).pack(pady=10)

        tk.Label(self.window, text="E-posta:", font=("Arial", 12)).pack(pady=5)
        self.email_entry = tk.Entry(self.window, font=("Arial", 12))
        self.email_entry.pack(pady=5)

        tk.Label(self.window, text="Şifre:", font=("Arial", 12)).pack(pady=5)
        self.password_entry = tk.Entry(self.window, show="*", font=("Arial", 12))
        self.password_entry.pack(pady=5)

        tk.Button(self.window, text="Giriş Yap", command=self.hasta_giris_yap, font=("Arial", 12)).pack(pady=10)
        tk.Button(self.window, text="Kayıt Ol", command=self.kayit_ol_ekrani, font=("Arial", 12)).pack(pady=5)

    def doktor_giris_ekrani(self):
        """Doktor giriş ekranı."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Doktor Giriş", font=("Arial", 12)).pack(pady=10)

        tk.Label(self.window, text="E-posta:", font=("Arial", 12)).pack(pady=5)
        self.doktor_email_entry = tk.Entry(self.window, font=("Arial", 12))
        self.doktor_email_entry.pack(pady=5)

        tk.Label(self.window, text="Şifre:", font=("Arial", 12)).pack(pady=5)
        self.doktor_password_entry = tk.Entry(self.window, show="*", font=("Arial", 12))
        self.doktor_password_entry.pack(pady=5)

        tk.Button(self.window, text="Giriş Yap", command=self.doktor_giris_yap, font=("Arial", 12)).pack(pady=10)

    def yonetici_giris_ekrani(self):
        """Yönetici giriş ekranı."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Yönetici Giriş", font=("Arial", 12)).pack(pady=10)

        tk.Label(self.window, text="E-posta:", font=("Arial", 12)).pack(pady=5)
        self.yonetici_email_entry = tk.Entry(self.window, font=("Arial", 12))
        self.yonetici_email_entry.pack(pady=5)

        tk.Label(self.window, text="Şifre:", font=("Arial", 12)).pack(pady=5)
        self.yonetici_password_entry = tk.Entry(self.window, show="*", font=("Arial", 12))
        self.yonetici_password_entry.pack(pady=5)

        tk.Button(self.window, text="Giriş Yap", command=self.yonetici_giris_yap, font=("Arial", 12)).pack(pady=10)
    def kayit_ol_ekrani(self):
        """Kayıt ol ekranı."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Kayıt Ol", font=("Arial", 12)).pack(pady=10)

        tk.Label(self.window, text="Ad:", font=("Arial", 12)).pack(pady=5)
        self.ad_entry = tk.Entry(self.window, font=("Arial", 12))
        self.ad_entry.pack(pady=5)

        tk.Label(self.window, text="Soyad:", font=("Arial", 12)).pack(pady=5)
        self.soyad_entry = tk.Entry(self.window, font=("Arial", 12))
        self.soyad_entry.pack(pady=5)

        tk.Label(self.window, text="E-posta:", font=("Arial", 12)).pack(pady=5)
        self.kayit_email_entry = tk.Entry(self.window, font=("Arial", 12))
        self.kayit_email_entry.pack(pady=5)

        tk.Label(self.window, text="Şifre:", font=("Arial", 12)).pack(pady=5)
        self.kayit_password_entry = tk.Entry(self.window, show="*", font=("Arial", 12))
        self.kayit_password_entry.pack(pady=5)

        tk.Label(self.window, text="Şifre Onayı:", font=("Arial", 12)).pack(pady=5)
        self.kayit_password_confirm_entry = tk.Entry(self.window, show="*", font=("Arial", 12))
        self.kayit_password_confirm_entry.pack(pady=5)

        tk.Button(self.window, text="Kayıt Ol ve Devam Et", command=self.kayit_yap_ve_devam_et,
                  font=("Arial", 12)).pack(pady=10)

    def kayit_yap_ve_devam_et(self):
        ad = self.ad_entry.get()
        soyad = self.soyad_entry.get()
        email = self.kayit_email_entry.get()
        sifre = self.kayit_password_entry.get()
        sifre_onay = self.kayit_password_confirm_entry.get()

        if not ad or not soyad or not email or not sifre or not sifre_onay:
            messagebox.showerror("Hata", "Lütfen tüm alanları doldurun.")
            return

        if sifre != sifre_onay:
            messagebox.showerror("Hata", "Şifreler uyuşmuyor.")
            return

        yeni_hasta = Hasta(ad, soyad, email, sifre)
        self.hastane.hastaEkle(yeni_hasta)
        messagebox.showinfo("Başarılı", "Kayıt işlemi başarılı! Giriş yapabilirsiniz.")

        self.hasta_giris_ekrani()

    def hasta_giris_yap(self):
        """Hasta giriş yapma simülasyonu."""
        email = self.email_entry.get()
        password = self.password_entry.get()

        mevcut_hasta = next(
            (hasta for hasta in self.hastane.getHastalar() if hasta.email == email and hasta.sifre == password), None)

        if mevcut_hasta:
            self.current_hasta = mevcut_hasta
            self.hasta_paneli()  # Hasta paneline geçiş yap
        else:
            messagebox.showerror("Hata", "Geçersiz e-posta veya şifre.")

    def doktor_giris_yap(self):
        """Doktor giriş yapma simülasyonu."""
        email = self.doktor_email_entry.get()
        password = self.doktor_password_entry.get()

        mevcut_doktor = next(
            (doktor for doktor in self.hastane.getDoktorlar() if doktor.email == email and doktor.sifre == password),
            None)

        if mevcut_doktor:
            self.current_doktor = mevcut_doktor
            self.doktor_paneli()
        else:
            messagebox.showerror("Hata", "Geçersiz e-posta veya şifre.")

    def yonetici_giris_yap(self):
        """Yönetici giriş yapma simülasyonu."""
        email = self.yonetici_email_entry.get()
        password = self.yonetici_password_entry.get()

        if email == self.yonetici.getEmail() and password == self.yonetici.sifre:
            self.yonetici_paneli()
        else:
            messagebox.showerror("Hata", "Geçersiz e-posta veya şifre.")



    def yonetici_paneli(self):
        """Yönetici paneli."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Yönetici Paneli", font=("Arial", 12)).pack(pady=10)

        tk.Button(self.window, text="Tüm Hastaları Görüntüle", command=self.hastalarimi_goruntule,
                  font=("Arial", 12)).pack(pady=5)
        tk.Button(self.window, text="Tüm Doktorları Görüntüle", command=self.doktorlarimi_goruntule,
                  font=("Arial", 12)).pack(pady=5)
        tk.Button(self.window, text="Tüm Randevuları Görüntüle", command=self.randevularimi_goruntule_yonetici,
                  font=("Arial", 12)).pack(pady=5)

    def hastalarimi_goruntule(self):
        """Tüm hastaları görüntüle."""
        hastalar = self.hastane.getHastalar()
        if not hastalar:
            messagebox.showinfo("Hastalar", "Hiçbir hasta bulunmamaktadır.")
            return

        hasta_listesi = "\n".join([f"{hasta.getIsim()} {hasta.getSoyad()} - {hasta.email}" for hasta in hastalar])
        messagebox.showinfo("Hastalar", hasta_listesi)

    def doktorlarimi_goruntule(self):
        """Tüm doktorları görüntüle."""
        doktorlar = self.hastane.getDoktorlar()
        if not doktorlar:
            messagebox.showinfo("Doktorlar", "Hiçbir doktor bulunmamaktadır.")
            return

        doktor_listesi = "\n".join(
            [f"{doktor.getIsim()} {doktor.getSoyad()} - {doktor.uzmanlik}" for doktor in doktorlar])
        messagebox.showinfo("Doktorlar", doktor_listesi)

    def randevularimi_goruntule_yonetici(self):
        """Tüm randevuları görüntüle."""
        randevular = self.hastane.getRezervasyonlar()
        if not randevular:
            messagebox.showinfo("Randevular", "Hiçbir randevu bulunmamaktadır.")
            return

        randevu_listesi = "\n".join(
            [f"Hasta: {r[0].getIsim()} {r[0].getSoyad()}, Doktor: {r[1].getIsim()} {r[1].getSoyad()}, Tarih: {r[2]}" for
             r in randevular])
        messagebox.showinfo("Randevular", randevu_listesi)

    def hasta_paneli(self):
        """Hasta paneli."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text=f"Hoşgeldiniz, {self.current_hasta.getIsim()} {self.current_hasta.getSoyad()}",
                 font=("Arial", 12)).pack(pady=10)

        tk.Button(self.window, text="Randevu Al", command=self.randevu_al, font=("Arial", 12)).pack(pady=10)
        tk.Button(self.window, text="Randevularım", command=self.randevularimi_goruntule, font=("Arial", 12)).pack(
            pady=10)
    def doktor_paneli(self):
        """Doktor paneli."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text=f"Doktor Paneli - Hoşgeldiniz, {self.current_doktor.getIsim()} {self.current_doktor.getSoyad()}",
                 font=("Arial", 12)).pack(pady=10)

        tk.Button(self.window, text="Randevularım", command=self.randevularimi_goruntule_doktor, font=("Arial", 12)).pack(pady=10)
        tk.Button(self.window, text="Profilim", command=self.profilim, font=("Arial", 12)).pack(pady=10)

    def randevu_al(self):
        """Randevu alma ekranı."""
        doktorlar = self.hastane.getDoktorlar()
        doktor_isimleri = [f"{d.getIsim()} {d.getSoyad()} - {d.uzmanlik}" for d in doktorlar]

        secim = simpledialog.askstring("Doktor Seçimi", "Bir doktor seçin:\n" + "\n".join(doktor_isimleri))

        secilen_doktor = next((d for d in doktorlar if f"{d.getIsim()} {d.getSoyad()}" in secim), None)
        if not secilen_doktor:
            messagebox.showerror("Hata", "Geçersiz seçim.")
            return

        tarih = simpledialog.askstring("Tarih Seçimi", "Randevu tarihi ve saati (örn: 2025-01-20 14:00):")
        if not tarih:
            messagebox.showerror("Hata", "Geçerli bir tarih girin.")
            return

        self.hastane.rezervasyonEkle(self.current_hasta, secilen_doktor, tarih)
        messagebox.showinfo("Başarılı", "Randevunuz başarıyla alındı.")

    def randevularimi_goruntule(self):
        """Mevcut randevuları görüntüle."""
        randevular = [r for r in self.hastane.getRezervasyonlar() if r[0] == self.current_hasta]

        if not randevular:
            messagebox.showinfo("Randevular", "Hiçbir randevunuz bulunmamaktadır.")
            return

        randevu_listesi = "\n".join([f"Doktor: {r[1].getIsim()} {r[1].getSoyad()}, Saat: {r[2]}" for r in randevular])
        messagebox.showinfo("Randevular", randevu_listesi)

    def randevularimi_goruntule_doktor(self):
        """Doktorun randevularını görüntüle."""
        bugun = datetime.now().date()
        randevular = [r for r in self.hastane.getRezervasyonlar() if r[1] == self.current_doktor and datetime.strptime(r[2], "%Y-%m-%d %H:%M").date() == bugun]

        if not randevular:
            messagebox.showinfo("Randevular", "Bugün için randevunuz bulunmamaktadır.")
            return

        randevu_listesi = "\n".join([f"Hasta: {r[0].getIsim()} {r[0].getSoyad()}, Saat: {r[2]}" for r in randevular])
        messagebox.showinfo("Bugünkü Randevular", randevu_listesi)

    def profilim(self):
        """Doktorun profilini güncelleme."""
        for widget in self.window.winfo_children():
            widget.destroy()

        tk.Label(self.window, text="Profilim", font=("Arial", 12)).pack(pady=10)

        tk.Label(self.window, text="Uzmanlık:", font=("Arial", 12)).pack(pady=5)
        self.uzmanlik_entry = tk.Entry(self.window, font=("Arial", 12))
        self.uzmanlik_entry.insert(0, self.current_doktor.uzmanlik)
        self.uzmanlik_entry.pack(pady=5)

        tk.Label(self.window, text="Çalışma Saatleri:", font=("Arial", 12)).pack(pady=5)
        self.calisma_saatleri_entry = tk.Entry(self.window, font=("Arial", 12))
        self.calisma_saatleri_entry.insert(0, self.current_doktor.getCalismaSaatleri())
        self.calisma_saatleri_entry.pack(pady=5)

        tk.Button(self.window, text="Güncelle", command=self.profil_guncelle, font=("Arial", 12)).pack(pady=10)

    def profil_guncelle(self):
        """Doktor profilini güncelleme işlemi."""
        uzmanlik = self.uzmanlik_entry.get()
        calisma_saatleri = self.calisma_saatleri_entry.get()

        self.current_doktor.uzmanlik = uzmanlik
        self.current_doktor.setCalismaSaatleri(calisma_saatleri)

        messagebox.showinfo("Başarılı", "Profil güncelleme işlemi başarılı.")

    def sifremi_unuttum(self):
        """Şifre sıfırlama işlemi simülasyonu."""
        messagebox.showinfo("Şifremi Unuttum", "Şifre sıfırlama işlemi burada yapılacak.")

# Uygulamanın başlatılması
hastane = Hastane("Örnek Hastane")
doktor1 = Doktor("Ahmet", "Yılmaz", "Dahiliye", "ahmetyılmaz@gmail.com", "123")
doktor2 = Doktor("Ayşe", "Demir", "Cerrah", "aysedemir@gmail.com", "123")

hastane.doktorEkle(doktor1)
hastane.doktorEkle(doktor2)

hastane.hastaEkle(Hasta("Ali", "Veli", "aliveli@gmail.com", "123"))
hastane.hastaEkle(Hasta("Ayşe", "Yılmaz", "ayseyılmaz@gmail.com", "123"))
yonetici = Yonetici("yonetici@gmail.com", "123")

app = KullaniciPaneli(hastane)
app.window.mainloop()