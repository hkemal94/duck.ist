# Sonraki adımlar: öneriler

Pano: https://claude.ai/artifact/YYbGBNHx96xzC5qQkQLMEs

Durum: yalnızca öneri. Kemal onaylamadan kurulum yapılmayacak.
Kural: ücretli API yok. "Doğrula" yazan maddeler denenmeden kesin bilgi sayılmaz.

## 0. Önce: paylaşım ve eşzamanlı yazma
- Pano şu an yalnız sahibine açık. Kemal, sayfanın paylaşım ayarından Ayşenur'u (ya da bağlantıya sahip herkesi) eklemeli. Bu ayar Claude araçlarıyla değiştirilemiyor.
- Veri sayfanın içinde tutulduğu için her kayıt yeni bir sürüm oluşturuyor. İki kişi aynı anda kaydederse biri reddedilebilir; o kişi sayfayı yenileyip tekrar kaydeder. Sorun çıkarsa veri ayrı bir veritabanına taşınabilir (ücretsiz).

## 1. ikas stok Excel'ini panoya okutmak

**Öneri (A): Drive üzerinden, Claude günceller (kurulum yok).**
1. Ayşenur ikas'tan ürün ve stok listesini dışa aktarır. Menü yeri: Ürünler > Dışa aktar. *Doğrula.*
2. Dosyayı ortak bir Drive klasörüne `duck.ist/stok/ikas-stok.xlsx` adıyla yükler ve her seferinde üzerine yazar.
3. Claude (Code ya da Ajan Kolu) dosyayı okur. Ürünleri panodaki ürün listesiyle ürün adı veya SKU üzerinden eşleştirir ve stok alanını doldurur.
4. Eşleşmeyen ürünler panodaki "Sorunlar" kartına yazılır. Claude tahminle eşleştirme yapmaz.

**(B): Panoya "Excel yükle" düğmesi.**
- Ayşenur dosyayı doğrudan panoya bırakır, sayfa stokları kendisi günceller.
- Artısı: Claude'a gerek kalmaz. Eksisi: sayfaya dosya okuma kodu eklenmesi gerekir.
- (A) bir iki hafta denenir, sonra (B)'ye geçilir.

**(C): ikas API.** Uygulama ve anahtar ister. Ücret ve paket durumu: *doğrula*. Şimdilik gerek yok.

## 2. Instagram ve TikTok performansı (ücretsiz)

**Öneri (A): Panoda elle girme.**
İçerik planında beğeni ve erişim sütunları zaten var. Ayşenur haftada bir, son gönderilerin rakamlarını şu ekranlardan girer:
- Instagram: Profesyonel panel ya da Meta Business Suite > İstatistikler
- TikTok: TikTok Studio > Analizler

Tahmini süre: haftada 5–10 dakika.

**Kolaylık:** Ekran görüntüsü. Ayşenur istatistik ekranlarının görüntüsünü Drive'a ya da sohbete atar; Claude rakamları okuyup panoya işler. Ek kurulum gerekmez.

**(B): Instagram Graph API (Meta, ücretsiz).**
- Şartlar: işletme hesabının bir Facebook sayfasına bağlı olması, bir Meta geliştirici uygulaması ve erişim anahtarı.
- Anahtar depoya ya da panoya asla girmez; Claude ortamının gizli ayarlarında tutulur.
- Sonuç: rakamlar her gün kendiliğinden gelir. Kurulumu yaklaşık bir saat sürer; anahtarın süresi dolabilir.

**TikTok API:** Başvuru ve onay istiyor. Bu hesap büyüklüğünde değmez; elle girmeye devam edilir.

## 3. Haftalık özet

**Öneri: Claude'da zamanlanmış görev (mevcut abonelik içinde, ek ücret yok).**
- Zaman: her pazartesi sabah (saat Kemal'den sorulacak).
- Görev şunları okur: panonun verisi, Drive'daki son stok dosyası, girilmiş beğeni ve erişim rakamları.
- Özet içeriği:
  - Geçen hafta tamamlananlar ve kalanlar
  - Bu haftanın gönderi planı ("ne paylaşacağım")
  - 2 hafta içindeki kampanya ve tarihler
  - Stoğu azalan ürünler
  - En iyi 3 gönderi
- Özet nereye gidecek?
  - Panonun en üstüne "Bu hafta" kartı olarak yazılır, eski özet notlara arşivlenir.
  - İstenirse e-posta taslağı da hazırlanır.
- Veri olmayan bölümde "veri yok" yazar; tahmin yazmaz.

## 4. Takvim hatırlatması

**Öneri: Ayrı bir "duck.ist" Google Takvimi.**
1. Kemal'in hesabında açılır, Ayşenur ile paylaşılır. Kems takvimlerine karışmaz.
2. Panodaki kampanya ve önemli tarihler buraya etkinlik olarak eklenir. Etkinlikten 3 gün önce ve 1 gün önce bildirim gider.
3. Eşitleme: haftalık özet görevi, panoya yeni eklenmiş tarihleri takvime ekler. Takvimde zaten olanı tekrar eklemez.

## Kemal'e sorulacaklar (tek tek)
1. Panoyu Ayşenur'la nasıl paylaşacaksın? a) Ayşenur'u kişi olarak ekle b) Bağlantıya sahip herkes c) Sonra
2. Stok Excel'i nereye konsun? a) Ortak Drive klasörüne b) Kemal'in Drive'ına c) Doğrudan panoya (B yolu)
3. Instagram ve TikTok rakamları nasıl girilsin? a) Ayşenur elle girsin b) Ekran görüntüsünü atsın, Claude işlesin c) Instagram API kurulsun
4. Haftalık özet ne zaman gelsin? a) Pazartesi 09:00 b) Pazar akşamı c) Başka bir zaman
5. Özet nereye gitsin? a) Panoya b) Panoya ve e-postaya
6. Ayrı bir "duck.ist" takvimi açılsın mı? a) Evet, Ayşenur'la paylaşılsın b) Hayır, Kemal'in ana takvimine eklensin

## Kararlar (5 Aralık 2026)
- Pano "bağlantıya sahip herkes" ile paylaşıldı. Ayşenur Claude'a Google hesabıyla girecek, Kemal onu düzenleyen olarak ekleyecek.
- Stok: Excel doğrudan panoya yükleniyor (`pano/index.html`, "Ürünler ve stok" kartı). Sütunlar otomatik bulunuyor, gerekirse elle seçiliyor. Gerçek ikas dosyasıyla henüz denenmedi; Ayşenur'dan örnek bekleniyor.
- Haftalık özet: panonun "Bu hafta" kartı, panodaki veriden kendiliğinden hazırlanıyor (her açılışta güncel).
- "duck.ist sabah turu" zamanlanmış görevi kapatıldı: görevlere Claude Artifacts bağlantısı eklenemiyor. Görev silinmedi, yalnız kapalı.
- Claude'a bırakılan notları Kemal sohbet açınca Claude okur.
- Takvim: uygulama içinde aylık takvim. Her etkinliğin yanında "Google Takvim'e ekle" bağlantısı var; hatırlatmayı herkes kendi Google Takvim'inde kuruyor.
- Instagram: API kurulacak (Kemal ve Ayşenur birlikte, bir kerelik). O güne kadar rakamlar panoya elle giriliyor.
- Kullanım kılavuzu: `kilavuz/` (Claude sayfası olarak da yayında).
