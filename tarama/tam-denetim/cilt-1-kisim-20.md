# Tam denetim — Cilt I Kısım 20

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-19-20)

`gecisler/cilt-1-temel/kisim-19-20.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d76350b4 | cümle | Bu bölüm, sınıf yazmanın buraya kadar anlatılan kurallarına uyularak yazılmış ve en sık kullanacağınız sınıflardan birini ele alıyor: standart kütüphanenin yazı sınıfını. |  | uygun |

## Kısım 20 — `std::string`

`cilt-1-temel/kisim-20-std-string/20-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 90b0af79 | atıf | Cilt I, Kısım 20 |  | uygun |
| 215a5102 | başlık | Kısım 20 — `std::string` |  | uygun |

## 20.1 Neden `char*` değil

`cilt-1-temel/kisim-20-std-string/20-01-neden-char-degil.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| de2f25d8 | cümle | C dilinde yazılar, sonunda boş karakter bulunan karakter dizileriyle temsil edilir. | [byte.strings]/1 (n4861, n4950): sonunda boş karakter bulunan karakter dizisi; C yazısının tanımıyla aynı | doğru |
| c2850e89 | cümle | Bellek yönetimi, uzunluk takibi ve taşma denetimi programcıya aittir; hataların büyük kısmı bu üç işten çıkar. | Hataların kaynağına ilişkin bölüm yazarın değerlendirmesi; standart iddiası gibi yazılmamış | uygun |
| 87362531 | cümle | `std::string` yazıyı bir nesne olarak ele alır: belleğini kendi yönetir, uzunluğunu kendi tutar, gerektiğinde kendi büyür. | [string.require]/3: belleği Allocator ile gerektikçe ayırır ve bırakır; [string.capacity] size(); [string.append]. n4861 ile n4950 aynı | doğru |
| 2e9ea866 | cümle | RAII uygular (Kısım 18.6). | [string.require]/3: ayrılan bellek nesne tarafından bırakılır; [container.reqmts] sonlandırıcı işlev; 18.6 aynı şeyi söylüyor | doğru |
| 4e6f8f82 | cümle | Kısım 13.9'daki *Rule of Zero*'yu mümkün kılan sınıflardandır: kaynak yönetimini `std::string` gibi veri elemanlarına bırakan bir sınıf, kopyalama ve taşıma fonksiyonlarını ve sonlandırıcı işlevi yazmak zorunda kalmaz. | [class.copy.ctor]/6, 8, 14; [class.copy.assign]/12; [class.dtor]/13 (n4861: /14): üyelerin kendi fonksiyonları çağrılır. Sanal sonlandırıcı istisnası atıf verilen 13.9'da yazılı | doğru |
| 18eed21e | atıf | Cilt I, Kısım 18.6 | 18.6 RAII'yi tanımlıyor ve std::string'i örnek veriyor | uygun |
| b41a2469 | atıf | Cilt I, Kısım 13.9 | 13.9 Rule of Zero'yu std::string elemanlı örnekle anlatıyor | uygun |
| e4316886 | başlık | 20.1 Neden `char*` değil |  | uygun |

## 20.2 Oluşturma ve temel işlemler

`cilt-1-temel/kisim-20-std-string/20-02-olusturma-ve-temel-islemler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3422e371 | kod | 9 satır, ilki: `#include <string>` | [string.cons]: (n, c), kopya ve (str, pos, n) kurucu işlevleri; s5 "rha". C++20 ve C++23 ile iki derleyicide çalıştırıldı; C++23'ün basic_string&& alan (pos, n) biçimi L-Value s2'yi etkilemez | uygun |
| a2d0774c | cümle | **Uzunluk, indis ve adet `std::string::size_type` türündendir.** `size()` bu türden bir değer döndürür; fonksiyonların indis ya da karakter sayısı bildiren parametreleri de bu türdendir (`s3`'teki `5`, `s5`'teki `2` ve `3`). | [basic.string] özeti (n4950 [basic.string.general]): size() ve pos/n parametreleri size_type; [string.cons], [string.compare], [string.find], [string.substr] | doğru |
| bfc59232 | cümle | `size_type`, `std::string` içinde bildirilmiş bir tür eş ismidir. | [basic.string] özeti: using size_type = typename allocator_traits<Allocator>::size_type | doğru |
| 05a56bba | cümle | `std::string` bir sınıf şablonundan elde edildiği için (Kısım 22), aynı şablondan elde edilen başka türlerde bu eş isim başka bir türe karşılık gelebilir. | [string.syn]: using string = basic_string<char>; [allocator.traits.types]: size_type bellek ayırıcıya göre değişir | doğru |
| 05a2c4e3 | cümle | `std::string` için bu tür `std::size_t`'dir, yani işaretsiz bir tamsayı türüdür; `npos` da bu türdendir (Kısım 20.3): | [default.allocator]: allocator<char>::size_type = size_t; [support.types.layout]/3: size_t işaretsiz; npos size_type türünden. static_assert ile de sınandı | doğru |
| 1054f362 | kod | 4 satır, ilki: `std::string::size_type n = s2.size();` |  | uygun |
| c500c7f8 | cümle | Eleman erişiminin iki yolu vardır ve aradaki fark önemlidir: |  | uygun |
| d3edf349 | kod | 2 satır, ilki: `s2[0];        // denetim yok — geçersiz indis tanımsız davranış` | [string.access]/1, 5. İlk blokta s2 boşaltıldığı için s2.at(0) birlikte okununca hata gönderir; yorumlar o durumda da doğru | uygun |
| d5134533 | cümle | `[]` için geçerli indisler `0`'dan `size()`'a kadardır; `s2[s2.size()]` boş karakteri verir; bu konuma başka bir değer yazmak tanımsız davranıştır. | [string.access]/1-2 (LWG 2475 sonrası metin); LWG 4378 kuralı değiştirmiyor. n4861 ile n4950 aynı | doğru |
| 10c84602 | cümle | `at` ise `size()` ve ötesi için `std::out_of_range` gönderir. | [string.access]: at, pos >= size() ise out_of_range | doğru |
| 84339999 | cümle | Birleştirme `+` ve `+=` ile yapılır. | [string.op.plus], [string.op.append] | doğru |
| 60ef7df4 | cümle | **Bir `std::string`, başka bir `std::string` ile ya da sonunda boş karakter bulunan bir karakter dizisiyle karşılaştırılabilir.** Böyle bir diziye **C yazısı** *(null-terminated string)* denir (Kısım 20.1). | [string.cmp]/1, [string.syn]: basic_string ile basic_string ve const charT*; C yazısı terimi sözlükte 20.2 | doğru |
| fae8a873 | cümle | Karşılaştırma karakter karakter, karakterlerin `unsigned char` olarak sayısal değerleriyle yapılır; biri ötekinin baş kısmıysa kısa olan küçüktür. | [string.cmp]/1, [string.view.ops] compare ve [char.traits.specializations.char]/2 (eq ve lt unsigned char için == ve < gibidir; eşitse uzunluk belirler); N4861 ve N4950 aynı. Test: "\x7f" < "\xff" iki derleyicide de doğru. | doğru |
| 6428d4ce | cümle | Bu, bir dilin alfabe sırası değildir: örneğin ASCII kodlamasında bütün büyük harfler küçük harflerden önce gelir. | Sıra unsigned char değerlerine göredir ([char.traits.specializations.char]/2); ASCII'de A-Z 65-90, a-z 97-122. Kodlama örnek olarak ve adıyla anılmış. | doğru |
| 064a1fa1 | cümle | Standart bu karşılaştırmalar için global `operator==` ve `operator<=>` fonksiyonları bildirir; `!=` ve dört sıralama operatörü (`<`, `<=`, `>`, `>=`) ve C yazısının sol operand olduğu karşılaştırmalar C++20'den itibaren bunlar kullanılarak yeniden yazılır; C yazısı soldaysa operandların yeri de değiştirilir (Kısım 14.3 ve 14.5; Cilt II, Kısım 16.4). | [string.cmp]: yalnızca == ve <=>, ikişer biçimle, sağda const charT*; yeniden yazma ve ters sıra [over.match.oper]/3.4 (N4861 ve N4950). "Global", 14.3 ve 23.2'deki gibi üye olmayan anlamında. | doğru |
| b9f3e843 | cümle | `operator==` ve `operator<=>`'nin ikişer *overload*'u vardır: biri iki `std::string`, öteki solda `std::string`, sağda C yazısı alır. | [string.syn], [string.cmp]: ikişer imza, (basic_string, basic_string) ve (basic_string, const charT*); n4950'de de aynı | doğru |
| df0c13c7 | cümle | `==`, `!=`, `<`, `<=`, `>`, `>=` ifadelerinin sonucu `bool`'dur. | [string.cmp]: operator== bool döndürür; [over.match.oper] (n4861 /8-9, n4950 /9-10): (x <=> y) @ 0 ve !(x == y); static_assert ile sınandı | doğru |
| f0ff476b | cümle | Bir karakterle karşılaştırma için fonksiyon yoktur: | [string.syn]: charT alan karşılaştırma yok; s == 'm' iki derleyicide ve iki standartta sentaks hatası | doğru |
| 56637124 | kod | 5 satır, ilki: `std::string s{"merhaba"};` | Sonuçlar test edildi: true, true, true; son satır sentaks hatası | uygun |
| ce0412eb | cümle | **`compare` üye fonksiyonu `int` döndürür:** `*this` küçükse negatif, eşitse sıfır, büyükse pozitif bir değer. | [string.compare], [string.view.ops] compare tablosu: < 0, 0, > 0 | doğru |
| 99384773 | cümle | Yazının bir bölümünü karşılaştıran *overload*'ları da vardır, bunlarda sonucu seçilen bölüm belirler; verilen bir konum, ait olduğu yazının uzunluğundan büyükse `std::out_of_range` gönderilir: | [string.compare]/5, 7: substr(pos1, n1).compare(sv.substr(pos2, n2)); [string.view.ops] substr: pos > size() ise out_of_range. Test: iki konum için de hata geldi | doğru |
| a873966a | kod | 4 satır, ilki: `s.compare("merhaba");       // 0` | Yorumlardaki işaretler test edildi | uygun |
| b66fe7b2 | atıf | Cilt I, Kısım 22 | 22.4 sınıf şablonlarını anlatıyor | uygun |
| 2190714c | atıf | Cilt I, Kısım 20.3 | 20.3 npos'u size_type türünden diye anlatıyor | uygun |
| c1444d24 | atıf | Cilt I, Kısım 20.1 | 20.1 sonunda boş karakter bulunan dizileri anlatıyor | uygun |
| 085e0da3 | atıf | Cilt I, Kısım 14.3 | 14.3'ün Standart Notu == ve != ifadelerinde operandların yer değiştirmesini anlatıyor. | uygun |
| ba6fff6b | atıf | Cilt I, Kısım 14.5 | Giderilmiş: atıf artık "Kısım 14.3 ve 14.5; Cilt II, Kısım 16.4". Yeniden yazma 14.5'te, operandların yer değiştirmesi 14.3'te (==, !=) ve Cilt II 16.4'te (<=>) anlatılıyor. | uygun |
| 1cacfb05 | atıf | Cilt II, Kısım 16.4 | Cilt II 16.4 <=> ile yeniden yazmayı, != için == kullanımını ve ters çevrilmiş adayları anlatıyor. | uygun |
| 413a79c6 | başlık | 20.2 Oluşturma ve temel işlemler | C yazısı ilk geçtiği yerde İngilizcesiyle tanıtılmış, sözlükte var ("işlenen" için 63d880fc) | uygun |

