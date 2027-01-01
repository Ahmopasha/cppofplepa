# Tam denetim — Cilt II Kısım 7

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-06-07)

`gecisler/cilt-2-ileri/kisim-06-07.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6fade0c7 | cümle | Kalıtımda, bir türün hangi işlemleri desteklemesi gerektiği taban sınıfın arayüzünde yazılıdır. |  | uygun |
| fe620756 | cümle | Şablonlarda böyle bir arayüzü doğrudan yazmanın yolu yoktu; şablonun bir türden ne beklediği çoğu zaman ancak gövdesinden anlaşılırdı. | C++17 (N4659) [temp] içinde requires cümlesi ve ilişkili kısıt yoktur; C++20'de [temp.constr.decl]/1-3 ile kısıtlar bildirimin parçası oldu. 'Doğrudan' ve 'çoğu zaman' kayıtları enable_if gibi dolaylı yolları dışarıda bırakıyor. | doğru |
| bcab04a8 | cümle | C++20'nin kavramları bu beklentiyi şablonun bildirimine taşır. | [temp.constr.decl]/1-2; [temp.pre]/9 | doğru |

## Kısım 7 — Concepts

`cilt-2-ileri/kisim-07-concepts/07-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 93e74859 | atıf | Cilt II, Kısım 7 | Kısım 7 başlığı var | uygun |
| 2dcb6ebc | başlık | Kısım 7 — Concepts | Kavram terimi 7.1 içinde tanıtılıyor | uygun |

## 7.1 Çözdüğü problem

