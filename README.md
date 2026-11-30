# İstanbul canlı trafik indeksi besleyicisi

İBB'nin açık **Trafik İndeks Değeri** web servisini saatte bir okuyup iki dosya yazar:

- `canli.json`: son değer (şehir geneli `TI`, Anadolu `TI_An`, Avrupa `TI_Av`; 0–100) ve son 24 saatlik değerler.
- `gecmis/<yıl>.csv`: saatlik indeks geçmişi (`zaman`, `indeks`). Servis yalnız yaklaşık son 400 günü tutuyor; bu dosyalar geçmişi biriktirir.

Neden var: İBB servisi tarayıcıya CORS izni vermiyor, yani bir web sayfası değeri doğrudan okuyamıyor.
`raw.githubusercontent.com` CORS izni verdiği için sayfalar `canli.json`'u buradan okuyabilir:

```
https://raw.githubusercontent.com/mveyseldelibas/ibb-trafik-indeks/main/canli.json
```

Kullanan sayfa: [Türkiye 3B şehir demosu](https://huggingface.co/spaces/mvdelibas/turkiye-3b-sehir-demo), İstanbul trafik katmanındaki "Şimdi" seçeneği.
Güncelleme GitHub Actions ile her saat başını 7 geçe çalışır; GitHub zamanlanmış işleri gecikmeli çalıştırabilir.

**Kaynak ve lisans:** Veri © İstanbul Büyükşehir Belediyesi, [İBB Açık Veri Portalı](https://data.ibb.gov.tr/dataset/trafik-indeks-degeri-web-servisi),
[İBB Açık Veri Lisansı](https://data.ibb.gov.tr/license) (atıf şart). Kod MIT lisanslı. Bu depo İBB ile bağlantılı değildir; resmi canlı harita: https://uym.ibb.gov.tr/yharita6/

## English

Hourly feeder for Istanbul's public traffic index (IBB Open Data). It writes `canli.json` (latest city-wide, Asian-side and European-side
index, 0–100, plus the last 24 hours) and accumulates hourly history in `gecmis/<year>.csv`, because the source service only keeps about
400 days. The source does not send CORS headers, so browsers read the copy here through `raw.githubusercontent.com`.
Data © Istanbul Metropolitan Municipality, IBB Open Data License (attribution required). Code: MIT. Not affiliated with IBB.
