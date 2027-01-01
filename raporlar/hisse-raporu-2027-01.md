# Aylık Hisse Araştırma Raporu — Ocak 2027

**Tarih:** 1 Ocak 2027 · **Hazırlayan:** Claude (otomatik aylık görev)

> **Yatırım danışmanlığı değildir.** Bu rapor bilgi amaçlıdır. Getiri vaadi ya da kesin al/sat tavsiyesi içermez. 100x ve 1.000x senaryoları teorik hesaplardır ve **gerçekleşme olasılıkları çok düşüktür**. Bu şirketlerin çoğu zarar ediyor. Hisseleri sert düşebilir, sermaye artırımıyla sulanabilir ve sıfıra yaklaşabilir.

## Varsayımlar ve veri notları

- Önceki rapor: `raporlar/hisse-raporu-2026-12.md` (1.12.2026). Önceki sıralama için `2026-12-aylik-guncelleme` ve `2026-12-yeni-aday` listeleri kullanıldı.
- **Fiyat kaynakları:**
  - Yabancı hisseler: `prices/yabanci.json` (çoğu 31.12.2026 kapanışı; Çin ve Avrupa'da bazıları 30.12).
  - BIST: `prices/bist.json` (31.12.2026).
  - Temel veriler: `prices/temel.json`. Bu çalışma sırasında GitHub Actions ile yeniden çekildi (1.1.2027 11:30).
  - İzleme listesi dışındaki şirketler (NVTS, QUBT, RXRX, SERV, AMSC) için fiyatlar web kaynaklarından alındı. Tarihleri tabloda yazıyor.
- **Kur:** Dolar raporlayan Londra şirketlerinde (Shell, Rio Tinto, Glencore, Fresnillo) HBK peniye **1 $ = 0,7863 £** kuruyla çevrildi (GBP/USD 1,2718; FXStreet, 30.12.2026). Geçen ay 0,7577 kullanılmıştı. Sterlin zayıfladığı için bu şirketlerin peni cinsinden adil değerleri biraz yükseldi.
- **Adil değer çarpanları:** Önceki ay kullanılan sektör çarpanları aynen korundu (Xylem 24, Cenergy 18, Mycronic 22, Rolls-Royce 24, Cohort 22, Southern Copper 18, Freeport 15 dahil). Böylece aylar arasında kıyas yapılabilir.
- **Kalite kategorileri (puan için):**
  - Defansif, kârlı, temettülü (+15): PG, JNJ, MDT, NEE, LMT, SAN.PA, ALV.DE.
  - Kaliteli büyüme, kârlı (+12): NVDA, TSM, ASML, ARM, ISRG, XYL, Cohort, Rolls-Royce, Cenergy, Mycronic, Cambricon.
  - Kârlı ama döngüsel/emtia (+5): madenciler, Shell, Cameco.
  - ETF (+5): COPX.
  - BIST kârlı (0). BIST kârlılığı zayıf (−20): EKGYO, KRDMD.
  - Kâr etmeyen spekülatif (−30).
- **Hisse sayısı:** Bazı sitelerin hisse sayıları (stockanalysis, massive) birkaç hafta eski olabilir. Piyasa değerleri "fiyat × son bilinen hisse sayısı" ile hesaplandı.

---

## Özet

- **Yüksek potansiyel sıralaması (ilk 5):**
  1. **POET** (Değişmedi): nakit (774 M$) hâlâ piyasa değerinin (~0,62 milyar $) üstünde.
  2. **BKSY** (Güçleniyor): NRO sözleşmesi genişledi, 6. Gen-3 uydu hizmete girdi.
  3. **SATL** (Güçleniyor): 13 M$ yeni uydu satışı ve deneyimli bir CFO geldi.
  4. **AMSC** (Değişmedi).
  5. **LASR** (yeni aday).
- **En önemli değişiklikler:**
  - **RGTI:** C-DAC 108 kübitlik sistemi kabul etti (29.12). 2026 gelir hedefi artık tek bir teslimata bağlı değil. Etiket "Zayıflıyor"dan "Güçleniyor"a döndü.
  - **QUBT:** Ordu THAAD programı için 31 M$'a kadar sipariş aldı. Piyasa değeri nakdinin altında. "Güçleniyor"; geçen ayki "çıkarılması düşünülebilir" notu kaldırıldı.
  - **MP:** Pentagon'un Çin kaynaklı mıknatıs yasağı 1.1.2027'de yürürlüğe girdi. Hisse Aralık'ta ~%13 yükseldi.
  - **RKLB:** Iridium satın alması 17.12'de, beklenenden ~6 ay erken tamamlandı.
  - **ASTS:** Blue Origin fırlatması Mart'a kaydı. "Zayıflıyor" etiketi sürüyor.
- **Yeni aday:** nLIGHT (**LASR**). Savunma lazerleri yapıyor; net nakdi var ve marjları düzeliyor.
- **Listeden çıkarılması düşünülebilir:** **LWLG** ve **SERV** (ikinci ay üst üste "Zayıflıyor").
- **İzleme listesinde ilk 5:** TSM, FROTO, NVDA, TCELL, SAHOL.
  - NVDA puana göre 1. sıradaydı; **elle 3. sıraya alındı.** Nedeni: CEO Huang hakkındaki yönetim kurulu incelemesi ve Çin ihracat denetimi riski.
- **Hedef alım fiyatının altında olanlar:** TSM, FROTO, NVDA, TCELL, SAHOL, MGROS, SATL. ASML hedefin %1 üstünde.

---

## (A) Yüksek potansiyelli şirketler

### Sıralama tablosu

| Sıra | Önceki | Sembol | Fiyat (tarih) | Piyasa değeri | Etiket | Kısa gerekçe |
|---|---|---|---|---|---|---|
| 1 | 1 | POET | 3,56 $ (31.12) | ~0,62 milyar $ | Değişmedi | Nakit > piyasa değeri; yeni haber yok, fiyat −%12 |
| 2 | 3 | BKSY | 16,62 $ (31.12) | ~0,69 milyar $ | Güçleniyor | NRO sözleşmesi genişledi, Gen-3 filosu büyüyor; borç yüksek |
| 3 | 2 | SATL | 2,56 $ (31.12) | ~0,39 milyar $ | Güçleniyor | 13 M$ uydu satışı, yeni CFO; Palantir belirsiz |
| 4 | 4 | AMSC | 25,34 $ (28.12) | ~1,23 milyar $ | Değişmedi | Kârlı, borçsuz; zayıf çeyrek beklentisi |
| 5 | – | LASR | 39,01 $ (31.12) | ~2,27 milyar $ | Yeni aday | Savunma lazerleri, net nakit; GAAP zararda |
| 6 | 5 | NVTS | 6,92 $ (16.12) | ~1,86 milyar $ | Değişmedi | Wolfspeed davası durdu; X-FAB'a 100 M$'a kadar yatırım taahhüdü |
| 7 | 6 | MP | 42,14 $ (31.12) | ~7,5 milyar $ | Güçleniyor | Pentagon mıknatıs yasağı yürürlükte |
| 8 | 7 | BEAM | 26,46 $ (31.12) | ~2,64 milyar $ | Güçleniyor | ASH'ta güçlü veri; BLA henüz duyurulmadı |
| 9 | 10 | RGTI | 9,90 $ (31.12) | ~3,4 milyar $ | Güçleniyor | C-DAC kabulü; F/S hâlâ ~170x |
| 10 | 12 | QUBT | 5,17 $ (31.12) | ~1,17 milyar $ | Güçleniyor | THAAD siparişi; piyasa değeri < nakit; brüt marj çok düşük |
| 11 | 8 | RXRX | 3,03 $ (29.12) | ~1,8 milyar $ | Değişmedi | Sessiz ay; Faz 3 2027'nin ikinci yarısında başlıyor |
| 12 | 9 | RKLB | 51,95 $ (31.12) | ~33 milyar $ (Iridium hisseleri hariç) | Güçleniyor | Iridium erken kapandı, 591 M$ sipariş; 100x için çok büyük |
| 13 | 13 | UEC | 5,55 $ (31.12) | ~2,75 milyar $ | Değişmedi | Hisse sayısı 495,7 M (10-Q); çeyrekte satış yok |
| 14 | 11 | ASTS | 24,83 $ (31.12) | ~9,7 milyar $ | Zayıflıyor | Fırlatma gecikmesi, borç 4,1 milyar $ |
| 15 | 14 | DNA | 6,74 $ (31.12) | ~0,44 milyar $ | Zayıflıyor | Yeni dip; gelir küçülüyor |
| 16 | 15 | LWLG | 2,80 $ (31.12) | ~0,43 milyar $ | Zayıflıyor | Yatırımcı davası incelemesi; listeden çıkarılması düşünülebilir |
| 17 | 16 | SERV | ~2,03 $ (31.12, gün içi) | ~0,18 milyar $ | Zayıflıyor | Ortaklıklar gelir getirmiyor; runway ~1 yıl; listeden çıkarılması düşünülebilir |

**Gelecek ay için kısa liste:** POET, BKSY, SATL ve RGTI. RGTI geri döndü: tek büyük riski (C-DAC kabulü) ortadan kalktı, ama değerlemesi çok yüksek.

### Şirket bölümleri

#### 1. POET Technologies (POET) — Değişmedi
- **Fiyat ve değer:** 3,56 $ (31.12). Piyasa değeri ~0,62 milyar $. Hisse sayısı ~174 milyon ve bir yılda **+%89** arttı (stockanalysis, 18.12). Piyasada ~79 milyon varant olduğu bildiriliyor (doğrulanmadı).
- **Aralık:** Şirketten basın bülteni yok. Hisse 17.12'de %8,6 yükseldi, 28.12'de %5,3 düştü; iki hareket için de haber gösterilmedi. Yeni içeriden işlem ya da sermaye artırımı bulunamadı (kapsamlı kontrol edilmedi).
- **Bilanço:** Yeni bir dosya yok. Nakit 30.9'da 774 M$'dı. Çeyreklik faaliyet zararı (varant kazancı hariç) ~13,9 M$. Runway çok uzun.
- **Katalizörler:**
  - 4Ç/2026 sonuçları, muhtemelen Mart 2027 (tarih doğrulanmadı).
  - 2Ç27'ye kadar 30.000 optik motor sevkiyatı hedefi.
  - Lumilens siparişinin teslimatı.
- **Riskler:** Gelir çok küçük (Q3'te 1,03 M$, beklenti 1,6 M$'dı). Takvim defalarca kaydı. Varantlar ve sulandırma baskı yaratıyor.
- **Gerekçe:** Temel tablo değişmedi. Fiyat düştüğü için nakit/piyasa değeri yastığı daha da belirginleşti.

#### 2. BlackSky (BKSY) — Güçleniyor
- **Fiyat ve değer:** 16,62 $ (31.12). Piyasa değeri ~0,69 milyar $. 41,4 milyon hisse var; bir yılda ~%29 arttı. EpochGeo çalışanlarına ayrıca 565 bin hisse senedi ödülü (RSU) verilecek.
- **Aralık:**
  - 1.12: NRO, EOCL sözleşmesini genişletti. Temel abonelik üç katına çıktı, Gen-3 garantili erişim eklendi ve sözleşme 5. yıl için yenilendi. Tutar açıklanmadı.
  - 2.12: Yatırımcı Günü yapıldı. Yeni uzun vadeli hedefler açıklanıp açıklanmadığı doğrulanmadı.
  - 17.12: 6. Gen-3 uydu hizmete girdi; ilk görüntüler fırlatmadan sonraki 36 saat içinde geldi.
- **Bilanço:** Yeni bir dosya yok. Q3'te nakit 231 M$, borç 220 M$.
- **Katalizörler:** 4Ç/2026 sonuçları ve 2027 beklentisi (Mart başı tahmini). Yeni Gen-3 fırlatmaları. Fransa/BAE konsorsiyumu için kesin sözleşmeler.
- **Riskler:** ABD hükümetine bağımlılık, borç yükü, yüksek yatırım harcaması.
- **Gerekçe:** En büyük müşterisi sözleşmeyi büyüttü ve Gen-3 filosu planlandığı gibi ilerliyor. Fiyat ise %9 düştü.

#### 3. Satellogic (SATL) — Güçleniyor
- **Fiyat ve değer:** 2,56 $ (31.12). Piyasa değeri ~0,39 milyar $. ~154 milyon hisse var; bir yılda ~%38 arttı (Ekim verisi).
- **Aralık:**
  - 10.12: Uluslararası bir devlet kurumuna 13 M$'lık yörüngede uydu satışı. Bu, 12 ayda 5. anlaşma: toplam 8 uydu, ~80 M$.
  - 23.12: AeroVironment'ın eski CFO'su Kevin McDonnell 28.12'den itibaren CFO oldu. Geçen ay "geçici CFO" riski olarak yazılmıştı; bu risk kalktı.
- **Palantir:** Uzatma hâlâ **doğrulanmadı**. Aralık'taki bültenlerde ve dosyalarda geçmiyor.
- **Bilanço:** Yeni bir dosya yok. Nakit 106,5 M$, toplam borç ~96 M$ (dönüştürülebilir tahvilin gerçeğe uygun değeri dahil).
- **Katalizörler:**
  - ~37 M$'lık üç uydu devri 2027 ortasına kadar tamamlanacak.
  - 4Ç sonuçları (Mart tahmini).
  - Merlin takımyıldızı.
- **Riskler:** Gelir tek seferlik uydu satışlarına bağlı ve dalgalı. Sipariş birikimi azalıyor. Borç ve sulandırma.
- **Gerekçe:** Satışlar ve yönetim güçlendi, ama fiyat %8 daha düştü. Analist ortalama hedefi 8,80 $ (5 analist).

#### 4. American Superconductor (AMSC) — Değişmedi
- **Fiyat ve değer:** 25,34 $ (28.12; 31.12 kapanışı doğrulanmadı). Piyasa değeri ~1,23 milyar $. 48,5 milyon hisse var; bir yılda +%18 arttı.
- **Aralık:** Yeni sipariş, sermaye artırımı ya da yönetim değişikliği bulunamadı.
- **Bilanço:** Nakit 181,9 M$, borç yok.
- **Katalizör:** Mali 3Ç sonuçları, beklenen tarih **3.2.2027**. Beklenti: gelir ~82,7 M$, hisse başı kâr 0,03 $.
- **Riskler:** Gelir bir basamak geriliyor, marj baskısı var.

#### 5. nLIGHT (LASR) — **YENİ ADAY**
- **Fiyat ve değer:** 39,01 $ (31.12, Yahoo). Piyasa değeri ~2,27 milyar $ (58,2 milyon hisse). 52 haftalık aralık 28,70–86,95 $.
- **Q3 2026:**
  - Gelir 73,8 M$ (+%10,5); savunma ve uzay +%15.
  - Brüt marj %33,1; bir yıl önce %31,1'di.
  - Düzeltilmiş FAVÖK 11,1 M$ (+%55).
  - 4Ç beklentisi 84–90 M$.
- **Bilanço:** Nakit ve menkul kıymetler 314 M$; fonlanmış borç yok (Yahoo'da toplam borç 19 M$, muhtemelen kiralar). Serbest nakit akışı pozitif (~27 M$).
- **Neden eklendi:** Savunmada yönlendirilmiş enerji (lazer silahları) talebi var, marjlar yükseliyor, net nakdi var ve kâra yakın. Analist ortalama hedefi 57 $ (8 analist).
- **Riskler:**
  - Hâlâ GAAP zararda.
  - Gelecek yıl F/K ~45x.
  - Tedarik kısıtları ~15 M$ geliri 2027'nin ilk yarısına kaydırdı.
  - Savunma bütçelerine bağımlı.
  - 2026'da ~192 M$'lık hisse satışı yapıldı (sulandırma).
- **Not:** 0,2–3 milyar $ aralığında ikinci bir aday olarak LightPath (LPTH) incelendi. Brüt marjı %41'e çıktı, sipariş birikimi 133 M$. Ancak hisse sayısı bir yılda %31 arttı ve güncel fiyatı doğrulanamadı, bu yüzden eklenmedi.

#### 6. Navitas Semiconductor (NVTS) — Değişmedi
- **Fiyat ve değer:** 6,92 $ (16.12; yıl sonu fiyatı doğrulanmadı, 17.12'de +%11). Piyasa değeri ~1,86 milyar $. 269,5 milyon hisse var; bir yılda +%22 arttı.
- **Aralık:**
  - 14.12: X-FAB ile uzun vadeli çerçeve. Navitas, Teksas'taki SiC fabrikasına 2030'a kadar **100 M$'a kadar** ortak yatırım yapacak.
  - 22.12: Wolfspeed'in patent davası durduruldu. ABD Patent Ofisi, ileri sürülen 5 patentin hepsi için yeniden inceleme kararı verdi.
  - Renesas'a karşı dava sürüyor.
- **Gerekçe:** Hukuki risk azaldı ama sermaye taahhüdü arttı. Başabaş için çeyrekte ~60 M$ gelir gerekiyor; bugün 14 M$.

#### 7. MP Materials (MP) — Güçleniyor
- **Fiyat ve değer:** 42,14 $ (31.12). Piyasa değeri ~7,5 milyar $. 178,3 milyon hisse var; bir yılda +%7 arttı.
- **Aralık:**
  - 1.1.2027'de Pentagon yasağı yürürlüğe girdi. Üretimin herhangi bir aşamasında Çin, Rusya, İran veya Kuzey Kore malzemesi içeren NdFeB ve SmCo mıknatıslar yasaklandı.
  - 22.12'de hisse %12 yükseldi.
  - ABD–Çin ticaret ateşkesi 10.7.2027'ye uzatıldı.
  - Eski Valero CEO'su Joseph Gorder yönetim kuruluna katıldı.
- **Doğrulanmayan:** GM'e mıknatıs sevkiyatının başladığı.
- **Riskler:** Değerleme ~19x satış. Son 12 ayda ~537 M$ nakit yakıldı. Çin politikasına bağımlı. 10X fabrikası 2028 sonunda.

#### 8. Beam Therapeutics (BEAM) — Güçleniyor
- **Fiyat ve değer:** 26,46 $ (31.12). Piyasa değeri ~2,64 milyar $. 99,7 milyon hisse var; bir yılda +%11 arttı.
- **ASH (12.12, sözlü sunum):**
  - 49 hasta, medyan takip 13,6 ay.
  - Ortalama HbF %60'ın üstünde.
  - Nakil tutunduktan sonra ağır kriz (VOC) görülmedi.
- **BLA:** "En erken 2026 sonu" hedefine rağmen başvuru **henüz duyurulmadı** (doğrulanmadı).
- **Katalizörler:** 13.1.2027 JPM sunumu. BLA başvurusu ve kabulü. BEAM-302 pivotal kohortu 1Y27'de.
- **Riskler:** BLA gecikmesi, Casgevy/Lyfgenia rekabeti, busulfan hazırlık tedavisi, açığa satış oranı ~%24.

#### 9. Rigetti Computing (RGTI) — Güçleniyor
- **Fiyat ve değer:** 9,90 $ (31.12). Piyasa değeri ~3,4 milyar $. 342,8 milyon hisse var; bir yılda +%17 arttı. Ticaret Bakanlığı'na CHIPS anlaşması kapsamında ~7,7 milyon hisse verildi (tarih doğrulanmadı).
- **29.12:** C-DAC, Bengaluru'daki 108 kübitlik Cepheus sistemini **kabul etti**. Gelir 4Ç26'da kaydedilecek; ~20 M$'lık 2026 gelir hedefi teyit edildi. Dosyada ödemenin gecikebileceği ya da azalabileceği uyarısı var.
- **İçeriden işlemler:** Kasım–Aralık'ta açık piyasada içeriden işlem yok.
- **Bilanço:** Nakit 497 M$, borç yok.
- **Gerekçe:** Geçen ayın ana riski çözüldü. Ama fiyat/satış oranı ~170x ve zarar çeyrekte ~33 M$.

#### 10. Quantum Computing Inc (QUBT) — Güçleniyor
- **Fiyat ve değer:** 5,17 $ (31.12). Piyasa değeri ~1,17 milyar $. 226,9 milyon hisse var; 4Ç'de neredeyse hiç sulandırma olmadı, ama bir yılda +%74 arttı.
- **7.12:** PacSci üzerinden ABD Ordusu THAAD programı için **31 M$'a kadar** bir yıllık sipariş. Sipariş henüz kesinleşmedi ve fona bağlı.
- **Bilanço:** Nakit ~1,3 milyar $, borç yok. Piyasa değeri nakdin altında.
- **Katalizörler:** 4–5 Ocak Rosenblatt ve 12–13 Ocak Needham konferansları.
- **Riskler:** Brüt marj %4,5. Sipariş kesinleşmedi.

#### 11. Recursion (RXRX) — Değişmedi
- **Fiyat ve değer:** 3,03 $ (29.12). Piyasa değeri ~1,8 milyar $. ~598 milyon hisse var; bir yılda +%41 arttı.
- **Aralık:** Yalnızca 2,35 milyon hisselik işe alım ödülü verildi.
- **Bilanço:** Pro forma nakit ~749 M$. Runway 2029'a kadar.
- **Katalizörler:** REC-4881 Faz 3 başlangıcı (2Y27), REC-1245 verisi (2Y27).
- **Riskler:** Sulandırma, açığa satış oranı %26, pivotal sonuç 2027'den sonra.

#### 12. Rocket Lab (RKLB) — Güçleniyor
- **Fiyat ve değer:** 51,95 $ (31.12). Piyasa değeri ~33 milyar $ (632 milyon hisseyle). Iridium için verilen hisseler (~40 milyon+, tahmini, doğrulanmadı) buna dahil değil.
- **Aralık:**
  - 17.12: Iridium satın alması **~6 ay erken** kapandı. Iridium'un 1,775 milyar $'lık kredisi devam ediyor, yani borç arttı.
  - 15.12: Viasat/Equatys'ten 160 uydu gövdesi için 591 M$ sipariş.
  - 16.12: Uzay Kuvvetleri'nin 266 M$'lık sözleşmesi kapsamında ilk fırlatma.
  - 27.12: 105. Electron fırlatması. 2026'da 26 fırlatmanın hepsi başarılı.
- **Neutron:** Yeni ön kubbe muayeneden geçti (3.12). Hidrostatik test bekleniyor; fırlatma için yalnızca "2027" deniyor.
- **Riskler:** Neutron gecikmesi, entegrasyon, borç ve yüksek değerleme. 100x pratikte imkânsız.

#### 13. Uranium Energy (UEC) — Değişmedi
- **Fiyat ve değer:** 5,55 $ (31.12). Piyasa değeri ~2,75 milyar $.
- **Hisse sayısı netleşti:** 10-Q kapak sayfasına göre **495.652.696 hisse** (8.12.2026). 386 milyon rakamı eskiydi. Bir yılda +%11 arttı.
- **Q1 mali 2027 (10.12):**
  - Satış yok.
  - Üretim 80.399 libre; gelecek çeyrek beklentisi 110–125 bin libre.
  - Nakit maliyet 30,91 $/libre.
  - Nakit 495 M$'dan **435 M$'a** düştü. Likit varlıklar 686 M$, borç yok.
- **Uranyum:** Vadeli fiyat Kasım'dan beri ~90 $/libre civarında.
- **Not:** Yahoo'daki analist ortalama hedefi 15,66 $'dan 12,50 $'a düştü. Adil değer buna göre 8,75 $'a indi.

#### 14. AST SpaceMobile (ASTS) — Zayıflıyor
- **Fiyat ve değer:** 24,83 $ (31.12; Aralık'ta −%13, 2026'da −%66). Piyasa değeri ~9,7 milyar $. 390 milyon hisse var; bir yılda +%25 arttı.
- **Aralık:**
  - 21.12: AT&T, T-Mobile ve Verizon'un ortak girişimi, doğrudan telefona uydu hizmeti için ilk ortak olarak AST'yi seçti. Anlaşma "prensipte", münhasır değil ve mali koşullar açıklanmadı. Hisse önce %21 yükseldi, sonra kazancı geri verdi.
  - Blue Origin'in BlueBird 17–19'u taşıyacak fırlatması ~8 Mart'a kaydı. 2027 ortasına kadar 45 uydu hedefi zor görünüyor.
  - BlueBird 14–16'nın ~30.12'de Falcon 9 ile fırlatıldığı bildirildi; **doğrulanmadı**.
- **Bilanço:** Nakit 2,8 milyar $, borç 4,12 milyar $. Son 12 ayda serbest nakit akışı ~−1,8 milyar $.

#### 15. Ginkgo Bioworks (DNA) — Zayıflıyor
- **Fiyat ve değer:** 6,74 $ (31.12; −%11). Piyasa değeri ~0,44 milyar $.
- **Aralık:** Şirket haberi yok. Analistlerin ortalama görüşü "Azalt"; BTIG "Sat" diyor, hedefi 5 $.
- **Bilanço:** Nakit 285 M$. 2026 nakit yakma beklentisi 125–150 M$; runway ~2 yıl (tahmini).
- **Gerekçe:** Gelir küçülmeye devam ediyor, hisse yeni dipte.

#### 16. Lightwave Logic (LWLG) — Zayıflıyor · *listeden çıkarılması düşünülebilir*
- **Fiyat ve değer:** 2,80 $ (31.12; −%12). Piyasa değeri ~0,43 milyar $. 154,5 milyon hisse var. Hisse satış programı (ATM) neredeyse bitti.
- **17.12:** Pomerantz hukuk bürosu, seri üretimin 2028'e ertelenmesinin ardından yatırımcılar adına inceleme başlattı.
- **Bilanço:** Nakit 87,8 M$. Yeni sermaye artırımı olası.
- **Gerekçe:** İkinci ay üst üste zayıflıyor ve olumlu bir gelişme yok.

#### 17. Serve Robotics (SERV) — Zayıflıyor · *listeden çıkarılması düşünülebilir*
- **Fiyat ve değer:** ~2,03 $ (31.12 gün içi; −%20). Piyasa değeri ~0,18 milyar $. 87,9 milyon hisse var; bir yılda +%44 arttı.
- **Aralık:**
  - T-Mobile ile çok yıllık bağlantı ortaklığı (başlangıçta 1.700 robot). Mali koşulları yok.
  - BD ile eczane robotiği keşif çalışması.
  - Chicago'ya genişleme.
- **Bilanço:** Nakit 198 M$, çeyreklik nakit yakma ~41 M$. Runway ~4–5 çeyrek; sermaye artırımı neredeyse kaçınılmaz.

### 100x / 1.000x teorik hesap

Bir şirketin 100 katına çıkması, piyasa değerinin 100 katına ulaşması demektir. Tabloda bunun için gereken yıllık gelir (5–10x satış çarpanıyla) ve net kâr (20–30x F/K ile) gösteriliyor.

| Sembol | Bugünkü piyasa değeri | 100x değeri | Gereken gelir (5–10x satış) | Gereken net kâr (20–30x) | 1.000x değeri |
|---|---|---|---|---|---|
| POET | 0,62 milyar $ | 62 milyar $ | 6–12 milyar $ | 2,1–3,1 milyar $ | 620 milyar $ |
| BKSY | 0,69 milyar $ | 69 milyar $ | 7–14 milyar $ | 2,3–3,5 milyar $ | 690 milyar $ |
| SATL | 0,39 milyar $ | 39 milyar $ | 4–8 milyar $ | 1,3–2,0 milyar $ | 390 milyar $ |
| AMSC | 1,23 milyar $ | 123 milyar $ | 12–25 milyar $ | 4–6 milyar $ | 1,2 trilyon $ |
| LASR | 2,27 milyar $ | 227 milyar $ | 23–45 milyar $ | 8–11 milyar $ | 2,3 trilyon $ |
| NVTS | 1,86 milyar $ | 186 milyar $ | 19–37 milyar $ | 6–9 milyar $ | 1,9 trilyon $ |
| MP | 7,5 milyar $ | 750 milyar $ | 75–150 milyar $ | 25–38 milyar $ | 7,5 trilyon $ |
| BEAM | 2,64 milyar $ | 264 milyar $ | 26–53 milyar $ | 9–13 milyar $ | 2,6 trilyon $ |
| RGTI | 3,4 milyar $ | 340 milyar $ | 34–68 milyar $ | 11–17 milyar $ | 3,4 trilyon $ |
| QUBT | 1,17 milyar $ | 117 milyar $ | 12–23 milyar $ | 4–6 milyar $ | 1,2 trilyon $ |
| RXRX | 1,8 milyar $ | 180 milyar $ | 18–36 milyar $ | 6–9 milyar $ | 1,8 trilyon $ |
| RKLB | ~33 milyar $ | 3,3 trilyon $ | 330–660 milyar $ | 110–165 milyar $ | 33 trilyon $ |
| UEC | 2,75 milyar $ | 275 milyar $ | 28–55 milyar $ | 9–14 milyar $ | 2,8 trilyon $ |
| ASTS | 9,7 milyar $ | 970 milyar $ | 97–194 milyar $ | 32–49 milyar $ | 9,7 trilyon $ |
| DNA | 0,44 milyar $ | 44 milyar $ | 4–9 milyar $ | 1,5–2,2 milyar $ | 440 milyar $ |
| LWLG | 0,43 milyar $ | 43 milyar $ | 4–9 milyar $ | 1,4–2,2 milyar $ | 430 milyar $ |
| SERV | 0,18 milyar $ | 18 milyar $ | 2–4 milyar $ | 0,6–0,9 milyar $ | 180 milyar $ |

**Kıyas:**
- Dünyanın en büyük şirketleri birkaç trilyon dolar değerinde. NVIDIA bile Aralık'taki düşüşten sonra ~3,3 trilyon $ civarında (hesaplanmış, yaklaşık).
- **1.000x senaryolarının neredeyse hepsi, bugünkü en büyük şirketlerin boyutuna ya da ötesine ulaşmayı gerektiriyor.** Bu pratikte imkânsıza yakın.
- 100x bile şu anlama geliyor:
  - BKSY'nin yıllık gelirinin ~145 M$'dan 7–14 milyar $'a çıkması gerekir. Bu, bugünkü ticari uydu görüntüleme pazarının tamamından büyük.
  - POET'in gelirinin ~4 M$'dan 6–12 milyar $'a çıkması gerekir.
  - LASR'ın yıllık gelirinin ~320 M$'dan 23–45 milyar $'a çıkması gerekir.
- **Sonuç:** 100x ihtimali tek tek her şirket için çok düşük (yüzde birlerin altında). 1.000x ise fiilen yok denecek kadar düşük. Bu hisselerin çoğu için daha olası senaryo, sulandırma veya başarısızlık nedeniyle sert değer kaybıdır.

### Önceki rapora göre önemli değişiklikler

1. **RGTI "Zayıflıyor"dan "Güçleniyor"a döndü ve kısa listeye geri girdi.** C-DAC kabulüyle 2026 gelir hedefi teyit edildi.
2. **QUBT "Güçleniyor" etiketi aldı.** THAAD siparişi geldi ve piyasa değeri nakdin altında. Geçen ayki "çıkarılması düşünülebilir" notu kaldırıldı.
3. **BKSY 2. sıraya çıktı, SATL 3. sıraya indi.** İkisi de güçleniyor. BKSY'nin ölçeği ve sözleşme kalitesi daha iyi; SATL'de Palantir belirsizliği sürüyor.
4. **LASR (nLIGHT) yeni aday olarak eklendi.** İzleme listesine de eklendi; Yahoo sembolü `prices/semboller.txt` dosyasına yazıldı.
5. **MP ve RKLB "Güçleniyor" etiketi aldı.** MP için Pentagon mıknatıs yasağı yürürlüğe girdi, RKLB'nin Iridium satın alması erken kapandı.
6. **DNA "Zayıflıyor" etiketi aldı.** LWLG ve SERV için "listeden çıkarılması düşünülebilir" notu sürüyor; ikisi de ikinci aydır zayıflıyor.

---

## (B)+(C) İzleme listesi: adil değer ve sıralama (1.1.2027)

**Kurallar 29.11.2026 ile aynı:**
- **Kârlı şirketler:** adil değer = DÜŞÜK olanı: (gelecek yıl HBK × sektör F/K) ve (analist ortalama hedefi × 0,9).
- **Kâr etmeyenler:** analist hedefi × 0,7 (5 veya daha fazla analist varsa) ya da × 0,6. Güvenlik marjı %50.
- **BIST:** DÜŞÜK olanı: (HBK × 10) ve (analist hedefi × 0,85).
- **Hedef alım fiyatı** = adil değer × (1 − güvenlik marjı).
- **Puan** = iskonto (−40 ile +45 arasında sınırlı) + kalite puanı + (temettü verimi ≥ %2,5 ise +5).
- **Elle düzeltme:** NVDA puana göre 1. sıradaydı, 3. sıraya alındı. Nedeni: CEO Jensen Huang'ın yönetim kurulu incelemesi ve ABD'nin Çin'e çip ihracatı denetimleri, puana yansımayan yönetişim ve yasal riskler oluşturuyor. Hisse Ekim zirvesinden ~%44 aşağıda, ama iş sonuçları güçlü (çeyrek geliri +%103).
- Para birimleri: GBX = peni, TRY = TL, CNY = yuan.

| Sıra | Sembol | Para | Fiyat | Adil değer | İskonto | Hedef alım | Önceki sıra → değişim |
|---|---|---|---|---|---|---|---|
| 1 | TSM | USD | 339,1 | 515,3 | %34 | 386,5 | 3 (▲2) |
| 2 | FROTO | TRY | 63,25 | 100,2 | %37 | 70,14 | 1 (▼1) |
| 3 | NVDA | USD | 134,8 | 208,7 | %35 | 146,1 | 2 (▼1) |
| 4 | TCELL | TRY | 83,95 | 127,7 | %34 | 89,39 | 6 (▲2) |
| 5 | SAHOL | TRY | 78,45 | 124,8 | %37 | 87,36 | 5 (=) |
| 6 | ASML.AS | EUR | 1.295 | 1.711 | %24 | 1.283 | 4 (▼2) |
| 7 | MGROS | TRY | 426,0 | 613,6 | %31 | 429,5 | 7 (=) |
| 8 | CHRT.L | GBX | 1.166 | 1.443 | %19 | 1.010 | 13 (▲5) |
| 9 | FRES.L | GBX | 2.271 | 2.803 | %19 | 1.962 | 9 (=) |
| 10 | XYL | USD | 95,29 | 112,5 | %15 | 90,00 | 10 (=) |
| 11 | CCJ | USD | 65,91 | 82,40 | %20 | 57,68 | 12 (▲1) |
| 12 | MDT | USD | 92,60 | 97,20 | %5 | 77,76 | 17 (▲5) |
| 13 | PAAS | USD | 32,67 | 39,72 | %18 | 27,80 | 8 (▼5) |
| 14 | RIO.L | GBX | 6.045 | 6.752 | %10 | 4.726 | 18 (▲4) |
| 15 | CENER.AT | EUR | 21,78 | 23,76 | %8 | 16,63 | 15 (=) |
| 16 | 688256.SS | CNY | 837,7 | 911,8 | %8 | 547,1 | 38 (▲22) |
| 17 | SAN.PA | EUR | 100,6 | 100,6 | %0 | 80,48 | 20 (▲3) |
| 18 | GLEN.L | GBX | 491,2 | 568,4 | %14 | 397,9 | 11 (▼7) |
| 19 | SATL | USD | 2,56 | 6,16 | %58 | 3,08 | 21 (▲2) |
| 20 | ISRG | USD | 430,4 | 439,8 | %2 | 329,9 | 22 (▲2) |
| 21 | PGSUS | TRY | 170,4 | 197,4 | %14 | 138,2 | 16 (▼5) |
| 22 | THYAO | TRY | 344,0 | 396,1 | %13 | 277,3 | 19 (▼3) |
| 23 | FCX | USD | 56,30 | 60,98 | %8 | 42,69 | 14 (▼9) |
| 24 | ASTOR | TRY | 151,0 | 172,1 | %12 | 120,5 | 26 (▲2) |
| 25 | SHEL.L | GBX | 3.886 | 3.936 | %1 | 2.755 | 24 (▼1) |
| 26 | COPX | USD | 62,87 | – | – | – | 25 (▼1) |
| 27 | PG | USD | 172,6 | 156,2 | −%11 | 125,0 | 27 (=) |
| 28 | NEE | USD | 82,25 | 74,28 | −%11 | 59,42 | 29 (▲1) |
| 29 | UEC | USD | 5,55 | 8,75 | %37 | 4,38 | 23 (▼6) |
| 30 | EKGYO | TRY | 15,55 | 19,76 | %21 | 11,86 | 32 (▲2) |
| 31 | LMT | USD | 628,9 | 566,4 | −%11 | 453,1 | 28 (▼3) |
| 32 | BKSY | USD | 16,62 | 25,14 | %34 | 12,57 | 39 (▲7) |
| 33 | TECK | USD | 50,43 | 48,96 | −%3 | 34,27 | 43 (▲10) |
| 34 | ASTS | USD | 24,83 | 36,51 | %32 | 18,25 | 41 (▲7) |
| 35 | ARM | USD | 171,6 | 154,7 | −%11 | 108,3 | 37 (▲2) |
| 36 | SCCO | USD | 145,9 | 132,1 | −%10 | 92,47 | 34 (▼2) |
| 37 | ALV.DE | EUR | 486,4 | 400,8 | −%21 | 320,6 | 31 (▼6) |
| 38 | TUPRS | TRY | 374,5 | 340,1 | −%10 | 238,1 | 36 (▼2) |
| 39 | BEAM | USD | 26,46 | 34,73 | %24 | 17,36 | 40 (▲1) |
| 40 | RGTI | USD | 9,90 | 12,92 | %23 | 6,46 | 33 (▼7) |
| 41 | BIMAS | TRY | 417,0 | 390,7 | −%7 | 273,5 | 30 (▼11) |
| 42 | LWLG | USD | 2,80 | 3,60 | %22 | 1,80 | 47 (▲5) |
| 43 | POET | USD | 3,56 | 4,53 | %21 | 2,27 | 48 (▲5) |
| 44 | RR.L | GBX | 1.497 | 1.230 | −%22 | 861,0 | 35 (▼9) |
| 45 | MYCR.ST | SEK | 316,8 | 257,4 | −%23 | 180,2 | 42 (▼3) |
| 46 | RKLB | USD | 51,95 | 62,84 | %17 | 31,42 | 46 (=) |
| 47 | KRDMD | TRY | 33,26 | 35,62 | %7 | 21,37 | 49 (▲2) |
| 48 | BHP | USD | 75,66 | 57,79 | −%31 | 40,45 | 44 (▼4) |
| 49 | JNJ | USD | 257,1 | 179,9 | −%43 | 143,9 | 50 (▲1) |
| 50 | MP | USD | 42,14 | 44,06 | %4 | 22,03 | 45 (▼5) |
| 51 | LASR | USD | 39,01 | 39,90 | %2 | 19,95 | – (yeni) |
| 52 | ASELS | TRY | 406,8 | 208,7 | −%95 | 146,1 | 51 (▼1) |
| 53 | MRNA | USD | 255,0 | 118,9 | −%114 | 59,45 | 52 (▼1) |
| 54 | DNA | USD | 6,74 | 4,80 | −%40 | 2,40 | 53 (▼1) |

**Hedef alım fiyatının altında olanlar:**
- TSM: 339,1 < 386,5
- FROTO: 63,25 < 70,14
- NVDA: 134,85 < 146,1 (yönetişim riski var; yukarıya bakın)
- TCELL: 83,95 < 89,39
- SAHOL: 78,45 < 87,36
- MGROS: 426,0 < 429,5 (tam sınırda)
- SATL: 2,56 < 3,08 (spekülatif)

**Yakın olan:** ASML.AS (1.294,6; hedef 1.283, %1 üstünde).

**Sırası en çok değişenler:**
- **Cambricon ▲22 (38→16):** Fiyat Aralık'ta ~%21 düştü; belirgin bir şirket haberi bulunamadı. Kâr tahmini (HBK 20,26) hâlâ yüksek ve marj %40.
- **BIMAS ▼11 (30→41):** Fiyat ~%12 yükseldi ve adil değerin üstüne çıktı.
- **TECK ▲10 (43→33):** Fiyat düştü, analist hedefi hafif arttı.
- **FCX ▼9 (14→23):** Fiyat ~%11 yükseldi, HBK tahmini hafif düştü.
- **RR.L ▼9 (35→44):** Fiyat ~%12 yükseldi.
- **BKSY ▲7 (39→32)** ve **ASTS ▲7 (41→34):** Fiyatları düştüğü için iskontoları arttı. ASTS'nin temelleri zayıflıyor.
- **RGTI ▼7 (33→40):** Temeller güçlense de fiyat ~%11 yükseldi ve analist hedefi hafif düştü.
- **GLEN.L ▼7 (11→18).**
- **UEC ▼6 (23→29):** Analist hedefi 15,66'dan 12,50'ye düştü.
- **LASR yeni:** 51. sırada (kâr etmeyen spekülatif kategori: −30 puan).

**Veri notları:**
- **JNJ:** %43 pahalı görünüyor. Bunun nedeni kuralın ilaç sektörü için F/K 16 öngörmesi; piyasa JNJ'yi daha yüksek bir çarpanla fiyatlıyor.
- **MRNA:** Fiyat (255 $) analist hedefinin (170 $) çok üstünde.
- **ASELS:** Fiyat ~%23 yükseldi; adil değerin (HBK 20,87 × 10) çok üstünde.
- **KRDMD:** Yahoo'nun gelecek yıl HBK tahmini (0,17) son 12 ay HBK'sıyla (5,17) çok çelişkili. Bu yüzden "kârlılığı zayıf" kuralı uygulandı.
- **Cenergy:** Analist tahmini yok. Son 12 ay HBK'sı × 1,2 büyüme varsayımı kullanıldı.
- **MP:** Gelecek yıl HBK tahmini küçük bir pozitif değer (0,28). Kârlılık çok zayıf olduğu için spekülatif kural uygulandı.
- **LASR:** Gelecek yıl HBK tahmini pozitif (0,86), ama son 12 ay GAAP zararda. Bu yüzden spekülatif kural uygulandı: 57 × 0,7.
- **Yıl dönümü:** Yahoo'nun "+1y" tahmini, şirketler 2026 sonuçlarını açıklayana kadar büyük ölçüde 2027 yılını gösteriyor. Şubat–Mart raporlarından sonra 2028'e kayabilir ve adil değerler sıçrayabilir.

---

## Kaynaklar

**Şirket dosyaları (SEC) ve basın bültenleri**
- Rocket Lab Iridium kapanışı (8-K): https://www.sec.gov/Archives/edgar/data/0001819994/000175392626002444/g086077_ex99-1.htm
- Rocket Lab 105. Electron fırlatması: https://finviz.com/news/436444/mission-success-rocket-lab-closes-out-record-breaking-2026-with-105th-electron-launch · Uzay Kuvvetleri: https://finviz.com/news/435296/rocket-lab-launches-first-mission-under-record-266m-contract-with-us-space-force
- UEC Q1 mali 2027 10-Q (hisse sayısı): https://www.sec.gov/Archives/edgar/data/0001334933/000143774926039279/uec20261031_10q.htm · Sonuçlar: https://finviz.com/news/432099/uranium-energy-corp-reports-first-quarter-fiscal-2027-results
- nLIGHT Q3 2026 (8-K): https://www.sec.gov/Archives/edgar/data/0001124796/000112479626000041/exhibit991-q32026.htm
- Rigetti C-DAC kabulü: https://www.globenewswire.com/news-release/2026/12/29/3428004/0/en/rigetti-deploys-india-s-largest-operational-quantum-computer-108-qubit-system-accepted-by-c-dac.html
- Satellogic 13 M$ uydu satışı: https://finviz.com/news/432226/satellogic-signs-13-million-agreement-to-deliver-in-orbit-newsat-satellite-to-an-international-government-customer · CFO ataması: https://www.globenewswire.com/news-release/2026/12/23/3427129/0/en/kevin-mcdonnell-appointed-as-chief-financial-officer-of-satellogic.html
- BlackSky NRO: https://finviz.com/news/428538/nro-expands-blacksky-eocl-contract-with-the-addition-of-gen-3-assured-access-services · Yatırımcı Günü: https://finviz.com/news/429038/blacksky-hosts-2026-investor-day · Gen-3: https://www.morningstar.com/news/business-wire/20261217405922/blackskys-newest-gen-3-satellite-delivers-first-light-imagery-within-36-hours-of-launch · RSU: https://www.webull.com/news/15979023045846016
- Beam ASH verisi: https://www.globenewswire.com/news-release/2026/12/12/3420309/0/en/index.html · JPM: https://finviz.com/news/434583/beam-therapeutics-to-present-at-45th-annual-jp-morgan-healthcare-conference · Basın bültenleri: https://investors.beamtx.com/press-releases
- Navitas–X-FAB: https://finviz.com/news/433460/navitas-and-x-fab-announce-long-term-strategic-partnership-to-boost-us-domestic-sic-manufacturing-for-the-next-gen-ai-infrastructure-market · Wolfspeed davası: https://finviz.com/news/436066/wolfspeed-patent-infringement-lawsuit-against-navitas-paused-for-patent-office-reexaminations
- QUBT THAAD: https://finviz.com/news/430638/quantum-computing-inc-announces-agreement-to-support-critical-us-defense-technology-program · Konferanslar: https://finviz.com/news/434708/quantum-computing-inc-announces-participation-in-january-2027-investor-conferences
- Serve Robotics T-Mobile: https://www.globenewswire.com/news-release/2026/12/11/3419877/0/en/index.html · BD: https://www.morningstar.com/news/pr-newswire/20261203ny11878/bd-and-serve-robotics-explore-the-future-of-robotics-in-pharmacy · Chicago: https://finviz.com/news/428872/serve-robotics-expands-operations-to-chicagos-south-side
- Recursion işe alım ödülü: https://finviz.com/news/433591/recursion-reports-grant-of-inducement-awards-as-permitted-by-the-nasdaq-listing-rules
- MP Materials yönetim kurulu: https://finviz.com/news/435020/mp-materials-elects-joseph-w-gorder-to-board
- AST SpaceMobile operatör ortak girişimi: https://about.att.com/story/2026/jv-ast-satellite-partner.html

**Haber ve analiz**
- NVIDIA düşüşü ve CEO incelemesi: https://stockanalysis.com/news/nvidia-closes-below-pre-huang-return-price/ · https://cryptobriefing.com/nvidia-shares-drop-inverse-etfs-surge/
- Rocket Lab Viasat siparişi: https://www.satellitetoday.com/manufacturing/2026/12/15/rocket-lab-signs-591-million-manufacturing-contract-with-viasat/ · Neutron: https://www.webull.com/news/16053415657505792
- ASTS Blue Origin gecikmesi: https://www.advanced-television.com/2026/12/21/blue-origins-catastrophic-delay/ · AT&T testi: https://www.tikr.com/blog/ast-spacemobile-slips-4-despite-att-handoff-win-now-down-67-in-2026
- Uranyum fiyatı: https://tradingeconomics.com/commodity/uranium/news/511813
- nLIGHT: https://finviz.com/news/433573/bull-of-the-day-nlight-lasr · LightPath: https://finviz.com/news/420532/lightpath-technologies-reports-fiscal-2027-first-quarter-financial-results
- Rigetti: https://247wallst.com/investing/2026/12/30/an-important-operational-milestone-says-rigetti-ceo-subodh-kulkarni-the-quantum-stock-has-lost-53-this-year-despite-delivering-indias-largest-quantum-computer/ · CHIPS hisseleri: https://247wallst.com/investing/2026/12/28/rigetti-is-down-10-in-a-week-and-sliding-6-today-as-quantum-stocks-sell-off-what-will-it-take-to-get-rgti-stock-back-to-11/
- QUBT nakit/değer: https://www.tikr.com/blog/quantum-computing-inc-is-down-46-in-2026-and-worth-less-than-its-cash-and-investments-time-to-load-up
- Lightwave Logic yatırımcı incelemesi: https://www.morningstar.com/news/pr-newswire/20261217dc22747/investor-alert-pomerantz-law-firm-investigates-claims-on-behalf-of-investors-of-lightwave-logic-inc-lwlg
- MP mıknatıs yasağı: https://kalkine.com/news/mining/why-is-mp-materials-nysemp-jumping-12-as-rare-earth-stocks-rally-ahead-of-a-january-magnet-rule · https://www.trefis.com/stock/mp/articles/639746/what-could-send-mp-materials-stock-higher/2026-12-29
- Beam: https://www.bostonglobe.com/2026/12/14/business/beam-therapeutics-crispr-therapy-sickle-cell-disease/
- Ginkgo: https://www.marketbeat.com/instant-alerts/price-ginkgo-bioworks-nyse-dna-shares-gap-up-still-a-buy-2026-12-21/
- POET: https://www.marketbeat.com/instant-alerts/price-poet-technologies-nasdaq-poet-stock-price-down-53-heres-why-2026-12-28/
- AMSC sonuç tarihi: https://www.earningswhispers.com/stocks/amsc
- Kur (GBP/USD): https://fxstreet.com/news/british-pound-tests-2026-lows-as-dollar-hits-fresh-highs-202612301512

**Piyasa verisi (fiyat, hisse sayısı, sahiplik)**
- stockanalysis.com istatistik sayfaları: https://stockanalysis.com/stocks/poet/statistics · https://stockanalysis.com/stocks/satl/statistics/ · https://stockanalysis.com/stocks/bksy/statistics/ · https://stockanalysis.com/stocks/amsc/statistics · https://stockanalysis.com/stocks/nvts/statistics/ · https://stockanalysis.com/stocks/rgti/statistics/ · https://stockanalysis.com/stocks/qubt/statistics/ · https://stockanalysis.com/stocks/lwlg/statistics/ · https://stockanalysis.com/stocks/serv/statistics/ · https://stockanalysis.com/stocks/rxrx/statistics/ · https://stockanalysis.com/stocks/beam/statistics/ · https://stockanalysis.com/stocks/dna/statistics/ · https://stockanalysis.com/stocks/mp/statistics/ · https://stockanalysis.com/stocks/rklb/statistics/ · https://stockanalysis.com/stocks/ASTS/statistics/ · https://stockanalysis.com/stocks/uec/statistics/ · https://stockanalysis.com/stocks/lasr/statistics/
- Fiyatlar: https://massive.com/quote/satl.md · https://massive.com/quote/bksy.md · https://massive.com/quote/amsc.md · https://markets.financialcontent.com/wss/quote?Symbol=nq%3Aqubt · https://markets.financialcontent.com/newsok/quote?Symbol=NQ%3ASERV · https://www.quiverquant.com/stock/RXRX/historical-prices/
- İzleme listesi fiyatları ve temel veriler: Yahoo Finance üzerinden `prices/temel.json`, `prices/yabanci.json`; BIST için `prices/bist.json` (bu repoda).

*"Doğrulanmadı" olarak işaretlenen bilgiler güvenilir bir kaynakta teyit edilemedi.*
