# Tarama — Cilt II Kısım 11 (Kasım 2026)

Kısım 11'deki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla. 11.0 normatif iddia
içermiyor.

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün
iddialar düzeltildi; metinler AI hakem panelinden geçti
(`~/ai-panel/calismalar/2026-11-27_c2-11-tarama`, üç hakem, üç hakem turu; durma kuralı
tur 3'te sağlandı; uzunluk sınırı 600; bitiş kısaltması yapılmadı). Panel ayrıca
şunları düzeltti: Cilt I Kısım 3.6'ya (*direct-list-initialization*) ve Cilt I Kısım
6.5'e (sabit ifade) atıf, *fixed underlying type* = "temel türü belli" tanıtımı, tekli
`~` işleci, aşırı yüklenmiş çağrılabilirin zorunlu değil seçenek olması. "Dinamik/sabit
uzunluklu" terim olarak tanıtılmadı: standartta yalnızca `std::dynamic_extent` var.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 11.1–11.6 | Metinde öneksiz `string_view`, `span`, `optional`, `variant`, `any`, `visit` | `std::` öneki kuralı (başlıklar hariç) | biçim |
| 2 | 11.2 | "İçinde yalnızca bir gösterici ve bir uzunluk tutar; bellek ayırmaz, kopyalamaz" | [string.view.template.general]: açıklama amaçlı `data_` ve `size_` üyeleri; /4 önemsiz kopyalanabilir tür | doğru |
| 3 | 11.2 | Cilt I 20.6 atfı | Cilt I 20.6 `std::string_view`'ü anıyor | doğru |
| 4 | 11.2 | `const std::string&`'e `const char*` verilince "geçici bir `std::string` oluşur ve bellek ayrılır" | Geçici nesne oluşur; bellek ayrılıp ayrılmadığını standart belirtmez (Cilt I 20.6 küçük yazı optimizasyonu) | gerçekleme |
| 5 | 11.2 | `bozuk()` örneği: döndürülen görünüm sarkar | [string.view.template.general]/2; `s`'nin ömrü işlevle biter | doğru |
| 6 | 11.2 | "Bir işlev çağrısı süresince kaynağın yaşadığı garantilidir; nesnenin ömrü boyunca değil" | [class.temporary]/4: geçici nesne, içinde oluştuğu tam ifadenin son adımında yok edilir; argüman olarak oluşturulan geçici nesne çağrı boyunca yaşar. Var olan bir nesneyi gösteren görünüm için güvence o nesnenin ömrüne bağlı | eksik |
| 7 | 11.2 | `data()` sonlandırıcı boş karakter içermek zorunda değil | [string.view.access]/14, Not 2 | doğru |
| 8 | 11.3 | Bitişik diziye görünüm; C++20 | [span.overview]/1 | doğru |
| 9 | 11.3 | Sabit uzunluklu `std::span<T, N>` "sıfır çalışma zamanı maliyeti getirir" | [span.overview]: açıklama amaçlı `data_` ve `size_` her iki biçimde de var; nesnede ne saklandığını standart belirtmez. Test: bu ortamda `sizeof(std::span<int, 3>)` 8, `sizeof(std::span<int>)` 16 | gerçekleme |
| 10 | 11.4 | C++17; `value()` `std::bad_optional_access` gönderir; `value_or`, `reset`, `std::nullopt` | [optional.observe], [optional.mod] | doğru |
| 11 | 11.4 | `*o; // denetimsiz erişim` | [optional.observe]/4: önkoşul "*this contains a value"; ihlal tanımsız davranış ([res.on.required]) | eksik |
| 12 | 11.4 | Değer nesnenin içinde; dinamik bellek ayrılmaz | [optional.optional.general]/1 ("Implementations are not permitted to use additional storage, such as dynamic memory") | doğru |
| 13 | 11.4 | Kısım 16.1 `explicit operator bool` atfı | Cilt II 16.1, 48. satır | doğru |
| 14 | 11.5 | "Belirtilen türlerden **tam olarak birini** tutar" | [variant.variant.general]/1: "either holds a value of one of its alternative types or holds no value"; [variant.status]/2 (tür değiştiren atama ya da `emplace` sırasında hata). Test: `valueless_by_exception()` doğru, `index()` `std::variant_npos` | eksik |
| 15 | 11.5 | `std::get` yanlış türde `std::bad_variant_access`; `std::get_if` `nullptr` | [variant.get] | doğru |
| 16 | 11.5 | `std::visit` "bütün olasılıkları kapsamaya zorlar"; "Ziyaretçi, her tür için çağrılabilir olmalıdır" | [variant.visit]/5 Mandates: her birleşim için geçerli ifade ve hepsi aynı tür ve değer kategorisinde. Test: farklı dönüş türü sentaks hatası | eksik |
| 17 | 11.5 | "Genelleştirilmiş lambda (bkz. Kısım 12)"; "Cilt II Kısım 6.13'te" | Konu Kısım 12.4'te; aynı cilt içi atıf "Kısım 6.13" | biçim |
| 18 | 11.5 | Sanal gönderim yerine `visit`: "`vptr` maliyeti ve dinamik bellek ortadan kalkar" | Dinamik bellek: [variant.variant.general]/1 (doğru). `vptr` standartta yok; Kısım 6'daki karar: "yaygın gerçekleme" diye işaretlenir | gerçekleme |
| 19 | 11.6 | Kopyalanabilir herhangi bir tür | [any.cons]/6: `is_copy_constructible_v<VT>` kısıtı | doğru |
| 20 | 11.6 | `std::any_cast` yanlış türde `std::bad_any_cast`; `type()` | [any.nonmembers]/7, [any.observers]/2 | doğru |
| 21 | 11.6 | Tür bilgisi çalışma zamanında, RTTI'ye dayanır (Cilt I 19); dinamik bellek ayırabilir | [any.observers]/2 (`typeid`), [any.nonmembers]/7; [any.class.general]/3 küçük değerde dinamik bellekten "kaçınmalı" (should) | doğru |
| 22 | 11.6 | `variant` "derleme zamanında denetimli, daha hızlı"; `any` "çalışma zamanında denetimli, daha esnek" | Hız için standart bir şey söylemez. Doğru alternatifle erişim `variant`'ta da çalışma zamanında denetlenir (`std::get` → `std::bad_variant_access`); derleme zamanında bilinen, olası türlerin kümesidir | düzeltilmeli |
| 23 | 11.7 | C++17, `<cstddef>`; `enum class byte : unsigned char {};` | [cstddef.syn] | doğru |
| 24 | 11.7 | Cilt I 5.3 atfı (`enum class`) | Cilt I 5.3 | doğru |
| 25 | 11.7 | `b + 1`, `b * 2`, `std::cout << b` sentaks hatası | Kapsamlı `enum` örtülü dönüşmez; [support.types.byteops] aritmetik ve akım işleci tanımlamaz. Kod denetimi | doğru |
| 26 | 11.7 | "Yalnızca bit işlemleri tanımlıdır: `&`, `|`, `^`, `~`, `<<`, `>>` ve bileşik atama" | [support.types.byteops]: kaydırmada sağ operand tamsayı (`is_integral_v`); ayrıca her `enum` gibi eşitlik ve sıralama karşılaştırmaları kullanılabilir ([expr.rel]/2, [expr.eq]). Test: `a != c`, `a < c` geçerli | eksik |
| 27 | 11.7 | `a & c`, `a | c`, `a << 2` sonuçları | [support.types.byteops]/4, /10, /12. Test | doğru |
| 28 | 11.7 | "kapsamlandırılmış `enum` türlerine tamsayı sabitinden doğrudan ilk değer verme C++17 ile mümkün oldu" | [dcl.init.list]/3.8: temel türü sabit her `enum`; tek değer temel türe örtülü ve daraltmasız dönüşebilmeli — sabit olması gerekmez. P0138R2 (EWG C++17 için onayladı). Test: `unsigned char` değişkenle geçerli, `int` değişkenle sentaks hatası | eksik |
| 29 | 11.7 | `std::byte c = 42;` sentaks hatası; `std::to_integer`, `static_cast` | [dcl.init.list]/3.8 yalnızca doğrudan liste ilk değer verme; [support.types.byteops] | doğru |
| 30 | 11.7 | `char`, `unsigned char`, `std::byte` örtüşme kuralının istisnası | [basic.lval]/11.3 | doğru |

Testler (`-std=c++23 -pedantic-errors`): `std::byte` için `!=` ve `<` geçerli; `unsigned
char` değişkenle `std::byte d{uc};` geçerli, `int` değişkenle sentaks hatası; tür
değiştiren `emplace` sırasında hata gönderilince `std::variant` değersiz kalıyor;
`std::variant<int, double, std::string>`'e `"merhaba"` atanınca `std::string` seçiliyor;
farklı türde sonuç döndüren ziyaretçiyle `std::visit` sentaks hatası.
