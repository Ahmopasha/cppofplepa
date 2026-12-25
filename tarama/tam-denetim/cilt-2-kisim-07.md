# Tam denetim — Cilt II Kısım 7

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-06-07)

`gecisler/cilt-2-ileri/kisim-06-07.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6fade0c7 | cümle | Kalıtımda, bir türün hangi işlemleri desteklemesi gerektiği taban sınıfın arayüzünde yazılıdır. |  | uygun |
| 3351b45c | cümle | Şablonlarda böyle yazılı bir arayüz yoktu; şablonun bir türden ne beklediği ancak gövdesinden anlaşılırdı. | Hafif: "ancak gövdesinden anlaşılırdı" fazla geniş. C++20 öncesinde de beklenti bildirimde yazılabiliyordu (hemen ardından gelen 7.1'deki `std::enable_if_t` varsayılan argümanı tam olarak bunu yapar; [temp.deduct.general]/5, /8). Yok olan, bunu doğrudan yazan bir dil aracıydı. | eksik |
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
| 4ee58702 | cümle | Kısım 4.8'de SFINAE anlatılmış, `std::enable_if` ile yazılan kısıtların okunması zor olduğu söylenmişti. | 4.8'de `std::enable_if` yazımı için "okunması zordur" deniyor | uygun |
| 20fab822 | cümle | Sorun ikiye ayrılır. |  | uygun |
| 78ee9623 | cümle | **Niyet gizlenir.** "Bu şablon yalnızca tamsayı türleriyle çalışır" demenin yolu şuydu: |  | uygun |
| 0783ce0c | kod | 2 satır, ilki: `template<typename T, typename = std::enable_if_t<std::is_integral_v<T>>>` | g++-16 ve clang++ ile C++23 kipinde derlendi (test/ok.cpp) | uygun |
| e13175dd | cümle | Yazılan şey bir kısıt değil, kısıt oluşturmak için kullanılan bir hile. | [temp.constr.constr.general]/1: böyle bir şablonun ilişkili kısıtı yoktur | uygun |
| dd8e91b8 | cümle | Fazladan bir şablon parametresi, kullanılmayan bir varsayılan argüman ve dolaylı bir tür ifadesi. | Hafif: kullanılmayan, adsız şablon parametresidir; varsayılan argüman ise kullanılır, aday tam da onun yerine koyma sırasında geçersiz olmasıyla elenir ([temp.deduct.general]/5). "Kullanılmayan bir varsayılan argüman" bir sonraki paragraftaki mekanizmayla çelişir. | eksik |
| f550fbd9 | cümle | **Elenmenin nedeni adlandırılamaz.** `std::enable_if` ile yazılan koşul, şablon argümanları yerleştirilirken oluşan bir hatanın yan etkisiyle adayı eler (Kısım 4.8). | [temp.deduct.general]/5, /8; 4.8 aynı şeyi anlatıyor | doğru |
| 2759fbfd | cümle | Ortada adı konmuş bir kısıt değil, yalnızca geçersiz bir tür vardır. | [temp.deduct.general]/8; [meta.trans.other] (`enable_if`, koşul yanlışsa `type` üyesi yok) | doğru |
| fbb63e16 | cümle | C++20'nin **kavramları** *(concepts)*, kısıtı doğrudan yazılabilir ve derleyicinin adlandırabileceği bir şey hâline getirdi. | [temp.concept]/1; N4659 [temp] içinde concept-name ve requires-clause yok, N4861'de var | doğru |
| c24d9603 | kod | 2 satır, ilki: `template<std::integral T>` | İki derleyiciyle derlendi (test/ok.cpp) | uygun |
| 180c780c | cümle | Kısıt sağlanmadığında aday, bildirimde yazılmış bir kısıt yüzünden elenir. | [over.match.viable]/3; [temp.constr.constr.general]/2 | doğru |
| e9932a3e | cümle | Tanının içeriğini standart belirtmez; ama kısıt artık bildirimin parçası olduğundan gösterilebilir. | [intro.compliance.general]/2 (yalnızca en az bir tanı iletisi istenir, içeriği belirtilmez); [temp.constr.decl]/1-3 | doğru |
| 8c5a58d6 | atıf | Cilt II, Kısım 4.8 | 4.8 SFINAE ve `std::enable_if` anlatıyor | uygun |
| 5d749ec2 | başlık | 7.1 Çözdüğü problem | Hafif: Kısmın temel terimi olan "kısıt" ilk kez burada geçiyor ama İngilizcesiyle (constraint) tanıtılmıyor; sözlükte de satırı yok. "Kavram" düzgün tanıtılmış. | biçim |

## 7.2 `requires` cümlesi

`cilt-2-ileri/kisim-07-concepts/07-02-requires-cumlesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cde4cbab | cümle | **`requires` cümlesi** *(requires-clause)*, bir şablona kısıt eklemenin en açık yoludur. | [temp.pre]/9; [temp.constr.decl]/1 | doğru |
| 3a4a075a | cümle | `requires` sözcüğünden sonra derleme zamanında değerlendirilen bir ifade gelir; `&&` ve `\|\|` ile birleştirilen her parça (ifade tek parçaysa kendisi), türü tam olarak `bool` olan bir sabit ifade olmalıdır, `bool`'a dönüşüm yapılmaz. | [temp.constr.atomic]/3 ("E shall be a constant expression of type bool"; yalnızca L-Value–R-Value dönüşümü yapılır); [temp.constr.normal]/1. `requires (sizeof(T))` iki derleyicide de hata | doğru |
| f5368e0f | cümle | Bu ifade, birincil ifadelerin (adlar, kavram kullanımları, `true`/`false` gibi sabitler, parantez içine alınmış ifadeler) tek başına ya da `&&` ve `\|\|` ile birleşimi olabilir; `requires sizeof(T) > 1` sentaks hatasıdır, `requires (sizeof(T) > 1)` geçerlidir. | Hafif: parantez içindeki birincil ifade listesi tam gibi okunuyor, ama `requires` ifadesi (7.4), lambda ve katlama ifadesi de birincil ifadedir ([expr.prim], [expr.prim.req.general]/3'ün ikinci örneği). Okur, `requires requires(T x) { ... }` yazımının parantezsiz geçersiz olduğunu sanabilir. Cümlenin geri kalanı ve iki örnek doğru ([temp.pre]/1, /9). | eksik |
| e393f863 | kod | 3 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 85578c3f | cümle | Şablon parametre listesinden sonra yazılabildiği gibi, fonksiyon bildiriminden sonra da yazılabilir: | [temp.constr.decl]/3.3.2, /3.3.4; [dcl.decl.general]/4 | doğru |
| 2a9cedab | kod | 2 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 127f461c | cümle | İkinci biçim, sınıf şablonunun şablon olmayan üye fonksiyonlarında gereklidir: kendi şablon parametre listeleri olmadığından sınıfın şablon parametrelerine kısıt ancak böyle konur. | [dcl.decl.general]/4; [temp.constr.decl]/1. Şablon başlığı olmayan üyede sınıfın parametresine kısıt koymanın tek yolu sondaki cümledir | doğru |
| 4cf2dd89 | cümle | Sınıf şablonunun şablon olmayan üyesi yine de şablonlu bir fonksiyondur (kendisi şablon olan ya da şablonlu bir varlığın üyesi olan veya onun içinde tanımlanan fonksiyon; şablonun içinde tanımlanan sınıflar da şablonludur); şablonlu olmayan bir fonksiyonda sondaki `requires` cümlesi sentaks hatasıdır. | [temp.pre]/8; [dcl.decl.general]/4 ve örneği; fonksiyon tanımı için CWG2831 (DR, Mart 2024, [dcl.fct.def.general]/1). `void f(int) requires std::integral<int>;` iki derleyicide de hata | doğru |
| e97d08fc | cümle | Kısıtlar mantık operatörleriyle birleştirilir: | [temp.constr.op]/1-3; [temp.constr.normal]/1.2-1.3 | doğru |
| bce8207f | kod | 3 satır, ilki: `template<typename T>` | İki derleyiciyle derlendi | uygun |
| 2fada146 | başlık | 7.2 `requires` cümlesi | "Şablonlu" (templated) sözlükte ilk geçtiği yer 7.2 diye kayıtlı, metinde ise İngilizcesi verilmeden kullanılıyor; tanımı da cümle ortasındaki parantezde kalmış. "Birincil ifade" (primary expression) ne İngilizcesiyle tanıtılmış ne sözlükte var. | biçim |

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
| 0ff0d65d | cümle | Gövdedeki ifadeler **çalıştırılmaz**, yalnızca geçerli olup olmadıklarına bakılır. | Hafif: çalıştırılmama doğru ([expr.prim.req.simple]/1, [expr.prim.req.compound]/1; CWG2911). Ama (1) "yalnızca geçerli olup olmadıklarına bakılır" aynı bölümdeki iç içe gereklilikle çelişir, orada kısıtın değeri de denetlenir ([expr.prim.req.nested]/1); (2) geçersizliğin sonucu hiç söylenmiyor: `requires` ifadesi `false` olur, ama yalnızca şablonlu bir varlığın içinde ve geçersizlik doğrudan bağlamdaysa ([expr.prim.req.general]/5 ve Note 1; CWG2672, DR Kasım 2023). Şablon dışında geçersiz ifade sentaks hatasıdır (iki derleyicide denendi). | eksik |
| c0e87e94 | cümle | Dört tür gereklilik yazılabilir. | [expr.prim.req.general]/1 (requirement: simple, type, compound, nested) | doğru |
| f9d570eb | cümle | **Basit gereklilik.** İfade geçerli olmalıdır. | [expr.prim.req.simple]/1 | doğru |
| 4475e835 | kod | 1 satır, ilki: `requires(T a) { a.func(); };` | Kavram bağlamında derlendi | uygun |
| 57b5dcef | cümle | **Tür gerekliliği.** Belirtilen tür var olmalıdır. | [expr.prim.req.type]/1 | doğru |
| 25d7fa6e | kod | 1 satır, ilki: `requires { typename T::value_type; };` | Kavram bağlamında derlendi | uygun |
| 7673b701 | cümle | **Bileşik gereklilik.** İfade geçerli olmalıdır; `->` yazılmışsa ifadenin `decltype((ifade))` türü (Kısım 1.1.4; ifade sol değerse bu bir referans türüdür) `->` sağındaki kavramı, bu tür ilk argüman olarak eklenmiş hâliyle sağlamalı, `noexcept` yazılmışsa ifade hata gönderebilecek bir ifade olmamalıdır. | İçerik doğru ([expr.prim.req.compound]/1.1-1.3), ama "ifade sol değerse" sözlüğe aykırı: L-Value çevrilmez (sözlük 2. ve 3. bölüm); "sol değer" iki ciltte yalnızca burada geçiyor. Ayrıca X-Value'da da sonuç referans türüdür (`T&&`); parantez yalnızca L-Value'yu anıyor, 1.1.4 tamamını veriyor. | biçim |
| bd850eef | kod | 4 satır, ilki: `requires(T a) {` | Kavram bağlamında derlendi; uygun bir türde sağlandığı denendi | uygun |
| ac0b56ee | cümle | Süslü parantez zorunludur ve `->` sağındaki, bir türü değil bir **kavramı** belirtir. | [expr.prim.req.compound] sözdizimi (`{ expression }`, `-> type-constraint`); parantezsiz ve türlü yazım iki derleyicide de hata | doğru |
| 99c74d50 | cümle | **İç içe gereklilik.** Başka bir kısıtın sağlanmasını ister. | [expr.prim.req.nested]/1 | doğru |
| 715f8b95 | kod | 4 satır, ilki: `requires(T a) {` | Kavram bağlamında derlendi; `double` için sağlanmadığı denendi | uygun |
| 0f7e6192 | cümle | İçerideki `requires` olmadan yazarsanız, gereklilik, `std::integral<T>` için yalnızca "bu ifade geçerli mi" diye sorar ve **her zaman sağlanır**; değeri denetlenmez. | [expr.prim.req.simple]/1-2; [temp.names]/9. `std::integral<T>;` gerekliliği `double` ve `std::string` için de sağlanıyor (test/ok.cpp) | doğru |
| 9c89c5cb | atıf | Cilt II, Kısım 1.1.4 | 1.1.4 `decltype` ve değer kategorisi tablosunu veriyor | uygun |
| 233ba7d0 | başlık | 7.4 `requires` ifadesi | Hafif: dört gerekliliğin adları (basit, tür, bileşik, iç içe gereklilik) ve "gereklilik" İngilizceleriyle (simple/type/compound/nested requirement) tanıtılmamış, sözlükte de yok. | biçim |

## 7.5 Kısaltılmış yazımlar

`cilt-2-ileri/kisim-07-concepts/07-05-kisaltilmis-yazimlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4790c7ae | cümle | Aynı kısıt üç ayrı biçimde yazılabilir; üçü de aynı argümanları kabul eder. | [temp.constr.decl]/3 ve Example 1; [dcl.fct]/22 | doğru |
| 779bc60e | kod | 9 satır, ilki: `// 1 — requires cümlesi` | İki derleyiciyle derlendi; `f3<int>(1)` da geçerli | uygun |
| 00d7bc7b | cümle | Kısıtsız `void f4(auto t);` ise türe hiçbir kısıt koymaz; üçüncü biçim, Kısım 1.2.1'de değinilen `auto` parametreli fonksiyonların kısıtlı hâlidir. | [dcl.fct]/22 (`auto`: kısıtsız, `type-constraint auto`: kısıtlı uydurulmuş parametre); 1.2.1'de `void func(auto&& x)` geçiyor | doğru |
| b52ee451 | cümle | En kısa ve en okunaklı olanıdır; birden fazla parametreye **aynı** türü dayatmanız gerekmiyorsa tercih edin. | Öneri | uygun |
| 4b384fd2 | cümle | Dikkat edilecek nokta: `void f(std::integral auto a, std::integral auto b)` yazımında `a` ile `b` **farklı türlerden** olabilir. | [dcl.fct]/22 (her yer tutucu için ayrı şablon parametresi); `f(1, 2L)` derlendi | doğru |
| 2ba5a8df | cümle | Aynı tür gerekiyorsa ikinci biçimi kullanın. | [temp.deduct.type]/2 (tek `T` için çelişen çıkarım başarısız); `f(1, 2L)` ikinci biçimde iki derleyicide de hata | doğru |
| 9c6bd067 | atıf | Cilt II, Kısım 1.2.1 | 1.2.1'deki `func(auto&& x)` örneğini gösteriyor | uygun |
| b89a902d | başlık | 7.5 Kısaltılmış yazımlar | Hafif: "kısaltılmış şablon sözdizimi" (abbreviated function template) yalnızca kod yorumunda, İngilizcesi verilmeden geçiyor; sözlükte yok. | biçim |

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
| 8b0e5110 | cümle | Bir kısıtın ötekini içermesine **kapsama** *(subsumption)* denir. | [temp.constr.order]/1 | doğru |
| 8ca70d75 | kod | 3 satır, ilki: `template<std::integral T>          void func(T);     // 1` | İki derleyicide de 2 numaralı şablon seçildi | uygun |
| ed352149 | cümle | Derleyici, kısıtları atomik parçalara ayırıp birinin diğerini kapsayıp kapsamadığına bakar. | [temp.constr.normal]/1-2; [temp.constr.order]/1 | doğru |
| 27159e78 | cümle | `std::signed_integral`, tanımı gereği `std::integral`'i içerdiği için daha kısıtlıdır. | [concepts.arithmetic] (`integral<T> && is_signed_v<T>`); [temp.constr.order]/1, /4 | doğru |
| 072baca0 | cümle | Bu, C++20 öncesinde `std::enable_if` ile yapılan "en özel olanı seç" düzenlerinin yerini alır ve onlardan farklı olarak derleyici tarafından anlaşılır. | [temp.func.order]/6.4; [temp.constr.order]/2, /4 | doğru |
| e9014840 | cümle | **Sıralama, kısıtların aynı kaynaktan gelmesine dayanır.** Kısıtlar atomik parçalara ayrıldığında, iki atomik kısıt ancak kaynak kodda aynı yerde yazılmış aynı ifadeden doğuyor ve eşdeğer şablon argümanlarına eşleniyorsa özdeş sayılır; bu yüzden ortak kısıt bir kavram olarak adlandırılır. | [temp.constr.atomic]/2; [temp.constr.normal]/1.4 | doğru |
| df1f7105 | cümle | `std::is_integral_v<T>` yazan bir kısıt ile `std::integral<T>` yazan bir kısıt arasında sıralama kurulamaz. | [temp.constr.atomic]/2; karşılıklı denemede çağrı iki derleyicide de çift anlamlı | doğru |
| 9a5f704d | cümle | `requires std::is_integral_v<T>` yazan bir şablon ile `requires std::is_integral_v<T> && std::is_signed_v<T>` yazan bir şablon arasında bile ikincisi daha kısıtlı sayılmaz; `int` argümanlı bir çağrı çift anlamlıdır. | [temp.constr.atomic]/2; `f(5)` iki derleyicide de çift anlamlı (test/e6.cpp) | doğru |
| 9c59e88f | başlık | 7.7 Kısıt sıralaması | Hafif: "kısıt sıralaması" sözlükte partial ordering by constraints karşılığı ve ilk yeri 7.7 diye kayıtlı, ama metinde İngilizcesi verilmiyor; "atomik kısıt" (atomic constraint) da tanıtılmamış, sözlükte yok. "Kapsama" düzgün tanıtılmış. | biçim |

## 7.8 SFINAE'nin yerini alması

`cilt-2-ileri/kisim-07-concepts/07-08-sfinae-nin-yerini-almasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 29a8bc92 | cümle | Kavramlar, Kısım 4.8'deki `std::enable_if` kullanımlarının neredeyse tamamını gereksiz kılar. | Değerlendirme | uygun |
| b0a78d63 | tablo | İhtiyaç: Türü kısıtlamak; C++20 öncesi: `std::enable_if_t` ile ek parametre; C++20: `requires` cümlesi | [temp.pre]/9; [temp.constr.decl]/1 | doğru |
| 4d4a8e29 | tablo | İhtiyaç: *Overload* seçmek; C++20 öncesi: Tag dispatching; C++20: Kısıt sıralaması | [temp.func.order]/6.4; 5.2 tag dispatching anlatımıyla uyumlu | doğru |
| b9d5ed6d | tablo | İhtiyaç: Derleme zamanı dallanma; C++20 öncesi: `std::enable_if` ile ikiz fonksiyon; C++20: `if constexpr` (Kısım 5.4) | `if constexpr` C++20'nin değil C++17'nindir (N4659 [stmt.if]/2). Satır onu "C++20" sütununa, `std::enable_if`'i "C++20 öncesi" sütununa koyarak `if constexpr`'in C++20 ile geldiğini söylüyor; kitabın 5.2'si ve 5.4'teki Standart Notu da C++17 diyor. | düzeltilmeli |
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
