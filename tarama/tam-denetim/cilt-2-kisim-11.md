# Tam denetim — Cilt II Kısım 11

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-10-11)

`gecisler/cilt-2-ileri/kisim-10-11.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1306b389 | cümle | `std::format`, biçimlendirmedeki hataları tür sistemine yakalatıyordu. | [format.fmt.string]/3: consteval kurucu, dizgi Args türleri için geçerli bir biçim dizgisi değilse sabit ifade değildir; denetim basic_format_string<charT, Args...> türüne dönüşümde yapılır. Kısım 10.2 aynı mekanizmayı anlatıyor. | doğru |
| 02df1ed2 | cümle | Bu bölümdeki türler aynı ilkeyi fonksiyon arayüzlerine uygular: "değer olmayabilir", "şu türlerden biri" ya da "sahiplenmeden bakılan bir dizi" gibi niyetleri, `-1` veya `nullptr` gibi özel değerlere başvurmadan türün kendisiyle ifade ederler. | Geçiş cümlesi; optional, variant ve span'in amacıyla uyumlu. | uygun |

## Kısım 11 — Vocabulary Türleri

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ffd69577 | atıf | Cilt II, Kısım 11 | Gösterilen kısım var; geçiş dosyasının 'sonraki' alanıyla uyuşuyor. | uygun |
| 5482fee8 | başlık | Kısım 11 — Vocabulary Türleri | "vocabulary types" sözlükte 'çevrilmedi', ilk geçtiği yer Cilt II 11.1. | uygun |

## 11.1 Ortak amaç

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-01-ortak-amac.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 77d03c07 | cümle | Bu bölümdeki türlerin ortak yanı, **arayüzlerde ortak bir kelime dağarcığı** oluşturmalarıdır. | Amaç cümlesi; normatif iddia yok. | uygun |
| 123bbe01 | cümle | İngilizcede bunlara **vocabulary types** denmesinin sebebi budur. | Adlandırmanın açıklaması; normatif iddia yok. Terim sözlükte çevrilmedi diye kayıtlı, ilk geçişte kalın yazılmış. | uygun |
| cb84b268 | cümle | Her proje kendi "isteğe bağlı değer" veya "şu türlerden biri" sınıfını yazarsa, iki kütüphane bir araya geldiğinde birbirine dönüştürme kodu gerekir. | Gerekçe; normatif iddia yok. | uygun |
| 378dec86 | cümle | Standart kütüphanenin bu türleri sunması, arayüzlerin ortak bir dilde konuşmasını sağlar. | Gerekçe; normatif iddia yok. | uygun |
| d28b8331 | cümle | Çoğu iki gruba ayrılır. | Kısmın türlerini gruplayan anlatım cümlesi; normatif iddia yok, dışarıda kalanlar aynı paragrafta söyleniyor. | uygun |
| 25e3810a | cümle | **Görünüm türleri** (`std::string_view`, `std::span`, `std::mdspan`) sahiplenmeden gösterir. | [string.view.template.general], [views.span], [mdspan.mdspan.overview]/1: üçü de başka yerdeki elemanların görünümüdür, elemanlara sahip olmaz. | doğru |
| 3312597b | cümle | **Sarmalayıcı türler** (`std::optional`, `std::variant`, `std::any`, `std::expected`) değerin sahibidir. | [optional.optional.general]/1, [variant.variant.general]/1, [any.class]/1 ve [expected.object.general]/1: değer nesnenin içinde tutulur ve ömrünü nesne yönetir. | doğru |
| d98bc199 | cümle | Bunlardan `std::mdspan` (Kısım 11.10) ile `std::expected` (Kısım 11.9) C++23 ile geldi. | [mdspan.syn] ve [expected.expected] N4950'de var, N4861'de yok. | doğru |
| 5a77bcd0 | cümle | Baytlarla çalışmak için kullanılan `std::byte` ve `std::endian` bu iki grubun dışındadır. | [cstddef.syn] ve [bit.endian]: ikisi de enum class; ne görünüm ne sarmalayıcı. | doğru |
| 2910d91d | atıf | Cilt II, Kısım 11.10 | 11.10 std::mdspan'i anlatıyor. | uygun |
| 714779aa | atıf | Cilt II, Kısım 11.9 | 11.9 std::expected'i anlatıyor. | uygun |
| a4edeec1 | başlık | 11.1 Ortak amaç | Terim sözlükte (Cilt II 11.1). | uygun |

## 11.2 `std::string_view`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-02-std-string-view.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6648b4df | cümle | Bir karakter dizisine **sahiplenmeyen görünümdür.** | [string.view.general]/1: "can refer to a constant contiguous sequence of char-like objects". | doğru |
| 6892f445 | cümle | İçinde yalnızca bir gösterici ve bir uzunluk tutar; bellek ayırmaz, kopyalamaz. | [string.view.template.general]: yalnızca data_ ve size_ (exposition only); [string.view.cons] kurucuları yalnızca bu ikisini kurar; /4 trivially copyable. | doğru |
| 3ba07d39 | kod | 6 satır, ilki: `#include <string_view>` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: std::string, yazı sabiti ve substr ile çağrı derlendi, çıktı beklenen. substr yeni std::string döndürür ([string.substr]); geçici, tam ifade sonuna dek yaşar. | uygun |
| bbea8da0 | cümle | Cilt I Kısım 20.6'da yalnızca adı geçmişti. | Cilt I'de string_view yalnızca 20.6'da (ve 0.2'deki sürüm listesinde) geçiyor; 20.6 ad ve atıf veriyor. | uygun |
| 7891956c | cümle | Kazancı şudur: `const std::string&` parametreli bir fonksiyona `const char*` geçirirseniz geçici bir `std::string` oluşur ve yazı ona kopyalanır; bunun için dinamik bellek ayrılıp ayrılmadığını standart belirtmez (yaygın gerçeklemelerde kısa yazılar için küçük yazı optimizasyonu, Cilt I Kısım 20.6). | [dcl.init.ref]/5 (geçici oluşur), [string.cons] (yazı kopyalanır); standart kısa yazı için bellek ayrılıp ayrılmayacağını belirtmez. Cilt I 20.6 küçük yazı optimizasyonunu anlatıyor. | doğru |
| 15afc61e | cümle | `std::string_view` ile geçici `std::string` oluşmaz. | [string.view.cons]/2-3: const charT* alan kurucu yalnızca gösterici ile uzunluğu saklar. | doğru |
| 13f2a349 | cümle | **Tehlikesi sahiplenmemesidir.** Gösterdiği yazı yok olursa elinizde *dangling* bir görünüm kalır: | [string.view.template.general]/2: gösterdiği aralığın göstericilerini geçersiz kılan her işlem görünümün verdiği gösterici, iteratör ve referansları da geçersiz kılar. | doğru |
| 203a9423 | kod | 5 satır, ilki: `std::string_view bozuk()` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: derlendi; clang yerel nesnenin adresinin döndüğünü bildirdi. s dönüşte yok edilir, yorum doğru. | uygun |
| d4301364 | cümle | Kural şudur: **`std::string_view`'ü parametre olarak alın, veri elemanı olarak saklamayın.** | Tavsiye; gerekçesi izleyen iki cümlede. Normatif iddia yok. | uygun |
| dfc2ae22 | cümle | Argüman ifadesinde oluşturulan geçici bir `std::string`, çağrıyı içeren tam ifadenin sonuna kadar yaşar; bu yüzden ona bakan görünüm çağrı süresince geçerli kalır. | [class.temporary]/4: geçici, oluşturulduğu yeri içeren tam ifadenin son adımında yok edilir; /5-7'deki istisnalar bu durumda ömrü kısaltmaz. N4861 ile N4950 karşılaştırıldı. | doğru |
| 2f8260c7 | cümle | Veri elemanında saklanan bir görünüm için böyle bir güvence yoktur; kaynağın ömrünü sizin izlemeniz gerekir. | [string.view.template.general]/2; [class.temporary]/6 uzatması yalnızca referans bağlanmasına uygulanır, string_view elemanı referans bağlamaz. | doğru |
| 76027246 | cümle | İkinci bir incelik: `std::string_view`'ün gösterdiği dizi **sonlandırıcı boş karakter içermek zorunda değildir.** | [string.view.access]/14 (Note 2): data() boş karakterle bitmeyen bir tampona gösterici döndürebilir. | doğru |
| b226f290 | cümle | `data()`'nın döndürdüğü göstericiyi, boş karakterle biten yazı bekleyen C arayüzlerine vermeyin; görünümün kendisinden bir `std::string` oluşturup (`std::string{sv}`) onun `c_str()` sonucunu verin. | [string.view.access]/14 (Not 2): data() boş karakterle bitmeyen bir tampon gösterebilir; [string.cons] explicit kurucu işlevi std::string{sv} yazımını sağlar. İki derleyicide derlenip çalıştırıldı. | doğru |
| 102694e3 | cümle | `main`, `int main(int argc, char* argv[])` biçiminde tanımlanırsa `argc` argümanların sayısını, `argv[0]`'dan `argv[argc - 1]`'e kadar olan göstericiler de argümanların yazılarını verir. | [basic.start.main]/2. | doğru |
| 9e146564 | cümle | `argc` sıfırdan büyükse `argv[0]` programın çağrıldığı addır ya da boş yazıdır. | [basic.start.main]/2: argv[0] "the name used to invoke the program or """. | doğru |
| b9f52a3d | cümle | `argv[argc]` her zaman boş göstericidir. | [basic.start.main]/2: "The value of argv[argc] shall be 0". | doğru |
| 130efee2 | cümle | Bütün argümanlar tek satırda bir `std::vector`'e alınabilir: | Örneği tanıtan cümle. | uygun |
| ca873b01 | kod | 8 satır, ilki: `int main(int argc, char* argv[])` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: derlendi ve --yardim argümanıyla çalıştırıldı. {argv, argv + argc}'de char** string_view'e dönüşemediği için initializer_list kurucusu uygun aday değil, iteratör çifti alan kurucu seçiliyor ([over.match.list]). | uygun |
| 9ef51518 | cümle | `argv` ve `argv + argc` bir iteratör aralığıdır; her `char*`'dan bir `std::string_view` oluşturulur, yazılar kopyalanmaz. | [vector.cons] iteratör aralığı kurucusu; [string.view.cons]/2-3 yazıyı kopyalamaz. | doğru |
| cf82483b | cümle | Görünümler *dangling* hâle gelmez: argüman yazıları `main` çalıştığı sürece geçerlidir, `args` da `main`'in yerel nesnesidir. | [basic.start.main]/2 yazıların main'e verildiğini söyler; main çalışırken ömürlerini bitiren bir kural yoktur (C11 taslağı N1570, 5.1.2.2.1/2 program bitene kadar korunduklarını açıkça söyler). args main'in otomatik ömürlü nesnesidir. | doğru |
| d3f565d3 | cümle | Karşılaştırma da kolaylaşır: `args[1] == "--yardim"` yazıların içeriğini, `argv[1] == "--yardim"` ise iki göstericiyi karşılaştırır. | [string.view.comparison]/1 ve [expr.eq]/3. | doğru |
| 88ec5cb7 | atıf | Cilt I, Kısım 20.6 | 20.6 küçük yazı optimizasyonunu anlatıyor ve string_view'ü adıyla anıyor; iki kullanım da doğru. | uygun |
| a24021c7 | başlık | 11.2 `std::string_view`; Komut satırı argümanları | "dangling" italik ve sözlüğe uygun; yeni terim yok. | uygun |

