# Tarama — Cilt II Kısım 16 (Kasım 2026)

Kısım 16'daki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla; C++17 metni N4659, C++11
metni N3337. 16.0 normatif iddia içermiyor.

**İşlem (2026-12):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün
iddialar düzeltildi; metinler AI hakem panelinden geçti
(`~/ai-panel/calismalar/2026-11-30_c2-16-tarama`, üç hakem, iki hakem turu; durma kuralı
tur 2'de sağlandı; uzunluk sınırı 1050; bitiş kısaltması yapılmadı). Panel ayrıca şunları
düzeltti: C++17 kurucu işlev kuralının tamamı (N4659), `const&` sürümünün R-Value
nesnelere bağlanması, şablonun L-Value nesnede `const` olmayan referans döndürmesi,
değer türündeki açık nesne parametresinin taşınabilmesi, `==` ve `<=>` için ters
çevrilmiş adaylar, C++20 değişikliğinin sıkılaştırma olması ve `= delete`. Yazar
kararıyla 16.6'ya kutu açılmadı (bölüm sürüm tarihçesini düz metinle anlatıyor). Sözlüğe
contextual conversion to bool, ref-qualifier, user-provided.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 16.1 | Cilt I 12.13 atfı; `Kesir` örneği | Cilt I 12.13. Test | doğru |
| 2 | 16.1 | "geri dönüş türü **yazılmaz**, parametre almaz, ve `static` olamaz" | [class.conv.fct]/2: "shall have no non-object parameters and shall be a non-static member function"; C++23'te açık nesne parametresi alabilir. Test: `operator double(this const Kesir& k)` geçerli | eksik |
| 3 | 16.1 | `if (k)` ve `k + 1` örtülü dönüşüm zinciri | [conv.general]/4; standart dönüşümler | doğru |
| 4 | 16.1 | `explicit` tavsiyesi; `double d = k; // sentaks hatası` | [over.match.conv]/1 (`explicit` dönüşüm işlevi yalnızca doğrudan ilk değer vermede aday) | doğru |
| 5 | 16.1 | "`explicit operator bool()` … `if`, `while` ve mantık operatörlerinin koşul konumunda açık çağrı olmadan devreye girer. Buna *bağlamsal dönüşüm* *(contextual conversion)* denir" | [conv.general]/4: "contextually converted to bool … if and only if the declaration `bool t(E);` is well-formed"; [over.match.conv]/1: doğrudan ilk değer vermede `explicit` dönüşüm işlevi yalnızca hedef türe (nitelik dönüşümüyle) dönüşüyorsa aday. Terim tanıtım biçiminde değil (kalın değil); standart terim "contextually converted to bool"; sözlükte yok | biçim |
| 6 | 16.1 | Akıllı göstericiler ve akım sınıfları `explicit operator bool` kullanır | Test: `if (p)`, `while (in >> x)` geçerli, `static_cast<bool>(p)` geçerli | doğru |
| 7 | 16.2 | Cilt I 12.7 atfı | Cilt I 12.7 | doğru |
| 8 | 16.2 | "**Referans niteleyicisi** ise nesnenin **değer kategorisini** belirler" | Niteleyici nesnenin değer kategorisini belirlemez; örtülü nesne parametresinin türünü, dolayısıyla üye işlevin hangi değer kategorisindeki nesne ifadeleri için seçilebileceğini belirler ([over.match.funcs.general]) | eksik |
| 9 | 16.2 | `func() &` / `func() &&` örneği | Test: L, R, R | doğru |
| 10 | 16.2 | Aynı imzanın hem niteleyicili hem niteleyicisiz sürümü birlikte bildirilemez | [basic.scope.scope]/3.1: niteleyicisiz örtülü nesne üye işlevi ile niteleyicili olan "corresponding object parameters" taşır, aynı bildirim sayılır. Test: `void f(); void f() &;` sentaks hatası | doğru |
| 11 | 16.2 | `Sarmal::al` iki sürüm; Kısım 2 atfı | Test | doğru |
| 12 | 16.2 | `operator=` için `&` niteleyicisi; "Bu olmadan `Myclass{} = m;` yazımı geçerlidir" | Test: `& = default` ile `N{} = a;` sentaks hatası | doğru |
| 13 | 16.3 | C++23, *deducing this* | P0847R7 ("Deducing this"); `__cpp_explicit_this_parameter` 202110L | doğru |
| 14 | 16.3 | "İlk parametre `this` anahtar sözcüğüyle başlarsa, o parametre nesnenin kendisidir" | [dcl.fct]/6–7; [expr.call]/6: açık nesne parametresi nesne argümanıyla sıradan bir parametre gibi ilk değer alır; değer türündeyse kopyadır | eksik |
| 15 | 16.3 | Gövdede `this` yoktur | [expr.prim.this]/3: `this` açık nesne üye işlevinde kullanılamaz | doğru |
| 16 | 16.3 | "Çözdüğü problem, 16.2'deki dört sürüm tekrarıdır" | Kısım 16.2 iki sürüm gösteriyor; atıf "Kısım 16.2" | biçim |
| 17 | 16.3 | `auto&& al(this Self&& self) { return std::forward<Self>(self).veri; }` "tek şablon" ile 16.2'deki sürümlerin yerine geçmesi | R-Value nesnede `std::vector<int>&&` döndürür, 16.2'deki gibi değer değil; dönen referans geçici nesnenin ömrüne bağlı. Test: `decltype(Sarmal{}.al())` `std::vector<int>&&`; `auto&& r = Sarmal{}.al();` sonrası `r.size()` adres denetleyicisinde (AddressSanitizer) "stack-use-after-scope"; C++23'te aralıklı `for` geçicinin ömrünü uzatır ([class.temporary]/7, `__cpp_range_based_for` 202211L) | eksik |
| 18 | 16.3 | Kısım 1.2 forwarding reference | Kısım 1.2 | doğru |
| 19 | 16.3 | "(bkz. Kısım 12)", "(bkz. Kısım 6.13 ve 14)" | Atıf "Kısım 12.6"; CRTP Kısım 6.13'te, Kısım 14 CRTP'yi yalnızca 14.8'de karşılaştırır | biçim |
| 20 | 16.3 | Standart Notu — C++23 | P0847R7 | doğru |
| 21 | 16.4 | Cilt I 14.5 atfı | Cilt I 14.5 | doğru |
| 22 | 16.4 | `= default` `<=>` altı operatörü sağlar | [class.compare.default]/4: `==` örtülü bildirilir. Test | doğru |
| 23 | 16.4 | "Derleyici veri elemanlarını bildirim sırasına göre sırayla karşılaştırır" | [class.compare.default]/5: önce doğrudan taban sınıf alt nesneleri, sonra veri elemanları; diziler eleman eleman | eksik |
| 24 | 16.4 | Sıralama kategorileri tablosu | [cmp.categories] | doğru |
| 25 | 16.4 | `a < b` → `(a <=> b) < 0`; `!=` → `!(a == b)`; yeniden yazılmış aday | [over.match.oper]/3.4: ayrıca argümanları ters çevrilmiş sentezlenmiş aday (`0 < (b <=> a)`, `b == a`) | eksik |
| 26 | 16.4 | `==` ayrıdır; `= default` `<=>` ve `operator==` yoksa örtülü `==` | [class.compare.default]/4 | doğru |
| 27 | 16.4 | Elle yazılan `<=>` ve `==`'nın örtülü bildirilmemesi | Test: elle yazılan `<=>` ile `a == b` sentaks hatası | doğru |
| 28 | 16.4 | Kutu: C++20 öncesi/ile satırları | [over.match.oper]/3.4; [class.compare.default] | doğru |
| 29 | 16.4 | Kutu, Neden değişti: "Altı operatörü elle yazmak hem tekrar hem hata kaynağıydı; özellikle `<` ile `<=` arasındaki tutarsızlıklar sessizce yanlış çalışan koda yol açıyordu" | P0515R0 (Sutter, 2017) özeti amacı şöyle verir: bütün karşılaştırmaları kapsayan, varsayılanları doğru, elle yazılmış kadar verimli ve "a type author just writes one function to opt into all comparisons". `<` ile `<=` tutarsızlığı iddiası önergede doğrulanamadı | düzeltilmeli |
| 30 | 16.5 | `operator""_km` örneği | Test: `2.5_km == 2500.0L` | doğru |
| 31 | 16.5 | "**Son ek alt çizgiyle başlamalıdır.** Alt çizgisiz son ekler standart kütüphaneye ayrılmıştır" | [usrlit.suffix]/1: alt çizgiyle başlamayanlar **gelecekteki standartlaştırmaya** ayrılmıştır; [over.literal]/1, Örnek 1: böyle bir bildirim derleyicinin bildirmek zorunda olmadığı hatadır ("ill-formed, no diagnostic required") | eksik |
| 32 | 16.5 | İzin verilen parametre listeleri; varsayılan argüman yasağı | [over.literal]/3 | doğru |
| 33 | 16.5 | `char8_t` C++20; ham biçim | `__cpp_char8_t` (C++20); [lex.ext]/3 | doğru |
| 34 | 16.5 | Standart kütüphanedeki örnekler: `std::chrono`, `std::string`, `std::complex` | Örnek olarak doğru | doğru |
| 35 | 16.6 | Cilt I 3.10'un "tam koşullar Kısım 16.6'da" göndermesi | Cilt I 3.10 | doğru |
| 36 | 16.6 | Koşul listesi: "Kullanıcı tanımlı, `explicit` veya kalıtılmış kurucu işlevi olmamalı" ve öteki üç madde | Liste C++17 metni (N4659 [dcl.init.aggr]/1: "no user-provided, explicit, or inherited constructors"). C++20/C++23 (N4950 [dcl.init.aggr]/1): "no user-declared or inherited constructors"; `private`/`protected` yasağı **doğrudan** veri elemanları ve doğrudan tabanlar için; sanal taban hiç olmamalı. Metin aynı bölümde C++20 değişikliğini anlatıyor; liste onunla çelişiyor | düzeltilmeli |
| 37 | 16.6 | `A`, `B`, `C`, `D` örnekleri | Test: `std::is_aggregate_v` | doğru |
| 38 | 16.6 | C++11'de taban sınıfı olan sınıf bileşik değildi; C++17 `public` tabana izin verdi | N3337 [dcl.init.aggr]/1: "no base classes"; `__cpp_aggregate_bases` 201603L | doğru |
| 39 | 16.6 | "C++20 ise iki değişiklik getirdi" (bildirilmiş kurucu, belirteçli ilk değer verme) | C++20 ayrıca parantezli bileşik ilk değer vermeyi getirdi (`__cpp_aggregate_paren_init` 201902L, P0960). Test: `A p(1, 2);` geçerli. "bildirilmiş olması bile yeter" ifadesi neye yettiğini söylemiyor | eksik |
| 40 | 16.6 | Belirteçli ilk değer verme C++20; sıra kuralı; C'de bu kısıt yok | `__cpp_designated_initializers` 201707L; [dcl.init.list]/3.1 Örnek 2: "designator order does not match declaration order" hatası; cppreference: C sırasız belirteçlere izin verir. Test | doğru |

Testler (`-std=c++23 -pedantic-errors`): açık nesne parametreli tür dönüştürme işlevi
geçerli; `void f(); void f() &;` sentaks hatası; `func() &`/`&&` L, R, R; `& = default`
atamayla `N{} = a;` sentaks hatası; `decltype(Sarmal{}.al())` `std::vector<int>&&`,
`auto&& r = Sarmal{}.al();` sonrası kullanım adres denetleyicisinde ömrü bitmiş nesneye
erişim; `= default` `<=>` ile altı karşılaştırma; elle yazılan `<=>` ile `==` sentaks
hatası; alt çizgisiz son ek reddediliyor; `std::is_aggregate_v` ile `A`, `D` bileşik, `B`
(`= default` kurucu) değil; `A p(1, 2);` ve belirteçli ilk değer verme geçerli; sırasız
belirteç sentaks hatası.
