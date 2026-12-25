# Tam denetim — Cilt I Kısım 7

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-06-07)

`gecisler/cilt-1-temel/kisim-06-07.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8830be9f | cümle | Bu bölümle birlikte fonksiyonların C'de bulunmayan özelliklerine geçiliyor. | Geçiş cümlesi, normatif iddia yok (constexpr fonksiyonlar 6.6'da geçti, ama orada konu sabit ifadeydi) | uygun |
| d046473b | cümle | Varsayılan argüman bunların en basitidir, ama *function overloading* ile (Kısım 9) bir arada kullanıldığında bir tuzak barındırır. | [over.match.viable]/2.3: varsayılan argüman uzun overload'u da uygun aday yapar, tuzak 7.3'te; test: iki derleyicide 'ambiguous'. 'En basiti' yazarın değerlendirmesi | doğru |
| 30e6b3a5 | atıf | Cilt I, Kısım 9 | Kısım 9 function overloading'i anlatıyor (9.1, 9.8) | uygun |

## Kısım 7 — Varsayılan Argümanlar

`cilt-1-temel/kisim-07-varsayilan-argumanlar/07-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b5824b33 | atıf | Cilt I, Kısım 7 | Kısım 7 varsayılan argümanlar | uygun |
| 98ad111e | başlık | Kısım 7 — Varsayılan Argümanlar | Kısım başlığı dosyası; terim tanıtımı 7.1 başlığında değerlendirildi | uygun |

## 7.1 Ne işe yarar

`cilt-1-temel/kisim-07-varsayilan-argumanlar/07-01-ne-ise-yarar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 55f9f6c4 | cümle | Bir parametreye varsayılan değer verirseniz, çağıran kod o argümanı yazmayabilir. | [dcl.fct.default]/1-2 (N4861, N4950); yalnızca sondaki argümanların atlanabildiği 7.2'de söyleniyor | doğru |
| bce792f9 | kod | 3 satır, ilki: `void yazdir(const std::string& s, char ayirici = '\n');` | Test: iki derleyici, C++20 ve C++23; çıktı yorumlarla uyuşuyor | uygun |
| 20b2cba5 | cümle | Aynı işi, fonksiyonun iki *overload*'unu yazarak (Kısım 9.1) da yapabilirdiniz. | [over.load]/1-2 (N4861): parametre listesi farklı bildirimler bir arada bulunabilir; [over.match.viable]/2.1 | doğru |
| c2dfc327 | cümle | Varsayılan argüman, tek bir tanımla aynı sonucu verir. | [dcl.fct.default]/1-2, /9: tek fonksiyon, eksik argüman çağrıda tamamlanır | doğru |
| dc953a19 | atıf | Cilt I, Kısım 9.1 | 9.1 function overloading'i ve overload terimini tanıtıyor | uygun |
| d20b0c58 | başlık | 7.1 Ne işe yarar | Hafif: 'varsayılan argüman' bölümün ana terimi, ama ne burada ne daha önce İngilizcesiyle (default argument) tanıtılmış; terim_sozlugu.md'de de yok ('varsayılan şablon argümanı' var). İlk cümle ayrıca 'varsayılan değer' diyor | biçim |

## 7.2 Üç kural

`cilt-1-temel/kisim-07-varsayilan-argumanlar/07-02-uc-kural.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 03af730a | cümle | **Varsayılan argüman alan parametreden sonraki bütün parametreler de varsayılan argüman almalıdır.** | Hafif: [dcl.fct.default]/4 (N4861, N4950) sonraki parametrelerin varsayılan argümanını 'bu ya da önceki bir bildirimde' ister, parametre paketlerini de dışarıda bırakır. 'Bütün ... almalıdır' okura, void k(int, int = 7); ardından void k(int = 1, int); yazmanın hata olduğunu düşündürür; geçerlidir (test: iki derleyici, C++20/23). template<class... Ts> void lg(int s = 0, Ts... ts) de geçerli. Karar (kullanıcı, 2026-12-25): basitleştirme olarak kalır. | kapatıldı |
| b87095d0 | kod | 2 satır, ilki: `void f1(int a, int b = 10, int c = 20);     // geçerli` | Test: f1 geçerli, f2 iki derleyicide hata; [dcl.fct.default]/4 | uygun |
| 29bf0916 | cümle | Sebep basittir: argümanlar soldan sağa eşleştirilir, aradaki bir argüman atlanamaz. | [expr.call]/7 parametreler karşılık gelen argümanla ilk değer alır; [dcl.fct.default]/1 notu: yalnızca sondaki (trailing) argümanlar eksik olabilir | doğru |
| 9fb9c711 | cümle | **Aradaki argümanı atlayamazsınız.** | [expr.call]/1 expression-list boş öğe içeremez; [dcl.fct.default]/1; test | doğru |
| affe292c | kod | 2 satır, ilki: `f1(1, , 30);      // sentaks hatası: böyle bir yazım yok` | Test: f1(1, , 30) iki derleyicide sentaks hatası, f1(1, 10, 30) geçerli | uygun |
| 5530ff0c | cümle | **Varsayılan argüman bir kez yazılır.** Aynı kapsamda hem bildirimde hem bu bildirimi gören tanımda (ör. başlık dosyasını dahil eden kaynak dosyada) yazmak, değer aynı olsa bile sentaks hatasıdır. | [basic.def.odr]/1 (N4861), /1-2 (N4950): bir çeviri biriminde aynı parametre için tek tanım; [dcl.fct.default]/4 notu 'not even to the same value'; CWG 2701 kapsam koşulunu değiştirmiyor; test: iki derleyicide hata | doğru |
| 6edb0ada | cümle | Varsayılan argüman, çağrı yerinde görülen bildirimden alınır (Kısım 7.4); bu yüzden yeri, çağıranların dahil ettiği bildirimdir, yani başlık dosyası. | [dcl.fct.default]/4, /9 (N4950: çağrı için erişilebilen, aynı kapsamdaki bildirimin varsayılan argümanı kullanılır); başlık dosyası önerisi bunun sonucu | doğru |
| ebc90d57 | kod | 4 satır, ilki: `// baslik.h` | Test: bildirimde varsayılan argüman, tanımda yok; 7.1'deki bildirimle aynı, derleniyor | uygun |
| c86cc70f | atıf | Cilt I, Kısım 7.4 | 7.4 çağrı yerinde görülen bildirimi anlatıyor | uygun |
| 8b1be521 | başlık | 7.2 Üç kural | Üç kural sırasıyla var; yeni terim yok | uygun |

