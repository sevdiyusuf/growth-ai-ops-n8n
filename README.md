# 🚀 Growth Automation & AI Ops Pipeline

Bu proje, Konuşarak Öğren "Growth Automation & AI Ops Intern" pozisyonu case study'si için hazırlanmış uçtan uca bir B2B Outbound Lead Generation sistemidir. 

Amacımız sadece veri kazımak değil; veriyi AI ile anlamlandırmak, lead scoring yapmak ve hyper-personalized (tamamen kişiselleştirilmiş) outreach kampanyaları kurgulamaktır.

## 🛠️ Mimari ve Kullanılan Teknolojiler (Tech Stack)

* **Veri Toplama (Scraping):** Python, Apify (Google X-Ray Search for LinkedIn)
* **Otomasyon Motoru (Workflow):** n8n
* **Yapay Zeka (Enrichment & Copywriting):** OpenAI (GPT-4o-mini)
* **Veritabanı ve CRM:** Airtable

## ⚙️ Sistem Nasıl Çalışıyor?

Sistem 3 ana fazdan oluşmaktadır:

### 1. Veri Kazıma (Data Extraction)
LinkedIn'in anti-bot sistemlerine ve rate-limit engellerine takılmamak adına, doğrudan tarayıcı otomasyonu yerine **Google Dorking (X-Ray Search)** stratejisi kullanılmıştır. `step1_scraper.py` scripti, Apify üzerinden Türkiye'deki HR profesyonellerinin LinkedIn profillerini çeker ve Pandas ile kopyaları temizleyerek CSV formatına getirir.

### 2. AI Lead Enrichment & Scoring (n8n Pipeline)
Airtable'a düşen ham veriler n8n trigger'ı ile sıraya alınır.
* **OpenAI Node 1:** Kişinin ham profil açıklamasını analiz eder; çalıştığı sektörü, şirket büyüklüğünü ve İK süreçlerinde yaşadığı **Pain Point'i (Zorluğu)** tespit eder.
* **Code Node (Scoring):** Gelen JSON verisi parse edilir. Kişinin ünvanı (Director, Head vb.), şirket büyüklüğü ve potansiyeline göre algoritmik olarak bir **Lead Score** (0-100) hesaplanır.

### 3. Hyper-Personalized Outreach (AI Copywriting)
Sıradan, generic "Umarım iyisinizdir" taslakları yerine, ikinci bir **OpenAI Node** devreye girer. Adayın sektörüne ve tespit edilen Pain Point'ine özel olarak:
* Maksimum 300 karakterlik doğrudan çözüme odaklı bir LinkedIn DM
* 2 aşamalı (Cold Email ve Follow-up) bir mail zinciri üretilir ve Airtable CRM'e aktarılır.

## 🛡️ Deliverability & Ölçekleme (Bonus)
Bu sistemi günde 500+ mesaja ölçeklerken hesap güvenliğini sağlamak için:
* **LinkedIn Outreach:** AdsPower veya benzeri anti-detect browser'lar ile özel proxy/fingerprint yapılandırması gerektirir.
* **Email Deliverability:** Gönderici domain'lerde SPF, DKIM ve DMARC kayıtlarının yapılması ve IP warming süreçlerinin işletilmesi planlanmıştır. N8n üzerindeki mail gönderim nodelarına statik olmayan gecikmeler (random delay) eklenerek spam filtrelerinden kaçınılır.

## 📂 Dosyalar
* `step1_scraper.py`: X-Ray scraping kodları.
* `HR_Leads_Workflow.json`: n8n üzerine import edilebilir otomasyon mimarisi.
* `hr_leads_raw.csv`: Kazınmış örnek ham veri seti.