`cilt-2-ileri/kisim-07-concepts/07-01-cozdugu-problem.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e49d9764 | cümle | Kısım 4.8'de SFINAE anlatılmış, `std::enable_if` ile yazılan koşulların okunması zor olduğu söylenmişti. | 4.8 açıldı: SFINAE ve std::enable_if anlatılıyor, sonunda 'okunmaları zordur' deniyor; atıf yerinde. | uygun |
| 20fab822 | cümle | Sorun ikiye ayrılır. |  | uygun |
| 78ee9623 | cümle | **Niyet gizlenir.** "Bu şablon yalnızca tamsayı türleriyle çalışır" demenin yolu şuydu: |  | uygun |
| 0783ce0c | kod | 2 satır, ilki: `template<typename T, typename = std::enable_if_t<std::is_integral_v<T>>>` | g++-16 ve clang++ ile C++23 kipinde derlendi (test/ok.cpp) | uygun |
| 9c46742f | cümle | Yazılan şey bir **kısıt** *(constraint)* değil, kısıt oluşturmak için kullanılan bir hile. | [temp.constr.decl]/2-3: ilişkili kısıtlar yalnızca requires cümlesi ve type-constraint ile oluşur; varsayılan şablon argümanındaki enable_if_t kısıt değildir, [temp.deduct.general]/8 ile adayı eler. | doğru |
| 81d5894c | cümle | Fazladan, adı bile olmayan bir şablon parametresi, onun varsayılan argümanı ve dolaylı bir tür ifadesi. | Kod örneğiyle uyuşuyor: adsız tür parametresi, varsayılan argüman ve enable_if_t tür ifadesi. | uygun |
| f550fbd9 | cümle | **Elenmenin nedeni adlandırılamaz.** `std::enable_if` ile yazılan koşul, şablon argümanları yerleştirilirken oluşan bir hatanın yan etkisiyle adayı eler (Kısım 4.8). | [temp.deduct.general]/5, /8; 4.8 aynı şeyi anlatıyor | doğru |
| 2759fbfd | cümle | Ortada adı konmuş bir kısıt değil, yalnızca geçersiz bir tür vardır. | [temp.deduct.general]/8; [meta.trans.other] (`enable_if`, koşul yanlışsa `type` üyesi yok) | doğru |
| fbb63e16 | cümle | C++20'nin **kavramları** *(concepts)*, kısıtı doğrudan yazılabilir ve derleyicinin adlandırabileceği bir şey hâline getirdi. | [temp.concept]/1; N4659 [temp] içinde concept-name ve requires-clause yok, N4861'de var | doğru |
| c24d9603 | kod | 2 satır, ilki: `template<std::integral T>` | İki derleyiciyle derlendi (test/ok.cpp) | uygun |
| 180c780c | cümle | Kısıt sağlanmadığında aday, bildirimde yazılmış bir kısıt yüzünden elenir. | [over.match.viable]/3; [temp.constr.constr.general]/2 | doğru |
| e9932a3e | cümle | Tanının içeriğini standart belirtmez; ama kısıt artık bildirimin parçası olduğundan gösterilebilir. | [intro.compliance.general]/2 (yalnızca en az bir tanı iletisi istenir, içeriği belirtilmez); [temp.constr.decl]/1-3 | doğru |
| 8c5a58d6 | atıf | Cilt II, Kısım 4.8 | 4.8 SFINAE ve `std::enable_if` anlatıyor | uygun |
| 5d749ec2 | başlık | 7.1 Çözdüğü problem | Giderildi: 7.1'de '**kısıt** *(constraint)*' olarak tanıtılıyor, terim_sozlugu.md'de constraint satırı 7.1'i gösteriyor. | uygun |

## 7.2 `requires` cümlesi

`cilt-2-ileri/kisim-07-concepts/07-02-requires-cumlesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cde4cbab | cümle | **`requires` cümlesi** *(requires-clause)*, bir şablona kısıt eklemenin en açık yoludur. | [temp.pre]/9; [temp.constr.decl]/1 | doğru |
| 3a4a075a | cümle | `requires` sözcüğünden sonra derleme zamanında değerlendirilen bir ifade gelir; `&&` ve `\|\|` ile birleştirilen her parça (ifade tek parçaysa kendisi), türü tam olarak `bool` olan bir sabit ifade olmalıdır, `bool`'a dönüşüm yapılmaz. | [temp.constr.atomic]/3 ("E shall be a constant expression of type bool"; yalnızca L-Value–R-Value dönüşümü yapılır); [temp.constr.normal]/1. `requires (sizeof(T))` iki derleyicide de hata | doğru |
| 5b53c46d | cümle | Bu ifade, **birincil ifadelerin** *(primary expressions)* tek başına ya da `&&` ve `\|\|` ile birleşimi olabilir. | [temp.pre]/1 dilbilgisi: constraint-logical-or-expression, && ya da veya operatörüyle bağlanan primary-expression'lardan oluşur; sondaki requires cümlesi de aynı dilbilgisini kullanır ([dcl.decl.general]/4). | doğru |
| 47f519ae | cümle | Örneğin adlar, kavram kullanımları, `true`/`false` gibi sabitler ve parantez içine alınmış ifadeler birincil ifadedir; `requires sizeof(T) > 1` sentaks hatasıdır, `requires (sizeof(T) > 1)` geçerlidir. | [expr.prim]: literal, id-expression (kavram kullanımı dahil) ve parantezli ifade birincil ifadedir; [temp.pre]/9 Not 7 parantez ister. Parantezsiz sizeof(T) > 1 iki derleyicide de reddedildi, parantezli biçim derlendi. | doğru |
| e393f863 | kod | 3 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 85578c3f | cümle | Şablon parametre listesinden sonra yazılabildiği gibi, fonksiyon bildiriminden sonra da yazılabilir: | [temp.constr.decl]/3.3.2, /3.3.4; [dcl.decl.general]/4 | doğru |
| 2a9cedab | kod | 2 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 127f461c | cümle | İkinci biçim, sınıf şablonunun şablon olmayan üye fonksiyonlarında gereklidir: kendi şablon parametre listeleri olmadığından sınıfın şablon parametrelerine kısıt ancak böyle konur. | [dcl.decl.general]/4; [temp.constr.decl]/1. Şablon başlığı olmayan üyede sınıfın parametresine kısıt koymanın tek yolu sondaki cümledir | doğru |
| e912b62b | cümle | Sınıf şablonunun şablon olmayan üyesi yine de **şablonlu** *(templated)* bir fonksiyondur (kendisi şablon olan ya da şablonlu bir varlığın üyesi olan veya onun içinde tanımlanan fonksiyon; şablonun içinde tanımlanan sınıflar da şablonludur); şablonlu olmayan bir fonksiyonda sondaki `requires` cümlesi sentaks hatasıdır. | [temp.pre]/8 (templated function; üye ve içinde tanımlanan varlıklar) ve [dcl.decl.general]/4 (sondaki requires yalnızca şablonlu fonksiyonda). Üye, iç sınıf üyesi ve friend tanımı derlendi; şablonsuz fonksiyon ve üye iki derleyicide de hata verdi. | doğru |
| e97d08fc | cümle | Kısıtlar mantık operatörleriyle birleştirilir: | [temp.constr.op]/1-3; [temp.constr.normal]/1.2-1.3 | doğru |
| bce8207f | kod | 3 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 2fada146 | başlık | 7.2 `requires` cümlesi | Giderildi: 7.2'de '**şablonlu** *(templated)*' ve '**birincil ifadelerin** *(primary expressions)*' İngilizceleriyle tanıtılıyor; ikisi de sözlükte 7.2 yeriyle var. | uygun |

