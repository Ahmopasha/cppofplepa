# Tam denetim — Cilt II Kısım 5

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-04-05)

`gecisler/cilt-2-ileri/kisim-04-05.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ffc7c90a | cümle | Şablon yazmaya başlayınca türler üzerinde hesap yapma ihtiyacı doğar: bir türün referans olup olmadığını sormak, `const`luğunu kaldırmak, türe göre farklı kod seçmek. | Örnekler kısımla uyuşuyor: tür sorgulama ve dönüştürme 5.1-5.3, koda göre seçim 5.4. | uygun |
| 1aa0027c | cümle | Bu bölüm bu hesapların derleme zamanında yapılmasını sağlayan araçları ele alıyor. | Kısmın içeriğiyle uyuşuyor; "bu bölüm" kullanımı öteki geçişlerle aynı. | uygun |

## Kısım 5 — Derleme Zamanı Araçları

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ee273bca | atıf | Cilt II, Kısım 5 | Hedef başlık var; geçiş metni Kısım 5'i tanıtıyor. | uygun |
| 020daff7 | başlık | Kısım 5 — Derleme Zamanı Araçları | Kısmın içeriğiyle uyuşuyor. | uygun |

## 5.1 Meta fonksiyon kavramı

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-01-meta-fonksiyon-kavrami.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2dea9bb2 | cümle | Sıradan bir fonksiyon değer alır, değer döndürür. | Benzetmenin giriş cümlesi; yanıltmıyor. | uygun |
| 8644fe73 | cümle | **Meta fonksiyon** *(metafunction)* tür alır, tür veya değer döndürür. | [meta.rqmts]/1-3: özellik şablonu bir tür argümanı (isteğe bağlı ek argümanlar) alır, değer ya da tür sunar; terim P0887R1'de de "metafunction". | doğru |
| 3201f9fe | cümle | Çalıştığı yer çalışma zamanı değil, derleme zamanıdır. | [meta.unary.general]/1, [meta.rel]/1: "at compile time". | doğru |
| cb025842 | cümle | C++'ta meta fonksiyon diye ayrı bir dil öğesi yoktur; sınıf şablonları bu amaçla kullanılır. | [meta.rqmts]/1-3: hepsi "shall be a class template"; dilde ayrı bir yapı yok. Cümle sınıf şablonunu tek yol saymıyor. | doğru |
| e36d185d | cümle | Sonuç, sınıfın bir üyesi olarak sunulur. | [meta.rqmts]/1-3: value, integral_constant tabanından; type, içsel tür olarak sunulur. | doğru |
| 373d8d84 | kod | 5 satır, ilki: `template<typename T>` | Test (clang++, g++-16, C++23): KaldirConst<const int>::type ve KaldirConst<int>::type int. | uygun |
| dcbac4c8 | cümle | Bütün mekanizma Kısım 4.4'teki kısmi özelleştirmeye dayanır: derleyici, türe uyan özelleştirmeyi seçer ve o özelleştirmedeki `type` okunur. | Hafif: Yalnızca üstteki örneğin seçimi için doğru. "Bütün mekanizma" meta fonksiyonların hepsi kısmi özelleştirmeye dayanıyormuş gibi okunuyor; kitabın kendi type_identity'sinde (5.7) hiç özelleştirme yok. Ayrıca const olmayan türde hiçbir kısmi özelleştirme uymaz, asıl şablon kullanılır ([temp.spec.partial.match]/1.3); cümle bunu söylemiyor. | eksik |
| a9bdc481 | cümle | Tür döndüren meta fonksiyonlarda sonuç `type`, değer döndürenlerde `value` adıyla sunulur. | [meta.rqmts]/1-3, [meta.help]: dönüştürenlerde type, sorgulayanlarda integral_constant tabanından value. | doğru |
| ba2648a2 | cümle | Bu bir dil kuralı değil, standart kütüphanenin yerleştirdiği bir sözleşmedir. | Kural kütüphane gereksiniminde ([meta.rqmts]/1-3); dil bölümlerinde meta fonksiyonlar için böyle bir kural yok. | doğru |
| fec879a9 | atıf | Cilt II, Kısım 4.4 | 4.4 kısmi özelleştirmeyi ve uyanlar arasından seçimi anlatıyor. | uygun |
| 1520c3f4 | başlık | 5.1 Meta fonksiyon kavramı | "Meta fonksiyon (metafunction)" burada tanıtılmış, sözlükte Cilt II 5.1. | uygun |

## 5.2 `std::integral_constant`

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-02-std-integral-constant.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 19d7b9c7 | cümle | Değer döndüren meta fonksiyonların ortak tabanıdır. | [meta.help]/1, [meta.rqmts]/1-2: tür özelliklerinin temel sınıfı integral_constant özelleştirmesi. ([meta.logical]/5 Not 2'deki conjunction istisnası okuru yanıltacak düzeyde değil.) | doğru |
| d97118f4 | cümle | Bir türü ve o türden bir değeri, tek bir tür içinde paketler. | [meta.help]: template<class T, T v> struct integral_constant; value ve value_type üyeleri. | doğru |
| 6b7d1907 | kod | 8 satır, ilki: `template<typename T, T v>` | [meta.help] tanımıyla aynı (using type = integral_constant; sınıf içindeki ad, aynı özelleştirme). Test: dönüşüm ve çağrı operatörü çalışıyor. | uygun |
| db74f70c | cümle | İki eş ismi sürekli karşınıza çıkar: | Kod bloğunu tanıtan cümle. | uygun |
| 27cf2ce0 | kod | 2 satır, ilki: `using true_type  = std::integral_constant<bool, true>;` | [meta.type.synop]: true_type = bool_constant<true>, yani integral_constant<bool, true>; is_same testi geçti. | uygun |
| a55cb554 | cümle | Önemi şudur: `true` ile `false` aynı türden **değerlerdir**; *overload resolution* onları ayırt edemez. | [over.best.ics] dönüşümleri türe göre sıralar; true ve false ikisi de bool. false, boş gösterici sabiti de değil ([conv.ptr]/1: yalnızca tamsayı sabiti 0 ya da nullptr_t). | doğru |
| 68f034b0 | cümle | `std::true_type` ile `std::false_type` ise ayrı **türlerdir**; birbirinden ayrı *overload*'lar seçebilirler. | [temp.type]/1.3: tür olmayan argümanları farklı, dolayısıyla ayrı türler. Test: iki overload ayrı seçiliyor. | doğru |
| 6013de9e | cümle | Derleme zamanında dallanmanın C++17 öncesindeki yollarından biri buydu. | if constexpr N4140 [stmt.if]'te yok, N4659'da var; cümle "yollarından biri" diyor. | doğru |
| a60acc24 | kod | 4 satır, ilki: `void islem(std::true_type)  { /* tamsayı yolu */ }` | Test: func(1) true_type, func(1.5) false_type yolunu seçiyor (is_integral<T>, tabanına dönüşür: [meta.unary.general]/2). | uygun |
| 8423f53f | cümle | Buna *tag dispatching* denir. | Yerleşik ad; sözlükte çevrilmedi, ilk geçtiği yer 5.2. | uygun |
| ca7b2dd2 | cümle | C++17'den itibaren aynı işi `if constexpr` çok daha kısa yapar, ama mevcut kodda bu kalıbı sık göreceksiniz. | N4659 [stmt.if]/2 (C++17); N4140'ta yok. Geri kalanı değerlendirme. | doğru |
| c228feb9 | başlık | 5.2 `std::integral_constant` | tag dispatching burada italik tanıtılıyor, sözlükte 5.2. | uygun |

## 5.3 `type_traits`

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-03-type-traits.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b2ebb981 | cümle | Standart kütüphanenin hazır meta fonksiyon koleksiyonudur. | [type.traits], [meta.type.synop]: <type_traits> başlığının içeriği. | doğru |
| 6882542f | cümle | Üç gruba ayrılır. | Yazarın kendi sınıflaması; standardın bölümlemesi gibi sunulmuyor. | uygun |
| 3fcc50c3 | cümle | **Tür sorgulayanlar** — `value` üzerinden `bool` döndürür. | Hafif: Bütün sorgular bool döndürmez. std::rank, std::extent ve std::alignment_of value'yu std::size_t olarak verir ([meta.unary.prop.query]/2: taban integral_constant<size_t, Value>); üç gruplu sınıflamada bunların yeri kalmıyor. | eksik |
| 8289f48a | kod | 6 satır, ilki: `std::is_integral<T>::value` | Altı satır da iki derleyicide derlendi; değerler beklenen. | uygun |
| 76882ebf | cümle | **Tür dönüştürenler** — `type` üzerinden tür döndürür. | [meta.rqmts]/3, [meta.trans.general]/2. | doğru |
| 4b3eaae6 | kod | 4 satır, ilki: `std::remove_reference<T>::type` | Dört satır derlendi; const int& için remove_const'un referansı değiştirmediği de sınandı. | uygun |
| 353e9450 | cümle | **Kısaltmalar.** Her sorgunun `_v` ekli değişken şablonu, her dönüşümün `_t` ekli eş isim şablonu vardır (bkz. Kısım 4.10). | [meta.type.synop] bildirimleri betikle tarandı: type ya da value sunan her özelliğin _t ya da _v kısaltması var. Tek kısaltmasız ad basic_common_reference; asıl şablonunda type yok, doğrudan kullanılmaz. | doğru |
| ceb70b10 | kod | 2 satır, ilki: `std::is_integral_v<T>          // ::value yerine` | [meta.type.synop]; iki satır derlendi. | uygun |
| 2b253751 | cümle | Yeni kodda kısaltmaları kullanın. | Öneri. | uygun |
| f9787a87 | cümle | Uzun biçimler C++11 dönemine aittir. | N3337 [meta]: yalnızca ::value ve ::type; _t N4140'ta (C++14), _v N4659'da (C++17) var. | doğru |
| 35367d25 | cümle | `std::decay`, argümanın değerle geçirilmesi hâlinde oluşacak türü verir: referanslık ile üst düzey `const` ve `volatile` düşer; dizi türü öğe göstericisine, fonksiyon türü fonksiyon göstericisine **çürür** (Cilt I Kısım 4.3). | [meta.trans.other], decay satırı ve Not 1 (by-value argument passing); is_same testleri: cv'li referans, const dizi, fonksiyon. | doğru |
| ecd5098b | cümle | Cilt I Kısım 4.2'deki `auto x = expr;` kalıbının meta fonksiyon karşılığıdır. | [dcl.type.auto.deduct], [temp.deduct.call]/2: aynı üç kural. Test: decay_t<decltype((e))> ile auto aynı türü verdi. | doğru |
| 7f68e819 | atıf | Cilt II, Kısım 4.10 | 4.10 eş isim ve değişken şablonlarını, _v örneğini anlatıyor. | uygun |
| 46b74e64 | atıf | Cilt I, Kısım 4.3 | Cilt I 4.3 dizi ve fonksiyonun çürümesini anlatıyor. | uygun |
| 2ddf18b3 | atıf | Cilt I, Kısım 4.2 | Cilt I 4.2'de "auto x = expr;" başlığı var; referans ve üst düzey const'un düştüğünü anlatıyor. | uygun |
| 09065c8a | başlık | 5.3 `type_traits` | Terimler sözlükle uyumlu (eş isim şablonu, değişken şablonu, çürüme). | uygun |

