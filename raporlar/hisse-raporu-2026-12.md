# Aylık Hisse Araştırma Raporu — Aralık 2026

**Tarih:** 1 Aralık 2026 · **Hazırlayan:** Claude (otomatik aylık görev)

> **Yatırım danışmanlığı değildir.** Bu rapor bilgi amaçlıdır. Getiri vaadi ya da kesin al/sat tavsiyesi içermez. 100x ve 1.000x senaryoları teorik hesaplardır ve **gerçekleşme olasılıkları çok düşüktür**. Bu şirketlerin çoğu zarar ediyor. Hisseleri sert düşebilir, sermaye artırımıyla sulanabilir ve sıfıra yaklaşabilir.

## Varsayımlar ve veri notları

- Bu, `raporlar/` klasöründeki ilk rapordur. Önceki sıralama olarak 28.11.2026 değerlendirmesi esas alındı (1 SATL, 2 POET, 3 RGTI, 4 LWLG). Önceki adil değer ve sıralama için 29.11.2026 listesi (`2026-11-29-siralama-ve-yeni`) kullanıldı.
- **Fiyat kaynakları:**
  - Yabancı hisseler: `prices/yabanci.json` (1.12.2026 11:34; çoğu fiyat 30.11 kapanışı).
  - BIST: `prices/bist.json` (30.11.2026).
  - Temel veriler: `prices/temel.json`, bu çalışma sırasında GitHub Actions ile yeniden çekildi (1.12.2026 11:34).
- **Kur:** Dolar raporlayan Londra şirketlerinde (Shell, Rio Tinto, Glencore, Fresnillo) HBK peniye 1 $ = 0,7577 £ kuruyla çevrildi. Bu, 29.11 hesabındaki kurdur; güncel kur güvenilir bir kaynaktan alınamadı. Fark küçük.
- **İzleme listesi dışındaki şirketler:** NVTS, BKSY, QUBT, RXRX, SERV ve AMSC'nin fiyatları web kaynaklarından alındı. Tarihleri tabloda yazıyor. AMSC'nin güncel fiyatı doğrulanamadı; 5.11.2026 fiyatı kullanıldı.
- **Adil değer çarpanları:** Önceki ay kullanılan sektör çarpanları aynen korundu. Bunlar Xylem 24, Cenergy 18, Mycronic 22, Rolls-Royce 24, Cohort 22, Southern Copper 18 ve Freeport 15'tir. Böylece aylar arasında kıyas yapılabilir.

---

## Özet

- **Yüksek potansiyel sıralaması:**
  1. **POET:** Nakdi (774 M$) piyasa değerinin (~0,70 milyar $) üstünde.
  2. **SATL:** Gelir hızla artıyor ve FAVÖK pozitif. Ancak sipariş birikimi azaldı ve Palantir sözleşmesi belirsiz.
  3. **BKSY (yeni aday):** Gelir +%118, düzeltilmiş FAVÖK pozitif, sipariş birikimi 355 M$.
  4. **AMSC:** Kârlı ve borçsuz.
- **LWLG kısa listeden çıktı.** Ticari gelir 2028'e kaydı ve yeni sermaye artırımı olası. **SERV, QUBT ve LWLG için "listeden çıkarılması düşünülebilir"** notu var.
- **İzleme listesinde ilk 5:** FROTO, NVDA, TSM, ASML, SAHOL. TSM 1. sıradan 3. sıraya indi. Bunun nedeni şirketin zayıflaması değil; fiyatı 3 günde ~%3 yükseldi.
- **Hedef alım fiyatının altında (veya çok yakınında) olanlar:** FROTO, NVDA (tam sınırda), TSM, ASML, SAHOL, TCELL, MGROS, SATL.

---

## (A) Yüksek potansiyelli şirketler

### Sıralama tablosu

| Sıra | Sembol | Fiyat (tarih) | Piyasa değeri | Etiket | Kısa gerekçe |
|---|---|---|---|---|---|
| 1 | POET | 4,04 $ (30.11) | ~0,70 milyar $ | Değişmedi | Nakit > piyasa değeri; ama üretim 2027'ye kaydı |
| 2 | SATL | 2,77 $ (30.11) | ~0,43 milyar $ | Değişmedi | Gelir +%342, FAVÖK +; sipariş birikimi düşüyor |
| 3 | BKSY | 18,25 $ (30.11) | ~0,75 milyar $ | Güçleniyor (yeni) | Gelir +%118, hedef yükseltildi; borç yüksek |
| 4 | AMSC | 26,26 $ (5.11, güncel doğrulanmadı) | ~1,27 milyar $ | Değişmedi | Kârlı, borçsuz; zayıf çeyrek beklentisi |
| 5 | NVTS | 7,26 $ (27.11) | ~1,9 milyar $ | Değişmedi | YZ 800V güç; başabaş noktası uzaklaştı |
| 6 | MP | 37,14 $ (30.11) | ~6,6 milyar $ | Güçleniyor | Operasyon güçlü; hisse zirvenin yarısında |
| 7 | BEAM | 25,59 $ (30.11) | ~2,6 milyar $ | Güçleniyor | Pivotal çalışma başarılı, BLA yakın |
| 8 | RXRX | 3,04 $ (30.11) | ~1,9 milyar $ | Güçleniyor | FDA ile Faz 3 uyumu; ağır sulandırma |
| 9 | RKLB | 54,27 $ (30.11) | ~34 milyar $ | Değişmedi | Rekor sipariş birikimi; 100x için çok büyük |
| 10 | RGTI | 8,91 $ (30.11) | ~3,0 milyar $ | Zayıflıyor | Gelir beklentinin altında; F/S ~250x |
| 11 | ASTS | 28,59 $ (30.11) | ~11,2 milyar $ | Zayıflıyor | Takvim kaydı, borç iki katına çıktı |
| 12 | QUBT | 4,59 $ (27.11) | ~1,0 milyar $ | Zayıflıyor | Brüt marj %4,5, sipariş birikimi azaldı |
| 13 | UEC | 6,18 $ (30.11) | ~3,1 milyar $ (hisse sayısı doğrulanmadı) | Zayıflıyor | Tahminler kesildi, üretim küçük |
| 14 | DNA | 7,56 $ (30.11) | ~0,47 milyar $ | Değişmedi | Gelir düşüyor, zarar daralıyor |
| 15 | LWLG | 3,19 $ (30.11) | ~0,49 milyar $ | Zayıflıyor | Ticari gelir 2028'e kaydı |
| 16 | SERV | 2,54 $ (~30.11) | ~0,22 milyar $ | Zayıflıyor | Gelirinin ~20 katı nakit yakıyor; runway ~1 yıl |

