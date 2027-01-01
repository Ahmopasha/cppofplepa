# Tam denetim — Cilt I Kısım 21

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-20-21)

`gecisler/cilt-1-temel/kisim-20-21.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 660a450d | cümle | `std::string` türünden bir veri elemanı barındıran her sınıf, bir sınıfı başka bir sınıfın parçası yapar. |  | uygun |
| a4118340 | cümle | Bu ilişkinin kendi kuralları vardır: parçaların hangi sırayla hayata geldiği ve özel üye fonksiyonların bu durumda nasıl davrandığı bu bölümün konusu. | 21.2 ve 21.3 bu iki kuralı anlatıyor | uygun |

## Kısım 21 — Composition

`cilt-1-temel/kisim-21-bilesik-nesneler/21-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c6eb8908 | atıf | Cilt I, Kısım 21 |  | uygun |
| cfdcb5b6 | başlık | Kısım 21 — Composition | composition çevrilmeyen terim; sözlükte ilk geçtiği yer Cilt I 17.1 | uygun |

## 21.1 has-a ilişkisi

`cilt-1-temel/kisim-21-bilesik-nesneler/21-01-has-a-iliskisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 94869f9e | cümle | Bir sınıfın, başka bir sınıf türünden veri elemanı barındırmasına *composition* denir. | Terim tanımı; 17.1'dekiyle aynı (Sonradan yalnızca italik değişti.) | uygun |
| c1ea95f4 | cümle | Kurulan ilişki has-a ilişkisidir (bkz. Kısım 17.1). |  | uygun |
| 2c74175e | kod | 6 satır, ilki: `class Motor { /* ... */ };` |  | uygun |
| 0a730896 | cümle | Kalıtımla karşılaştırması Kısım 17.1'de verildi; sorulacak soru "B bir A mıdır" idi. | 17.1'deki soruyla aynı | uygun |
| c4ae337f | cümle | Cevap hayırsa *composition* kullanılır. | 17.1'deki öğüdün yinelemesi; private kalıtım istisnası 21.4'te atıfla veriliyor (Sonradan yalnızca italik değişti.) | uygun |
| c9addaf1 | cümle | Pratikte *composition*, kalıtımdan **çok daha sık** ihtiyaç duyulan araçtır. | Yazarın değerlendirmesi (Sonradan yalnızca italik değişti.) | uygun |
| 7d72fbf6 | atıf | Cilt I, Kısım 17.1 | 17.1 is-a / has-a ayrımını ve composition'ı anlatıyor | uygun |
| 6a210171 | başlık | 21.1 has-a ilişkisi |  | uygun |

## 21.2 Hayata gelme sırası

`cilt-1-temel/kisim-21-bilesik-nesneler/21-02-hayata-gelme-sirasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3085ebcd | cümle | *Composition* ile kurulmuş bir nesne hayata gelirken sıra şudur: |  | uygun |
| d7e8b07a | cümle | Varsa taban sınıfın kurucu işlevi | [class.base.init]/13.1-13.2: veri elemanlarından önce taban sınıflar; birden çok ve sanal taban Cilt II'nin konusu. n4861 ile n4950 aynı | doğru |
| 2f8f2a9d | cümle | Veri elemanları, **sınıf tanımındaki bildirim sırasına göre** | [class.base.init]/13.3; test: bildirim sırası m1, m2 | doğru |
| fcdabde4 | cümle | Sınıfın kendi kurucu işlevinin gövdesi | [class.base.init]/13.4 | doğru |
| 31ce0393 | cümle | Hayat biterken sıra tam tersidir. | [class.dtor] (n4861 /14, n4950 /13): gövde, sonra elemanlar, sonra tabanlar; kurulma sırasının tersi. Test: ~govde, -m2, -m1, -taban | doğru |
| ad440e22 | cümle | Bu, Kısım 17.3'te kalıtım için verilen sıranın aynısıdır; ikisi tek bir kuraldır. | 17.3'teki liste aynı; ikisi de [class.base.init]/13 ve [class.dtor]'a dayanıyor | doğru |
| e0cf7acb | cümle | Veri elemanlarına ilk değer, kurucu işlev ilk değer verme listesinde verilir: | [class.base.init]/1, 7. Sınıf içi ilk değer 12.11'de anlatılmıştı; cümle onu dışlamıyor, örneği tanıtıyor | doğru |
| 55c9221d | kod | 6 satır, ilki: `class Araba {` | Motor(int) bağlamıyla iki derleyicide, C++20 ve C++23 ile derlendi | uygun |
| 9f7773f9 | cümle | Listedeki yazım sırasının hiçbir etkisi yoktur; sıralama bildirim sırasına göredir (bkz. Kısım 12.10). | [class.base.init]/13.3: mem-initializer sırasına bakılmaksızın bildirim sırası; listesi m2, m1 yazılmış sınıfla test edildi | doğru |
| e417f20c | atıf | Cilt I, Kısım 17.3 | 17.3 aynı sırayı veriyor | uygun |
| 46bf83f6 | atıf | Cilt I, Kısım 12.10 | 12.10 kuralı açıkça söylüyor | uygun |
| 48886e26 | başlık | 21.2 Hayata gelme sırası |  | uygun |