## 20.3 Arama ve `npos`

`cilt-1-temel/kisim-20-std-string/20-03-arama-ve-npos.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f224fe29 | cümle | `find`, aranan yazının ya da karakterin ilk geçtiği yerin indisini döndürür. | [string.find]/1-3 ve [string.view.find]/3-5: koşulları sağlayan en küçük konum (varsayılan pos 0); N4861 ve N4950 aynı. | doğru |
| 0215e141 | cümle | Bulamazsa `std::string::npos` döndürür. | [string.find], [string.view.find]: konum bulunamazsa npos. LWG 4259 yalnızca size_type'ı size_t olmayan türleri etkiler, std::string'i değil | doğru |
| cb5acb50 | kod | 4 satır, ilki: `auto i = s.find("abc");` |  | uygun |
| ed0166e1 | cümle | `npos`, `std::string::size_type` türünden temsil edilebilen en büyük değerdir. | [basic.string] özeti: npos = -1, size_type'a dönüşünce en büyük değer ([conv.integral]/3); n4950'de constexpr size_type(-1), değer aynı; static_assert ile sınandı | doğru |
| 687e5f6d | cümle | Bu tür **işaretsizdir**; değeri `-1` ile karşılaştırmayın, `int` değişkene atamayın. | [basic.string]: size_type allocator_traits'ten gelir, std::string için std::size_t, yani işaretsizdir; npos size_type(-1). Kalanı öğüt. | doğru |
| 28c3c891 | kod | 2 satır, ilki: `int i = s.find("abc");     // yanlış — npos int'e sığmaz` | npos int ile temsil edilemez; dönüşüm geçerlidir, sentaks hatası olduğu söylenmiyor ([conv.integral]/3) | uygun |
| 5714ae54 | cümle | Öteki arama fonksiyonları da bulamadıklarında `npos` döndürür: | [string.view.find]/8, 11, 14, 17, 20: beş fonksiyon da bulamazsa npos döndürür; test edildi. | doğru |
| b5c83a3c | cümle | `rfind`, aranan yazının ya da karakterin **son** geçtiği yeri bulur. | [string.view.find]/6-8: koşulları sağlayan en büyük konum (varsayılan pos npos). | doğru |
| df1e3f9c | cümle | `find_first_of` ve `find_last_of`, sırasıyla, verilen karakterlerden **herhangi birinin** ilk ve son geçtiği yeri bulur. | [string.view.find]/9-14: str'nin herhangi bir elemanına eşit karakterin en küçük ve en büyük konumu. | doğru |
| 135c004f | cümle | `find_first_not_of` ve `find_last_not_of`, sırasıyla, verilen karakterlerin **dışında** kalan ilk ve son karakterin yerini bulur. | [string.view.find]/15-20: str'nin hiçbir elemanına eşit olmayan karakterin en küçük ve en büyük konumu. | doğru |
| ece22801 | cümle | `"xxbyyabc"` yazısında `find("abc")` bu yüzden 5, `find_first_of("abc")` ise 2 döndürür. | [string.view.find]/3-5 ve 9-11; iki derleyicide C++20 ve C++23 ile çalıştırıldı: find 5, find_first_of 2. | doğru |
| 493e782d | başlık | 20.3 Arama ve `npos` |  | uygun |