## 5.4 `if constexpr`

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-04-if-constexpr.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c1f15088 | cümle | Derleyiciye derleme zamanında kod seçimi yaptırır. | [stmt.if]/2: koşul sabit ifade, öbür dal atılan deyim. | doğru |
| d240fdba | kod | 8 satır, ilki: `template<typename T>` | Test: yazdir(&i) gösterilen değeri, yazdir(7) 7 yazdı; int için *t örneklenmedi. | uygun |
| 52dcc61b | cümle | Sıradan `if`'ten farkı belirleyicidir: şablon örneklenirken **seçilmeyen dal örneklenmez.** | [stmt.if]/2: koşul örneklemeden sonra değere bağlı değilse atılan alt deyim örneklenmez; koşul hâlâ bağlıysa henüz seçilmiş dal yoktur. N4861 ile bu kural aynı. | doğru |
| efe4015f | cümle | Yukarıdaki kodda `T` örneğin `int` ise `*t` ifadesi o özelleştirme için hiç örneklenmez. | [stmt.if]/2; test derlendi. | doğru |
| 9ccb0582 | cümle | Sıradan `if` kullanılsaydı iki dal da örneklenir ve `*t` sentaks hatası verirdi. | [expr.unary.op]/1: operand gösterici olmalı; test n1: iki derleyici de int için hata verdi. | doğru |
| c9fea38c | cümle | Şablon dışında ise iki dal da denetlenir; seçilmeyen dalda kullanılan varlıkların tanımı gerekmez. | Hafif: Muafiyet yalnızca ODR kullanımı olan fonksiyon ve değişkenler için ([stmt.if]/2 Not 1, [basic.def.odr]/11-12). "Varlık" sınıfı da kapsar, ama tamamlanmış tür gerektiren kullanımda sınıfın tanımı atılan dalda da gerekir ([basic.def.odr]/13); test: tanımsız sınıftan nesne ve tanımı görülmeyen auto dönüşlü fonksiyon çağrısı iki derleyicide de hata. | eksik |
| 64355271 | cümle | İki sınır vardır. | Sonraki cümleleri tanıtıyor (sayılanların eksiği 3ef20603'te). | uygun |
| 9e83853f | cümle | Koşul derleme zamanında bilinmelidir. | [stmt.if]/2: bool'a çevrilen koşul sabit ifade olmalı; test n9 hata. | doğru |
| 3ef20603 | cümle | Ve seçilmeyen dal, örneklenmese de şablon tanımının parçası olarak denetlenir: sözdizimi geçerli olmalıdır ve şablon parametresine bağlı olmayan isimler tanım noktasında aranır (Kısım 4.9). | Hafif: Denetim sözdizimi ve isim aramayla bitmiyor. Şablon parametresine bağlı olmayan her geçersiz yapı (ör. int* p = 3.5;) ve hiçbir geçerli özelleştirmesi olamayan dal, dal hiç seçilmese de derleyicinin bildirmek zorunda olmadığı hatadır ([temp.res.general]/6.1 constexpr if alt deyimini açıkça sayar, 6.4; CWG 2720). Test: clang++ hata verdi, g++ sessiz kaldı. | eksik |
| 1ec76be2 | cümle | Seçilmeyen dalda tanım noktasında bildirimi bulunmayan bağımsız bir ismi kullanmak (ör. `bildirilmemis_isim();`) yine sentaks hatasıdır. | [temp.res.general]/1 Örnek 2 ("not dependent; error"), [basic.lookup.general]/1; test n2 iki derleyicide hata. | doğru |
| e8b9f57b | cümle | `if constexpr`, Kısım 5.2'deki tag dispatching kalıbının ve Kısım 4.8'deki `std::enable_if` kullanımlarının büyük kısmının yerini almıştır. | Kullanım değerlendirmesi; P0128R1 aynı kullanımları örnek veriyor. | uygun |
| 4db8c911 | not | Standart Notu — C++17 | C++17: N4659 [stmt.if]/2'de var, N4140'ta yok; önergeler P0128R1, P0292R2. | doğru |
| 3d7c30c7 | cümle | **C++17 öncesi:** Derleme zamanında dallanmak için tag dispatching, `std::enable_if` ile SFINAE, veya sınıf şablonu özelleştirmesi kullanılırdı. | N4140'ta if constexpr yok; sayılan üç yol C++17 öncesi dilde var (enable_if N3337 [meta.trans.other]). | doğru |
| 0692d045 | cümle | Üçü de niyeti gizleyen dolaylı yöntemlerdi. | Değerlendirme. | uygun |
| 0d9ee96d | cümle | **C++17 ile:** `if constexpr` ile doğrudan yazılır. | N4659 [stmt.if]/2. | doğru |
| e4ef78ef | cümle | **Neden değişti:** Derleme zamanında karar vermek için birden çok *overload* yazmak ve *overload resolution* ile SFINAE'nin ayrıntılarını bilmek gerekiyordu; `if constexpr` kararı tek bir yerde, basit kodla yazdırır. | P0128R1 ve N4461 özeti: birden çok overload'a başvurmadan karar; overload resolution, kısmi sıralama ve SFINAE ayrıntılarını bilmeden basit, yerel kod. | doğru |
| bfa1c960 | atıf | Cilt II, Kısım 4.9 | 4.9 bağımsız isimlerin tanım noktasında arandığını anlatıyor. | uygun |
| d8b8e66a | atıf | Cilt II, Kısım 5.2 | 5.2 tag dispatching örneğini içeriyor. | uygun |
| 489f3455 | atıf | Cilt II, Kısım 4.8 | 4.8 std::enable_if ile kısıtlamayı anlatıyor. | uygun |
| cb2a90ba | başlık | 5.4 `if constexpr` | Terimler (örnekleme, özelleştirme, bağımsız isim) sözlükle uyumlu, önceden tanıtılmış. | uygun |

## 5.5 `std::declval`

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-05-std-declval.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 627af7b2 | cümle | Bir türden nesne **oluşturmadan**, o türden bir ifadeye sahipmiş gibi davranmayı sağlar. | [declval]/1: değerlendirilmeyen operandda ifade yazmayı kolaylaştırır; [expr.context]/1: operand değerlendirilmez. | doğru |
| 2710ede0 | kod | 2 satır, ilki: `template<typename T>` | [declval] bildirimiyle aynı; test: std::declval ile aynı türü verdi. | uygun |
| 0ad19bc4 | cümle | Yalnızca **değerlendirilmeyen bağlamlarda** kullanılır; `decltype` ve `sizeof` operandları böyle bağlamlardır. | [declval]/1-2; [expr.context]/1 [expr.sizeof] ve [dcl.type.decltype]'ı sayar. Liste örnek olarak verilmiş. | doğru |
| 1605a712 | cümle | Değerlendirilmeyen bir bağlam dışında kullanılırsa program sentaks hatasıdır; bu yüzden tanımına ihtiyaç duyulmaz. | [declval]/2 (Mandates: ODR kullanımı yok), [basic.def.odr]/8 ve 11; N3337'de de sentaks hatası. Test n4 hata. | doğru |
| aeaa7938 | cümle | Çözdüğü problem şudur: bir fonksiyonun geri dönüş türünü sormak istiyorsunuz ama o fonksiyonu çağırabilmek için bir nesneye ihtiyacınız var; nesneyi oluşturmak için de kurucu işleve. | Sorunun anlatımı; yanıltmıyor. | uygun |
| 0f3f9084 | cümle | Sınıfın varsayılan kurucu işlevi yoksa sıkışırsınız. | Anlatım cümlesi; test: varsayılan kurucusu silinmiş sınıfta declval çalıştı. | uygun |
| 76bf95d2 | kod | 2 satır, ilki: `template<typename T>` | Test: varsayılan kurucusu silinmiş V için SonucTuru<V> double. | uygun |
| d36a5b1d | cümle | `std::declval<T>()` gerçekte hiçbir nesne üretmez; `T` referans değilse derleyiciye "farz et ki elimde `T` türünden bir ifade var" der. | [expr.context]/1: operand değerlendirilmez, nesne oluşmaz; [declval]/1. | doğru |
| 9337ef20 | cümle | `T` bir nesne türüyse ifade bir X-Value'dur (Kısım 1.1.3). | [expr.call]: nesne türüne R-Value referans döndüren çağrı X-Value; [meta.trans.ref]: T&&. Test geçti. | doğru |
| bb7a8fca | cümle | Dönüş türünün değer değil referans olması kasıtlıdır: diziler ve fonksiyonlar değerle döndürülemez. | Dizi ve fonksiyon türü döndürülemez ([dcl.fct]); [meta.rel]/5 Not 2 declval'ın dizi, fonksiyon ve void için de tanımlı sonuç verdiğini söylüyor; add_rvalue_reference seçimi N2958 ve N2979'da gerekçeli. | doğru |
| c46b2e4d | cümle | `std::add_rvalue_reference_t`, `T` sol taraf referansıysa referans çökmesiyle (Kısım 1.2.2) sol taraf referansı, `void` ise `void` verir; böylece `std::declval<int&>()` bir L-Value olur, `std::declval<void>()` da yazılabilir. | [meta.trans.ref] ve Not 2, [dcl.ref]; is_same testleri: int& için int&, void için void. | doğru |
| 5d43cf84 | atıf | Cilt II, Kısım 1.1.3 | 1.1.3 nesne türüne T&& döndüren çağrının X-Value olduğunu söylüyor. | uygun |
| 7ab9fb25 | atıf | Cilt II, Kısım 1.2.2 | 1.2.2 T& && biçiminin T& olduğunu gösteriyor. | uygun |
| f6639a05 | başlık | 5.5 `std::declval` | Hafif: "Değerlendirilmeyen bağlam" kitapta ilk kez burada geçiyor, 12.8 ve 13.2 de açıklaması için buraya gönderiyor; ama İngilizcesi (unevaluated operand) verilmemiş, ne demek olduğu söylenmemiş, terim sözlükte yok. | biçim |

## 5.6 `static_assert`

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-06-static-assert.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 35f032c9 | cümle | Derleme zamanında bir koşulu denetler; sağlanmazsa derlemeyi durdurur. | [dcl.pre]/10, [intro.compliance.general]/2.6: başarısız static_assert içeren çeviri birimi kabul edilmez. Şablon tanımındaki istisna ef70877a'da. | doğru |
| 350a88b5 | cümle | Koşulu çalışma zamanında denetleyen `assert` makrosu Cilt I, Kısım 18.11'dedir. | [assertions.assert]; Cilt I 18.11 makronun çalışma zamanı denetimini anlatıyor. | doğru |
| 94cbabb6 | kod | 5 satır, ilki: `template<typename T>` | Test: Kutu<int> derlendi, Kutu<std::unique_ptr<int>> verilen mesajla hata verdi. | uygun |
| b7c2434f | cümle | Mesajsız biçimi C++17'den beri geçerlidir: | N4659 [dcl.dcl] dilbilgisinde mesajsız biçim var, N4140'ta yok (N3928); -std=c++14 testinde hata. | doğru |
| d9848be6 | kod | 1 satır, ilki: `static_assert(sizeof(int) == 4);` | Derlendi; int'in boyutu gerçeklemeye bağlı, metin aksini söylemiyor. | uygun |
| ef70877a | cümle | Kazancı, hatanın **erken** ve **sizin seçtiğiniz bir mesajla** bildirilmesidir: koşul sağlanmazsa program sentaks hatasıdır ve standart, tanı mesajının yazdığınız metni içermesini önerir. | "Koşul sağlanmazsa program sentaks hatasıdır" istisnasız yazılmış. Şablon tanımı bağlamında değerlendirilen static_assert'in etkisi yoktur; örneklenmeyen şablonda ya da örneklemede atılan if constexpr dalında static_assert(false) hata değildir ([dcl.pre]/10 ve Örnek 5; CWG 2518 ile P2593R1, kusur raporu; N4861'de yok). Test iki derleyicide derlendi. Mesajın içerilmesinin öneri olması doğru (N4950 "should"). | eksik |
| c772ebed | cümle | Şablonun derinlerinde oluşan bir hatanın tanısının biçimini ise standart belirtmez; asıl sebebi göstermeyebilir. | [intro.compliance.general]/2.3 yalnızca en az bir tanı ister; tanı iletisi gerçeklemenin belirlediği bir çıktıdır ([defns.diagnostic]). | doğru |
| fd7660a2 | cümle | Bunun daha ileri ve daha okunabilir hâli C++20'nin kavramlarıdır: **Kısım 7.** | Değerlendirme; 7.1 ve 7.8'deki tabloyla uyumlu. | uygun |
| d2b737cd | atıf | Cilt I, Kısım 18.11 | Cilt I 18.11 assert makrosunu anlatıyor ve buraya gönderiyor. | uygun |
| d756a2b9 | atıf | Cilt II, Kısım 7 | Kısım 7 kavramları anlatıyor. | uygun |
| c92647bd | başlık | 5.6 `static_assert` | Yeni terim yok; "kavram" ayrıntısı için Kısım 7'ye gönderiyor. | uygun |

