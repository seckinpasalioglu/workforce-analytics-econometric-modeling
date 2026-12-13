# Workforce Analytics & Econometric Modeling
### Data-Driven HR Analytics: Workforce Modeling and Econometric Strategies (Python Scripts & Datasets)

[🇬🇧 English Overview & Guide](#-english-overview--guide) | [🇹🇷 Türkçe Kullanım Rehberi](#-türkçe-kullanım-rehberi)

---

## 🇬🇧 English Overview & Guide

This cloud-based open-access repository hosts the advanced **econometric models**, **AI simulations**, **Excel templates**, and **live Python scripts (.py)** featured in the book *"Data-Driven HR Analytics: Workforce Modeling and Econometric Strategies"*.

* **Access All English Scripts & Sample Excel Data:** Open the **[`English_Edition/`](./English_Edition)** folder above to view or download all **45 Applied Operational Cases**, **Chapter 12 Econometric Models**, and the ready-to-use **`company_data.xlsx`** template (or click the green **`<> Code`** button at the top right and select **`Download ZIP`**).

### How to Run in Google Colab (Zero Installation)
You do not need to modify the internal logic of the Python scripts:
1. **Test Immediately with Built-In Data:** Copy any `.py` script from the [`English_Edition/`](./English_Edition) folder into a free [Google Colab](https://google.com) notebook notebook and press **Run (▶️)** to reproduce the exact benchmark results from the book.
2. **Analyze Your Own Company Data:** Save your Excel file as **`company_data.xlsx`** and upload it via the **folder icon** on the left sidebar of Google Colab before pressing **Run (▶️)**.

> *💡 Practical Tips & Common Pitfalls*
> * **File Extension:** If file extensions are hidden on your computer, name the file `company_data` instead of `company_data.xlsx` (otherwise it saves as `company_data.xlsx.xlsx` and will not be recognized).
> * **Row 1 Header Rule:** Place your column headers strictly in **Row 1** of the Excel sheet using standard ASCII characters without spaces or parentheses (e.g., `Training_Hours`). Leave no blank rows or titles above Row 1.
> * **Numbers Only:** Enter pure numeric values in data cells without text units (e.g., enter `30` instead of `30 hours`).
> * **Temporary Colab Storage:** Uploaded Excel files are automatically cleared when a Google Colab session closes for security; re-upload `company_data.xlsx` when starting a new session.

### 🗂️ Chapter 12 Core Econometric Models (English Edition)

| Book Case No. | Analytical Model & Strategic Topic | Live Python Script (.py) |
| :--- | :--- | :--- |
| *Case 12.2.1* | DPLAM Parabolic Surveillance & Productivity Optimization | [View Script](English_Edition/Case_12_2_1_DPLAM_Parabolic_Optimization.py) |
| *Case 12.2.2* | TEDID Difference-in-Differences Training ROI Analysis | [View Script](English_Edition/Case_12_2_2_TEDID_Training_ROI_DiD.py) |
| *Case 12.2.3* | Cox Proportional Hazards Pay Inequity & Survival Risk | [View Script](English_Edition/Case_12_2_3_Cox_Hazards_Pay_Inequity.py) |
| *Case 12.3.1* | Workforce Managers' Index (WMI) Macro Modeling | [View Script](English_Edition/Case_12_3_1_WMI_Workforce_Managers_Index.py) |
| *Case 12.3.2* | HR-Laffer Curve & Toxic Surveillance Threshold | [View Script](English_Edition/Case_12_3_2_HR_Laffer_Curve_Threshold.py) |
| *Section 12.4* | Methodological Control Matrix & 100-Branch Master Dashboard | [View Script](English_Edition/Case_12_4_Methodological_Control_Matrix.py) |

---

## 🇹🇷 Türkçe Kullanım Rehberi

ÖNEMLİ KULLANIM KILAVUZU (Lütfen Uygulamadan Önce Okuyunuz)
Python kodlarının içine müdahale etmenize gerek yoktur. Modelleri:
1. Hiç Excel yüklemeden doğrudan test etmek için iki farklı şekilde çalıştırabilirsiniz: Kodların içinde kitabımızdaki örnek veri setleri hazır tanımlıdır; doğrudan Oynat (▶️) tuşuna basarak kitaptaki sonuçları anında görebilirsiniz.
2. Kendi şirket verinizi analiz etmek için: Excel dosyanızın adını ilgili vaka bölümünde belirtilen isimle (örneğin dplam_veri.xlsx, tedid_veri.xlsx) veya sirket_verisi.xlsx olarak kaydedip Google Colab sol menüsüne yüklemeniz yeterlidir.

> *💡 Sık Karşılaşılan Hatalar ve Pratik Çözümler (İpuçları)*
> * *Dosya Adı Uzantısı:* Bilgisayarınızda Excel uzantıları gizliyse, dosyayı kaydederken adını sirket_verisi.xlsx yerine sadece *sirket_verisi* olarak yazın (aksi halde sirket_verisi.xlsx.xlsx oluşur ve sistem dosyayı bulamaz).
> * *1. Satır Kuralı:* Sütun başlıklarınız mutlaka Excel'in *en üstteki 1. satırında* yer almalıdır; üstünde boş satır veya tablo başlığı bırakmayın.
> * *Sadece Rakam Girin:* Veri hücrelerinin içine birim yazmayın (örneğin 30 saat yerine sadece 30 yazın).
> * *Colab Geçici Depolama:* Google Colab sayfasını kapatıp tekrar açtığınızda sol menüye yüklediğiniz Excel dosyası güvenlik gereği silinir; her yeni oturumda dosyayı sol klasör menüsünden tekrar yüklemeniz gerekir.

Bu bulut tabanlı açık erişim kütüphanesi, **"Veri Odaklı İK Analitiği: İş Gücü Modellemesi ve Ekonometrik Stratejiler"** kitabımızda yer alan tüm ileri düzey ekonometrik modellerin, yapay zeka simülasyonlarının canlı şablonlarını ve büyük veri egzersiz setlerini barındırmaktadır.

### 🗂️ Fonksiyonel Model ve Excel Egzersiz İndeksi

Aşağıdaki tablodan, arka plandaki büyük veri simülasyonunu koşturan Python kodlarını (.py) görüntüleyebilirsiniz:

| Kitap Vaka No | Analitik Model ve Proje Konusu | Canlı Python Kodu (.py) |
| :--- | :--- | :--- |
| *Vaka 12.2.1* | DPLAM Parabolik Gözetim ve Verimlilik Optimizasyonu | [Kodu görüntüle](Vaka_12_2_1_DPLAM_Analizi.py) |
| *Vaka 12.2.2* | TEDID Farkların Farkı Regresyonu ve Eğitim ROI Analizi | [Kodu görüntüle](Vaka_12_2_2_TEDID_Egitim_ROI_Analizi.py) |
| *Vaka 12.2.3* | Cox Proportional Hazards Modeli ile Ücret Adaletsizliği | [Kodu görüntüle](Vaka_12_2_3_Cox_Hazards_Ucret_Adaletsizligi.py) |
| *Vaka 12.3.1* | Küresel İş Gücü Duyarlılık ve Genişleme Endeksi (WMI) Modellemesi | [Kodu görüntüle](Vaka_12_3_1_WMI_Modellemesi.py) |
| *Vaka 12.3.2* | İK-Laffer Eğrisi ve Toksik Gözetim Sınırının Belirlenmesi | [Kodu görüntüle](Vaka_12_3_2_IK_Laffer_Egrisi.py) |
| *Bölüm 12.4* | Metodolojik Özet ve 100 Şubelik Ana Kumanda Masası | [Kodu görüntüle](Vaka_12_4_Metodoloji_Matrisi_Ana_Kumanda_Masasi.py) |

### 🛠️ Nasıl Kullanılır?
1. Algoritmaların holding ölçeğindeki büyük veri simülasyon kodlarına erişmek için **Canlı Python Kodu** linklerine tıklayarak kaynak kodları kopyalayabilir ve Google Colab üzerinde tek tıkla koşturabilirsiniz.

---

## Lisans / License

Bu depodaki Python betikleri, veri simülasyon kodları ve Excel şablonları *MIT Lisansı* kapsamında açık kaynak olarak sunulmaktadır. Yasal metnin tamamı için ana dizindeki LICENSE dosyasına bakabilirsiniz.

The Python scripts, data simulation codes, and Excel templates in this repository are provided under the *MIT License*. Please see the LICENSE file in the root directory for the full legal text.

