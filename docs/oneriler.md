# Öneriler: veri kaynakları, haftalık özet, takvim

Durum: yalnızca öneri. Kemal onaylamadan kurulum yapılmayacak.
Kural: ücretli API yok. "Doğrula" yazan maddeler denenmeden kesin bilgi sayılmaz.

## 1. ikas stok ve ürün verisi

**Öneri (A): Excel'i Drive'a koymak (en kolay, sıfır kurulum)**
1. Ayşenur ikas panelinden ürün ve stok listesini Excel olarak dışa aktarır. Menü yeri: Ürünler > Dışa aktar. *Doğrula.*
2. Dosyayı ortak bir Google Drive klasörüne (ör. `duck.ist/stok/`) aynı adla yükler ya da üzerine yazar.
3. Claude dosyayı Drive'dan okur, panodaki stok kartlarını günceller.

- Sıklık: haftada bir veya kampanya öncesi yeterli. Her gün gerekirse günlük.
- Artısı: yeni hesap ya da uygulama gerekmez.
- Eksisi: elle dışa aktarım gerekir.

**Sonra (B): ikas API.**
ikas'ın geliştirici API'si var. Uygulama oluşturmak ve anahtar almak gerekir. Ücretsiz olup olmadığı ve hangi pakette açık olduğu: *doğrula*. A yöntemi oturunca bakılır.

## 2. Instagram (işletme hesabı)

**Öneri (A): Elle, haftalık 5 dakika.**
- Ayşenur haftada bir Instagram'daki "Profesyonel panel" ya da Meta Business Suite > İstatistikler ekranından son gönderilerin erişim, beğeni, kaydetme ve yorum sayılarını panodaki forma girer.
- Meta Business Suite'te dışa aktarma (CSV) seçeneği varsa dosya Drive'a konur, Claude okur. *Doğrula.*

**Sonra (B): Instagram Graph API.**
- Meta'nın resmî API'si ücretsiz.
- Şartlar: işletme hesabının bir Facebook sayfasına bağlı olması, bir Meta geliştirici uygulaması ve erişim anahtarı. Anahtar Kemal'in onayıyla, güvenli yerde tutulur; depoya asla girmez.
- Kurulumu yarım saat ile bir saat sürer. Anahtarın süresi dolabilir; bakım ister.

## 3. TikTok

**Öneri (A): Elle.**
TikTok Studio > Analizler ekranından haftalık izlenme, beğeni ve paylaşım sayıları forma girilir. Veri indirme seçeneği: *doğrula*.

**(B): API.**
TikTok'un resmî API'si başvuru ve uygulama onayı istiyor. Küçük hesap için şimdilik zahmetine değmez.

## 4. Haftalık özet

**Öneri: Claude'da zamanlanmış görev (ek ücret yok, mevcut abonelik içinde).**
- Zaman: her pazartesi sabah (saat Kemal'den sorulacak).
- Görev şunları okur: panonun veritabanı, Drive'daki son ikas Excel'i, girilmiş sosyal medya rakamları.
- Özet içeriği:
  - Geçen hafta yapılanlar ve kalanlar
  - Bu haftanın gönderi planı ("ne paylaşacağım")
  - Yaklaşan kampanyalar ve tarihler
  - Stoğu azalan ürünler (Excel varsa)
  - Gönderi performansı (en iyi 3)
- Özet nereye gidecek? Seçenekler:
  - (a) Panoda "Bu hafta" kartı
  - (b) Kemal ve Ayşenur'a e-posta taslağı
  - (c) İkisi birden
- Not: ilk sürümde veri az olacağı için özet kısa olur. Boş kalan bölümde "veri yok" yazar; tahmin yazılmaz.

## 5. Takvim hatırlatmaları

**Öneri: Ortak bir Google Takvim.**
1. Kemal'in hesabında "duck.ist" adlı ayrı bir takvim açılır. Kems takvimlerine karışmaz.
2. Takvim Ayşenur ile paylaşılır (ücretsiz, Google hesabı yeterli).
3. Panodaki kampanya ve önemli tarihler buraya etkinlik olarak eklenir. Kampanya başlangıcından 3 gün önce ve 1 gün önce bildirim gider.
4. Eşitleme: haftalık özet görevi yeni tarihleri takvime ekler. İlk başta Claude'a "takvime ekle" demek de yeter.

İlk girilecek tarihler (önerilen; Kemal ve Ayşenur seçecek):
- Aralık kampanyası ("Merhaba Aralık!") bitiş tarihi
- Yılbaşı: 31 Aralık
- Sevgililer Günü: 14 Şubat
- Anneler Günü (Türkiye): mayıs ayının 2. pazarı
- Okula dönüş dönemi (sırt çantası için)
- Yaz ve plaj sezonu açılışı (Sunkissed Ducky için)

## Kemal'e sorulacaklar (tek tek)
1. ikas Excel'i nereye konsun? a) Ortak Drive klasörü b) Kemal'in Drive'ı c) Panoya yükleme
2. Haftalık özet hangi gün ve saatte gelsin? a) Pazartesi 09:00 b) Pazar akşamı c) Başka
3. Özet nereye gitsin? a) Panoya b) E-postaya c) İkisine
4. Ayrı bir "duck.ist" Google Takvimi açılsın ve Ayşenur'la paylaşılsın mı? a) Evet b) Hayır, Kemal'in ana takvimine eklensin
5. Instagram API kurulumu (B) ne zaman denensin? a) Şimdi b) Elle yöntem bir ay oturduktan sonra c) Gerek yok