## 5.7 `std::type_identity`

`cilt-2-ileri/kisim-05-derleme-zamani-araclari/05-07-std-type-identity.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2f04ab02 | cümle | C++20 ile eklendi. | N4861 [meta.trans.other]'da var, N4659 [meta]'da yok; P0887R1. | doğru |
| 881c1df7 | cümle | Karşılık geldiği türü aynen döndürür; görünürde hiçbir şey yapmaz. | [meta.trans.other]: type, T'yi belirtir. | doğru |
| f84af54e | kod | 2 satır, ilki: `template<typename T>` | [meta.trans.other] ve P0887R1'deki tanımla aynı. | uygun |
| fbf8046d | cümle | Fonksiyonu, **tür çıkarımını engellemektir.** | P0887R1 §2.1 ilk gerekçe olarak bunu veriyor; [temp.deduct.type]/5.1. (Önergedeki yapı taşı kullanımı söylenmemiş, yanıltmıyor.) | doğru |
| 863b5ad3 | cümle | Bir fonksiyon parametresinin türü `std::type_identity_t<T>` olarak yazılırsa, o fonksiyon parametresi `T`'nin çıkarımına katılmaz; `T` öteki fonksiyon parametrelerinden çıkarılır, açıkça belirtilir ya da varsayılan şablon argümanından alınır. | [temp.alias]/2 ile typename type_identity<T>::type'a eşdeğer; [temp.deduct.type]/4 ve 5.1. Test: öteki parametreden, açıkça ve varsayılan argümandan üç yol da çalıştı. | doğru |
| 4f6eec07 | kod | 3 satır, ilki: `template<typename T>` | Test: func(1, 2.5) için T int; double'dan int'e örtülü dönüşüm geçerli. | uygun |
| c2e0de32 | cümle | `std::type_identity` olmasaydı `T` ilk argümandan `int`, ikinciden `double` çıkarılır ve çelişki sentaks hatası verirdi (bkz. Cilt I Kısım 22.2). | [temp.deduct.type]/2: farklı çiftler farklı değer verirse çıkarım başarısız; test n5: uygun fonksiyon yok, hata. | doğru |
| 44a5b389 | cümle | Bu tür bağlamlara **çıkarılmayan bağlam** *(non-deduced context)* denir. | [temp.deduct.type]/5: "The non-deduced contexts are". | doğru |
| 2495091f | atıf | Cilt I, Kısım 22.2 | Cilt I 22.2, enbuyuk(3, 5.2) ile aynı çelişkiyi gösteriyor. | uygun |
| b68aeb45 | başlık | 5.7 `std::type_identity` | "Çıkarılmayan bağlam (non-deduced context)" burada tanıtılmış, sözlükte 5.7. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — ef70877a: şablon tanımında değerlendirilen `static_assert` hata vermez (CWG 2518)

```cpp
#include <type_traits>