## 21.3 Özel üye fonksiyonlar ve composition

`cilt-1-temel/kisim-21-bilesik-nesneler/21-03-ozel-uye-fonksiyonlar-ve-composition.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 262daf73 | cümle | *Composition*'ın en büyük pratik kazancı burada ortaya çıkar. |  | uygun |
| 49a281f0 | cümle | Veri elemanlarınızın hepsi kendi kaynaklarını doğru yönetiyorsa, **sizin kopyalama ve taşıma fonksiyonlarını ve sonlandırıcı işlevi yazmanıza gerek kalmaz** (türemiş sınıf nesneleri taban sınıf göstericisiyle siliniyorsa sanal sonlandırıcı işlev gerekir, Kısım 17.7; onu bildirirseniz derleyici taşıma fonksiyonlarını kendiliğinden bildirmez). | [expr.delete]/3 (sanal sonlandırıcı işlev), [class.copy.ctor]/8 ve [class.copy.assign]/4 (bildirilmiş sonlandırıcı işlev varsa taşıma fonksiyonları örtülü bildirilmez); N4861 ve N4950 aynı. Testte böyle bir sınıf taşınırken kopyalandı. | doğru |
| 1ddb4294 | cümle | Derleyicinin yazdığı fonksiyonlar, sınıf türünden her veri elemanı için o elemanın kendi fonksiyonunu çağırır; kopyalama ve taşıma fonksiyonları yerleşik türden (ör. `int`, gösterici) elemanları doğrudan kopyalar (Kısım 13.2). | [class.copy.ctor]/14, [class.copy.assign]/12, [class.default.ctor] ve [class.base.init]/9, [class.dtor]: sınıf türünden elemanın kendi fonksiyonu, skaler elemanda doğrudan kopyalama | doğru |
| 33cbbcc0 | cümle | Bir elemanın kopyalayan kurucu işlevi ya da kopyalayan atama fonksiyonu silinmiş ya da erişilemez ise, derleyicinin bildirdiği karşılık gelen fonksiyon silinmiş (Kısım 13.10) sayılır. | [class.copy.ctor]/10.1, [class.copy.assign]/7.4: overload resolution silinmiş ya da erişilemez fonksiyon bulursa silinmiş tanımlanır. Cümle öteki nedenleri dışlamıyor; n4861 ile n4950 aynı | doğru |
| 976c7ae1 | kod | 8 satır, ilki: `class Kayit {` | Yorumlar test edildi: b'nin tanımı iki derleyicide sentaks hatası, c geçerli | uygun |
| 95d21b95 | cümle | `std::unique_ptr` (Kısım 25) kopyalanamadığı için `Kayit`'in kopyalayan kurucu işlevi de kopyalayan atama fonksiyonu da silinmiş sayılır; `Kayit` kopyalanamaz, `b`'nin tanımı bu yüzden sentaks hatasıdır. | [unique.ptr.single] (n4950 [unique.ptr.single.general]): kopyalama fonksiyonları = delete; [class.copy.ctor]/10.1, [class.copy.assign]/7.4; static_assert ile sınandı | doğru |
| 62343e57 | cümle | Taşıma fonksiyonları ve sonlandırıcı işlev ise doğru çalışır; tek satır yazmadınız. | [class.copy.ctor]/8: kopyalama, taşıma ataması ve sonlandırıcı bildirilmediği için taşıma örtülü bildirilir; static_assert ile sınandı | doğru |
| b2f8cb5b | cümle | Kısım 13.9'daki *Rule of Zero* tam olarak budur ve *composition* onun uygulama aracıdır. | 13.9'daki kuralla uyuşuyor (kapsam farkı için 17c4b4f2) | uygun |
| 47061ec2 | atıf | Cilt I, Kısım 17.7 | 17.7 taban sınıf göstericisiyle silmede sanal sonlandırıcı işlev gereğini anlatıyor. | uygun |
| 544691a4 | atıf | Cilt I, Kısım 13.2 | 13.2 üye üye kopyalamayı anlatıyor | uygun |
| 6ff92529 | atıf | Cilt I, Kısım 13.10 | 13.10 silinmiş fonksiyonu anlatıyor | uygun |
| 6bf84a13 | atıf | Cilt I, Kısım 25 | 25.2 std::unique_ptr'ın kopyalanamadığını anlatıyor | uygun |
| c6c4b5c3 | atıf | Cilt I, Kısım 13.9 |  | uygun |
| b6ef7420 | başlık | 21.3 Özel üye fonksiyonlar ve composition |  | uygun |

## 21.4 Arayüz devretme

`cilt-1-temel/kisim-21-bilesik-nesneler/21-04-arayuz-devretme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a7d29bb0 | cümle | *Composition*'da, içerdiğiniz nesnenin arayüzü dışarıya **otomatik olarak açılmaz.** | Eleman private ise arayüzüne dışarıdan ulaşılamaz ([class.access.general]/1) | uygun |
| 5fbe44bc | cümle | Açılmasını istediğiniz kısmı kendiniz yazarsınız. |  | uygun |
| bc05ca32 | cümle | Örnekteki `std::map`, anahtarları değerlerle eşleyen bir kaptır (Kısım 23.14); `veri[k] = d`, `k` anahtarına `d` değerini verir, anahtar yoksa ekler. | [map.access]/1: operator[] try_emplace(x).first->second döndürür; anahtar yoksa eleman eklenir, sonra d atanır. Testte ikinci ekleme değeri değiştirdi, boyut artmadı. | doğru |
| 2569b2a1 | kod | 7 satır, ilki: `class Sozluk {` | Giderilmiş: kod öncesindeki cümle std::map'i ve veri[k] = d'yi açıklıyor, Kısım 23.14'e atıf veriyor. Kod iki derleyicide C++20 ve C++23 ile derlendi. | uygun |
| a26849fa | cümle | Bu bir kısıtlama değil, **üstünlüktür.** | Yazarın değerlendirmesi | uygun |
| 2f21aa29 | cümle | `public` kalıtımda taban sınıfın `public` üyeleri türemiş sınıfın da `public` üyeleri olur; istemediğiniz fonksiyonlar da dışarıya açılır. | [class.access.base]/1; n4861 ile n4950 aynı | doğru |
| 8c19d097 | cümle | *Composition*'da ne açacağınıza siz karar verirsiniz. |  | uygun |
| 0ba03aed | cümle | `private` kalıtımın *composition* ile karşılaştırması ve hangi üç durumda tercih edilmesi gerektiği: **Cilt II, Kısım 6.7.** | 6.7 iki durumu sayıyor, üçüncüsü için 6.8'e gönderiyor (Sonradan yalnızca italik değişti.) | uygun |
| abbfe589 | atıf | Cilt I, Kısım 23.14 | 23.14 std::map'i ve [] operatörünün anahtar yoksa eklemesini anlatıyor. | uygun |
| a249f629 | atıf | Cilt II, Kısım 6.7 | 6.7 composition karşılaştırmasını içeriyor; üçüncü durum oradan 6.8'e atıfla veriliyor | uygun |
| 20f7cdc4 | başlık | 21.4 Arayüz devretme |  | uygun |

## 21.5 İçsel türler

`cilt-1-temel/kisim-21-bilesik-nesneler/21-05-icsel-turler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6db102ab | cümle | Sınıf bloğu içinde tanımlanan türler Kısım 12.18'de ele alındı; burada tekrarlanmıyor. | 12.18 içsel sınıf, enum ve tür eş ismini anlatıyor | uygun |
| 66e07e41 | cümle | Tipik kullanımları, bir sınıfın yalnızca kendi içinde anlamlı olan yardımcı türleri barındırmasıdır: | Tipik kullanımı anlatan cümle; Kısım 12.18 ile uyumlu, normatif iddia yok. | uygun |
| 72ca5899 | kod | 7 satır, ilki: `class BagliListe {` | İki derleyicide C++20 ve C++23 ile derlendi; Dugum private olduğu için dışarıdan kullanımı hata verdi, yorum doğru. | uygun |
| d909d741 | cümle | `Dugum` ismi `private` bölümde olduğu için sınıfın üyesi ya da `friend`'i olmayan kod bu ismi kullanamaz. | [class.access]/1.1: private isim yalnızca sınıfın üyelerince ve friend'lerince kullanılabilir (N4861 ve N4950). BagliListe::Dugum dışarıda iki derleyicide de hata. | doğru |
| 7b2e5374 | cümle | Bu, ayrı bir dosyada global bir `Dugum` sınıfı tanımlamaktan hem daha güvenli hem daha okunaklıdır. | Yazarın değerlendirmesi | uygun |
| e8094275 | cümle | Bu örnekte *composition* yoktur: `bas` bir `Dugum` değil, `Dugum`'u gösteren bir göstericidir. | 21.1'deki tanıma göre composition sınıf türünden veri elemanı ister; bas, Dugum* türündendir, Dugum'un elemanları da int ve göstericidir. (Sonradan yalnızca italik değişti.) | doğru |
| 0a9f271a | cümle | Düğümlerin belleğini `BagliListe` yönetecekse Kısım 21.3'teki kolaylık da geçerli olmaz; düğümleri silen bir sonlandırıcı işlev yazılmalı, kopyalama fonksiyonları da Kısım 13.5'teki nedenle ya yazılmalı ya da silinmelidir (Kısım 13.10). | [class.copy.ctor]/14: örtülü kopyalama üye üyedir, yalnızca göstericiyi kopyalar; iki nesne aynı düğümleri silerse operator delete'in ön koşulu çiğnenir ([new.delete.single]). Örtülü sonlandırıcı işlev düğümleri silmez. | doğru |
| b377235d | atıf | Cilt I, Kısım 12.18 |  | uygun |
| 828e8514 | atıf | Cilt I, Kısım 21.3 | 21.3 kopyalama, taşıma ve sonlandırıcı işlevi yazmama kolaylığını anlatıyor. | uygun |
| 33224dfc | atıf | Cilt I, Kısım 13.5 | 13.5 göstericinin üye üye kopyalanmasıyla aynı belleğin iki kez serbest bırakılmasını anlatıyor. | uygun |
| 47721cf2 | atıf | Cilt I, Kısım 13.10 | 13.10 kopyalama fonksiyonlarını = delete ile silmeyi anlatıyor. | uygun |
| 184d076d | başlık | 21.5 İçsel türler |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 17c4b4f2: başka bir kurucu işlev varsa varsayılan kurucu işlev bildirilmez

```cpp
#include <string>

class Araba {
    std::string model;
public:
    Araba(std::string m) : model{m} {}
};

void dene()
{
    Araba a{"x"};
    Araba b;      // sentaks hatası
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| e0cf7acb | Veri elemanlarına ilk değer, kurucu işlev ilk değer verme listesinde verilir: |  doğru |
| 2f8f2a9d | Veri elemanları, **sınıf tanımındaki bildirim sırasına göre** |  doğru |
| 2f21aa29 | `public` kalıtımda taban sınıfın `public` üyeleri türemiş sınıfın da `public` üyeleri olur; istemediğiniz fonksiyonlar da dışarıya açılır. |  doğru |
| 1ddb4294 | Derleyicinin yazdığı fonksiyonlar, sınıf türünden her veri elemanı için o elemanın kendi fonksiyonunu çağırır; kopyalama ve taşıma fonksiyonları yerleşik türden (ör. `int`, gösterici) elemanları doğrudan kopyalar (Kısım 13.2). |  doğru |
| 95d21b95 | `std::unique_ptr` (Kısım 25) kopyalanamadığı için `Kayit`'in kopyalayan kurucu işlevi de kopyalayan atama fonksiyonu da silinmiş sayılır; `Kayit` kopyalanamaz, `b`'nin tanımı bu yüzden sentaks hatasıdır. |  doğru |
| 33cbbcc0 | Bir elemanın kopyalayan kurucu işlevi ya da kopyalayan atama fonksiyonu silinmiş ya da erişilemez ise, derleyicinin bildirdiği karşılık gelen fonksiyon silinmiş (Kısım 13.10) sayılır. |  doğru |
| 62343e57 | Taşıma fonksiyonları ve sonlandırıcı işlev ise doğru çalışır; tek satır yazmadınız. |  doğru |
| e24432b3 | `Dugum` sınıfı `private` bölümde olduğu için dışarıdan kullanılamaz. |  doğru |
| fcdabde4 | Sınıfın kendi kurucu işlevinin gövdesi |  doğru |
| d7e8b07a | Varsa taban sınıfın kurucu işlevi |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-21.md`'deki 9 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