**Gelecek ay için kısa liste:**
- POET, SATL ve BKSY.
- RGTI de listede kalıyor ama "Zayıflıyor" etiketiyle yakın izlemede.
- LWLG kısa listeden çıktı.

### Şirket bölümleri

#### 1. POET Technologies (POET) — Değişmedi
- **Fiyat ve değer:** 4,04 $ (30.11). Piyasa değeri ~0,70 milyar $. 173 milyon hisse var; bir yılda hisse sayısı **+%76** arttı (ağır sulandırma).
- **Q3 2026:**
  - Gelir 1,03 M$ (+%244).
  - Net zarar 7,6 M$; varant değerleme kazancı hariç 13,9 M$.
  - Brüt marj ve faaliyet zararı ayrıca açıklanmadı.
- **Bilanço:**
  - Nakit ve yatırımlar **774 M$**. Mayıs'ta 400 M$, Ocak'ta 150 M$ sermaye artırımı yapıldı. Önemli bir borç yok.
  - Çeyreklik nakit yakma ~12,7 M$. Bu hızla runway 10 yılı aşıyor.
  - **Nakdin piyasa değerinden fazla olması** aşağı yönlü riski azaltıyor. Ama bu nakit sermaye artırımıyla, yani sulandırmayla toplandı.
- **İçeriden sahiplik:** ~%0,4 (düşük). Kanada SEDI kayıtları kontrol edilmedi; son içeriden işlemler doğrulanmadı.
- **Anlaşmalar:**
  - Lumilens'ten 50 M$ ilk sipariş. 5 yılda 500 M$'ı aşma potansiyeli var (sipariş dışı kısmı doğrulanmadı).
  - Tier-1 lazer firmasıyla 2,4 M$ ek sipariş.
  - 9 müşteriden 7'sinin 2027'de üretime geçmesi bekleniyor.
- **Rakipler:** Coherent, Lumentum, InnoLight, Eoptolink, Broadcom/Intel silikon fotonik (doğrulanmadı).
- **Katalizörler:**
  - 4Ç26: 800G/1.6T prototipleri.
  - 2Ç27'ye kadar motor sevkiyatları.
  - 1.3.2027: 4Ç sonuçları.
  - 3Ç27: modül üretimi.
- **Riskler:**
  - 2026 sevkiyat hedefi 2027'ye kaydı.
  - Malezya'da 10 kat kapasite artışını uygulamak zor olabilir.
  - Sulandırma sürebilir.
- **Gerekçe:** Nakit yastığı çok güçlü, ama gelir rampası yine ertelendi. İkisi birbirini dengeliyor.

#### 2. Satellogic (SATL) — Değişmedi
- **Fiyat ve değer:** 2,77 $ (30.11). Piyasa değeri ~0,43 milyar $. 154,1 milyon hisse var (A+B sınıfı). 52 haftalık aralık 1,55–12,00 $. 12 aylık sulandırma oranı doğrulanmadı.
- **Q3 2026:**
  - Gelir 16,0 M$; yıllık +%342, ama bir önceki çeyreğe göre yatay.
  - Brüt marj (amortisman hariç) ~%78; önceki çeyrekte %82'ydi.
  - Faaliyet zararı 2,3 M$. Düzeltilmiş FAVÖK +1,2 M$.
- **Bilanço:**
  - Nakit 106,5 M$.
  - Dönüştürülebilir tahvil: anapara 18 M$, gerçeğe uygun değeri 86 M$.
  - Çeyreklik serbest nakit akışı −11,7 M$. Runway ~9 çeyrek.
- **Sipariş birikimi:**
  - Kalan edim yükümlülüğü 80,7 M$'dan **66,9 M$'a düştü**.
  - Çeyrek sonrasında ~37 M$'lık uydu satışı yapıldı; bu 4Ç'de sipariş birikimini doldurabilir.
- **Müşteriler:** CEiiA (18 M$), HEO, ONR Slingshot III, SynMax.
- **İçeriden sahiplik:** Kurucu, oy gücü yüksek B sınıfı hisselere sahip. Yahoo'ya göre içeriden sahiplik ~%5,8. Son içeriden işlemler ve Tether payı doğrulanmadı.
- **Rakipler:** Planet Labs, BlackSky, Vantor (Maxar), ICEYE.
- **Katalizörler:**
  - Palantir anlaşması Kasım'da sona erdi; uzatıldığı doğrulanmadı.
  - Uydu satışı 2027 ortasına kadar kapanacak.
  - Merlin.01 geliri 2027'nin ikinci yarısında başlayacak.
- **Riskler:**
  - Palantir gelirinin kaybı.
  - Geçici CFO.
  - Nakit tamponu azalıyor.
  - Gelir dalgalı.
  - 4 aracı kurum hedef fiyatını 7–10 $'a düşürdü.
- **Gerekçe:** Büyüme ve FAVÖK gerçek, ancak sipariş birikimi ve Palantir riski de gerçek. Hisse adil değer hesabına göre çok iskontolu görünüyor, ama analist hedefleri düşüyor.

#### 3. BlackSky Technology (BKSY) — Güçleniyor · **YENİ ADAY**
- **Fiyat ve değer:** 18,25 $ (30.11). Piyasa değeri ~0,75 milyar $. 41,1 milyon hisse var; bir yılda +%29 arttı.
- **Q3 2026:**
  - Gelir **42,8 M$ (+%118)**.
  - Faaliyet kârı +0,4 M$. Düzeltilmiş FAVÖK 12,8 M$.
  - 2026 gelir hedefi 140–150 M$'a yükseltildi.
  - Brüt marj ~%79 (hesaplanmış, doğrulanmadı).
- **Bilanço:**
  - Nakit 231 M$, borç **220 M$**.
  - Çeyreklik ~15 M$ yatırım harcaması. Runway 3 yıldan fazla (tahmini).