template <typename T>
int f(T)
{
    if constexpr (std::is_integral_v<T>) return 1;
    else static_assert(false, "yalnızca tamsayı");
}

int x = f(1);

void g()
{
    static_assert(false);      // sentaks hatası
}
```

### Test 2 — 3fcc50c3: tür sorgulayanların hepsi `bool` vermez

```cpp
#include <cstddef>
#include <type_traits>

static_assert(std::is_same_v<std::rank<int[2][3]>::value_type, std::size_t>);
static_assert(std::rank_v<int[2][3]> == 2 && std::extent_v<int[2][3]> == 2);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| a9bdc481 | Tür döndüren meta fonksiyonlarda sonuç `type`, değer döndürenlerde `value` adıyla sunulur. |  doğru |
| b7c2434f | Mesajsız biçimi C++17'den beri geçerlidir: |  doğru |
| 1605a712 | Değerlendirilmeyen bir bağlam dışında kullanılırsa program sentaks hatasıdır; bu yüzden tanımına ihtiyaç duyulmaz. |  doğru |
| c46b2e4d | `std::add_rvalue_reference_t`, `T` sol taraf referansıysa referans çökmesiyle (Kısım 1.2.2) sol taraf referansı, `void` ise `void` verir; böylece `std::declval<int&>()` bir L-Value olur, `std::declval<void>()` da yazılabilir. |  doğru |
| d97118f4 | Bir türü ve o türden bir değeri, tek bir tür içinde paketler. |  doğru |
| 863b5ad3 | Bir fonksiyon parametresinin türü `std::type_identity_t<T>` olarak yazılırsa, o fonksiyon parametresi `T`'nin çıkarımına katılmaz; `T` öteki fonksiyon parametrelerinden çıkarılır, açıkça belirtilir ya da varsayılan şablon argümanından alınır. |  doğru |
| 4db8c911 | Standart Notu — C++17 |  doğru |
| 6013de9e | Derleme zamanında dallanmanın C++17 öncesindeki yollarından biri buydu. |  doğru |
| bb7a8fca | Dönüş türünün değer değil referans olması kasıtlıdır: diziler ve fonksiyonlar değerle döndürülemez. |  doğru |
| 627af7b2 | Bir türden nesne **oluşturmadan**, o türden bir ifadeye sahipmiş gibi davranmayı sağlar. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-05.md`'deki 19 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 3 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

Dikkat, c9fea38c (5.4): panel "yalnızca" ile yapılan kapalı sayımı bilerek çıkarmıştı; düzeltmede
geri gelmemeli.

## Akıcılık notları