## 7.3 Kavram tanımlamak

`cilt-2-ileri/kisim-07-concepts/07-03-kavram-tanimlamak.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2c40fd61 | cümle | Aynı kısıtı defalarca yazmak yerine isimlendirilir. |  | uygun |
| a16b6e94 | cümle | **Kavram**, isimlendirilmiş bir kısıttır. | [temp.concept]/1-2 | doğru |
| 09db877a | kod | 4 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| f2da211b | cümle | `concept` bir `constexpr bool` değişken şablonu gibi davranır; doğrudan da sorgulanabilir: | [temp.names]/9 (concept-id `bool` türünde PR-Value, sabit ifadede kullanılabilir); benzetmenin sınırı (özelleştirilemez) iki satır sonra söyleniyor | doğru |
| 28a92f4e | kod | 2 satır, ilki: `static_assert(Sayisal<int>);` | İki `static_assert` de iki derleyicide geçti | uygun |
| 84d924b8 | cümle | Kavramlar özelleştirilemez ve özyinelemeli olamaz. | [temp.concept]/5 Note 1; [basic.scope.pdecl]/13 ve Note 3 (kavram adı kendi kısıt ifadesinde kullanılamaz). İkisi de derleyicilerde hata | doğru |
| fd8d8154 | başlık | 7.3 Kavram tanımlamak |  | uygun |

## 7.4 `requires` ifadesi

`cilt-2-ileri/kisim-07-concepts/07-04-requires-ifadesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 348df5d9 | cümle | **`requires` ifadesi** *(requires-expression)*, kısıtın kendisini yazmanın aracıdır. | [expr.prim.req.general]/1 | doğru |
| fb9f2ba6 | cümle | `requires` cümlesiyle karıştırılmamalıdır: cümle kısıt **uygular**, ifade kısıt **oluşturur.** | [temp.pre]/9; [expr.prim.req.general]/1, /3 | doğru |
| 0ec9260b | kod | 4 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 980f1d49 | cümle | Parantez içindeki değişkenler gerçek değildir; yalnızca gövdedeki ifadeleri yazabilmek için vardır. | [expr.prim.req.general]/4 ("no linkage, storage, or lifetime; only used as notation") | doğru |
| cad9e74c | cümle | Gövdedeki ifadeler **çalıştırılmaz**; yalnızca gövdede yazılan koşulların sağlanıp sağlanmadığına bakılır. | [expr.prim.req.general]/2: gövdedeki ifadeler değerlendirilmeyen operandlardır; /5: sonucu gerekliliklerin sağlanması belirler. | doğru |
| 7f3dd6a7 | cümle | Koşullardan biri sağlanmıyorsa, örneğin bir ifade geçersizse, `requires` ifadesinin değeri `false` olur. | [expr.prim.req.general]/5: geçersiz tür ya da ifade veya anlamsal kısıtın ihlali requires ifadesini false yapar; istisnaları hemen sonraki iki cümlede veriliyor. | doğru |
| 16569248 | cümle | Geçersiz bir ifade ya da tür, ancak geçersizlik şablon argümanları yerine konurken doğrudan bağlamda (Kısım 4.8) ortaya çıkıyorsa `false` verir; şablon dışında yazılmışsa sentaks hatasıdır. | [expr.prim.req.general]/5 ve Not 1, doğrudan bağlam için [temp.deduct.general]/8. İki derleyicide sınandı: sınıf şablonu örneklemesinin içindeki hata ve şablon dışındaki geçersiz tür hata verdi, doğrudan bağlamdaki false verdi. | doğru |
| bb2e14b6 | cümle | Hiçbir argümanla geçerli olamayacak biçimde yazılmışsa da program hatalıdır, ama derleyici bunu bildirmek zorunda değildir. | [expr.prim.req.general]/5: yerine koyma her zaman başarısız olacaksa program ill-formed, no diagnostic required. | doğru |
| e33f85a5 | cümle | Dört tür **gereklilik** *(requirement)* yazılabilir. | [expr.prim.req.general]/1 dilbilgisi: simple, type, compound ve nested requirement; başka tür yok. Terim İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| 048ee133 | cümle | **Basit gereklilik** *(simple requirement)*. | [expr.prim.req.simple] adıyla uyuşuyor; sözlükte 7.4 yeriyle var. | uygun |
| 9768b331 | cümle | İfade geçerli olmalıdır. | [expr.prim.req.simple]/1: basit gereklilik ifadenin geçerliliğini ister. | doğru |
| 4475e835 | kod | 1 satır, ilki: `requires(T a) { a.func(); };` | Kavram bağlamında derlendi | uygun |
| 84be7995 | cümle | **Tür gerekliliği** *(type requirement)*. | [expr.prim.req.type] adıyla uyuşuyor; sözlükte 7.4 yeriyle var. | uygun |
| ce88b267 | cümle | Belirtilen tür var olmalıdır. | [expr.prim.req.type]/1: türün geçerliliği istenir; /2'deki tamamlanmamış tür serbestliğiyle de çelişmiyor. | doğru |
| 25d7fa6e | kod | 1 satır, ilki: `requires { typename T::value_type; };` | Kavram bağlamında derlendi | uygun |
| 4b7ae178 | cümle | **Bileşik gereklilik** *(compound requirement)*. | [expr.prim.req.compound] adıyla uyuşuyor; sözlükte 7.4 yeriyle var. | uygun |
| 0cb888e7 | cümle | İfade geçerli olmalıdır; `->` yazılmışsa ifadenin `decltype((ifade))` türü (Kısım 1.1.4; ifade PR-Value değilse bu bir referans türüdür) `->` sağındaki kavramı, bu tür ilk argüman olarak eklenmiş hâliyle sağlamalı, `noexcept` yazılmışsa ifade hata gönderebilecek bir ifade olmamalıdır. | [expr.prim.req.compound]/1 (1.1-1.3.2): geçerlilik, noexcept'te potentially-throwing olmama, type-constraint'in decltype((E)) için sağlanması. Referans kuralı 1.1.4'teki tabloyla uyuşuyor; same_as<T&>, same_as<T>, same_as<T&&> ile iki derleyicide sınandı. | doğru |
| bd850eef | kod | 4 satır, ilki: `requires(T a) {` | Kavram bağlamında derlendi; uygun bir türde sağlandığı denendi | uygun |
| ac0b56ee | cümle | Süslü parantez zorunludur ve `->` sağındaki, bir türü değil bir **kavramı** belirtir. | [expr.prim.req.compound] sözdizimi (`{ expression }`, `-> type-constraint`); parantezsiz ve türlü yazım iki derleyicide de hata | doğru |
| 9ca6c1f5 | cümle | **İç içe gereklilik** *(nested requirement)*. | [expr.prim.req.nested] adıyla uyuşuyor; sözlükte 7.4 yeriyle var. | uygun |
| 5bd04b18 | cümle | Başka bir kısıtın sağlanmasını ister. | [expr.prim.req.nested]/1: constraint-expression sağlanmalıdır. | doğru |
| 715f8b95 | kod | 4 satır, ilki: `requires(T a) {` | Kavram bağlamında derlendi; `double` için sağlanmadığı denendi | uygun |
| 0f7e6192 | cümle | İçerideki `requires` olmadan yazarsanız, gereklilik, `std::integral<T>` için yalnızca "bu ifade geçerli mi" diye sorar ve **her zaman sağlanır**; değeri denetlenmez. | [expr.prim.req.simple]/1-2; [temp.names]/9. `std::integral<T>;` gerekliliği `double` ve `std::string` için de sağlanıyor (test/ok.cpp) | doğru |
| 81b62edc | atıf | Cilt II, Kısım 4.8 | 4.8 açıldı: doğrudan bağlam *(immediate context)* orada tanıtılıyor, içinde ve dışında kalan yerler sayılıyor. | uygun |
| 9c89c5cb | atıf | Cilt II, Kısım 1.1.4 | 1.1.4 `decltype` ve değer kategorisi tablosunu veriyor | uygun |
| 233ba7d0 | başlık | 7.4 `requires` ifadesi | Giderildi: gereklilik ve dört türü 7.4'te İngilizceleriyle tanıtılıyor; beşi de sözlükte 7.4 yeriyle var. | uygun |