- **Sipariş birikimi ve anlaşmalar:**
  - Sipariş birikimi **355 M$**.
  - Fransa/BAE konsorsiyumunda (1 milyar $, 50 uydu) münhasır optik uydu tedarikçisi. Kesin sözleşmeler henüz imzalanmadı.
  - 10.11'de yeni bir uluslararası savunma bakanlığı sözleşmesi.
- **İçeriden sahiplik:** ~%3,5. Haziran 2026'da yöneticiler ~1,4 M$ hisse sattı.
- **Rakipler:** Planet, Vantor, Airbus, Satellogic, ICEYE, Capella.
- **Katalizörler:**
  - 2.12.2026: Yatırımcı Günü.
  - 2026 sonuna kadar 2 Gen-3 uydu fırlatması daha.
  - 1Ç27: 2027 yıl beklentisi.
  - 24.11: EpochGeo satın alması (koşulları doğrulanmadı).
- **Riskler:**
  - Yüksek borç.
  - Devlet müşterilerine bağımlılık.
  - Fırlatma gecikmeleri.
  - Konsorsiyum anlaşması henüz kesinleşmedi.
- **Neden eklendi:** Mevcut adaylar içinde gelir büyümesi, FAVÖK kârlılığı ve sipariş birikimi en iyi dengelenen şirket. Analist ortalama hedefi 36,45 $ (9 analist; Yahoo).

#### 4. American Superconductor (AMSC) — Değişmedi
- **Fiyat ve değer:** 26,26 $ (5.11). Güncel fiyat doğrulanmadı. Piyasa değeri ~1,27 milyar $. 48,4 milyon hisse var; bir yılda +%18 arttı.
- **Mali 2Ç (Eylül çeyreği):**
  - Gelir **94,0 M$ (+%43)**.
  - Brüt marj %28,2; önceki dönemde %31'di.
  - Faaliyet kârı 5,4 M$. GAAP net kâr 3,0 M$.
- **Bilanço:** Nakit 181,9 M$, borç yok. Faaliyet nakit akışı pozitif (~33 M$).
- **Sipariş birikimi:**
  - 12 aylık sipariş birikimi ~320 M$ (+%50).
  - Yarı iletken fabrikaları ve veri merkezlerinden siparişler var.
  - Rüzgâr gelirinde tek müşteriye bağımlılık var.
- **İçeriden işlemler:** CEO Haziran'da ~41–42 $'dan 10b5-1 planı kapsamında hisse sattı.
- **Rakipler:** ABB, Hitachi Energy, Siemens Energy, Eaton.
- **Katalizör:** Şubat 2027'de mali 3Ç sonuçları. Beklenti: gelir >80 M$, düzeltilmiş net kâr >7 M$; ikisi de bir önceki çeyreğin altında.
- **Gerekçe:** Temel veriler sağlam, ama çeyrek beklentisi zayıf ve marj geriledi. Hisse 12 ayda ~%57 düştü.

#### 5. Navitas Semiconductor (NVTS) — Değişmedi
- **Fiyat ve değer:** 7,26 $ (27.11). Piyasa değeri ~1,9 milyar $. Bir yılda hisse sayısı +%20 arttı.
- **Q3 2026:**
  - Gelir 14,0 M$ (+%38).
  - Brüt marj %21,5 (GAAP), %40 (düzeltilmiş).
  - Faaliyet zararı 34,4 M$.
  - 4Ç beklentisi 16 M$.
- **Bilanço:** Nakit ~405 M$ (Claros ödemesinden sonra), borç neredeyse yok. Runway 5 yıldan fazla (tahmini).
- **Doğrulama:** NVIDIA 800V güç kartı, Microchip referans tasarımı, ABD hükümetinin 10kV SiC programı.
- **İçeriden sahiplik:** ~%6. Açığa satış oranı ~%18.
- **Rakipler:** Infineon, Renesas, EPC, Innoscience, Wolfspeed, onsemi, ST.
- **Riskler:**
  - Başabaş için gereken çeyreklik gelir "60 M$'ın alt kısmına" yükseldi.
  - Claros'tan anlamlı gelir 2028–29'dan önce beklenmiyor.
  - Renesas ile patent davası.
- **Gerekçe:** Gelir ve marj düzeliyor, ama başabaş noktası uzaklaştı.

#### 6. MP Materials (MP) — Güçleniyor
- **Fiyat ve değer:** 37,14 $ (30.11). Piyasa değeri ~6,6 milyar $. 52 haftalık zirve 76,80 $; hisse bunun yarısı civarında.
- **Q3 2026:**
  - Gelir 147,7 M$ (+%176). Bunun 31,6 M$'ı tek seferlik ağır nadir toprak satışı.
  - Düzeltilmiş FAVÖK +41,1 M$. NdPr üretimi 1.018 ton (+%41).
- **Bilanço:** Nakit 1,34 milyar $, borç 936 M$. 2026 yatırım harcaması 500–600 M$.
- **İçeriden sahiplik:**
  - CEO Litinsky ~%7 paya sahip; Nisan'da 300 bin hisse sattı.
  - ABD Savunma Bakanlığı (DoW) ~%15 pay sahibi.
- **Anlaşmalar:**
  - Devletin taban fiyat garantisi.
  - GM'e mıknatıs teslimatları 4Ç26'da başlıyor.
  - Apple'dan ön ödemeler.
- **Rakipler:** Lynas, Çinli üreticiler, USA Rare Earth, Neo.
- **Riskler:** Federal payların siyasi tartışma konusu olması; mıknatıs kârının 2028'e kadar sınırlı kalması.

#### 7. Beam Therapeutics (BEAM) — Güçleniyor
- **Fiyat ve değer:** 25,59 $ (30.11). Piyasa değeri ~2,6 milyar $. Bir yılda hisse sayısı +%16 arttı.
- **Q3 2026:** Gelir 0,3 M$. Faaliyet zararı 141 M$.
- **Bilanço:**
  - Nakit 1,04 milyar $.
  - Şirket runway'i "2029 ortasına kadar" görüyor; bu, Sixth Street kredi imkânından 200 M$ ek çekim varsayımına dayanıyor.
  - Borç ~247 M$ (üçüncü taraf verisi).