## 11.3 `std::span`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-03-std-span.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 03d0ab26 | cümle | `std::string_view`'ün karakter dizilerine yaptığını, herhangi bir **bitişik diziye** yapar. | [span.overview]/1: sahibi başka nesne olan bitişik bir dizinin görünümü. | doğru |
| 5c64897b | cümle | C++20 ile geldi. | N4861'de [views.span] var, N4659'da yok; __cpp_lib_span 202002L. | doğru |
| e1c9499e | kod | 8 satır, ilki: `#include <span>` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: vector, C dizisi ve std::array ile üç çağrı da derlendi ([span.cons]/11, /14). | uygun |
| 8f150452 | cümle | Çözdüğü problem, C'den miras kalan `(gösterici, uzunluk)` ikilisidir. | Amaç cümlesi. | uygun |
| 5c9ce412 | cümle | O ikili, ikisinin tutarlılığını programcıya bırakır; `std::span` ikisini tek nesnede birleştirir ve dizi boyutunu otomatik çıkarır. | [span.cons]/11-13 ve /16: dizi, std::array ve kaplarda uzunluk argümandan alınır. | doğru |
| b22f4de1 | cümle | İki biçimi vardır. | [span.syn], [span.overview]: Extent varsayılanı dynamic_extent; dinamik ya da sabit. | doğru |
| 157bb737 | cümle | **Dinamik uzunluklu** `std::span<T>` uzunluğu çalışma zamanında tutar. | [span.overview]: Extent = dynamic_extent; [span.obs] size() size_'ı döndürür. | doğru |
| d06da1af | cümle | **Sabit uzunluklu** `std::span<T, N>` uzunluğu türün parçası yapar; uzunluk derleme zamanında bilinir. | [span.overview]: static constexpr extent = Extent. | doğru |
| 922d9550 | cümle | Sabit uzunluklu biçimin nesnede uzunluğu ayrıca saklayıp saklamadığını standart belirtmez. | [span.overview]: size_ yalnızca "exposition only"; standart nesnenin düzenini belirlemez. | doğru |
| 27c4fd41 | cümle | `std::string_view`'deki ömür uyarısı burada da aynen geçerlidir. | [span.overview]/1: bellek başka bir nesnenindir. | doğru |
| 56ab29e9 | başlık | 11.3 `std::span` | Yeni terim yok. | uygun |

## 11.4 `std::optional`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-04-std-optional.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d98a292e | cümle | Bir değeri **taşıyabilen veya taşımayabilen** sarmalayıcıdır. | [optional.optional.general]/1. | doğru |
| 4a39c709 | cümle | C++17 ile geldi. | N4659 [optional] var, N4140'ta yok; __cpp_lib_optional 201606L. | doğru |
| 26fe7e16 | kod | 5 satır, ilki: `#include <optional>` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors. | uygun |
| bdb39494 | cümle | Çözdüğü problem, "değer yok" durumunu bildirmenin standart bir yolunun olmamasıdır. | Amaç cümlesi; normatif iddia yok. | uygun |
| 14f95cd1 | cümle | Önceki çözümler ya özel bir değer ayırmak (`-1`, `npos`), ya gösterici döndürmek, ya da çıkış parametresi kullanmaktı; üçü de niyeti gizler. | Karşılaştırma ve değerlendirme; normatif iddia yok. | uygun |
| a4583242 | kod | 8 satır, ilki: `std::optional<int> o;              // boş` | [optional.observe]/3-4, /9, /13, /16; [optional.mod]/1-2; [optional.assign]. test: g++-16 ve clang++, -std=c++23 -pedantic-errors, yorumlar çalıştırılarak doğrulandı. | uygun |
| bab0a025 | cümle | Değer nesnenin **içinde** tutulur; dinamik bellek ayrılmaz. | [optional.optional.general]/1: değer nesnenin içinde ayrılır, ek bellek kullanılmasına izin verilmez (LWG4141 yalnızca ifadeyi değiştiriyor). | doğru |
| 14144646 | cümle | `bool` bağlamında kullanılabilmesi, Kısım 16.1'deki `explicit operator bool` mekanizmasının uygulamasıdır. | [optional.observe]/9: constexpr explicit operator bool; 16.1 bağlamsal dönüşümü anlatıyor. | doğru |
| 00c0c4da | cümle | Birkaç adımın her biri değer döndürmeyebiliyorsa araya denetimler girer: | Örneği tanıtan cümle. | uygun |
| b6dad05d | kod | 9 satır, ilki: `std::optional<std::string> ayar_bul(const std::string& ad);` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: 90 saniye için 90000 döndü. | uygun |
| a6d8cc16 | cümle | C++23'te gelen üç üye fonksiyon denetimi üstlenir: | [optional.monadic]; P0798R8; N4861'de yok, N4950'de __cpp_lib_optional 202110L. | doğru |
| a1da4914 | kod | 7 satır, ilki: `int sure_ms()` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: elle yazılan sürümle aynı sonuç; yorumlar [optional.monadic]/3, /9 ile uyumlu. | uygun |
| 3486b95b | cümle | **`transform(f)`**, değer varsa `f`'i onunla çağırır ve sonucu yeni bir `std::optional`'a koyar; `f` `void` ya da referans döndüremez. | [optional.monadic]/7-9: U dizi olmayan bir nesne türü olmalı; void ve referans döndüren f iki derleyicide de hata verdi. | doğru |
| e25a99cb | cümle | Değer yoksa `f` çağrılmaz, boş bir `std::optional` döner. | [optional.monadic]/9, /12: aksi hâlde optional<U>(). | doğru |
| edb84435 | cümle | **`and_then(f)`** da böyledir, ama `f`'in kendisi bir `std::optional` döndürmelidir; sonuç olduğu gibi döner. | [optional.monadic]/2-3, /5-6. | doğru |
| 97eeac02 | cümle | Yukarıda `and_then` yerine `transform` yazılsaydı sonuç `std::optional<std::optional<int>>` olurdu. | [optional.monadic]/7-9; test: g++-16 ve clang++, -std=c++23 -pedantic-errors: decltype static_assert ile doğrulandı. | doğru |
| b0047e91 | cümle | **`or_else(f)`** tersini yapar: değer varsa `std::optional` olduğu gibi döner, yoksa `f` argümansız çağrılır. | [optional.monadic]/13-18. | doğru |
| 7cf4d8e2 | cümle | `f` aynı türden bir `std::optional` döndürmelidir; örneğin ayarı ikinci bir kaynakta arayabilir. | [optional.monadic]/14, /17: is_same_v<remove_cvref_t<...>, optional>; int döndüren f hata verdi. | doğru |
| a93d95e0 | cümle | Standart bunlara *monadic* işlemler der. | Bölüm adı: Monadic operations [optional.monadic]. | doğru |
| 272f2720 | cümle | Ortak yanları, verilen fonksiyonun değerin bulunup bulunmamasına göre çağrılması ve sonucun yine bir sarmalayıcı olmasıdır. | [optional.monadic]/3, /9, /15. | doğru |
| 53d2e462 | cümle | Çağrılar bu sayede art arda yazılabilir. | Bir önceki cümlenin sonucu. | uygun |
| e316c163 | not | Standart Notu — C++23 | P0798R8, C++23: N4861'de [optional.monadic] yok, N4950'de var. Kutuda "Neden değişti" satırı yok. | doğru |
| ef898e5a | cümle | **C++23 öncesi:** `std::optional`'da bu üç fonksiyon yoktur; adımlar ilk örnekteki gibi elle denetlenir. | N4861 [optional.optional] özetinde and_then, transform, or_else yok. | doğru |
| 9f97ebf2 | cümle | **C++23 ile:** Adımlar `and_then`, `transform` ve `or_else` ile zincirlenebilir. | [optional.monadic] (N4950). | doğru |
| c99bf5ab | atıf | Cilt II, Kısım 16.1 | 16.1 explicit operator bool'u ve bağlamsal dönüşümü anlatıyor. | uygun |
| 6be09551 | başlık | 11.4 `std::optional`; Değer varsa sürdürmek: `and_then`, `transform`, `or_else` | "monadic" sözlükte 'çevrilmedi', ilk geçtiği yer Cilt II 11.4. | uygun |