## 20.4 Değiştirme işlemleri

`cilt-1-temel/kisim-20-std-string/20-04-degistirme-islemleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 61a79766 | kod | 7 satır, ilki: `s.append("ek");` | [string.append], [string.insert], [string.erase], [string.replace], [string.substr] ile uyumlu; iki derleyicide C++20 ve C++23 ile derlendi, çalıştırıldı. Yalnızca substr sonucu kullanılmadığı için uyarı var. | uygun |
| 73114b51 | cümle | `substr` dışındakiler nesnenin kendisini değiştirir. | [string.append], [string.insert], [string.erase], [string.replace], [string.substr]. C++23'te substr'ın && biçimi R-Value yazıyı değiştirebilir (P2438R2; test: libc++ ile std::move(m).substr sonrası m boş), ama bloktaki s L-Value olduğundan const& biçimi seçilir; cümle C++23'te de doğru | doğru |
| 23f1c3c5 | cümle | `insert` ve `erase`'in iteratör alan biçimleri ve `std::string`'in bir kap olarak kullanımı Kısım 23.24'te anlatılıyor. | 23.24 ikisini de anlatıyor; iteratör ve kap için ileri atıf verilmiş | uygun |
| b4f17c99 | atıf | Cilt I, Kısım 23.24 |  | uygun |
| 488d3474 | başlık | 20.4 Değiştirme işlemleri |  | uygun |

## 20.5 C arayüzleriyle köprü

`cilt-1-temel/kisim-20-std-string/20-05-c-arayuzleriyle-kopru.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5994ca56 | cümle | `c_str()` üye fonksiyonu, sonunda boş karakter bulunan bir `const char*` döndürür. | [string.accessors]/1: [0, size()] için p + i == addressof(operator[](i)); [basic.string]/3: data() + size() boş karakteri gösterir | doğru |
| f8d43323 | kod | 2 satır, ilki: `std::string dosya{"veri.txt"};` |  | uygun |
| 19791b6d | cümle | Döndürülen gösterici, `std::string` nesnesinin kendi belleğini gösterir. | [string.accessors]/1: gösterici nesnenin kendi elemanlarının adresidir | doğru |
| 19d9776e | cümle | Nesnenin ömrü bittiğinde gösterici geçersiz olur. | [string.require]/3: bellek nesneyle birlikte bırakılır; [basic.stc]/4 (n4950 [basic.stc.general]/4): saklama süresi bitince gösterici geçersiz olur | doğru |
| 2e79df05 | cümle | Nesne üzerinde `const` olmayan üye fonksiyonların çoğu (ör. `append`, `+=`, `clear`) çağrıldığında ya da nesne `std::getline` gibi onu değiştirebilecek bir fonksiyona verildiğinde de geçersiz hâle gelebilir; saklamayın. | [string.require]/4: const olmayan üye fonksiyonlar (operator[], at, data, front, back, begin, rbegin, end, rend dışında) ve const olmayan referans alan kütüphane fonksiyonları; dipnot getline'ı sayıyor. n4861 ile n4950 aynı | doğru |
| 4c1fc291 | cümle | Sayı dönüşümleri için: |  | uygun |
| 9901e651 | kod | 3 satır, ilki: `int x = std::stoi("42");` | [string.conversions]; çalıştırıldı: 42, 3.14, "42" | uygun |
| ec265924 | başlık | 20.5 C arayüzleriyle köprü |  | uygun |