- **Klinik:**
  - 10.11'de risto-cel (orak hücre) pivotal BEACON çalışması tüm birincil ve ikincil hedefleri tuttu.
  - Aralık'ta ASH kongresinde sözlü sunum.
  - En erken yıl sonunda BLA başvurusu.
- **Rakipler:** Vertex/CRISPR (Casgevy), bluebird, Intellia, Verve/Lilly.
- **Riskler:**
  - Ticari başarı (busulfan hazırlık tedavisi zorluğu).
  - FDA incelemesi.
  - Sulandırma.
  - Açığa satış oranı ~%28.

#### 8. Recursion Pharmaceuticals (RXRX) — Güçleniyor
- **Fiyat ve değer:** 3,04 $ (30.11). Piyasa değeri ~1,9 milyar $. Bir yılda hisse sayısı **+%41** arttı; Ekim'de 3,25 $'dan 200 M$ sermaye artırımı yapıldı.
- **Q3 2026:**
  - Gelir 18,6 M$ (Sanofi kilometre taşı ödemesi).
  - Faaliyet zararı 123 M$.
- **Bilanço:** Pro forma nakit ~749 M$. Runway 2029'a kadar.
- **Klinik:**
  - 18.11'de FDA ile REC-4881 (FAP) Faz 3 tasarımında uzlaşıldı; çalışma 2027'nin ikinci yarısında başlayacak.
  - Sanofi ve Genentech opsiyonları kullanıldı.
- **Riskler:**
  - Uzun Faz 3 süreci.
  - Sulandırma.
  - YZ platformu henüz onaylı bir ilaç çıkarmadı.

#### 9. Rocket Lab (RKLB) — Değişmedi
- **Fiyat ve değer:** 54,27 $ (30.11). Piyasa değeri ~34 milyar $. Bir yılda hisse sayısı +%20 arttı (Iridium için 1,94 milyar $ hisse satışı).
- **Q3 2026:**
  - Gelir 267,8 M$ (+%73).
  - Brüt marj %33,6.
  - Faaliyet zararı 79 M$. Hisse başı kâr beklentinin altında kaldı.
- **Bilanço ve sipariş birikimi:**
  - Nakit ~4,45 milyar $.
  - Sipariş birikimi rekor seviyede: **3,57 milyar $**.
  - 8 milyar $'lık Iridium satın alması 2027 ortasında tamamlanacak.