## 11.5 `std::variant`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-05-std-variant.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a732db46 | cümle | Belirtilen türlerden **tam olarak birini** tutar. | [variant.variant.general]/1; değer tutmama durumu iki cümle sonra söyleniyor. | doğru |
| 3e93a111 | cümle | Tür güvenli `union`'dır. | [variant.general], [variant.get]/4, /6: yanlış türle erişim bad_variant_access; yerleşik union'da böyle bir denetim yok ([class.union.general]/2). | doğru |
| b873dc5b | cümle | İstisnası şudur: tür değiştiren bir atama ya da `emplace` sırasında hata gönderilirse `std::variant` hiçbir değer tutmayabilir; o durumda `valueless_by_exception()` doğru, `index()` `std::variant_npos` döndürür. | [variant.status]/1-3, [variant.assign]/10.1, /16.2, [variant.mod]/11, /18. "tutmayabilir" doğru: standart izin verir, zorunlu tutmaz (LWG3991 taşıma atamasını da böyle yapıyor). | doğru |
| 37a691e7 | kod | 8 satır, ilki: `#include <variant>` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: index() değerleri, bad_variant_access ve nullptr çalıştırılarak doğrulandı ([variant.assign]/11, [variant.get]/6, /8). "merhaba" std::string seçer; P0608R3 ve P1957R2 sonucu değiştirmiyor. | uygun |
| 144ba838 | cümle | Erişimin asıl yolu `std::visit`'tir; bütün olasılıkları kapsamaya zorlar: | [variant.visit]/5 (Mandates): her seçenek için çağrı geçerli olmalı. | doğru |
| 6627af7e | kod | 1 satır, ilki: `std::visit([](const auto& deger) { std::cout << deger; }, v);` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: çıktı merhaba; lambda her türde void döndürür. | uygun |
| 6ec58a09 | cümle | Dönüş türü belirtilmeden çağrılan `std::visit`'te **ziyaretçi** *(visitor)*, yani verilen çağrılabilir nesne, her tür için çağrılabilir olmalı ve her türde aynı dönüş türünü vermelidir; değilse sentaks hatasıdır. | [variant.visit]/5 Mandates: her seçenek için ifade geçerli, hepsi aynı tür ve değer kategorisinde olmalı; yalnızca R verilmeyen biçimde geçerli olduğu söylenmiş. Üç ihlal ve visit<R> iki derleyicide denendi. | doğru |
| 1e10a911 | cümle | Genelleştirilmiş lambda (bkz. Kısım 12.4) bütün türleri tek satırda karşılar; gövdesinin her türde geçerli olması ve aynı dönüş türünü vermesi ise gerekir. | [variant.visit]/5; Kısım 12.4. | doğru |
| a504c2e0 | cümle | Türlere göre farklı davranmak isterseniz *overload* edilmiş bir çağrılabilir kullanılabilir (Kısım 14.4). | [variant.visit]/4-5: seçenek başına overload resolution yapılır; 14.4'teki Overloader bunun örneği. | doğru |
| 0ed7b417 | cümle | Kısım 6.13'te, `std::variant`'ın kalıtıma alternatif olduğu söylenmişti. | 6.13 std::variant'ı sanal gönderimin alternatifi olarak sayıyor. | uygun |
| 55d1ae76 | cümle | Tür kümesi kapalı ve önceden biliniyorsa, sanal gönderim yerine `std::visit` kullanılabilir. | 6.13 ile aynı öneri; normatif iddia yok. | uygun |
| 339b7c80 | cümle | Değer `std::variant` nesnesinin içinde tutulur, `std::variant` onun için dinamik bellek ayırmaz; sınıflar sanal fonksiyon taşımadığı için yaygın gerçeklemedeki `vptr` maliyeti de ortadan kalkar. | [variant.variant.general]/1: ek bellek kullanılamaz. vptr maliyeti "yaygın gerçekleme" diye nitelenmiş (Kısım 6.1). | doğru |
| 3c69eda5 | cümle | Bedeli, yeni tür eklemenin `std::variant` bildirimine dokunmayı gerektirmesidir. | Şablon argüman listesinin doğal sonucu. | uygun |
| 234678d3 | atıf | Cilt II, Kısım 12.4 | 12.4 genelleştirilmiş lambdayı ve std::visit ile kullanımını anlatıyor. | uygun |
| 19c5c002 | atıf | Cilt II, Kısım 14.4 | 14.4, Overloader başlığında std::visit ile kullanılan birleşik çağrılabiliri anlatıyor. | uygun |
| a0b0c207 | atıf | Cilt II, Kısım 6.13 | 6.13'te std::variant alternatifi var, 11.5'e atıf veriyor. | uygun |
| eb5eddeb | başlık | 11.5 `std::variant` | Giderildi: ziyaretçi 11.5'te İngilizcesiyle tanıtılıyor ve sözlükte (visitor, Cilt II 11.5) var; 12.4 sonradan kullanıyor. | uygun |

## 11.6 `std::any`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-06-std-any.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4989ebf9 | cümle | Kopyalanabilir **herhangi bir türü** tutar. | [any.class.general]/1, [any.cons]/6-7: VT Cpp17CopyConstructible; move-only tür iki derleyicide de hata verdi. | doğru |
| 627cd097 | cümle | `std::variant`'tan farkı, tür kümesinin önceden belirtilmemesidir. | [any.class.general]/1. | doğru |
| 951c5848 | kod | 6 satır, ilki: `#include <any>` | [any.nonmembers]/7, [any.observers]/2; test: g++-16 ve clang++, -std=c++23 -pedantic-errors. | uygun |
| df8fa761 | cümle | Tür bilgisi çalışma zamanında taşınır; bu, RTTI'ye dayanır (bkz. Cilt I Kısım 19). | [any.observers]/2 type() sonucunu typeid(T) diye, [any.nonmembers]/7 ve /9 any_cast denetimini typeid karşılaştırmasıyla tanımlar; typeid, Cilt I 19.1'e göre RTTI aracıdır. | doğru |
| 4872cc25 | cümle | `std::any`, tuttuğu değer için dinamik bellek ayırabilir. | [any.class.general]/3: küçük değerlerde dinamik bellekten kaçınılması yalnızca önerilir, ayırma serbesttir. | doğru |
| f316ca34 | cümle | `std::variant` ile karşılaştırması: `std::variant` kapalı bir tür kümesinden bir değer tutar; olası türler derleme zamanında bilinir ve `std::visit` hepsinin ele alınmasını zorunlu kılar. | [variant.variant.general]/1, [variant.visit]/5. | doğru |
| 4fb5aa9d | cümle | `std::any`'de tür kümesi açıktır; doğru türle erişilip erişilmediği yalnızca çalışma zamanında anlaşılır. | [any.nonmembers]/7, /9: denetim typeid karşılaştırmasıyla çalışma zamanında. | doğru |
| 46fe4867 | cümle | İkisinin hızını standart belirtmez. | [variant.visit]/8 yalnızca karmaşıklık verir, [any] hız ya da karmaşıklık belirtmez; karşılaştırma standartta yok. | doğru |
| 0385db9a | cümle | Hangi türlerin geleceğini biliyorsanız `std::variant` kullanın. | Tavsiye. | uygun |
| 4f1a4e96 | cümle | `std::any` en çok eklenti mimarilerinde ve tür bilgisinin gerçekten önceden bilinemediği yerlerde yararlıdır. | Kullanım değerlendirmesi; normatif iddia yok. | uygun |
| b9cdd86a | cümle | İhtiyacınız olmadığı hâlde kullanmak, tür sistemini devre dışı bırakmak demektir. | Değerlendirme: tür denetimi derleme zamanından çalışma zamanına kayar. | uygun |
| 86cc9db3 | atıf | Cilt I, Kısım 19 | Cilt I Kısım 19 RTTI'yi ve 19.3 std::type_info'yu anlatıyor. | uygun |
| f21260db | başlık | 11.6 `std::any` | RTTI Cilt I 19.1'de tanıtılmış; yeni terim yok. | uygun |

