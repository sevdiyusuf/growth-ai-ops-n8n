from apify_client import ApifyClient
import pandas as pd

# 1. API Token'ınızı buraya girin
APIFY_API_TOKEN = "apify_api_sLQUkJTGC3PRQgtPfv8bkMmNDmzd9R45yn2C"
client = ApifyClient(APIFY_API_TOKEN)

# 2. X-Ray Search için Arama Terimimiz (Google Dork)
# Türkiye'deki HR, IK ve Talent Acquisition kelimelerini içeren LinkedIn profillerini arıyoruz.
search_query = 'site:tr.linkedin.com/in/ "Human Resources" OR "HR" OR "Talent Acquisition" OR "İnsan Kaynakları"'

# Apify Actor ayarları
run_input = {
    "queries": search_query,
    "resultsPerPage": 100,
    "maxPagesPerQuery": 5, # 5 sayfa x 100 sonuç = Yaklaşık 500 lead hedefliyoruz
    "languageCode": "tr",
    "countryCode": "tr",
}

print("🚀 Apify tetikleniyor... Google üzerinden LinkedIn profilleri taranıyor. (Bu işlem 1-2 dakika sürebilir)")

# apify/google-search-scraper actor'ünü çağırıyoruz
run = client.actor("apify/google-search-scraper").call(run_input=run_input)

print("✅ Tarama tamamlandı! Veriler Apify sunucularından alınıyor...")

# 3. Sonuçları çekip işleme
dataset_items = client.dataset(run["defaultDatasetId"]).iterate_items()

leads = []
for item in dataset_items:
    if "organicResults" in item:
        for result in item["organicResults"]:
            url = result.get("url", "")
            title = result.get("title", "")
            description = result.get("description", "")

            # Sadece geçerli LinkedIn profil linklerini filtreliyoruz
            if "linkedin.com/in/" in url:
                # İsim bilgisini ham başlık içinden ayıklama denemesi
                name = title.split("-")[0].strip() if "-" in title else title.split("|")[0].strip()

                leads.append({
                    "Ad Soyad": name,
                    "LinkedIn URL": url,
                    "Ham Veri (Title)": title,
                    "Ham Veri (Description)": description
                })

# 4. Veriyi Pandas ile temizleyip CSV'ye kaydetme
df = pd.DataFrame(leads)

# Aynı kişileri (kopya verileri) URL'ye göre temizliyoruz
df.drop_duplicates(subset=["LinkedIn URL"], inplace=True) 

print(f"🎉 Toplam {len(df)} adet benzersiz HR profesyoneli bulundu!")

# Veriyi dışa aktar
df.to_csv("hr_leads_raw.csv", index=False, encoding="utf-8-sig")
print("📁 'hr_leads_raw.csv' dosyası başarıyla oluşturuldu. Step 1 Tamamlandı!")