## 7.5 Kısaltılmış yazımlar

`cilt-2-ileri/kisim-07-concepts/07-05-kisaltilmis-yazimlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4790c7ae | cümle | Aynı kısıt üç ayrı biçimde yazılabilir; üçü de aynı argümanları kabul eder. | [temp.constr.decl]/3 ve Example 1; [dcl.fct]/22 | doğru |
| 779bc60e | kod | 9 satır, ilki: `// 1 — requires cümlesi` | İki derleyiciyle derlendi; `f3<int>(1)` da geçerli | uygun |
| 6efd5425 | cümle | Kısım 1.2.1'de değinilen `auto` parametreli fonksiyon bildirimlerine **kısaltılmış şablon sözdizimi** *(abbreviated function template)* denir. | [dcl.fct]/22: genel parametre türü yer tutucusu (auto) içeren fonksiyon bildirimi abbreviated function template'tir. 1.2.1'de 'void func(auto&& x)' kısaltılmış yazım olarak geçiyor. | doğru |
| 53dcfb49 | cümle | Kısıtsız `void f4(auto t);` de bu adla anılır, ama türe hiçbir kısıt koymaz; üçüncü biçim bunun kısıtlı hâlidir. | [dcl.fct]/22: auto biçiminde uydurulan parametre kısıtsızdır, type-constraint auto biçiminde o kısıtı taşır; ikisi de aynı adla anılır. f4(auto) derlendi. | doğru |
| b52ee451 | cümle | En kısa ve en okunaklı olanıdır; birden fazla parametreye **aynı** türü dayatmanız gerekmiyorsa tercih edin. | Öneri | uygun |
| 4b384fd2 | cümle | Dikkat edilecek nokta: `void f(std::integral auto a, std::integral auto b)` yazımında `a` ile `b` **farklı türlerden** olabilir. | [dcl.fct]/22 (her yer tutucu için ayrı şablon parametresi); `f(1, 2L)` derlendi | doğru |
| 2ba5a8df | cümle | Aynı tür gerekiyorsa ikinci biçimi kullanın. | [temp.deduct.type]/2 (tek `T` için çelişen çıkarım başarısız); `f(1, 2L)` ikinci biçimde iki derleyicide de hata | doğru |
| 9c6bd067 | atıf | Cilt II, Kısım 1.2.1 | 1.2.1'deki `func(auto&& x)` örneğini gösteriyor | uygun |
| b89a902d | başlık | 7.5 Kısaltılmış yazımlar | Giderildi: 7.5'te '**kısaltılmış şablon sözdizimi** *(abbreviated function template)*' metinde tanıtılıyor, sözlükte 7.5 yeriyle var. | uygun |

