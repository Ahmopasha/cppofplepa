---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.1 Garanti seviyeleri"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 13.1 Garanti seviyeleri

Cilt I Kısım 18'de hatanın nasıl gönderilip yakalandığı anlatılmıştı. Bu bölümün konusu,
bir fonksiyonun hata durumunda **ne vaat ettiğidir.**

Dört seviye vardır ve zayıftan güçlüye sıralanır.

**Garanti yok.** Hata durumunda kaynak sızabilir, nesne tutarsız kalabilir. Kabul
edilebilir değildir; bu düzeydeki kod düzeltilmelidir.

**Temel garanti** *(basic guarantee)*. Kaynak sızıntısı yoktur ve programın durumu
geçerlidir. Ama hangi duruma geçildiği belirtilmemiştir; nesne değişmiş olabilir.

**Güçlü garanti** *(strong guarantee)*. Temel garantinin üzerine şunu ekler: hata
oluşursa program, işlem hiç başlamamış gibi **eski durumuna döner.** İşlem ya tamamen
yapılır ya hiç yapılmaz.

**Hata göndermeme garantisi** *(nothrow guarantee)*. Fonksiyondan hata ile çıkılmaz. Dilde
bunu bildirmenin yolu `noexcept` belirtecidir (Kısım 13.2); ama garanti belirtece bağlı
değildir, belirteç taşımayan bir fonksiyon da bu garantiyi verebilir.

Kısım 2.6'daki `std::vector` örneği bu sıralamanın somut uygulamasıydı: `reserve` ve sona
tek öğe ekleme gibi işlemlerde `std::vector` güçlü garanti verir; tek istisna aşağıdadır.
Bu yüzden yer değiştirirken, tür kopyalanabiliyorsa taşıyan kurucu işlevi yalnızca
`noexcept` ise kullanır, değilse kopyalar; tür kopyalanamıyorsa hata gönderebilen taşıyan
kurucu işlevi de kullanır, ama o durumda güçlü garanti yoktur.

Güçlü garanti bedava değildir; genellikle geçici bir kopya oluşturup başarı hâlinde takas
etmeyi gerektirir. Kısım 2.8'deki copy-and-swap deyimi tam olarak bu düzeni kurar.

> Her fonksiyon için **hangi garantiyi verdiğinizi belgeleyin.** Belgelenmemiş bir
> garanti, çağıran kod tarafından varsayılamaz.