- **Riskler:**
  - Neutron'un ilk uçuşu "en erken 2027".
  - Yöneticilerin sürekli hisse satışı (CFO 2.11'de sattı).
  - Bu büyüklükte bir şirket için 100x pratikte imkânsız.

#### 10. Rigetti Computing (RGTI) — Zayıflıyor
- **Fiyat ve değer:** 8,91 $ (30.11). Piyasa değeri ~3,0 milyar $. Bir yılda hisse sayısı +%32 arttı; hisse 1 yılda ~%64 düştü.
- **Q3 2026:**
  - Gelir **1,4 M$ (−%27)**, beklentinin altında.
  - Faaliyet zararı 33,2 M$.
- **Bilanço:**
  - Şirkete göre nakit 497 M$. Trefis'e göre nakit 383 M$ ve borç 7 M$.
  - Çeyreklik nakit yakma ~28 M$. Runway 3,5 yıldan fazla.
- **Gelişmeler:**
  - Ticaret Bakanlığı'ndan 100 M$'a kadar CHIPS desteği. Karşılığında devlet azınlık hisse alıyor.
  - Cepheus 108 kübit sisteminde iki kübit doğruluğu %99,5.
- **Rakipler:** IonQ, D-Wave, Quantinuum, IBM, Google.
- **Riskler:**
  - ~20 M$'lık 2026 gelir hedefi tek bir C-DAC kabulüne bağlı.
  - Fiyat/satış oranı ~250x.
- **Gerekçe:** Gelir beklentiyi karşılamadı ve yılın sonucu tek bir teslimata bağlı. Teknik ilerleme var ama değerleme çok yüksek.

#### 11. AST SpaceMobile (ASTS) — Zayıflıyor
- **Fiyat ve değer:** 28,59 $ (30.11). Piyasa değeri ~11,2 milyar $.
- **Q3 2026:**
  - Gelir 42,3 M$ (+%187), beklentinin %5 altında.
  - Faaliyet zararı ~169 M$.
- **Bilanço:**
  - Nakit ~3,2 milyar $.
  - Uzun vadeli borç **4,08 milyar $**; önceki dönemde 2,21 milyar $'dı.
  - Çeyreklik nakit yakma ~0,55–0,65 milyar $.
- **İçeriden işlemler:** Yönetim kurulu üyesi Cisneros 20.11'de ~23,5 $'dan hisse aldı. Bu olumlu bir işaret.
- **Riskler:** Uydu takvimi yine kaydı; faiz gideri ~30 M$/çeyrek. 6.11'deki 1,3 milyar $'lık Firefly motor anlaşması tartışmalı bulunuyor.

#### 12. Quantum Computing Inc (QUBT) — Zayıflıyor · *listeden çıkarılması düşünülebilir*
- **Fiyat ve değer:** 4,59 $ (27.11). Piyasa değeri ~1,0 milyar $. Bir yılda hisse sayısı **+%74** arttı.
- **Q3 2026:**
  - Gelir 9,5 M$; büyük kısmı satın almalardan geliyor.
  - Brüt marj **%4,5**.
  - Faaliyet zararı 28,6 M$.
- **Bilanço:** Nakit ~1,3 milyar $, borç yok.
- **Riskler:**
  - Sipariş birikimi geriledi (39,1 M$).
  - Dirac-3 kıyas sonuçları karışık.
  - Açığa satış oranı ~%30.

#### 13. Uranium Energy (UEC) — Zayıflıyor
- **Fiyat ve değer:** 6,18 $ (30.11). 52 haftalık zirve 20,34 $. Hisse sayısı kaynaklar arasında çelişkili (386–495 milyon), bu yüzden piyasa değeri ~2,4–3,1 milyar $ aralığında.
- **Mali yıl 2026 (Temmuz sonu):**
  - Gelir 37,3 M$ (−%44).
  - Net zarar 137 M$.
  - Üretim 229 bin libre; nakit maliyet 34 $/libre.
- **Bilanço:** Nakit 495 M$, borç yok.
- **Gelişme:** 5.11'de iki ABD kamu hizmeti şirketiyle 1,1 milyon libre spot fiyatlı satış anlaşması.
- **Riskler:**
  - Uranyum spot fiyatı düşüyor.
  - Üretim artışı yavaş.
  - Analist tahminleri ~%50 kesildi.
- **Not:** Yahoo'daki analist ortalama hedefi (15,66 $) gecikmeli olabilir. Bu nedenle izleme listesinde görünen %44 iskonto abartılı olabilir.

#### 14. Ginkgo Bioworks (DNA) — Değişmedi
- **Fiyat ve değer:** 7,56 $ (30.11). Piyasa değeri ~0,47 milyar $ (61,8 milyon hisse).
- **Q3 2026:**
  - Gelir 27,7 M$ (−%6).
  - Faaliyet zararı 43,6 M$; bir yıl önce 82,3 M$'dı.
- **Bilanço:** Nakit 285 M$ ve 84 M$ kısıtlı nakit. Finansal borç yok, ama kira yükümlülüğü ~397 M$.
- **Gelişmeler:**
  - Novo Nordisk'e ilk otonom laboratuvar satışı.
  - ARPA-H alt sözleşmesi.
- **Risk:** Gelir küçülüyor; analistlerin hiçbiri "al" demiyor.

#### 15. Lightwave Logic (LWLG) — Zayıflıyor · *listeden çıkarılması düşünülebilir*
- **Fiyat ve değer:** 3,19 $ (30.11). Piyasa değeri ~0,49 milyar $. Bir yılda hisse sayısı +%18 arttı.
- **Finansallar:**
  - 9 aylık gelir yalnızca 99 bin $ (lisans).
  - Q3 giderleri +%54.
  - Nakit 87,8 M$; Mart 2028'e kadar yetiyor.
  - Hisse satış programı (ATM) neredeyse tükendi.
- **Gelişmeler:**
  - 29.10'da Hon Hai (Foxconn) etkinliğinde polimer modülatör gösterildi.
  - 4 Fortune 500 müşterisi isimsiz; tedarik anlaşması henüz imzalanmadı.
- **Gerekçe:** Yönetim yüksek hacimli geliri "en erken 2028"e kaydırdı. Yeni sermaye artırımı olası.

#### 16. Serve Robotics (SERV) — Zayıflıyor · *listeden çıkarılması düşünülebilir*
- **Fiyat ve değer:** 2,54 $ (~30.11; sayfadaki tarih tutarsız). Piyasa değeri ~0,22 milyar $. Bir yılda hisse sayısı +%44 arttı.
- **Q3 2026:**
  - Gelir 2,84 M$ (+%313).
  - **Brüt zarar** 7,6 M$.
  - Faaliyet zararı 61 M$.
- **Bilanço:** Nakit 198 M$. Çeyreklik nakit yakma ~41 M$; runway ~4–5 çeyrek.
- **Riskler:** Hisse 12 ayda ~%79 düştü; açığa satış oranı ~%34. Sermaye artırımı neredeyse kaçınılmaz.

### 100x / 1.000x teorik hesap

Bir şirketin 100 katına çıkması, piyasa değerinin 100 katına ulaşması demektir. Tabloda bunun için gereken yıllık gelir (5–10x satış çarpanıyla) ve net kâr (20–30x F/K ile) gösteriliyor.

| Sembol | Bugünkü piyasa değeri | 100x değeri | Gereken gelir (5–10x satış) | Gereken net kâr (20–30x) | 1.000x değeri |
|---|---|---|---|---|---|
| POET | 0,70 milyar $ | 70 milyar $ | 7–14 milyar $ | 2,3–3,5 milyar $ | 700 milyar $ |
| SATL | 0,43 milyar $ | 43 milyar $ | 4–9 milyar $ | 1,4–2,1 milyar $ | 430 milyar $ |
| BKSY | 0,75 milyar $ | 75 milyar $ | 8–15 milyar $ | 2,5–3,8 milyar $ | 750 milyar $ |
| AMSC | 1,27 milyar $ | 127 milyar $ | 13–25 milyar $ | 4–6 milyar $ | 1,3 trilyon $ |
| NVTS | 1,9 milyar $ | 190 milyar $ | 19–38 milyar $ | 6–10 milyar $ | 1,9 trilyon $ |
| MP | 6,6 milyar $ | 660 milyar $ | 66–132 milyar $ | 22–33 milyar $ | 6,6 trilyon $ |
| BEAM | 2,6 milyar $ | 256 milyar $ | 26–51 milyar $ | 9–13 milyar $ | 2,6 trilyon $ |
| RXRX | 1,9 milyar $ | 189 milyar $ | 19–38 milyar $ | 6–9 milyar $ | 1,9 trilyon $ |
| RKLB | 34 milyar $ | 3,4 trilyon $ | 343–686 milyar $ | 114–171 milyar $ | 34 trilyon $ |
| RGTI | 3,0 milyar $ | 297 milyar $ | 30–59 milyar $ | 10–15 milyar $ | 3,0 trilyon $ |
| ASTS | 11,2 milyar $ | 1,1 trilyon $ | 112–223 milyar $ | 37–56 milyar $ | 11,2 trilyon $ |
| QUBT | 1,0 milyar $ | 104 milyar $ | 10–21 milyar $ | 3–5 milyar $ | 1,0 trilyon $ |
| UEC | ~3,1 milyar $ | 306 milyar $ | 31–61 milyar $ | 10–15 milyar $ | 3,1 trilyon $ |
| DNA | 0,47 milyar $ | 47 milyar $ | 5–9 milyar $ | 1,6–2,4 milyar $ | 470 milyar $ |
| LWLG | 0,49 milyar $ | 49 milyar $ | 5–10 milyar $ | 1,6–2,5 milyar $ | 490 milyar $ |
| SERV | 0,22 milyar $ | 22 milyar $ | 2–4 milyar $ | 0,7–1,1 milyar $ | 220 milyar $ |

**Kıyas:**
- Dünyanın en büyük şirketleri (NVIDIA, Apple, Microsoft) birkaç trilyon dolar değerinde. TSMC'nin değeri ~1,9 trilyon $ civarında.
- **1.000x senaryolarının çoğu, bugünkü en büyük şirketlerin boyutuna ya da ötesine ulaşmayı gerektiriyor.** Bu pratikte imkânsıza yakın.
- 100x bile şu anlama geliyor: SATL'nin yıllık gelirinin ~45–50 M$'dan 4–9 milyar $'a çıkması gerekir. Bu, bugün Planet Labs ve Vantor'un toplamının birkaç katı demek.
- POET veya LWLG için de 7–14 milyar $ gelir gerekir; bu, optik modül pazarının çok büyük bir payı anlamına geliyor.
- **Sonuç:** 100x ihtimali tek tek her şirket için çok düşük (yüzde birlerin altında). 1.000x ise fiilen yok denecek kadar düşük. Bu hisselerin çoğu için daha olası senaryo, sulandırma veya başarısızlık nedeniyle sert değer kaybıdır.

### Önceki rapora göre önemli değişiklikler

1. **LWLG kısa listeden çıktı ve "Zayıflıyor" etiketi aldı.** Ticari gelir 2028'e kaydı ve hisse satış programı tükendi.
2. **BKSY yeni aday olarak eklendi.** Gelir iki katına çıktı, FAVÖK pozitif, sipariş birikimi 355 M$. İzleme listesine de eklendi; Yahoo verileri `prices/semboller.txt` üzerinden çekiliyor.
3. **POET 2. sıradan 1. sıraya çıktı.** Nakit (774 M$) piyasa değerinin üstünde. SATL'de ise sipariş birikiminin azalması ve Palantir sözleşmesinin belirsizliği bir risk olarak öne çıktı.
4. **RGTI 3. sıradan 10. sıraya indi ve "Zayıflıyor" etiketi aldı.** Q3 geliri beklentinin altında kaldı ve fiyat/satış ~250x.
5. **BEAM (pivotal başarı) ve RXRX (FDA ile Faz 3 uyumu) "Güçleniyor" etiketi aldı.**
6. **ASTS, QUBT, UEC ve SERV "Zayıflıyor" etiketi aldı.** SERV, QUBT ve LWLG için "listeden çıkarılması düşünülebilir" notu eklendi.

---

## (B)+(C) İzleme listesi: adil değer ve sıralama (1.12.2026)

**Kurallar 29.11.2026 ile aynı:**
- **Kârlı şirketler:** adil değer = DÜŞÜK olanı: (gelecek yıl HBK × sektör F/K) ve (analist ortalama hedefi × 0,9).
- **Kâr etmeyenler:** analist hedefi × 0,7 (5 veya daha fazla analist varsa) ya da × 0,6. Güvenlik marjı %50.
- **BIST:** DÜŞÜK olanı: (HBK × 10) ve (analist hedefi × 0,85).
- **Hedef alım fiyatı** = adil değer × (1 − güvenlik marjı).
- **Puan** = iskonto (−40 ile +45 arasında sınırlı) + kalite puanı + (temettü verimi ≥ %2,5 ise +5).
- Bu ay elle bir sıra düzeltmesi **yapılmadı**. Önemli gelişmeler rankNote'larda yazıyor.
- Para birimleri: GBX = peni, TRY = TL, CNY = yuan.

| Sıra | Sembol | Para | Fiyat | Adil değer | İskonto | Hedef alım | Önceki sıra → değişim |
|---|---|---|---|---|---|---|---|
| 1 | FROTO | TRY | 68,35 | 110,7 | %38 | 77,49 | 2 (▲1) |
| 2 | NVDA | USD | 152,6 | 218,0 | %30 | 152,6 | 3 (▲1) |
| 3 | TSM | USD | 365,4 | 515,1 | %29 | 386,3 | 1 (▼2) |
| 4 | ASML.AS | EUR | 1.215 | 1.709 | %29 | 1.282 | 4 (=) |
| 5 | SAHOL | TRY | 75,20 | 124,8 | %40 | 87,36 | 5 (=) |
| 6 | TCELL | TRY | 88,80 | 132,6 | %33 | 92,82 | 6 (=) |
| 7 | MGROS | TRY | 407,2 | 606,1 | %33 | 424,3 | 7 (=) |
| 8 | PAAS | USD | 34,95 | 46,59 | %25 | 32,61 | 10 (▲2) |
| 9 | FRES.L | GBX | 2.341 | 2.911 | %20 | 2.038 | 8 (▼1) |
| 10 | XYL | USD | 95,83 | 112,0 | %14 | 89,60 | 11 (▲1) |
| 11 | GLEN.L | GBX | 479,1 | 582,5 | %18 | 407,8 | 9 (▼2) |
| 12 | CCJ | USD | 65,64 | 82,26 | %20 | 57,58 | 12 (=) |
| 13 | CHRT.L | GBX | 1.320 | 1.517 | %13 | 1.062 | 13 (=) |
| 14 | FCX | USD | 50,71 | 62,83 | %19 | 43,98 | 15 (▲1) |
| 15 | CENER.AT | EUR | 21,42 | 24,41 | %12 | 17,09 | 17 (▲2) |
| 16 | PGSUS | TRY | 151,2 | 197,4 | %23 | 138,2 | 16 (=) |
| 17 | MDT | USD | 94,74 | 96,96 | %2 | 77,57 | 18 (▲1) |
| 18 | RIO.L | GBX | 6.019 | 6.854 | %12 | 4.798 | 14 (▼4) |
| 19 | THYAO | TRY | 315,5 | 388,3 | %19 | 271,8 | 19 (=) |
| 20 | SAN.PA | EUR | 98,97 | 96,35 | −%3 | 77,08 | 20 (=) |
| 21 | SATL | USD | 2,77 | 6,16 | %55 | 3,08 | 22 (▲1) |
| 22 | ISRG | USD | 428,8 | 438,9 | %2 | 329,2 | 24 (▲2) |
| 23 | UEC | USD | 6,18 | 10,96 | %44 | 5,48 | 21 (▼2) |
| 24 | SHEL.L | GBX | 3.706 | 3.830 | %3 | 2.681 | 23 (▼1) |
| 25 | COPX | USD | 62,43 | – | – | – | 25 (=) |
| 26 | ASTOR | TRY | 155,0 | 172,1 | %10 | 120,5 | 28 (▲2) |
| 27 | PG | USD | 173,0 | 156,0 | −%11 | 124,8 | 26 (▼1) |
| 28 | LMT | USD | 610,6 | 566,0 | −%8 | 452,8 | 27 (▼1) |
| 29 | NEE | USD | 85,00 | 74,28 | −%14 | 59,42 | 30 (▲1) |
| 30 | BIMAS | TRY | 370,8 | 386,6 | %4 | 270,6 | 33 (▲3) |
| 31 | ALV.DE | EUR | 469,6 | 404,2 | −%16 | 323,4 | 31 (=) |
| 32 | EKGYO | TRY | 16,09 | 19,76 | %19 | 11,86 | 37 (▲5) |
| 33 | RGTI | USD | 8,91 | 13,29 | %33 | 6,64 | 29 (▼4) |
| 34 | SCCO | USD | 145,8 | 135,8 | −%7 | 95,06 | 36 (▲2) |
| 35 | RR.L | GBX | 1.335 | 1.221 | −%9 | 854,7 | 32 (▼3) |
| 36 | TUPRS | TRY | 332,0 | 322,3 | −%3 | 225,6 | 35 (▼1) |
| 37 | ARM | USD | 171,3 | 154,7 | −%11 | 108,3 | 38 (▲1) |
| 38 | 688256.SS | CNY | 1.067 | 951,9 | −%12 | 571,1 | 42 (▲4) |
| 39 | BKSY | USD | 18,25 | 25,51 | %28 | 12,76 | – (yeni) |
| 40 | BEAM | USD | 25,59 | 34,89 | %27 | 17,45 | 39 (▼1) |
| 41 | ASTS | USD | 28,59 | 38,98 | %27 | 19,49 | 34 (▼7) |
| 42 | MYCR.ST | SEK | 297,4 | 256,1 | −%16 | 179,3 | 40 (▼2) |
| 43 | TECK | USD | 54,72 | 49,59 | −%10 | 34,71 | 41 (▼2) |
| 44 | BHP | USD | 73,23 | 60,00 | −%22 | 42,00 | 46 (▲2) |
| 45 | MP | USD | 37,14 | 45,15 | %18 | 22,57 | 43 (▼2) |
| 46 | RKLB | USD | 54,27 | 63,22 | %14 | 31,61 | 44 (▼2) |
| 47 | LWLG | USD | 3,19 | 3,60 | %11 | 1,80 | 45 (▼2) |
| 48 | POET | USD | 4,04 | 4,53 | %11 | 2,27 | 47 (▼1) |
| 49 | KRDMD | TRY | 36,24 | 36,31 | %0 | 21,79 | 48 (▼1) |
| 50 | JNJ | USD | 271,0 | 185,7 | −%46 | 148,6 | 49 (▼1) |
| 51 | ASELS | TRY | 330,5 | 208,7 | −%58 | 146,1 | 50 (▼1) |
| 52 | MRNA | USD | 243,8 | 114,6 | −%113 | 57,30 | 51 (▼1) |
| 53 | DNA | USD | 7,56 | 4,80 | −%57 | 2,40 | 52 (▼1) |

**Hedef alım fiyatının altında (veya çok yakınında) olanlar:**
- FROTO: 68,35 < 77,49
- NVDA: 152,55 ≈ 152,60 (tam sınırda)
- TSM: 365,4 < 386,3
- ASML: 1.215 < 1.282
- SAHOL: 75,20 < 87,36
- TCELL: 88,80 < 92,82
- MGROS: 407,3 < 424,3
- SATL: 2,77 < 3,08 (spekülatif; analist hedefleri düşüyor)

**Yakın olanlar:** PAAS (34,95; hedef 32,61) ve PGSUS (151,2; hedef 138,2).

**Sırası en çok değişenler:**
- **EKGYO ▲5 (37→32):** Fiyatı düştü, iskonto arttı.
- **ASTS ▼7 (34→41):** Fiyat yükseldi, analist hedefi düştü. Takvim yine kaydı.
- **RIO.L ▼4 (14→18):** Fiyat %4 yükseldi.
- **RGTI ▼4 (29→33):** Fiyat yükseldi.
- **Cambricon ▲4 (42→38):** Fiyat ~%5 düştü.
- **BIMAS ▲3 (33→30).**
- **RR.L ▼3 (32→35).**
- **BKSY yeni:** 39. sırada.
- **Not:** Sıra değişimlerinin çoğu, 29.11–30.11 arasındaki fiyat hareketlerinden ve yeni BKSY satırının araya girmesinden kaynaklanıyor. Adil değerler büyük ölçüde değişmedi, çünkü analist tahminleri 3 günde pek değişmedi.

**Veri notları:**
- **JNJ:** %46 pahalı görünüyor. Bunun nedeni kuralın ilaç sektörü için F/K 16 öngörmesi; piyasa JNJ'yi ~23 F/K ile fiyatlıyor.
- **MRNA:** Fiyat (243,8 $) analist hedeflerinin (163,7 $) çok üstünde. Veri tutarlı görünüyor ama dikkat gerekiyor.
- **KRDMD:** Yahoo'nun gelecek yıl HBK tahmini (0,17) son 12 ay HBK'sıyla (5,17) çok çelişkili. Bu yüzden önceki ay gibi "kârlılığı zayıf" kuralı uygulandı.
- **Cenergy:** Analist tahmini yok. Son 12 ay HBK'sı × 1,2 büyüme varsayımı kullanıldı.

---

## Kaynaklar

**Şirket dosyaları (SEC) ve basın bültenleri**
- POET Q3 2026 6-K: https://www.sec.gov/Archives/edgar/data/0001437424/000117184326007469/exh_991.htm
- Satellogic Q3 2026 8-K: https://www.sec.gov/Archives/edgar/data/0001874315/000143774926036168/ex_1042327.htm
- BlackSky Q3 2026 8-K: https://www.sec.gov/Archives/edgar/data/0001753539/000175353926000154/exhibit991-blackskyq32026e.htm · Q3 transkripti: https://s21.q4cdn.com/515173672/files/doc_earnings/2026/q3/transcript/Transcript-Q326.pdf
- AMSC mali 2Ç 8-K: https://www.sec.gov/Archives/edgar/data/0000880807/000143774926034935/ex_1006437.htm
- Navitas Q3 2026 8-K: https://www.sec.gov/Archives/edgar/data/0001821769/000162828026069489/exhibit991-navitassemicond.htm
- MP Materials Q3 2026: https://www.sec.gov/Archives/edgar/data/0001801368/000180136826000056/mpmcq32026er.htm
- Beam Q3 2026: https://www.globenewswire.com/news-release/2026/11/03/3394035
- Rocket Lab Q3 2026: https://www.sec.gov/Archives/edgar/data/0001819994/000181999426000073/rklb-11092026ex991.htm · Iridium: https://www.nasdaq.com/press-release/rocket-lab-acquire-iridium-historic-deal-creating-fully-vertically-integrated-space-0
- AST SpaceMobile Q3 2026: https://www.sec.gov/Archives/edgar/data/0001780312/000119312526453758/asts-ex99_1.htm
- Serve Robotics Q3 2026: https://www.sec.gov/Archives/edgar/data/0001832483/000183248326000048/serv-20260930_ex991earning.htm
- Ginkgo Q3 2026 10-Q: https://www.sec.gov/Archives/edgar/data/0001830214/000162828026072290/dna-20260930.htm

**Haber ve analiz**
- Satellogic sipariş birikimi ve Palantir: https://finviz.com/news/420742/satellogic-beats-on-revenue-but-misses-on-eps-as-q2s-profit-inflection-fades-and-backlog-draws-down
- Rigetti Q3: https://thequantuminsider.com/2026/11/11/rigetti-q3-2026-results-quantum-computing-roadmap/ · https://www.trefis.com/stock/rgti/articles/625159/what-just-happened-to-rigetti-computing-stock/2026-11-16
- Lightwave Logic: https://finviz.com/news/414485/lightwave-logic-faces-a-commercialization-test-as-its-stock-slides-toward-the-lows · https://www.panabee.com/news/lightwave-logic-earnings-q3-2026
- Navitas: https://finviz.com/news/415056/navitas-matches-the-whisper-as-ai-driven-revenue-accelerates-but-claros-spending-pushes-breakeven-further-out · https://semiconductor-today.com/news_items/2026/nov/navitas-renesas-131126.shtml
- BlackSky sözleşmesi: https://finviz.com/news/420118/blacksky-wins-seven-figure-contract-with-new-major-international-ministry-of-defense-to-deliver-assured-real-time-intelligence
- QUBT Q3: https://finviz.com/news/419419/quantum-computing-inc-reports-third-quarter-2026-financial-results · https://www.zacks.com/stock/news/3027443/qubt-q3-earnings-call-focuses-on-commercial-growth-scaling
- Recursion Q3: https://finviz.com/news/413647/recursion-reports-third-quarter-2026-financial-results-and-extends-cash-runway-highlights-positive-clinical-data-in-rec-4881-and-rec-1245-sanofi-development-candidate-option-and-appointment-of-fred-hassan-as-chair · FDA uyumu: https://finviz.com/news/424428/recursion-announces-alignment-with-fda-on-registrational-phase-3-trial-design-for-rec-4881-in-familial-adenomatous-polyposis · Sermaye artırımı: https://finviz.com/news/403012/recursion-announces-pricing-of-200-million-underwritten-offering-of-class-a-common-stock
- AMSC Q2: https://finviz.com/news/417430/amsc-beats-on-revenue-but-pull-ins-push-december-guidance-lower-while-orders-and-backlog-build
- ASTS: https://finviz.com/news/419709/ast-spacemobile-edges-the-whisper-but-slips-its-timeline-again-as-spending-climbs · https://finviz.com/news/418299/firefly-aerospace-signs-rocket-engine-deal-valued-at-more-than-13-billion-with-ast-spacemobile · İçeriden işlemler: https://massive.com/quote/asts/insider-trading
- Rocket Lab Q3: https://finviz.com/news/419807/rocket-lab-shares-fall-over-5-after-q3-earnings-miss-despite-73-revenue-growth-and-record-backlog · İçeriden işlemler: https://massive.com/quote/rklb/insider-trading
- Serve Robotics: https://finviz.com/news/420930/serve-robotics-opens-its-robot-delivery-network-for-anyone-to-build-on
- Beam BEACON: https://www.zacks.com/stock/news/3027970
- MP Materials: https://www.zacks.com/stock/news/3026486
- UEC: https://finviz.com/news/396246 · https://finviz.com/news/416543 · https://www.zacks.com/stock/news/3018760
- Ginkgo: https://finviz.com/news/418032

**Piyasa verisi (fiyat, hisse sayısı, sahiplik)**
- POET: https://companiesmarketcap.com/poet-technologies/marketcap/ · https://stockanalysis.com/stocks/poet/statistics
- RGTI: https://companiesmarketcap.com/rigetti-computing/marketcap/ · https://stockanalysis.com/stocks/rgti/statistics
- LWLG: https://stockanalysis.com/stocks/lwlg/statistics
- SATL: https://stockanalysis.com/stocks/cfv/
- NVTS: https://stockanalysis.com/stocks/nvts/statistics/
- BKSY: https://stockanalysis.com/stocks/bksy/statistics/
- QUBT: https://stockanalysis.com/stocks/qubt/statistics/ · https://www.foxbusiness.com/quote?stockTicker=QUBT
- AMSC: https://stockanalysis.com/stocks/amsc/statistics
- ASTS: https://stockanalysis.com/stocks/ASTS/statistics/
- RKLB: https://stockanalysis.com/stocks/rklb/statistics/
- SERV: https://stockanalysis.com/stocks/serv/statistics/ · https://www.investing.com/equities/serve-robotics
- İzleme listesi fiyatları ve temel veriler: Yahoo Finance üzerinden `prices/temel.json`, `prices/yabanci.json`; BIST için TradingView üzerinden `prices/bist.json` (bu repoda).

*"Doğrulanmadı" olarak işaretlenen bilgiler en az iki güvenilir kaynakta teyit edilemedi.*