## 7.6 Standart kavramlar

`cilt-2-ileri/kisim-07-concepts/07-06-standart-kavramlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e8d30242 | cümle | `<concepts>` başlığı, sık ihtiyaç duyulan kısıtları hazır sunar. | [concepts.general]/1; [concepts.syn] | doğru |
| 23852bc2 | tablo | Grup: Tür ilişkileri; Örnekler: `std::same_as`, `std::derived_from`, `std::convertible_to`, `std::common_with` | [concept.same], [concept.derived], [concept.convertible], [concept.common] | doğru |
| 547e001d | tablo | Grup: Aritmetik; Örnekler: `std::integral`, `std::signed_integral`, `std::floating_point` | [concepts.arithmetic] | doğru |
| 3a4b0ace | tablo | Grup: Karşılaştırma; Örnekler: `std::equality_comparable`, `std::totally_ordered` | [concept.equalitycomparable], [concept.totallyordered] | doğru |
| 32878b82 | tablo | Grup: Nesne; Örnekler: `std::movable`, `std::copyable`, `std::semiregular`, `std::regular` | [concepts.object] | doğru |
| 1a558bec | tablo | Grup: Çağrılabilir; Örnekler: `std::invocable`, `std::regular_invocable`, `std::predicate` | [concept.invocable], [concept.regularinvocable], [concept.predicate] | doğru |
| 20b5c922 | cümle | `<iterator>` başlığı iteratör kavramlarını sunar: `std::input_iterator`, `std::output_iterator` (yazılacak değerin türünü de argüman olarak alır), `std::forward_iterator`, `std::bidirectional_iterator`, `std::random_access_iterator`, `std::contiguous_iterator`. | [iterator.synopsis]; [iterator.concept.output] (`output_iterator<I, T>`) | doğru |
| 56e78016 | cümle | Bunlar Cilt I Kısım 23.2'deki iteratör kategorilerine karşılık gelir ama onlarla birebir aynı değildir: örneğin `std::input_iterator` eşitlik karşılaştırması istemez. | [iterator.concept.input] Note 1; `==` operatörü olmayan bir tür `std::input_iterator`'ı sağlıyor (test/ok.cpp) | doğru |
| 720e2646 | cümle | Etiket türüne göre *overload* seçmek (Kısım 5.2) yerine doğrudan kısıt olarak kullanılırlar; `std::output_iterator` dışındakiler etiketi de denetler (örneğin `std::input_iterator`, bildirilen etiketin en az `std::input_iterator_tag` olmasını ister; etiket önce `iterator_concept`, o yoksa `iterator_category` üyesinden alınır (`std::iterator_traits` özelleştirilmişse onunkinden, değilse iteratörünkinden); etiket bildirilmemişse ve `std::iterator_traits` (Kısım 4.11) özelleştirilmemişse `std::random_access_iterator_tag` varsayılır). | [iterator.concepts.general]/1.1-1.4; [iterator.concept.input], [iterator.concept.forward], [iterator.concept.bidir], [iterator.concept.random.access], [iterator.concept.contiguous]; [iterator.concept.output] ITER_CONCEPT istemez | doğru |
| f18cbbfc | cümle | `std::regular`, bir türün "sıradan bir değer gibi" davrandığını söyler: varsayılan kurucu işlevi, kopyalaması ve `==` operatörü vardır. | [concepts.object]/1 (regular = semiregular ve equality_comparable), /3 Note 2 | doğru |
| 338e444b | cümle | Kendi türlerinizi tasarlarken hedeflenecek sözleşme çoğu zaman budur. | Öneri | uygun |
| 154b3472 | atıf | Cilt I, Kısım 23.2 | 23.2 kategori tablosunu veriyor | uygun |
| 885f1708 | atıf | Cilt II, Kısım 5.2 | 5.2 tag dispatching anlatıyor | uygun |
| 232353ff | atıf | Cilt II, Kısım 4.11 | 4.11 `std::iterator_traits` anlatıyor | uygun |
| 9a903e41 | başlık | 7.6 Standart kavramlar; tablo: Grup / Örnekler |  | uygun |

## 7.7 Kısıt sıralaması

`cilt-2-ileri/kisim-07-concepts/07-07-kisit-siralamasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d3fdf4db | cümle | İki *overload* öteki bütün ölçütlerde eşitse ve şablon parametre listeleri ile fonksiyon parametre türleri eşdeğerse, **daha kısıtlı olan** seçilir. | [temp.func.order]/6.1-6.4; [over.match.best.general]/2.5-2.6 (üye fonksiyonlar için CWG2789, DR Kasım 2023) | doğru |
| 33c0a874 | cümle | Kısıtlar arasındaki bu sıraya **kısıt sıralaması** *(partial ordering by constraints)* denir. | [temp.constr.order]/2: kapsama bağıntısı kısıtlar üzerinde kısmi sıralama tanımlar; bölüm adı Partial ordering by constraints. | doğru |
| 8b0e5110 | cümle | Bir kısıtın ötekini içermesine **kapsama** *(subsumption)* denir. | [temp.constr.order]/1 | doğru |
| 8ca70d75 | kod | 3 satır, ilki: `template<std::integral T>          void func(T);     // 1` | İki derleyicide de 2 numaralı şablon seçildi | uygun |
| 1f63cdec | cümle | Derleyici, kısıtları **atomik kısıtlara** *(atomic constraints)* ayırıp birinin diğerini kapsayıp kapsamadığına bakar. | [temp.constr.normal]/1 kısıtları atomik kısıtlara indirger; [temp.constr.order]/1 kapsamayı bunlar üzerinden tanımlar. | doğru |
| 27159e78 | cümle | `std::signed_integral`, tanımı gereği `std::integral`'i içerdiği için daha kısıtlıdır. | [concepts.arithmetic] (`integral<T> && is_signed_v<T>`); [temp.constr.order]/1, /4 | doğru |
| 072baca0 | cümle | Bu, C++20 öncesinde `std::enable_if` ile yapılan "en özel olanı seç" düzenlerinin yerini alır ve onlardan farklı olarak derleyici tarafından anlaşılır. | [temp.func.order]/6.4; [temp.constr.order]/2, /4 | doğru |
| 61466fc9 | cümle | **Sıralama, kısıtların aynı kaynaktan gelmesine dayanır.** İki atomik kısıt ancak kaynak kodda aynı yerde yazılmış aynı ifadeden doğuyor ve eşdeğer şablon argümanlarına eşleniyorsa özdeş sayılır; bu yüzden ortak kısıt bir kavram olarak adlandırılır. | [temp.constr.atomic]/2: aynı ifadenin aynı yazılışı ve parametre eşlemesinin hedeflerinin aynı olması. İki derleyicide sınandı: is_integral_v'yi yineleyen çift çift anlamlı, kavramla yazılan çiftte daha kısıtlı olan seçildi. | doğru |
| df1f7105 | cümle | `std::is_integral_v<T>` yazan bir kısıt ile `std::integral<T>` yazan bir kısıt arasında sıralama kurulamaz. | [temp.constr.atomic]/2; karşılıklı denemede çağrı iki derleyicide de çift anlamlı | doğru |
| 9a5f704d | cümle | `requires std::is_integral_v<T>` yazan bir şablon ile `requires std::is_integral_v<T> && std::is_signed_v<T>` yazan bir şablon arasında bile ikincisi daha kısıtlı sayılmaz; `int` argümanlı bir çağrı çift anlamlıdır. | [temp.constr.atomic]/2; `f(5)` iki derleyicide de çift anlamlı (test/e6.cpp) | doğru |
| 9c59e88f | başlık | 7.7 Kısıt sıralaması | Giderildi: 7.7'de kısıt sıralaması *(partial ordering by constraints)* ve atomik kısıt *(atomic constraints)* İngilizceleriyle tanıtılıyor; ikisi de sözlükte 7.7 yeriyle var. | uygun |

