# Tarama — Cilt II Kısım 7 (Kasım 2026)

Kısım 7'deki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf). Kaynaklar C++23 (N4950) bölüm adlarıyla. 7.0 normatif iddia içermiyor.
Kütüphane adları tablo hücrelerinde ve metinde kimi yerde `std::` öneksiz (7.6 tablosu ve
iteratör kavramları, 7.8 tablosu ve kutusu: `enable_if`, `enable_if_t`). "`requires`
cümlesi" *(requires-clause)* ve "`requires` ifadesi" *(requires-expression)* İngilizcesiyle
tanıtılmıyor (biçim).

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün iddialar
düzeltildi; metinler AI hakem panelinden geçti (`~/ai-panel/calismalar/2026-11-24_c2-07-tarama`,
üç hakem, beş hakem turu; tur sınırında bitti; uzunluk 560 → 640 brief v2, orkestratörün
kısaltma maddesi plandan çıkarıldı; bitiş kısaltması 656 → 637). 7.8 kutusunun "Neden
değişti" satırı, önergeye ulaşılamadığı için kaldırıldı. Panel ayrıca şunları düzeltti:
`bool` koşulunun her atomik parçaya uygulanması ve `bool`'a dönüşüm yapılmaması, sondaki
`requires` cümlesinin şablonlu işlevle sınırı, bileşik gereklilikte kavramın ilk argümanı
ve `noexcept`'in hata gönderebilecek ifade olarak tanımı, `std::output_iterator` ve
etiket denetimi, eşdeğer şablon argümanlarına eşlenme koşulu, iki ayrı
`std::is_integral_v<T>` örneği. Yazarın kendi taslağındaki üç aşırı genelleme
(`noexcept`'in çalışma zamanı anlatımı, `bool` koşulunun bütün ifadeye konması, "dönüşüm
yapılmaz") panelde yakalandı.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 7.1 | "derleyici, şablon örnekleme zincirinin tamamını döker; asıl sebep onlarca satırın içinde kaybolur"; kavramlarla "derleyici artık '`T`, `std::integral` kısıtını sağlamıyor' diyebilir" | Tanının içeriği standartta yok ([intro.compliance]); derleyici davranışı. Standardın söylediği: kısıt şablonun bildiriminin parçasıdır, aday sağlanmayan atomik kısıt yüzünden elenir ([temp.constr.atomic]/3, [over.match.viable]/3) | gerçekleme |
| 2 | 7.2 | `requires` cümlesi "Derleme zamanında `bool` üreten bir ifade alır" | [temp.pre]/1 dilbilgisi: *constraint-logical-or-expression* yalnızca *primary-expression*'ların `&&`/`\|\|` ile birleşimi; [temp.constr.atomic]/3: atomik kısıt tam olarak `bool` türünde sabit ifade (dönüşüm yok). Test: `requires sizeof(T) > 1` parantezsiz sentaks hatası; `requires (sizeof(T))` `bool` değil, sentaks hatası | eksik |
| 3 | 7.2 | Sondaki `requires` biçimi "üye işlevlerde sınıfın şablon parametrelerine kısıt koymak için gereklidir" | Şablon olmayan üye işlevde *template-head* yok; kısıt yalnızca sondaki `requires` ile konur ([dcl.decl]/4). Üye işlev şablonunda iki biçim de kullanılabilir | eksik |
| 4 | 7.3 | Kavram isimlendirilmiş kısıt; `constexpr bool` değişken şablonu gibi sorgulanır; "özelleştirilemez ve özyinelemeli olamaz" | [temp.concept]/1, /5 Not 1 (açık örnekleme, tam ve kısmi özelleştirme yok); [basic.scope.pdecl]/13 Not 3 (*constraint-expression* kavramın adını kullanamaz). Test | doğru |
| 5 | 7.4 | Parametreler gerçek değil, ifadeler çalıştırılmaz; dört gereklilik türü | [expr.prim.req.general]/2, /5 | doğru |
| 6 | 7.4 | Bileşik gereklilik: "sonucunun türü bir kısıtı sağlamalıdır"; `{ a.func() } noexcept;` açıklanmıyor | [expr.prim.req.compound]/1: kısıt `decltype((E))` ile sınanır (lvalue için referans türü); `noexcept` ifadenin hata göndermeyeceğini ister. Test: `{ s.x } -> std::same_as<int&>` sağlanıyor | eksik |
| 7 | 7.4 | İç içe `requires` olmadan `std::integral<T>` "her zaman doğru çıkar"; "Bu, kavram yazarken en sık yapılan hatadır" | [expr.prim.req.simple]; test (`double` için sağlanıyor). "En sık yapılan hata" doğrulanamaz | doğru; düzeltilmeli (doğrulanamayan sıklık iddiası) |
| 8 | 7.5 | "Aynı kısıt dört ayrı biçimde yazılabilir. Hepsi eşdeğerdir." ve 4. biçim `void f4(auto t);` | `f4` kısıtsızdır (test: `f4(2.5)` geçerli). 2. ve 3. biçim eşdeğer bildirimlerdir ([dcl.fct]/22, [temp.over.link]); 1. biçim işlevsel olarak eşdeğerdir | düzeltilmeli |
| 9 | 7.5 | Kısaltılmış biçimde `a` ve `b` farklı türlerden olabilir; Cilt II 1.2.1 atfı | [dcl.fct]/22 (her `auto` için ayrı şablon parametresi); test `ikili(1, 2L)` | doğru |
| 10 | 7.6 | Tablodaki kavramlar `<concepts>`'ta | [concepts.syn] | doğru; biçim (`std::`) |
| 11 | 7.6 | İteratör kavramları "Cilt I Kısım 23.2'deki iteratör kategorilerinin kavram karşılığıdır" | [iterator.concept.input]: `std::input_iterator` eşitlik karşılaştırması istemez, sonek `++` `void` döndürebilir; C++17 gereksinimleriyle birebir aynı değil. Test: `operator==`'sız iteratör `std::input_iterator`'ı sağlıyor | eksik |
| 12 | 7.6 | `std::regular`: varsayılan kurucu, kopyalama, `==` | [concept.regular]: `semiregular` (`copyable` ve `default_initializable`) ve `equality_comparable` | doğru |
| 13 | 7.7 | "İki yükleme de uygunsa, daha kısıtlı olan seçilir. Buna *subsumption* denir." | [over.match.best.general]/2.5–2.6, [temp.func.order]/6: kısıtlar ancak öteki ölçütler ayırmadığında ve şablon ile parametre listeleri eşdeğerse sıralamaya girer. *Subsumption* seçimin değil, kısıtlar arası ilişkinin adı ([temp.constr.order]/1) | eksik |
| 14 | 7.7 | `integral`/`signed_integral` örneği; normal biçim | [concepts.arithmetic]; [temp.constr.normal]; test | doğru |
| 15 | 7.7 | "Sıralamanın çalışması için kısıtların sözdizimsel olarak ilişkili olması gerekir"; `std::is_integral_v<T>` ile `std::integral<T>` arasında çift anlamlılık | [temp.constr.atomic]/2: atomik kısıtlar ancak aynı ifadenin aynı yerde geçişinden oluşuyorsa özdeştir; aynı biçimde yazılmış iki ayrı `std::is_integral_v<T>` bile özdeş değildir. Test: iki şablonda ayrı ayrı yazılan `std::is_integral_v<T>` (biri `&& std::is_signed_v<T>` ile) çift anlamlı | eksik |
| 16 | 7.8 | Tablo; `if constexpr` Kısım 5.4 | Kısım 5.4 | doğru; biçim (`std::`) |
| 17 | 7.8 | Kutu: "derleyici onu adlandıramaz, hata mesajında gösteremezdi"; "hata mesajlarında gösterilebilir" | Tanı içeriği standartta yok (bkz. 1) | gerçekleme |
| 18 | 7.8 | Kutu: "**Neden değişti:** Şablon kısıtı, dilin başından beri ihtiyaç duyulan ama araç sağlanmayan bir kavramdı. SFINAE bir çözüm değil, bir yan etkiden yararlanmaydı." | Önergeye (N3580, P0734R0) bu oturumda ulaşılamadı (open-std.org zaman aşımı); doğrulanamadı | düzeltilmeli (doğrulanamıyor) |

Testler (Apple clang 21, `-std=c++23 -pedantic-errors`): bölümdeki kod örnekleri geçerli;
`requires sizeof(T) > 1` sentaks hatası (parantez gerekir), `requires (sizeof(T))` "atomik
kısıt `bool` değil" sentaks hatası; `requires { std::integral<T>; }` `double` için
sağlanıyor, `requires { requires std::integral<T>; }` sağlanmıyor; `{ s.x } ->
std::same_as<int&>` sağlanıyor; `void f4(auto t)` `2.5` ile çağrılabiliyor;
`ikili(1, 2L)` geçerli; kavramın özelleştirilmesi ve kendine başvurması sentaks hatası;
`operator==`'sız iteratör `std::input_iterator`; `std::is_integral_v<T>` ile
`std::integral` arasında ve iki ayrı `std::is_integral_v<T>` arasında çağrı çift anlamlı;
`template<std::integral T> void f2(T);` ve `void f2(std::integral auto)` aynı bildirim.
