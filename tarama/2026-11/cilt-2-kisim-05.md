# Tarama — Cilt II Kısım 5 (Kasım 2026)

Kısım 5'teki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf). Kaynaklar C++23 (N4950) bölüm adlarıyla. 5.0 normatif iddia içermiyor.
"Meta işlev" *(metafunction)* ve *tag dispatching* tanıtılıyor ama İngilizcesi ya da sözlük
kaydı yok (biçim). Kısım içi atıflar "Kısım" sözcüğü olmadan yazılmış ("4.4", "4.10",
"5.2", "4.8"). Kütüphane adları metinde kimi yerde `std::` öneksiz (`true_type`,
`false_type`, `enable_if`, `type_identity`, `type_identity_t`).

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün iddialar
düzeltildi; metinler AI hakem panelinden geçti (`~/ai-panel/calismalar/2026-11-24_c2-05-tarama`,
üç hakem, iki hakem turu; durma kuralı tur 2'de sağlandı; uzunluk 420 → 470 brief v2).
Panel ayrıca şunları düzeltti: şablon dışı seçilmeyen dal için kapalı sayım ("yalnızca";
`auto` dönüş türü çıkarımı da seçilmeyen daldaki `return`'ü yok sayar), "`T` gösterici
değilse `*t` hatadır" genellemesi (örnek `int`'e bağlandı), referans `T` için ifadenin türü,
`std::declval`'ın değerlendirilmeyen bağlam dışında kullanımı, `T`'nin açıkça ya da
varsayılan şablon argümanıyla belirlenmesi, "operand" terimi. Terim tanıtımları ve
`std::` önekleri uygulama adımında yapıldı (panele gitmedi).

Not (Cilt II Kısım 1.1.3 için): "Geri dönüş türü `T&&` olan (`T` referans olmayan bir tür)
işlev çağrısı X-Value" kuralı `T` işlev türüyse doğru değil; [expr.call]: işleve sağ taraf
referansı döndüren çağrı L-Value.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 5.1 | Meta işlev sınıf şablonuyla yazılır; sonuç `type` ya da `value` üyesi; bu bir dil kuralı değil, kütüphane sözleşmesi | [meta.rqmts]/1–3 (UnaryTypeTrait, BinaryTypeTrait, TransformationTrait: `type` üyesi); test (`KaldirConst<const int>::type` `int`) | doğru |
| 2 | 5.2 | `std::integral_constant` tanımı; `true_type`/`false_type`; değer döndüren meta işlevlerin ortak tabanı | [meta.help]; [meta.rqmts]/2 (taban özellik `integral_constant` özelleştirmesi) | doğru |
| 3 | 5.2 | "Derleme zamanında dallanmanın C++17 öncesindeki yolu buydu" | 5.4'ün kutusu üç yol sayıyor (tag dispatching, `std::enable_if` ile SFINAE, sınıf şablonu özelleştirmesi); kapalı sayım | eksik |
| 4 | 5.3 | `_v` ve `_t` kısaltmaları her sorgu ve dönüşüm için var | [meta.type.synop] | doğru |
| 5 | 5.3 | `std::decay`: "referanslık ve üst düzey `const`luk düşer, dizi ve işlev isimleri çürür"; Cilt I 4.2 `auto x = expr;` | [meta.trans.other] `decay`: `remove_reference_t`, dizi → `remove_extent_t<U>*`, işlev → `add_pointer_t<U>`, değilse `remove_cv_t<U>` (`volatile` de düşer). Çürüyen isim değil tür. Test: `std::decay_t<const volatile int&>` `int` | eksik |
| 6 | 5.4 | "`static if` adıyla da anılır" | Standartta yok. P0128R1 Abstract: "I want to bring back parts of static if" — `if constexpr` reddedilen `static if` önerisinin (N3329) kısıtlanmış biçimi; ikisi aynı şey değil (N3329'da seçilmeyen dal ayrıştırılmıyordu) | düzeltilmeli |
| 7 | 5.4 | "seçilmeyen dal örneklenmez"; "`*t` ifadesi hiç derlenmez" | [stmt.if]/2: seçilmeyen dal yalnızca kapsayan şablonlu varlığın örneklenmesi sırasında, koşul değere bağlı değilse örneklenmez. Şablon dışında iki dal da denetlenir (yalnızca tanım gerekmez, not 1). Test: şablon dışında seçilmeyen dalda `int* p = 5;` sentaks hatası | eksik |
| 8 | 5.4 | Seçilmeyen dal "sözdizimsel olarak geçerli olmak zorundadır" | [temp.res.general]/1: bağımsız isimler tanımda aranır. Test: şablonda seçilmeyen daldaki bağımsız `tanimsiz_isim()` sentaks hatası, bağımlı `tanimsiz_isim(t)` geçerli. Yalnızca sözdizimi değil, bağımsız yapılar da denetlenir | eksik |
| 9 | 5.4 | Kutu: "**Neden değişti:** Derleme zamanı dallanma, şablon kodunun en yaygın ihtiyacıydı ve mevcut çözümlerin hiçbiri okunabilir değildi" | P0128R1 Abstract: "it allows making static decisions without having to resort to multiple overloads. Having a static if allows for simple and local code, without having to know the intricacies of overload resolution, partial ordering and SFINAE." "En yaygın ihtiyaç" önergede yok (BAKIM.md'deki kutu örneği de bu satırı kullanıyor) | düzeltilmeli |
| 10 | 5.5 | `std::declval` bildirimi; "Tanımı yoktur ve çağrılamaz" (kodda "// tanımı YOKTUR") | [declval]/2 "Mandates: This function is not odr-used" — ODR kullanımı sentaks hatası; standart tanımın varlığından söz etmez. Test: `int x = std::declval<int>();` sentaks hatası | gerçekleme |
| 11 | 5.5 | `decltype` ve `sizeof` değerlendirilmeyen bağlamlar | [expr.context]/1 | doğru |
| 12 | 5.5 | "derleyiciye 'farz et ki elimde `T&&` türünden bir ifade var' der" | [expr.type]/1: ifadenin türü referans değildir, `T` olarak düzeltilir; ifade xvalue (`T` sol taraf referansıysa lvalue). Cilt II 1.1.2: "Bir ifadenin türü asla referans olamaz." | düzeltilmeli |
| 13 | 5.5 | "Geri dönüş türünün `T&&` olması kasıtlıdır: `T` bir referans türü değilse bile ifade oluşturulabilir, ve referans çökmesi sayesinde `T` referanssa da doğru sonuç verir" | Dönüş türü `std::add_rvalue_reference_t<T>`, `T&&` değil (`void` için `void`). Değerle dönüş dizi ve işlev türlerinde olamaz ([dcl.fct]/15); [declval]/3: `T` eksik tür olabilir. Test: `std::declval<void>()`, `std::declval<int[3]>()`, soyut sınıf ve eksik tür geçerli; `T` döndüren işlev şablonu `int[3]` ile kullanılamıyor | eksik |
| 14 | 5.6 | Sınıf içinde `static_assert`; mesajsız biçim C++17'den beri | [dcl.pre]/10; N3928 | doğru |
| 15 | 5.6 | "Şablon kodunda kısıt ihlali edilince oluşan hata mesajları genellikle onlarca satırdır ve asıl sebebi göstermez; `static_assert` yazdığınız mesajı gösterir" | Tanının biçimi standartta yok ([intro.compliance]); [dcl.pre]/10: tanı mesajı yazıyı "should include" (öneri). Derleyici davranışı kural gibi | gerçekleme |
| 16 | 5.7 | `std::type_identity` C++20; tanımı | [meta.trans.other]; P0887R1 | doğru |
| 17 | 5.7 | "Bir şablon parametresi `type_identity_t<T>` içinden geçerse, o parametre çıkarıma katılmaz; çıkarım diğer parametrelerden yapılır" | [temp.deduct.type]/5.1: türü `type_identity_t<T>` (yani `typename type_identity<T>::type`) olan **işlev parametresi** çıkarılmayan bağlamdır; `T` öteki işlev parametrelerinden çıkarılır | düzeltilmeli |
| 18 | 5.7 | `func(1, 2.5)` → `T = int`; `type_identity` olmasaydı çelişki sentaks hatası; Cilt I 22.2 | Test; Cilt I 22.2 (`enbuyuk(3, 5.2)`) | doğru |
| 19 | 5.7 | "çıkarılmayan bağlam" *(non-deduced context)* | [temp.deduct.type]/5; sözlük | doğru |

Testler (Apple clang 21, `-std=c++23 -pedantic-errors`): bölümdeki kod örnekleri geçerli;
`std::decay_t<const volatile int&>` `int`, `int[3]` → `int*`, `void(int)` → `void(*)(int)`;
`decltype(std::declval<int>())` `int&&`, `std::declval<int&>()` `int&`, `std::declval<void>()`
`void`, `std::declval<int[3]>()` `int(&&)[3]`, soyut sınıf ve eksik tür için geçerli;
`int x = std::declval<int>();` sentaks hatası; `T` döndüren şablon `int[3]` ile aday
olmuyor; şablon dışında `if constexpr (false)` dalındaki `int* p = 5;` sentaks hatası,
seçilmeyen daldaki tanımsız `extern int` kullanımı geçerli; şablonda seçilmeyen daldaki
bağımsız tanımsız isim sentaks hatası, bağımlı çağrı geçerli; tag dispatching örneği
"tamsayi", "diger"; `func(1, 2.5)` `T = int`, `type_identity_t` olmadan sentaks hatası.