## 7.8 SFINAE'nin yerini alması

`cilt-2-ileri/kisim-07-concepts/07-08-sfinae-nin-yerini-almasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 29a8bc92 | cümle | Kavramlar, Kısım 4.8'deki `std::enable_if` kullanımlarının neredeyse tamamını gereksiz kılar. | Değerlendirme | uygun |
| b0a78d63 | tablo | İhtiyaç: Türü kısıtlamak; C++20 öncesi: `std::enable_if_t` ile ek parametre; C++20: `requires` cümlesi | [temp.pre]/9; [temp.constr.decl]/1 | doğru |
| b5715382 | tablo | İhtiyaç: *Overload* seçmek; C++20 öncesi: *Tag dispatching*; C++20: Kısıt sıralaması | 5.2 tag dispatching'i overload seçme yolu olarak anlatıyor; C++20'de [over.match.best] ve [temp.func.order] daha kısıtlı adayı seçer. 7.6 ve 7.7 ile uyumlu. | doğru |
| c39f8e1d | tablo | İhtiyaç: Derleme zamanı dallanma; C++20 öncesi: `std::enable_if` ile ikiz fonksiyon (C++17 öncesi); C++20: `if constexpr` (C++17'den beri; Kısım 5.4) | if constexpr N4659 [stmt.if]'te var, N4140'ta yok; 5.4 C++17 öncesi yollar arasında enable_if'i sayıyor. 'C++17'den beri' kaydı sütun başlığının yanıltmasını önlüyor. | doğru |
| 37e48786 | tablo | İhtiyaç: Kısıt ihlalini bildirmek; C++20 öncesi: `static_assert`; C++20: Kavramın kendisi | [temp.constr.constr.general]/2; [dcl.pre]/10 (`static_assert`) | doğru |
| 70188fb0 | cümle | SFINAE hâlâ dilde vardır ve mevcut kodda karşınıza çıkacaktır; ama yeni kod yazarken kavram kullanmak için bir sebep aramaya gerek yoktur. | Öneri; SFINAE [temp.deduct.general]/8 ile sürüyor | uygun |
| bccc8892 | not | Standart Notu — C++20 | Kavramlar ve kısıtlar N4861'de var ([temp.constr], [temp.concept]), N4659'da yok; kutuda önerge numarası ve "Neden değişti" satırı yok | doğru |
| 17e4e532 | cümle | **C++20 öncesi:** Şablon kısıtları, SFINAE'nin yan etkisiyle dolaylı yoldan kurulurdu. | N4659 [temp.deduct]/8; N4659 [temp] içinde kısıt sözdizimi yok | doğru |
| acda2e15 | cümle | Kısıt bir dil öğesi değildi. | N4659 [temp] içinde requires-clause, constraint-expression, concept-name geçmiyor | doğru |
| 86f97073 | cümle | **C++20 ile:** Kısıtlar dilin birinci sınıf öğesi oldu: isimlendirilebilir, birleştirilebilir ve kısıt sıralamasıyla karşılaştırılabilir. | [temp.concept]/1; [temp.constr.op]/1; [temp.constr.order]/2 | doğru |
| aa01afa7 | atıf | Cilt II, Kısım 5.4 | 5.4 `if constexpr` anlatıyor | uygun |
| 494fa967 | atıf | Cilt II, Kısım 4.8 | 4.8 `std::enable_if` anlatıyor | uygun |
| a01c0f5b | başlık | 7.8 SFINAE'nin yerini alması; tablo: İhtiyaç / C++20 öncesi / C++20 |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 0ff0d65d: geçersiz ifade yalnızca şablonda `false` olur (CWG 2672)

```cpp
template <typename T>
constexpr bool toplanir = requires(T a) { a + a; };