## 20.6 Küçük yazı optimizasyonu

`cilt-1-temel/kisim-20-std-string/20-06-kucuk-yazi-optimizasyonu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 12de4990 | cümle | Standart, kısa yazıların nesnenin içinde mi yoksa dinamik bellekte mi tutulacağını belirlemez. | [basic.string], [string.require] (n4861, n4950): saklama yeri belirtilmiyor; [string.require]/4 takasın da göstericileri geçersiz kılmasına izin verir | doğru |
| 9fc77d1d | cümle | Gerçeklemelerin çoğu, kısa yazıları dinamik bellek ayırmadan doğrudan nesnenin içinde tutar. | Gerçeklemelerin kaynağı: libc++ <string> (__short), libstdc++ basic_string.h (_M_local_buf), Microsoft STL xstring (_Small_string_capacity). Cümle bunu gerçeklemelere bağlıyor | doğru |
| e9479c47 | cümle | Buna **küçük yazı optimizasyonu** *(small string optimization)* denir. | Terim biçimine uygun tanıtılmış, sözlükte 20.6 | uygun |
| 2750792d | cümle | Bunun hangi uzunluğa kadar yapıldığı gerçeklemeden gerçeklemeye değişir. | Test: boş std::string'in capacity() değeri libc++'ta 22, libstdc++'ta 15 | doğru |
| cb726d54 | cümle | Pratik sonucu, kısa yazılarla çalışmanın sanıldığından ucuz olabilmesidir. |  | uygun |
| 20381cfe | cümle | Bir fonksiyon, parametresi olan yazıyı yalnızca okuyacaksa onu `const std::string&` olarak almak, argüman bir `std::string` olduğunda kopyalamayı önler. | [dcl.init.ref]/5: referans argümana doğrudan bağlanır; kapsam "argüman bir std::string olduğunda" diye sınırlanmış | doğru |
| f944cf60 | cümle | `std::string_view` (Cilt II, Kısım 11.2) çoğu zaman daha da iyidir. | Öğüt; sınırları Cilt II 11.2'de | uygun |
| bd1c631c | atıf | Cilt II, Kısım 11.2 | 11.2 std::string_view'ü ve const std::string& ile farkını anlatıyor | uygun |
| d87c6dd7 | başlık | 20.6 Küçük yazı optimizasyonu |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 0dbec951: `npos` bir tür değil, `size_type` türünden bir sabittir

```cpp
#include <string>
#include <type_traits>