## 7.3 Çift anlamlılık tuzağı

`cilt-1-temel/kisim-07-varsayilan-argumanlar/07-03-cift-anlamlilik-tuzagi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f2cfbc0e | cümle | Varsayılan argüman, *function overloading* ile (Kısım 9.1) birlikte kullanılınca çift anlamlılığa yol açabilir: | [over.match.viable]/2.3, [over.match.best]/2; test | doğru |
| 73821a89 | kod | 3 satır, ilki: `void func(int);` | Test: func(5) iki derleyicide, C++20 ve C++23'te 'ambiguous'; iki bildirim bir arada geçerli | uygun |
| 63bd0352 | cümle | İki bildirimin imzaları (Kısım 9.2) farklıdır, bu yüzden ikisi birden bildirilebilir. | [defns.signature]: imza parameter-type-list'i içerir; [over.load] (N4861), [basic.scope.scope] (N4950): farklı parametre listeli bildirimler çakışmaz | doğru |
| ac46ef10 | cümle | Ama varsayılan argüman ikinci fonksiyonu da tek argümanla çağrılabilir kılar ve ikisinin de ilk parametresi `int` olduğu için *overload resolution* (Kısım 9.3) ikisi arasında seçim yapamaz (Kısım 9.8). | [over.match.viable]/2.3: parametre listesi sağdan kısaltılır; kalan int parametreleri için dönüşüm dizileri aynı, [over.match.best]/2'ye göre daha iyi aday yok | doğru |
| 58b8f714 | atıf | Cilt I, Kısım 9.1 | 9.1 function overloading | uygun |
| 7a2f1436 | atıf | Cilt I, Kısım 9.2 | 9.2 imzanın içeriği; varsayılan argüman 'parçası değil' sütununda | uygun |
| 079b58de | atıf | Cilt I, Kısım 9.3 | 9.3 overload resolution aşaması | uygun |
| e257f940 | atıf | Cilt I, Kısım 9.8 | 9.8 aynı çift anlamlılığı overload resolution açısından açıklıyor | uygun |
| 4b21caf1 | başlık | 7.3 Çift anlamlılık tuzağı | Terimler sözlüğe uygun (çift anlamlılık, function overloading) | uygun |

## 7.4 İmzanın parçası değildir

`cilt-1-temel/kisim-07-varsayilan-argumanlar/07-04-imzanin-parcasi-degildir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 14cf25a0 | cümle | Hangi varsayılan argümanın kullanılacağı **çalışma zamanında değil, derleme sırasında, çağrı yerinde görülen bildirime göre** belirlenir; değeri ise varsayılan argümanın kullanıldığı her çağrıda yeniden hesaplanır. | [dcl.fct.default]/4-5 (isimler ve koşullar bildirim yerinde bağlanır), /9: eksik argümanlı her çağrıda değerlendirilir; test: m() 1, m() 2 yazıyor. N4950'nin /5'teki immediate invocation istisnası sonucu değiştirmiyor | doğru |
| 9b8ca5d7 | cümle | Sanal fonksiyonlarda hangi varsayılan argümanın kullanılacağını nesnenin değil, çağrıda kullanılan göstericinin ya da referansın türü belirler; bu bir tuzağa dönüşür; geçersiz kılan fonksiyonda farklı varsayılan argüman vermeyin (Kısım 17.10). | [dcl.fct.default]/10: nesneyi gösteren gösterici ya da referansın statik türü; test: B* üzerinden 'D10'. Terimler için 17.10'a ileri atıf var | doğru |
| 955f79d8 | cümle | Varsayılan argüman imzanın parçası olmadığı için (Kısım 9.2) onu eklemek ya da çıkarmak fonksiyonun kendisini değiştirmez; çağrı yerinde uygulandığı için de yalnızca o bildirimi gören çeviri birimlerindeki çağrıları etkiler. | Hafif: imza kısmı doğru ([dcl.fct.default]/9, [defns.signature]), ama 'fonksiyonun kendisini değiştirmez ... yalnızca çağrıları etkiler' kurucu işlevlerde geçerli değil: varsayılan argüman eklemek kurucuyu varsayılan ([class.default.ctor]/1) ya da kopyalayan ([class.copy.ctor]/1) kurucu işlev yapabilir ve örtülü olanın bildirilmesini engeller. Test: K(const K&, int) ile örtülü kopyalayan kurucu, K2(const K2&, int = 0) ile programcınınki çalışıyor. Kitapta bu istisna yalnızca 3.9'da dolaylı geçiyor | eksik |
| 4da78bb2 | cümle | Ancak standart, varsayılan argümanı da ODR açısından bir tanım sayar (Kısım 2.7): `inline` fonksiyon tanımları gibi birden çok çeviri biriminde bulunabilir, ama aynı kapsamda bulunduğu her birimde aynı olmalıdır. | [basic.def.odr]/1, /13.5, /13.8 (N4861); /1.6, /14 (N4950): aynı belirteç dizisi ve aynı varlıklar | doğru |
| 0c913db1 | cümle | Bu yüzden aynı fonksiyonun aynı parametresine farklı çeviri birimlerinde, aynı kapsamda (ör. ikisi de bütün fonksiyonların dışında) farklı varsayılan argüman vermek programı hatalı yapar ve standart, gerçeklemenin bunu her durumda bildirmesini istemez. | [basic.def.odr]/13, /15 (N4861), /14 (N4950): ill-formed; bildirim yalnızca adlandırılmış modüle bağlı ve önceki tanım erişilebilirse zorunlu, 'her durumda' bunu karşılıyor; [diff.cpp17.dcl.dcl]/2 | doğru |
| 80e869d4 | cümle | `inline` bir fonksiyonda (Kısım 11) ayrıca fonksiyonun tanımlandığı her çeviri biriminde aynı parametrelere aynı varsayılan argümanlar verilmiş olmalıdır; birinde verilip ötekinde verilmemesi de programı hatalı yapar ve standart, gerçeklemenin bunu bildirmesini istemez. | [dcl.fct.default]/4: farklı çeviri birimlerinde tanımlanan inline fonksiyonun varsayılan argüman kümeleri aynı olmalı, bildirim zorunlu değil (N4861 ve N4950'de aynı) | doğru |
| a192d0bd | not | Standart Notu — C++20 | Hafif: C++20 yarısı doğru (P1766R1 4. bölüm; N4861 [basic.def.odr]/1, /13.5, /15; Ek C [diff.cpp17]). Ama 'C++20 öncesi ... yalnızca inline fonksiyonlar içindi' dar: N4659 [dcl.fct.default]/4 özel kuralı yalnızca inline için koyar, buna karşılık N4659 [basic.def.odr]/6 birden çok birimde tanımlanan sınıfların ve fonksiyon şablonlarının aynı token dizisinden oluşmasını ister; sınıf içinde bildirilen inline olmayan üye fonksiyonun ve fonksiyon şablonu tanımının varsayılan argümanları C++17'de de aynı olmak zorundaydı. P1766R1 4.1 de kuralı şablon ve üye ayrımı yapmadan 'non-inline function declarations' için anlatır | eksik |
| 54e500ac | cümle | **C++20 öncesi:** Farklı çeviri birimlerindeki varsayılan argümanların aynı olma koşulu yalnızca `inline` fonksiyonlar içindi. | 'Yalnızca inline fonksiyonlar içindi' fazla dar: C++17'de de sınıf tanımları ve şablonlar her çeviri biriminde aynı belirteç dizisinden oluşmak zorundaydı (N4659 [basic.def.odr]/6, /6.1), dolayısıyla sınıf içinde bildirilen üye fonksiyonların ve fonksiyon şablonlarının varsayılan argümanları da. P1766R1 4.1'in sözünü ettiği serbestlik, isim alanı kapsamındaki inline olmayan fonksiyon bildirimleri içindi | eksik |
| d98ffbe3 | cümle | **C++20 ile:** Aynı fonksiyonun aynı parametresine farklı çeviri birimlerinde, aynı kapsamda farklı varsayılan argüman vermek `inline` olmayan fonksiyonlarda da programı hatalı yapar; standart, gerçeklemenin bunu her durumda bildirmesini istemez. | [basic.def.odr]/13, /15 (N4861), /14 (N4950); [diff.cpp17.dcl.dcl]/2; P1766R1 4.2 | doğru |
| 62368814 | atıf | Cilt I, Kısım 17.10 | 17.10 geçersiz kılan fonksiyonda farklı varsayılan argümanı örnekle anlatıyor | uygun |
| 4382dbe7 | atıf | Cilt I, Kısım 9.2 | 9.2 tablosunda varsayılan argümanlar imzanın parçası değil | uygun |
| 0a502643 | atıf | Cilt I, Kısım 2.7 | 2.7 ODR'yi ve tanımların aynı olma koşulunu anlatıyor | uygun |
| c961f42f | atıf | Cilt I, Kısım 11 | Kısım 11 inline; 11.1 aynı tanım koşulu | uygun |
| 2041f13f | başlık | 7.4 İmzanın parçası değildir | Terimler (ODR, çeviri birimi, gerçekleme) sözlükte; sanal fonksiyon ve geçersiz kılma için ileri atıf var | uygun |

## 7.5 Çağrı yerinin bilgisi: `std::source_location`

`cilt-1-temel/kisim-07-varsayilan-argumanlar/07-05-std-source-location.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5dcfa666 | cümle | `std::source_location` (`<source_location>`, C++20) kaynak koddaki bir yeri tutan sınıftır: `file_name()` dosyanın, `function_name()` fonksiyonun adını, `line()` satırın, `column()` sütunun numarasını döndürür. | [support.srcloc.class], [support.srcloc.cons] tablosu, [support.srcloc.obs]; başlık C++20'de (N4659'da yok). Sütunun gerçeklemeye bağlı olduğu iki paragraf sonra söyleniyor | doğru |
| 0a6f4c2d | cümle | Bulunulan yeri `static` üye fonksiyonu (Kısım 12.14) `current()` verir. | [support.srcloc.class]: static consteval source_location current() noexcept | doğru |
| 78e128fb | cümle | **`current()` çağrısı varsayılan argüman olarak yazılırsa, fonksiyonun bildirildiği yeri değil, fonksiyonu çağıran kodun yerini gösterir.** Bir günlük fonksiyonu, çağıran kod hiçbir ek argüman yazmadan nereden çağrıldığını böyle öğrenir: | [support.srcloc.cons]/2: varsayılan argümandaki current çağrısı, onu kullanan çağrının yerine karşılık gelmeli ('should'); öneri olduğu 6be3eaaa'da söyleniyor. Test: iki derleyicide çağıranın satırı | doğru |
| 93218a45 | kod | 14 satır, ilki: `#include <iostream>` | Test: iki derleyici, C++20 ve C++23; satır numaraları çağrı satırları, ad main | uygun |
| 6be3eaaa | cümle | Bu değerlerin ayrıntısı gerçeklemeye bağlıdır: `function_name()` yalnızca `main` de, `int main()` de döndürebilir; varsayılan argümanın çağıran kodun yerini göstermesi de standardın gerçeklemelere önerisidir. | [support.srcloc.cons]/1.1 'implementation-defined value'; tablo: __func__ gibi bir ad, [dcl.fct.def.general]/8 gerçeklemeye bağlı dizgi; /2 'should' | doğru |
| df1a6c64 | cümle | `std::source_location` nesnesi sıradan bir değerdir: kopyalanır, bir kapta saklanır, varsayılan argümanın yerine açıkça verilir. | [support.srcloc.class]/1, /3: kopyalanabilir, atanabilir, kopya aynı değerleri taşır; varsayılan argüman yalnızca argüman eksikse kullanılır ([dcl.fct.default]/1). 'Kap' için 3.9 23.4'e atıf vermişti | doğru |
| 91420691 | cümle | `current()` bir fonksiyonun içinde çağrılırsa o fonksiyonun içindeki yeri gösterir: | [support.srcloc.cons]/1.1 tablosu: bulunulan satır, dosya ve fonksiyon; /3 örneği (b bu satırı gösterir); test | doğru |
| f0882745 | kod | 8 satır, ilki: `std::vector<std::source_location> izler;` | Hafif: kod doğru (test: saklanan yerler oku ve isle içini gösteriyor), ama kitapta aralık tabanlı for ilk kez burada kodda kullanılıyor; anlatımı 23.3'te ve burada ileri atıf yok (4.2'de yalnızca adı geçmişti) | sorun |
| 41d7c384 | not | Standart Notu — C++20 | std::source_location C++20: N4861 [support.srcloc] var, N4659'da yok; 'Neden değişti' satırı yok | doğru |
| f38be653 | cümle | **C++20 öncesi:** Dosya, satır ve fonksiyon bilgisi için `__FILE__` ve `__LINE__` makroları ile `__func__` değişkeni kullanılırdı. | [cpp.predefined]/1 __FILE__, __LINE__ makro; [dcl.fct.def.general]/8 __func__ önceden tanımlı yerel değişken (N4659'da da var) | doğru |
| f172008a | cümle | Bunlar yazıldıkları yeri gösterir; bir fonksiyonun gövdesinde yazıldıklarında çağıran kodun yerini vermezler. | [cpp.predefined]/1 (geçerli kaynak satırı ve dosyası), [dcl.fct.def.general]/8 (içinde bulunulan fonksiyonun adı) | doğru |
| f6ef0ec6 | cümle | Bu yüzden günlük fonksiyonu genellikle bu isimleri çağrı yerinde yazan bir makroyla sarılırdı. | Yaygın uygulama hakkında gözlem; test: makro çağrı yerinin satırını ve adını veriyor | uygun |
| b197a381 | cümle | **C++20 ile:** `std::source_location::current()` varsayılan argüman olarak yazılır; makroya gerek kalmaz. | [support.srcloc.cons]/2; test | doğru |
| 0b7cc9bc | cümle | Eski isimler hâlâ geçerlidir. | N4861 ve N4950 [cpp.predefined]/1, [dcl.fct.def.general]/8 | doğru |
| f7f1a64b | atıf | Cilt I, Kısım 12.14 | 12.14 static üye fonksiyonları anlatıyor | uygun |
| 53f0f8cb | başlık | 7.5 Çağrı yerinin bilgisi: `std::source_location` | Kütüphane adı std:: önekli; 'static üye fonksiyon' için atıf var | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 03af730a: sonraki parametrenin varsayılan argümanı önceki bildirimden gelebilir

```cpp
void ayarla(int, int = 7);
void ayarla(int = 1, int);

template <class... Ts>
void yaz(int seviye = 0, Ts... degerler);

void dene() { ayarla(); yaz(); }
```

### Test 2 — 955f79d8: varsayılan argüman kurucu işlevin türünü değiştirebilir

```cpp
#include <type_traits>

struct A { A(int); };
struct B { B(int = 0); };
static_assert(!std::is_default_constructible_v<A>);
static_assert(std::is_default_constructible_v<B>);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 9b8ca5d7 | Sanal fonksiyonlarda hangi varsayılan argümanın kullanılacağını nesnenin değil, çağrıda kullanılan göstericinin ya da referansın türü belirler; bu bir tuzağa dönüşür; geçersiz kılan fonksiyonda farklı varsayılan argüman vermeyin (Kısım 17.10). |  doğru |
| f2cfbc0e | Varsayılan argüman, *function overloading* ile (Kısım 9.1) birlikte kullanılınca çift anlamlılığa yol açabilir: |  doğru |
| 63bd0352 | İki bildirimin imzaları (Kısım 9.2) farklıdır, bu yüzden ikisi birden bildirilebilir. |  doğru |
| a192d0bd | Standart Notu — C++20 |  eksik |
| f38be653 | **C++20 öncesi:** Dosya, satır ve fonksiyon bilgisi için `__FILE__` ve `__LINE__` makroları ile `__func__` değişkeni kullanılırdı. |  doğru |
| f172008a | Bunlar yazıldıkları yeri gösterir; bir fonksiyonun gövdesinde yazıldıklarında çağıran kodun yerini vermezler. |  doğru |
| 41d7c384 | Standart Notu — C++20 |  doğru |
| d046473b | Varsayılan argüman bunların en basitidir, ama *function overloading* ile (Kısım 9) bir arada kullanıldığında bir tuzak barındırır. |  uygun |
| 14cf25a0 | Hangi varsayılan argümanın kullanılacağı **çalışma zamanında değil, derleme sırasında, çağrı yerinde görülen bildirime göre** belirlenir; değeri ise varsayılan argümanın kullanıldığı her çağrıda yeniden hesaplanır. |  doğru |
| d98ffbe3 | **C++20 ile:** Aynı fonksiyonun aynı parametresine farklı çeviri birimlerinde, aynı kapsamda farklı varsayılan argüman vermek `inline` olmayan fonksiyonlarda da programı hatalı yapar; standart, gerçeklemenin bunu her durumda bildirmesini istemez. |  doğru |

10 iddiadan birinde hafif eksik çıktı (a192d0bd). Sorun yeni değil: ilk denetim onu aynı
notun içindeki cümleye yazmıştı (54e500ac). Kural gereği kalan 19 "doğru" yine de yeniden
denetlendi, hepsi doğru çıktı.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-07.md`'deki 12 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 2 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, 03af730a (satır 3; kuralda ayrılık yok, seçim): Eski tablo önceki
  bildirimle birikmeyi ve parametre paketi istisnasını biliyor, "Cilt I için ayrıntı —
  basitleştirme olarak kabul" deyip cümleyi bilerek bırakmış; yeni liste aynı iki istisna
  yüzünden cümleyi "eksik" (hafif) saymış. Olgu ortak: ayrılık yalnızca basitleştirmenin kabul
  edilip edilmeyeceğinde.
- **İki denetim çelişiyor**, 54e500ac ("İşlem" paragrafı; yeni denetim haklı): Eski tablo (İşlem,
  12 numaralı iddia) "`inline` olmayan işlevler için bu kural C++17'de yoktu" deyip 7.4'teki
  Standart Notu'nu ("yalnızca `inline` fonksiyonlar içindi") açmış; yeni liste bunu fazla dar
  bulmuş (54e500ac, aynı sorun a192d0bd). C++17'de birden çok birimde tanımlanan sınıfların ve
  fonksiyon şablonlarının tanımları aynı belirteç dizisinden oluşmak zorundaydı; sınıf içinde
  bildirilen `inline` olmayan üye fonksiyonun varsayılan argümanı da buna girer. Eski sonuç
  yalnızca isim alanı kapsamındaki şablon olmayan bildirimler için doğru.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