struct S { };

static_assert(toplanir<int> && !toplanir<S>);

constexpr bool b = requires(S a) { a + a; };      // sentaks hatası
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 27159e78 | `std::signed_integral`, tanımı gereği `std::integral`'i içerdiği için daha kısıtlıdır. |  doğru |
| 127f461c | İkinci biçim, sınıf şablonunun şablon olmayan üye fonksiyonlarında gereklidir: kendi şablon parametre listeleri olmadığından sınıfın şablon parametrelerine kısıt ancak böyle konur. |  doğru |
| 17e4e532 | **C++20 öncesi:** Şablon kısıtları, SFINAE'nin yan etkisiyle dolaylı yoldan kurulurdu. |  doğru |
| fb9f2ba6 | `requires` cümlesiyle karıştırılmamalıdır: cümle kısıt **uygular**, ifade kısıt **oluşturur.** |  doğru |
| 1a558bec | Grup: Çağrılabilir; Örnekler: `std::invocable`, `std::regular_invocable`, `std::predicate` |  doğru |
| 0f7e6192 | İçerideki `requires` olmadan yazarsanız, gereklilik, `std::integral<T>` için yalnızca "bu ifade geçerli mi" diye sorar ve **her zaman sağlanır**; değeri denetlenmez. |  doğru |
| f18cbbfc | `std::regular`, bir türün "sıradan bir değer gibi" davrandığını söyler: varsayılan kurucu işlevi, kopyalaması ve `==` operatörü vardır. |  doğru |
| 348df5d9 | **`requires` ifadesi** *(requires-expression)*, kısıtın kendisini yazmanın aracıdır. |  doğru |
| 9a5f704d | `requires std::is_integral_v<T>` yazan bir şablon ile `requires std::is_integral_v<T> && std::is_signed_v<T>` yazan bir şablon arasında bile ikincisi daha kısıtlı sayılmaz; `int` argümanlı bir çağrı çift anlamlıdır. |  doğru |
| 00d7bc7b | Kısıtsız `void f4(auto t);` ise türe hiçbir kısıt koymaz; üçüncü biçim, Kısım 1.2.1'de değinilen `auto` parametreli fonksiyonların kısıtlı hâlidir. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-07.md`'deki 18 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 2 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, b9d5ed6d (satır 16; yeni denetim haklı): Eski tablo 7.8 tablosuna
  "doğru; biçim" demiş; yeni liste `if constexpr`'in "C++20" sütununda verilmesini "düzeltilmeli"
  sayıyor. `if constexpr` C++17 ile geldi; kitabın 5.4'teki Standart Notu da C++17 diyor.
- **Eski kararı etkiliyor**, f5368e0f (satır 2; kuralda ayrılık yok, seçim): Yeni liste 7.2'deki
  birincil ifade sayımında `requires` ifadesinin bulunmamasını "eksik" sayıyor. Panelde bu
  bilerek dışarıda bırakılmıştı: "`requires requires` kapsam dışı olduğu için gereklilik
  ifadeleri sayıma eklenmemeli". Teknik içerikte iki denetim uyuşuyor; ayrılık yalnızca kapsamda.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