static_assert(std::is_same_v<decltype(std::string::npos), const std::string::size_type>);
static_assert(std::is_unsigned_v<std::string::size_type>);
```

### Test 2 — 98cd22c7: `find_first_of` yazıyı değil, karakterlerden birini arar

```cpp
#include <string_view>

constexpr std::string_view s = "xxbyyabc";
static_assert(s.find("abc") == 5);
static_assert(s.find_first_of("abc") == 2);
```

### Test 3 — 8333f2f3: sıra karakter değerlerine dayanır

```cpp
#include <string_view>

static_assert(std::string_view{"Zeynep"} < std::string_view{"ahmet"});
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 9fc77d1d | Gerçeklemelerin çoğu, kısa yazıları dinamik bellek ayırmadan doğrudan nesnenin içinde tutar. |  doğru |
| bfc59232 | `size_type`, `std::string` içinde bildirilmiş bir tür eş ismidir. |  doğru |
| b9f3e843 | `operator==` ve `operator<=>`'nin ikişer *overload*'u vardır: biri iki `std::string`, öteki solda `std::string`, sağda C yazısı alır. |  doğru |
| ce0412eb | **`compare` üye fonksiyonu `int` döndürür:** `*this` küçükse negatif, eşitse sıfır, büyükse pozitif bir değer. |  doğru |
| ed0166e1 | `npos`, `std::string::size_type` türünden temsil edilebilen en büyük değerdir. |  doğru |
| 4e6f8f82 | Kısım 13.9'daki Rule of Zero'yu mümkün kılan sınıflardandır: kaynak yönetimini `std::string` gibi veri elemanlarına bırakan bir sınıf, kopyalama ve taşıma fonksiyonlarını ve sonlandırıcı işlevi yazmak zorunda kalmaz. |  doğru |
| 19d9776e | Nesnenin ömrü bittiğinde gösterici geçersiz olur. |  doğru |
| f0ff476b | Bir karakterle karşılaştırma için fonksiyon yoktur: |  doğru |
| df0c13c7 | `==`, `!=`, `<`, `<=`, `>`, `>=` ifadelerinin sonucu `bool`'dur. |  doğru |
| 05a2c4e3 | `std::string` için bu tür `std::size_t`'dir, yani işaretsiz bir tamsayı türüdür; `npos` da bu türdendir (Kısım 20.3): |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-20.md`'deki 12 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 1 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, 0dbec951 (satır 5; yeni denetim haklı): Eski tablo 20.3'ü bütünüyle
  doğru saymış (başlık paragrafı; satır 5: npos "işaretsiz"), cümle o zaman da böyleydi; yeni
  liste "İşaretsiz bir türdür" cümlesine düzeltilmeli demiş. Hafif: ayrılık kuralda değil
  cümlenin öznesinde; npos bir tür değil, işaretsiz size_type türünden bir sabittir.

## Akıcılık notları