## 11.7 `std::byte`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-07-std-byte.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 51767da9 | cümle | Ham belleği temsil etmeye yarayan türdür. | [cstddef.syn], [support.types.byteops]; P0298R3 "byte-oriented access to memory". | doğru |
| b46ff6f3 | cümle | C++17 ile `<cstddef>` başlığına eklendi. | N4659 [cstddef.syn]'de var; __cpp_lib_byte 201603L; P0298R3. | doğru |
| 6ee7178d | cümle | Çözdüğü problem bir adlandırma karışıklığıdır. | Giriş cümlesi; P0298R3 "triple duty". | uygun |
| e22fbd5a | cümle | C++'ta ham bellek geleneksel olarak `char` veya `unsigned char` ile temsil edilir, ama o türlerin **üç ayrı işi** vardır: metin taşımak, küçük tamsayı tutmak, ham bayt göstermek. | P0298R3, Motivation: char ailesi bayt adresleme, aritmetik tür ve karakter türü olarak üç iş görür. | doğru |
| 94195687 | cümle | Bildirime bakarak hangisinin kastedildiği anlaşılmaz. | Gerekçe; P0298R3 ile uyumlu. | uygun |
| 98427a2f | kod | 2 satır, ilki: `void islem(unsigned char* veri, std::size_t n);   // metin mi, sayı mı, bayt mı?` | Bildirimler geçerli; test: g++-16 ve clang++, -std=c++23 -pedantic-errors. | uygun |
| b9776f7b | cümle | Tanımı şudur: | Tanımı tanıtan cümle. | uygun |
| 5292d344 | kod | 1 satır, ilki: `enum class byte : unsigned char {};` | [cstddef.syn]: enum class byte : unsigned char {}; aynen. | doğru |
| e2fe370a | cümle | Kapsamlandırılmış bir `enum` olduğu için (bkz. Cilt I Kısım 5.3) tamsayı türlerine örtülü olarak dönüşmez. | [dcl.enum]/11 ve [conv.integral]/1: örtülü tamsayı dönüşümü yalnızca kapsamlandırılmamış enum'da. | doğru |
| 4852ae57 | cümle | Doğrudan sonucu, **aritmetik işlemlere kapalı olmasıdır:** | [expr.add]/1, [expr.mul]/2: operandlar aritmetik ya da kapsamlandırılmamış enum olmalı; [support.types.byteops] aritmetik operatör tanımlamaz. | doğru |
| ff394f7f | kod | 4 satır, ilki: `std::byte b{42};` | Üç satır da iki derleyicide hata verdi. | uygun |
| ef964453 | cümle | Kütüphane operatör olarak yalnızca bit operatörlerini tanımlar: `&`, `\|`, `^`, `<<`, `>>` ve bunların bileşik atama biçimleri ile tekli `~`; kaydırmada sağ operand bir tamsayıdır. | [support.types.byteops]/1-17: tam liste; kaydırmada is_integral_v<IntType>. N4861 ile aynı. | doğru |
| 66bb26d6 | cümle | Bunların yanında, her `enum` gibi, eşitlik ve sıralama karşılaştırmaları da kullanılabilir. | [expr.rel]/6, [expr.eq]/7 (enum operandlar); test: g++-16 ve clang++, -std=c++23 -pedantic-errors. | doğru |
| 504150be | kod | 4 satır, ilki: `std::byte a{0b1100}, c{0b1010};` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: üç sonuç assert ile doğrulandı. | uygun |
| 585e9b16 | cümle | Bu kısıtlama kasıtlıdır. | P0298R3, Motivation ve Design Decisions: bellek üzerinde yanlışlıkla aritmetik yapılmasını önlemek amaç olarak yazılı. | doğru |
| 6e6b7e0f | cümle | Ham bellek üzerinde aritmetik yapmak neredeyse her zaman bir hatadır; tür, o hatayı derleme zamanında yakalar. | Değerlendirme; P0298R3 "accidentally performing arithmetic on memory" ile uyumlu. | uygun |
| ab0d5d86 | cümle | Küme parantezi kullanılır. | [dcl.init.list]/3.8; std::byte b = 42 ve std::byte b(42) hata verdi. | doğru |
| a5c1708e | cümle | C++17'den beri, **temel türü belli** *(fixed underlying type)* bir `enum`'a (temel türü yazılmış ya da kapsamlandırılmış) tek bir değerle doğrudan küme parantezli ilk değer verilebilir (*direct-list-initialization*, Cilt I Kısım 3.6); değer temel türe örtülü ve daraltma olmadan dönüşebilmelidir. | [dcl.init.list]/3.8 (N4659'da var, N4140'ta yok), [dcl.enum]/5 sabit temel tür tanımı; örtülü dönüşüm koşulu CWG2374, skaler koşulu CWG2252. Cilt I 3.6 direct-list-initialization. | doğru |
| 17508004 | cümle | `int n = 7;` iken `std::byte b{n};` bu yüzden sentaks hatasıdır; `42` gibi, değeri temel türe sığan tamsayı türünden bir sabit ifade (Cilt I Kısım 6.5) ise daraltma sayılmaz. | [dcl.init.list]/7.4, /7.4.2; n ile kurulum iki derleyicide de hata verdi. | doğru |
| 0e401b56 | kod | 2 satır, ilki: `std::byte b{42};        // geçerli` | İlk satır geçerli, ikincisi iki derleyicide hata. | uygun |
| acfbb6b3 | cümle | Sayıya çevirmek için `std::to_integer` kullanılır: | [support.types.byteops]/16-17. | doğru |
| dc65ab91 | kod | 2 satır, ilki: `int n = std::to_integer<int>(b);` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors. static_cast<int>(b) de olur; yorum, açık dönüşüm gereğini anlatıyor. | uygun |
| ed2ded0b | cümle | Ters yön `static_cast` iledir: | [expr.static.cast]/10 (tamsayıdan enum'a). | doğru |
| fc165c09 | kod | 1 satır, ilki: `auto b2 = static_cast<std::byte>(n);` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: b2 == b doğrulandı. | uygun |
| eda9b5c2 | cümle | Her iki dönüşümün de **açıkça yazılması gerekir.** | [dcl.enum]/11; tamsayıdan enum'a örtülü dönüşüm yok ([conv.integral]). | doğru |
| aca01057 | cümle | Ham bellekle sayı arasında gidip gelmek, koda bakan kişinin görmesi gereken bir karardır. | Değerlendirme. | uygun |
| a28c08d8 | cümle | `char`, `unsigned char` ve `std::byte`, katı örtüşme kuralının (Cilt I Kısım 10.4) istisnasıdır: bu türlerden bir gösterici, **herhangi bir nesnenin** baytlarına bakmak için kullanılabilir. | [basic.lval]/11.3 üç türü de sayar; Cilt I 10.4 ile tutarlı. | doğru |
| 01da4647 | kod | 2 satır, ilki: `Myclass nesne;` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors; [expr.reinterpret.cast]/7. | uygun |
| 37e426a8 | cümle | Bu üç türün dışında, bir nesnenin değerine yalnızca kendi türü, onun işaretli ya da işaretsiz karşılığı ve bunlara **benzer** *(similar)* türler üzerinden erişilebilir; örneğin yalnızca `const` ya da `volatile` nitelemesi, türün kendisinde ya da gösterici zincirinin, gösterilen tür dâhil, herhangi bir düzeyinde farklı olan türler benzerdir. | [basic.lval]/11.1-11.2 ve [conv.qual]/1-2: niteleyiciler cv0'dan cvn'e her düzeyde farklı olabilir, Pi ve U aynı kalır. Örneğin diye verildiği için dizi ve üye göstericisi hâlleri dışlanmıyor. | doğru |
| cdfbdaae | cümle | Başka bir tür üzerinden erişmek tanımsız davranıştır. | [basic.lval]/11: listedeki türlere benzer olmayan bir türle erişim tanımsız davranıştır. | doğru |
| 5120d987 | cümle | Bir nesnenin bitlerini başka bir türde okumak için `std::bit_cast` kullanılır (Kısım 11.8). | [bit.cast]/2: sonuç, kaynağın nesne gösterimindeki bitleri taşır; Cilt I 10.4 ile aynı. | doğru |
| 1a725eb6 | cümle | Serileştirme, bellek kopyalama ve donanım erişimi gibi işlerde bu üç türe tanınan istisna kullanılır. | Kullanım alanı cümlesi, normatif iddia yok; dayandığı istisna [basic.lval]/11.3, bayt kopyalama [basic.types.general]/2-3. | uygun |
| a257ce6f | cümle | Bir bayt dizisi üzerinde çalışıyor ve içeriğinin **metin de sayı da olmadığını** ifade etmek istiyorsanız `std::byte` kullanın: tampon yönetimi, ağ paketleri, dosya biçimleri, kriptografi. | Tavsiye. | uygun |
| 8ac04a6f | cümle | Metin işliyorsanız `char`, küçük sayı tutuyorsanız `unsigned char` veya `std::uint8_t` doğru tercihtir. | Tavsiye. | uygun |
| 2262cc5d | cümle | Türün kazancı, üç işi birbirinden ayırmasıdır; hepsine `std::byte` demek kazancı ortadan kaldırır. | Değerlendirme; P0298R3'ün amacıyla uyumlu. | uygun |
| ab97f5b2 | atıf | Cilt I, Kısım 5.3 | 5.3 enum class'ı ve örtülü dönüşüm olmadığını anlatıyor. | uygun |
| 3765a97e | atıf | Cilt I, Kısım 3.6 | 3.6'nın başlığı Direct-list-initialization. | uygun |
| a31abc95 | atıf | Cilt I, Kısım 6.5 | 6.5 sabit ifadeyi ve derleme zamanında bilinen değeri anlatıyor. | uygun |
| f5c8e814 | atıf | Cilt I, Kısım 10.4 | Cilt I 10.4 katı örtüşme kuralını İngilizcesiyle tanıtıyor. | uygun |
| 3df4dd16 | atıf | Cilt II, Kısım 11.8 | 11.8 std::bit_cast'i anlatıyor. | uygun |
| 31675b40 | başlık | 11.7 `std::byte`; Bir sınıf değil, bir `enum class`; İlk değer verme ve dönüştürme; Örtüşme kuralının istisnası; Ne zaman kullanmalı | Giderildi: sözlükte strict aliasing satırı artık Cilt I 10.4 (ayrıntısı Cilt II 11.7) diyor. Benzer ve temel türü belli terimleri de sözlükte 11.7 ile kayıtlı. | uygun |

## 11.8 `std::bit_cast` ve `std::endian`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-08-std-bit-cast-ve-std-endian.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 41675875 | cümle | İkisi de C++20 ile gelen `<bit>` başlık dosyasındadır. | N4861 [bit.syn], [bit.cast], [bit.endian]; __cpp_lib_bit_cast 201806L, __cpp_lib_endian 201907L. | doğru |
| 69d2a33d | cümle | Başlığın bit sayan ve kaydıran fonksiyonları Cilt I, Kısım 23.29'dadır. | 23.29 rotl, popcount, countl_zero vb. fonksiyonları tabloyla anlatıyor. | uygun |
| 78393668 | cümle | **`std::bit_cast<Hedef>(kaynak)`, kaynak nesnenin bitlerini taşıyan `Hedef` türünden yeni bir nesne döndürür.** `static_cast` değeri dönüştürür; `std::bit_cast` bitleri korur, bu yüzden aynı bitler hedef türde başka bir değer olarak okunur: | [bit.cast]/2: sonucun değer gösterimindeki her bit kaynağın nesne gösterimindeki bite eşit. | doğru |
| e2cf43b6 | kod | 3 satır, ilki: `float f = 1.0f;` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: 1 ve 0x3F800000. | uygun |
| 77547176 | cümle | `float`'ın gösterimi gerçeklemeye bağlıdır; 32 bitlik IEEE 754 biçiminde `b`'nin değeri `0x3F800000`'dır. | [basic.fundamental]/12: gerçek sayı türlerinin nesne ve değer gösterimi gerçeklemeye bağlı; IEEE 754 binary32'de 1.0f = 0x3F800000 (test). | doğru |
| b3b5dd3d | cümle | İki türün boyutu aynı olmalı, ikisi de *trivially copyable* olmalıdır. | [bit.cast]/1.1-1.3. | doğru |
| 5a763994 | cümle | Bunlar, değeri yalnızca baytları kopyalanarak kopyalanabilen türlerdir: yerleşik türler ile sanal fonksiyonu ve sanal tabanı olmayan, kopyalayan ve taşıyan kurucu işlevlerini, atama operatörlerini ve sonlandırıcı işlevini derleyicinin yazdığı, bütün elemanları ve tabanları da böyle olan sınıflar bunlardandır. | [class.prop]/1 ve Note 1, [basic.types.general]/2-3, /9; "bunlardandır" listenin kapalı olmadığını söylüyor. | doğru |
| 841f0d73 | cümle | İki koşul da derleme sırasında denetlenir: | [bit.cast]/1 (Constraints): sağlanmazsa uygun aday yok; iki durum da derleyicilerde hata verdi. | doğru |
| 9f3be522 | kod | 12 satır, ilki: `struct Cift {` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: c.a 1, c.b 2; son iki satır iki derleyicide de hata. | uygun |
| 7880dfcd | cümle | `std::bit_cast`, türlerden biri ya da alt nesnelerinden birinin türü gösterici, `union`, üye göstericisi ya da `volatile` olmadıkça ve referans eleman içermedikçe sabit ifadede kullanılabilir: | [bit.cast]/3.1-3.5; N4861 ile aynı. union ve gösterici denemeleri sabit ifadede reddedildi. | doğru |
| d453d0b5 | kod | 1 satır, ilki: `constexpr auto bir = std::bit_cast<std::uint32_t>(1.0f);` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors. | uygun |
| d0c3100c | cümle | **Kaynağın bitleri hedef türün bir değerine karşılık gelmiyorsa davranış tanımsızdır.** Kaynaktaki **dolgu bitlerinin** *(padding bits)* (dolgu baytları ya da bit alanlı bir yapının kullanılmayan bitleri; Kısım 17.8) değeri de belirsizdir; böyle bir bit hedefteki bir nesnenin değerini oluşturan bitlerden birine denk geliyorsa ve o nesne işaretsiz bir karakter türünden (`unsigned char`) ya da `std::byte` türünden değilse davranış yine tanımsızdır. | [bit.cast]/2: karşılık gelen değer yoksa tanımsız; kaynağın değer bitine denk gelmeyen bit belirsizdir, onu içeren en küçük nesne unsigned char ya da std::byte değilse tanımsız. Sıfırlanmış kaynakta da sonuç aynı; iki derleyicide sabit ifadeyle sınandı. | doğru |
| 6611d71c | not | Standart Notu — C++20 | P0476R2, C++20 (__cpp_lib_bit_cast 201806L); önerge numarası ve gerekçe önergede doğrulandı. | doğru |
| 6d1b121d | cümle | **C++20 öncesi:** Bir nesnenin bitlerini başka bir türde okumanın tanımlı yolu, `std::memcpy` (`<cstring>`) ile hedef türden bir nesneye kopyalamaktı. | P0476R2, Background ve Appendix; [basic.types.general]/2-3. | doğru |
| 7d7f01a0 | cümle | Bu çağrı sabit ifadede kullanılamaz; boyutların eşitliğini de programcı denetler. | [cstring.syn]: memcpy constexpr değil; P0476R2 "memcpy itself isn't constexpr". Boyut denetimi yok. | doğru |
| cf1d0f8e | cümle | Yaygın iki başka yol, `*reinterpret_cast<std::uint32_t*>(&f)` ile okumak (Kısım 11.7) ve bir `union`'ın bir elemanına değer verip bitleri başka türden bir elemanı üzerinden okumak, tanımsız davranıştır. | [basic.lval]/11 (float ile std::uint32_t benzer ya da işaret karşılığı değil); [class.union.general]/2, [basic.life]. [class.mem.general]/26'daki ortak ilk dizi istisnası bitleri başka türde okumak değildir. | doğru |
| 7c46f792 | cümle | **C++20 ile:** `std::bit_cast` aynı işi tek ifadeyle yapar, koşullarını derleme sırasında denetler ve sabit ifadede kullanılabilir. | [bit.cast]/1-3. | doğru |
| 4fe30d3b | cümle | **Neden değişti:** `reinterpret_cast` ve `union` akla ilk gelen, ama hatalı çözümlerdi; doğru çözüm olan `std::memcpy` ile sabit ifadede kullanılabilen bir sürüm yazmak mümkün değildi (P0476R2). | P0476R2, Background: "reinterpret_cast or union runs afoul of type-aliasing rules yet these are the intuitive solutions"; "impossible to implement a constexpr bit-cast function, as memcpy itself isn't constexpr". | doğru |
| f0263591 | cümle | Birden çok bayttan oluşan bir skaler değerin (ör. bir `int`'in) baytlarının bellekteki sırası çalışma ortamına bağlıdır. | [bit.endian]/1: çok baytlı skaler türlerin sırası çalışma ortamının özelliği. | doğru |
| 2e44ccd4 | cümle | *Little-endian* sırada en düşük anlamlı bayt, *big-endian* sırada en yüksek anlamlı bayt önce gelir. | [bit.endian]/1. | doğru |
| f471a8d9 | cümle | **`std::endian::native`, programın çalışacağı ortamın sırasını derleme zamanında verir:** | [bit.endian]/1-2: çalışma ortamının sırası, sabit olarak. | doğru |
| 1067d06f | kod | 6 satır, ilki: `if constexpr (std::endian::native == std::endian::little)` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: little-endian. | uygun |
| 9d6471d2 | cümle | `std::endian`, numaralandırıcıları `little`, `big` ve `native` olan bir `enum class`'tır. | [bit.endian]: enum class endian, numaralandırıcıları little, big, native. | doğru |
| 01a92fd4 | cümle | Bütün skaler türler *little-endian* ise `native`, `little`'a; hepsi *big-endian* ise `big`'e eşittir. | [bit.endian]/2. | doğru |
| 1ad60ee7 | cümle | Türlerin sırası bunların ikisine de uymuyorsa `native` ikisinden de farklıdır. | [bit.endian]/2, son cümle. | doğru |
| 68f9a78f | cümle | C++20 öncesinde bunun için çalışma zamanında bir tamsayının ilk baytına bakılırdı. | N4659'da std::endian yok; __cpp_lib_endian C++20 ile geldi. | doğru |
| 57f3e90e | cümle | Bu sınama tanımlıdır, çünkü nesneye `char` üzerinden erişilir (Kısım 11.7), ama sabit ifadede yapılamaz ve yalnızca `int`'in sırasını gösterir: | [basic.lval]/11.3; [expr.const]/5.15: reinterpret_cast sabit ifadede olamaz. | doğru |
| 59665c3b | kod | 2 satır, ilki: `int x = 1;` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: endian::native ile aynı sonuç. | uygun |
| c31ea800 | cümle | Bayt sırası, bir nesnenin baytları bir dosyaya ya da ağa olduğu gibi yazıldığında önem kazanır (Cilt I, Kısım 26.9): farklı sırayı kullanan bir ortam aynı baytlardan başka bir değer okur. | [bit.endian]/1; Cilt I 26.9 ikili dosyada baytların sırasından söz ediyor ve buraya atıf veriyor. | doğru |
| b78ab5f6 | atıf | Cilt I, Kısım 23.29 | 23.29 `<bit>` fonksiyonlarını anlatıyor. | uygun |
| d2dd02c4 | atıf | Cilt II, Kısım 17.8 | 17.8 dolguyu (elemanlar arası ve nesne sonu) anlatıyor. | uygun |
| 91b1c745 | atıf | Cilt II, Kısım 11.7 | 11.7 örtüşme kuralının istisnasını anlatıyor. | uygun |
| 92110897 | atıf | Cilt I, Kısım 26.9 | 26.9 write/read ile nesnenin baytlarını yazmayı ve bayt sırasını anlatıyor. | uygun |
| acf5f3d2 | başlık | 11.8 `std::bit_cast` ve `std::endian`; `std::bit_cast`; `std::endian` | trivially copyable, little-endian, big-endian sözlükte Cilt II 11.8 ile kayıtlı. "Dolgu" için bkz. 19511fe0. | uygun |

## 11.9 `std::expected`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-09-std-expected.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4959341e | cümle | `std::optional` değerin olmadığını bildirir, nedenini bildirmez. | [optional.optional.general]/1. | doğru |
| e908a7d6 | cümle | C++23'te gelen `std::expected<T, E>` (`<expected>`) ya `T` türünden bir **değer** ya da `E` türünden bir **hata bilgisi** tutar. | [expected.object.general]/1; P0323R12; __cpp_lib_expected, N4861'de yok. | doğru |
| 7060f2f7 | cümle | Kısım 11.4'teki `saniye_oku` onunla başarısızlığın nedenini de döndürür: | 11.4'te saniye_oku std::optional<int> ile bildirilmiş; söylenen genişletme doğru. | uygun |
| bb05e8f9 | kod | 16 satır, ilki: `#include <expected>` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: 90, sayı değil ve çok büyük durumları denendi; 600 sınırı taşmayı önlüyor. | uygun |
| 9fcf50f4 | cümle | Değer doğrudan döndürülür, hata bilgisi `std::unexpected` ile sarılır. | [expected.object.cons]/23-31. | doğru |
| 78fdbd94 | cümle | Hangisinin döndürüldüğü böylece `T` ile `E` aynı tür olduğunda da bellidir. | [expected.object.cons]/23.3; expected<int,int> ile denendi. | doğru |
| ff8ff240 | cümle | Arayüzü `std::optional`'ınkine benzer: | Örneği tanıtan cümle. | uygun |
| f6b3d876 | kod | 8 satır, ilki: `auto s = saniye_oku("90");` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: yorumlardaki değerler ve bad_expected_access<AyarHatasi> doğrulandı ([expected.object.obs]/7-19). | uygun |
| ee5c8b15 | cümle | `*s` ve `s.error()` denetim yapmaz: değer yokken `*s`, değer varken `s.error()` yazmak tanımsız davranıştır. | [expected.object.obs]/3, /5, /14, /16 (Preconditions). | doğru |
| 72a874a5 | cümle | `std::bad_expected_access<E>` nesnesi hata bilgisini de taşır; ona `error()` ile erişilir. | [expected.bad]/2-4. | doğru |
| 7f2c4b2c | cümle | Değer ya da hata bilgisi nesnenin **içinde** tutulur, dinamik bellek ayrılmaz. | [expected.object.general]/1: ek bellek kullanılamaz. | doğru |
| 20000daf | cümle | Boş bir `std::expected` yoktur: argümansız kurulan nesne, `T` buna izin veriyorsa, `T{}` değerini tutar. | [expected.object.general]/1; [expected.object.cons]/2-4: is_default_constructible_v<T> ise val değerle ilk değer alır; static_assert ile denendi. | doğru |
| fdcd96cb | cümle | Döndürecek değeri olmayan ama başarısız olabilen bir fonksiyon `std::expected<void, E>` döndürür; başarıyı `return {};` ile bildirir. | [expected.void.cons]/1; test: g++-16 ve clang++, -std=c++23 -pedantic-errors: return {}; ile has_value() true. | doğru |
| 734b4e4e | cümle | Kısım 11.4'teki `and_then`, `transform` ve `or_else` burada da vardır: | [expected.object.monadic]; P2505R5. | doğru |
| 4234357c | kod | 9 satır, ilki: `std::expected<std::string, AyarHatasi> ayar_bul(const std::string& ad);` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: başarı 90000, ayar yoksa mesaj. | uygun |
| 7a08d2c7 | cümle | Bir adım başarısız olursa sonraki `and_then` ve `transform` çağrıları verilen fonksiyonu çalıştırmaz; hata bilgisi zincirin sonuna taşınır. | [expected.object.monadic]/4, /8, /20.1. | doğru |
| 7bf078fa | cümle | `std::optional`'dan başlıca farkları şunlardır: | Liste girişi; "başlıca" diyerek kapalı liste iddiası yok. | uygun |
| b3d179a1 | cümle | `and_then`'e verilen fonksiyon, hata bilgisinin türü aynı olan bir `std::expected` döndürmelidir. | [expected.object.monadic]/3, /7; farklı E ile iki derleyicide de hata. | doğru |
| e0ac3947 | cümle | Yukarıda `ayar_bul` ile `saniye_oku` bu yüzden aynı `AyarHatasi`'nı kullanır. | Önceki kuralın örneğe uygulanması; doğru. | uygun |
| b5597108 | cümle | `or_else`'e verilen fonksiyon hata bilgisini argüman olarak alır ve değerinin türü aynı olan bir `std::expected` döndürmelidir; hata bilgisinin türü değişebilir. | [expected.object.monadic]/9-12; farklı T ile iki derleyicide de hata. | doğru |
| 85b10ca0 | cümle | `transform_error` değere dokunmaz, hata bilgisini dönüştürür. | [expected.object.monadic]/25-32. | doğru |
| 929fe76c | cümle | Örnekte `AyarHatasi` okunabilir bir mesaja çevrilir. | Örnekteki mesaj fonksiyonuyla uyumlu. | uygun |
| 6a8ffcbf | cümle | `std::expected<void, E>`'de `and_then` ve `transform`, verilen fonksiyonu argümansız çağırır. | [expected.void.monadic]/1-8, /15-22. | doğru |
| 7c7d23c8 | cümle | `transform`'a verilen fonksiyon `void` da döndürebilir. | [expected.object.monadic]/17-20.3, [expected.void.monadic]/18.3; static_assert ile denendi. | doğru |
| 62fc1bc0 | cümle | `or_else` bir başarısızlığı değere çevirebilir: | [expected.object.monadic]/12, /16. | doğru |
| 78cb8b1f | kod | 9 satır, ilki: `std::expected<int, std::string> sinirli_sure(const std::string& yazi)` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: 9999 için 600, ab için mesaj. | uygun |
| ac62a73b | cümle | Değerin yokluğu tek başına yeterince açıksa, örneğin aranan bir öğe bulunamadıysa, `std::optional` yeter. | Tavsiye. | uygun |
| ad2ca5d9 | cümle | Nedenin de bilinmesi gerekiyorsa ve çağıran kod başarısızlığı hemen ele alacaksa `std::expected` uygundur: başarısızlık olasılığı fonksiyonun geri dönüş türünde görünür. | Tavsiye; geri dönüş türü gerekçesi doğru. | uygun |
| 86a71e6d | cümle | Başarısızlık birkaç katman yukarıda ele alınacaksa ya da fonksiyonun geri dönüş türü yoksa (kurucu işlevler gibi) hata göndermek daha uygundur (Cilt I, Kısım 18.1). | Tavsiye; kurucu işlevin geri dönüş türü olmadığı 18.1'de de yazılı ([class.ctor.general]). | uygun |
| f4de0a67 | cümle | Gönderilen bir hata yakalanmazsa program sonlanır; döndürülen bir `std::expected`'e bakılmazsa başarısızlık fark edilmez. | [except.handle]/9, [except.terminate]/1.2; expected'e bakılmaması için bir yaptırım yok. | doğru |
| d6b507a5 | cümle | Bu yüzden böyle fonksiyonları `[[nodiscard]]` ile bildirin (Cilt I, Kısım 31.1); örneklerde kısalık için yazılmadı. | Tavsiye; 31.1 nodiscard'ın uyarı önerdiğini, zorunlu kılmadığını anlatıyor. | uygun |
| 1438f4ec | not | Standart Notu — C++23 | P0323R12 ve P2505R5, C++23; N4861'de [expected] yok, N4950'de var. "Neden değişti" satırı yok. | doğru |
| 4a45ff18 | cümle | **C++23 öncesi:** `<expected>` yoktur. | N4861'de <expected> yok (__cpp_lib_expected yalnızca N4950'de). | doğru |
| ec3d85a0 | cümle | Nedeni bildirmek isteyen fonksiyon hata gönderir ya da hata kodunu geri dönüş değeriyle veya bir çıkış parametresiyle döndürür (Cilt I, Kısım 18.1). | 18.1'deki iki yaklaşımla aynı; normatif iddia yok. | uygun |
| c421a447 | cümle | **C++23 ile:** Değer ile hata bilgisi tek nesnede döndürülebilir. | [expected.object.general]/1. | doğru |
| 86ea9105 | atıf | Cilt II, Kısım 11.4 | 11.4 and_then, transform, or_else ve saniye_oku'yu içeriyor. | uygun |
| c183e425 | atıf | Cilt I, Kısım 18.1 | 18.1 hata kodu ile hata göndermeyi karşılaştırıyor, kurucu işlevi de anıyor. | uygun |
| bd033687 | atıf | Cilt I, Kısım 31.1 | 31.1 [[nodiscard]]'ı anlatıyor. | uygun |
| 4fedd971 | başlık | 11.9 `std::expected`; Adımları birleştirmek; Hangisini seçmeli? | Yeni terim yok; terimler sözlüğe uygun. | uygun |

## 11.10 `std::mdspan`

`cilt-2-ileri/kisim-11-vocabulary-turleri/11-10-std-mdspan.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8fb85ffe | cümle | `std::span` bitişik bir diziyi tek boyutlu gösterir (Kısım 11.3). | [span.overview]/1. | doğru |
| f0e3acf9 | cümle | C++23'te gelen `std::mdspan` (`<mdspan>`) aynı elemanları **çok boyutlu bir dizi gibi** gösterir. | [mdspan.mdspan.overview]/1; P0009R18; __cpp_lib_mdspan 202207L. | doğru |
| 5062c02d | cümle | Elemanların sahibi değildir, onları kopyalamaz: | [mdspan.mdspan.overview]: yalnızca erişim nesnesi, eşleme ve gösterici tutar. | doğru |
| b65c9442 | kod | 8 satır, ilki: `#include <mdspan>` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: yorumlardaki değerler ve veri[6] doğrulandı. | uygun |
| 255cd0fc | cümle | Elemana, birden çok parametreli `operator[]` ile erişilir (Kısım 16.8). | [mdspan.mdspan.members]/1; 16.8 çok parametreli operator[]'yi anlatıyor. | doğru |
| 4a9ad513 | cümle | İndisler denetlenmez; sınırların dışına çıkmak tanımsız davranıştır. | [mdspan.mdspan.members]/3 Preconditions, denetim yok; [structure.specifications]/3.3: ön koşul ihlali tanımsız davranıştır. | doğru |
| a0213f2c | cümle | `std::mdspan` gösterdiği bellekte kaç eleman olduğunu bilmez; verilen uzunlukların gerektirdiği kadar eleman bulunmasını sağlamak programcının işidir, sağlanmazsa davranış tanımsızdır. | [mdspan.mdspan.cons]/6: [0, required_span_size()) erişilebilir olmalı. | doğru |
| fa329349 | cümle | `std::span`'deki ömür uyarısı burada da geçerlidir: `veri` yok olursa ya da belleği yeniden ayrılırsa `m` *dangling* hâle gelir. | [container.requirements.pre], [vector.capacity]: yeniden ayırma göstericileri geçersiz kılar; mdspan yalnızca göstericiyi tutar. | doğru |
| 7aabe378 | cümle | Boyut sayısı türün parçasıdır. | [mdspan.extents.overview]: static constexpr rank() = sizeof...(Extents). | doğru |
| 954c30cd | cümle | Uzunluğun nerede tutulduğunu ise nasıl yazıldığı belirler: `std::extents`'e sayı olarak yazılan uzunluk türde tutulur ve derleme zamanında belli olmalıdır; yerine `std::dynamic_extent` yazılan uzunluk nesnede tutulur ve çalışma zamanında belli olabilir. | [mdspan.extents.overview]/3: dynamic-extents dizisi yalnızca rank_dynamic() öğe tutar. | doğru |
| 31b025d3 | cümle | `std::dextents`, bütün uzunlukları dinamik olan `std::extents`'in kısa yazımıdır. | [mdspan.extents.dextents]. | doğru |
| 0df11651 | cümle | İkisinde de ilk şablon argümanı indis türüdür; `std::extents`'te onu uzunluklar, `std::dextents`'te ise boyut sayısı izler. | [mdspan.extents.overview]: extents<IndexType, size_t... Extents>; [mdspan.extents.dextents]: dextents<IndexType, size_t Rank>. | doğru |
| a32539f3 | cümle | İlk örnekteki `m`'nin türü `std::mdspan<double, std::dextents<std::size_t, 2>>` olarak çıkarılır; 3 ile 4 nesnede tutulur. | [mdspan.mdspan.overview] deduction guide: dextents<size_t, sizeof...(Integrals)>; static_assert ile doğrulandı. | doğru |
| d4748539 | kod | 11 satır, ilki: `using Tablo = std::mdspan<const double, std::dextents<std::size_t, 2>>;` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors; double'dan const double'a dönüşüm örtülü ([mdspan.mdspan.cons]/23, [mdspan.accessor.default.members]/1). | uygun |
| 8119f330 | cümle | `Tablo` iki boyutludur; `yazdir` her büyüklükte tabloyu alır. | dextents<size_t, 2>: iki boyut, uzunluklar dinamik; [mdspan.extents.cons]/1. | doğru |
| a4d64cbc | cümle | `Donus`'ün uzunlukları (3 ve | extents<size_t, 3, 3>: uzunluklar türde ([mdspan.extents.overview]/3). Cümle araçta "3)" satır başında olduğu için bölünmüş. | doğru |
| 29b85a23 | cümle | türünde yazılıdır; kurulurken yalnızca gösterici vermek yeterlidir. | [mdspan.mdspan.cons]/5.3: N == rank_dynamic() == 0; Donus d{p} derlendi. | doğru |
| 97359d8a | cümle | Sabit ve dinamik uzunluk aynı `std::extents`'te bulunabilir: `std::extents<std::size_t, std::dynamic_extent, 3>` türünde ilk uzunluk nesnede, ikincisi türde tutulur. | [mdspan.extents.overview]/3; rank_dynamic() == 1 doğrulandı. | doğru |
| 730a0ff9 | cümle | `std::mdspan` bir aralık değildir, `begin` ve `end` üye fonksiyonları yoktur; elemanlar indislerle dolaşılır. | [mdspan.mdspan.overview] özetinde begin ve end yok; std::ranges::range sınaması iki derleyicide false. | doğru |
| 4bc0c486 | cümle | İndislerin hangi elemana karşılık geldiğini, yani **yerleşimi** *(layout)*, üçüncü şablon parametresi belirler. | [mdspan.mdspan.overview]: üçüncü parametre LayoutPolicy; [mdspan.mdspan.members]/4 elemanı map_(i...) ile bulur. | doğru |
| 94c6254a | cümle | Varsayılan `std::layout_right`, C dizilerindeki gibi satırları art arda koyar: son indis en hızlı değişir. | [mdspan.mdspan.overview] varsayılanı layout_right; [mdspan.layout.right.overview]/1: en sağdaki boyutun adımı 1. Örnekle sınandı. | doğru |
| 5aadcaf8 | cümle | `std::layout_left` sütunları art arda koyar: | [mdspan.layout.left.overview]/1; iki boyutta sütunlar art arda. | doğru |
| 80e84367 | kod | 6 satır, ilki: `std::vector<int> v{1, 2, 3, 4, 5, 6};` | test: g++-16 ve clang++, -std=c++23 -pedantic-errors: 4 ve 2, altı elemanın düzeni assert ile doğrulandı. | uygun |
| a7cb05a9 | cümle | Aynı bellek, elemanlar kopyalanmadan iki ayrı düzende okunur. | Örnekte iki görünüm aynı v.data()'yı kullanıyor. | doğru |
| cbe25a31 | cümle | Yerleşim türün parçasıdır; yukarıdaki `yazdir` yalnızca satırları art arda duran tabloları alır. | [mdspan.layout.right.cons]/6.1 (layout_left yalnızca rank <= 1), layout_stride'dan dönüşüm rank > 0 iken explicit; iki tür de yazdir'e geçirilemedi (static_assert). | doğru |
| 5e31cfa6 | cümle | İki düzenle de çalışacak, örneğin verisini sütun sütun saklayan bir kütüphaneden gelen matrisi de alacak bir fonksiyon yerleşimi de eleman türünü de şablon parametresi yapar. | [temp.deduct.call]; yerleşimi ve elemanı parametre yapan şablon iki düzenle de çağrıldı. | doğru |
| 69be1315 | cümle | Şablon argüman çıkarımı örtülü dönüşüm uygulamaz; eleman türü `const double` olarak sabit bırakılırsa `double` elemanlı bir görünüm doğrudan geçirilemez. | [temp.deduct.call]/4; const double sabit bırakılınca mdspan<double,...> ile çağrı olmadı (static_assert). | doğru |
| 3a862019 | cümle | Üçüncü hazır yerleşim `std::layout_stride`, her boyutta indis bir artınca kaç eleman ilerleneceğini nesnede tutar; büyük bir matrisin bir parçasını göstermek için kullanılır. | [mdspan.layout.stride.overview]: adımlar kullanıcı tanımlı, strides_ dizisinde tutulur. Alt matris örneği iki derleyicide doğru sonuç verdi. | doğru |
| e4030599 | not | Standart Notu — C++23 | P0009R18, C++23; N4861'de <mdspan> yok. "Neden değişti" satırı yok. | doğru |
| ba9134d8 | cümle | **C++23 öncesi:** Standart kütüphanede çok boyutlu görünüm yoktur; indis `i * sutun + j` gibi elle hesaplanır ya da bunu yapan bir sınıf yazılır. | N4861'de [mdspan.syn] ve çok boyutlu görünüm yok; std::span tek boyutlu. | doğru |
| 1fd756f8 | cümle | **C++23 ile:** `<mdspan>` başlık dosyası ve `std::mdspan` eklendi. | [mdspan.syn]; __cpp_lib_mdspan 202207L. | doğru |
| 36730578 | atıf | Cilt II, Kısım 11.3 | 11.3 std::span'i anlatıyor. | uygun |
| fcd12e17 | atıf | Cilt II, Kısım 16.8 | 16.8 birden çok parametreli operator[]'yi anlatıyor. | uygun |
| 0a4e71e0 | başlık | 11.10 `std::mdspan`; Yerleşim | Giderildi: bölümde yalnızca indis geçiyor, kitabın geri kalanıyla aynı; indeks sözcüğü kitapta bu anlamda kalmamış. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 5f02d84d: `int`, işaretsiz karşılığı üzerinden okunabilir

```cpp
#include <iostream>

int main()
{
    int x = 7;
    unsigned* p = reinterpret_cast<unsigned*>(&x);
    std::cout << *p;      // 7
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 7891956c | Kazancı şudur: `const std::string&` parametreli bir fonksiyona `const char*` geçirirseniz geçici bir `std::string` oluşur ve yazı ona kopyalanır; bunun için dinamik bellek ayrılıp ayrılmadığını standart belirtmez (yaygın gerçeklemelerde kısa yazılar için küçük yazı optimizasyonu, Cilt I Kısım 20.6). |  doğru |
| dd1dbd7c | Üçüncü hazır yerleşim `std::layout_stride`, her boyutta indeks bir artınca kaç eleman ilerleneceğini nesnede tutar; büyük bir matrisin bir parçasını göstermek için kullanılır. |  doğru |
| b22f4de1 | İki biçimi vardır. |  doğru |
| acfbb6b3 | Sayıya çevirmek için `std::to_integer` kullanılır: |  doğru |
| e2fe370a | Kapsamlandırılmış bir `enum` olduğu için (bkz. Cilt I Kısım 5.3) tamsayı türlerine örtülü olarak dönüşmez. |  doğru |
| b3b5dd3d | İki türün boyutu aynı olmalı, ikisi de *trivially copyable* olmalıdır. |  doğru |
| cf1d0f8e | Yaygın iki başka yol, `*reinterpret_cast<std::uint32_t*>(&f)` ile okumak (Kısım 11.7) ve bir `union`'ın bir elemanına değer verip bitleri başka türden bir elemanı üzerinden okumak, tanımsız davranıştır. |  doğru |
| 78fdbd94 | Hangisinin döndürüldüğü böylece `T` ile `E` aynı tür olduğunda da bellidir. |  doğru |
| 585e9b16 | Bu kısıtlama kasıtlıdır. |  doğru |
| 5a6c69b4 | İndekslerin hangi elemana karşılık geldiğini, yani **yerleşimi** *(layout)*, üçüncü şablon parametresi belirler. |  doğru |
| 1306b389 | `std::format`, biçimlendirmedeki hataları tür sistemine yakalatıyordu. |  doğru |
| 5c9ce412 | O ikili, ikisinin tutarlılığını programcıya bırakır; `std::span` ikisini tek nesnede birleştirir ve dizi boyutunu otomatik çıkarır. |  doğru |
| 4852ae57 | Doğrudan sonucu, **aritmetik işlemlere kapalı olmasıdır:** |  doğru |
| 62fc1bc0 | `or_else` bir başarısızlığı değere çevirebilir: |  doğru |

Araç notu, 09018daa (11.9): kutudaki atıf "(Cilt I," ile "> Kısım 18.1)" arasında bölünüyor ve
hem bu listeyi çıkaran betik hem `derle.py`'nin atıf denetimi onu Cilt II 18.1 sayıyor. Metin
doğru; derlenmiş kitapta bu atıflardan bağlantı üretilmediği için okuru etkilemiyor. İki ciltte
böyle bölünen tek yer burası. Düzeltme geçişinde satır kırılması ya da betik düzeltilmeli.

Seçilenlerin dışında bir gözlem (11.7, hafif): koddaki "yazdırmak için de bu gerekir" yorumu biraz
güçlü; `static_cast<int>(b)` de aynı işi yapar ([support.types.byteops]: `std::to_integer` ona
eşdeğerdir).

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-11.md`'deki 30 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
