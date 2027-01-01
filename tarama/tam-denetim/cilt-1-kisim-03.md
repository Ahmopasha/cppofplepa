# Tam denetim — Cilt I Kısım 3

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-02-03)

`gecisler/cilt-1-temel/kisim-02-03.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fa283bc5 | cümle | Kısım 2.1'de, bir değişkenin tanımının o nesneyi oluşturduğu söylendi. | [intro.object]/1: nesneyi tanım oluşturur; Kısım 2.1 bunu gerçekten söylüyor ("tanım: değişken burada oluşturuluyor"). | doğru |
| 6a01e192 | cümle | Oluşturulan nesnenin hangi değerle hayata başlayacağı ayrı bir sorudur; bu bölüm o sorunun cevaplarını ve aralarından hangisinin neden tercih edilmesi gerektiğini ele alıyor. | İddia yok; tercih gerekçeleri 3.7–3.9'da var. | uygun |
| 4643d242 | atıf | Cilt I, Kısım 2.1 | 2.1 bildirim ve tanımı anlatıyor. | uygun |

## Kısım 3 — İlk Değer Verme

`cilt-1-temel/kisim-03-ilk-deger-verme/03-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 78c7deb7 | atıf | Cilt I, Kısım 3 | Başlık var. | uygun |
| 077ed2cc | başlık | Kısım 3 — İlk Değer Verme |  | uygun |

## 3.1 Beş biçim

`cilt-1-temel/kisim-03-ilk-deger-verme/03-01-bes-bicim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 228828e9 | cümle | C++'ta bir nesneye ilk değer vermenin beş temel yazımı vardır. | n4950 [dcl.init.general]/9, /12, /14–16 ve [dcl.init.list]/1 (n4861 [dcl.init], [dcl.init.list] aynı): biçimler var. "Beş temel" ayrımı yazarın sınıflandırması; altıncı yazım (copy-list) hemen altta veriliyor. | doğru |
| ca0dfbbf | cümle | Aralarındaki farklar çoğu zaman önemsiz görünür ama bazı durumlarda davranış değişir. | 3.5, 3.7 ve 3.9'daki farklarla uyumlu. | uygun |
| 2e720458 | kod | 5 satır, ilki: `int x;              // default-initialization` | Beş yazımın adları doğru: [dcl.init.general]/12, /14, /15; [dcl.init.list]/1, /3.11. Aynı adların yinelenmesi seçenek listesi olarak okunuyor; tek tek derlendi (C++20/23, iki derleyici). | uygun |
| 7ce3266a | cümle | Eşittir ile küme parantezi birlikte de yazılabilir: `Myclass mx = {10};`. | [dcl.init.general]/1 sözdizimi (= braced-init-list); derlendi. | doğru |
| a0a1e65d | cümle | Bu yazıma **copy-list-initialization** denir. | [dcl.init.list]/1: copy-initialization bağlamındaki liste ile ilk değer verme copy-list-initialization adını alır (n4861 ve n4950 aynı). | doğru |
| 2b906f2e | cümle | Küme parantezinin kuralları (Kısım 3.7, 3.9) ona da uygulanır; seçilen **kurucu işlev** *(constructor)* (Kısım 12.8) `explicit` ise sentaks hatasıdır (Kısım 3.5). | [dcl.init.list]/3 iki yazıma da aynı kuralları uygular; [over.match.list]/1: copy-list-initialization explicit kurucu işlev seçerse sentaks hatasıdır. Test: iki derleyici, iki sürüm. | doğru |
| 8c4fd8d1 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşümü anlatıyor. | uygun |
| fbf51841 | atıf | Cilt I, Kısım 3.9 | 3.9 std::initializer_list önceliğini anlatıyor. | uygun |
| 9519daae | atıf | Cilt I, Kısım 12.8 | 12.8 kurucu işlevi tanımlıyor ve İngilizcesini veriyor. | uygun |
| 0843ddd5 | atıf | Cilt I, Kısım 3.5 | 3.5 explicit kurucu işlevi anlatıyor. | uygun |
| 78daf873 | başlık | 3.1 Beş biçim | Altı ilk değer verme terimi ve kurucu işlev (Cilt I 3.1) sözlükte. Kurucu işlev burada İngilizcesiyle ve 12.8 atfıyla tanıtılıyor. | uygun |

## 3.2 Default-initialization

`cilt-1-temel/kisim-03-ilk-deger-verme/03-02-default-initialization.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0e9a00a7 | cümle | İlk değer verme ifadesi hiç yazılmaz. | [dcl.init.general]/12: ilk değer verme ifadesi yoksa default-initialize edilir (n4861 [dcl.init]/12 aynı). | doğru |
| 031e3313 | cümle | Yerleşik türlerde sonuç, değişkenin **ömür kategorisine** *(storage duration)* bağlıdır (Kısım 15.1). | [dcl.init.general]/7.3 ve /12, [basic.indet]/1: ilk değer verilmez, otomatik ömürlüde değer belirsiz kalır; [basic.start.static]/2: statik ömürlü önce sıfırlanır. | doğru |
| fec08c74 | cümle | **Otomatik ömürlü** değişkenler **belirsiz değer** *(indeterminate value)*, yaygın adıyla çöp değer tutar; o değeri okumak, `unsigned char`, `std::byte` ve işaretsiz olduğu gerçeklemelerde `char` için tanınan dar istisnalar dışında, tanımsız davranıştır. | [basic.indet]/1-2 istisnayı unsigned ordinary character type ve std::byte ile sınırlar; [basic.fundamental]/7: char işaretsiz seçilmişse bu kümededir. n4861 ve n4950 aynı. | doğru |
| f43314f1 | cümle | **Statik ömürlü** değişkenler ise önce sıfırlanır. | [basic.start.static]/2: sabit ilk değer verme yapılmıyorsa statik ömürlü değişken sıfırla ilk değer alır; n4861 aynı. | doğru |
| d41d5a18 | kod | 6 satır, ilki: `int g;              // global — 0` | [basic.start.static]/2, [basic.indet]/2; yorumlar doğru. | uygun |
| 9c858ece | cümle | Sınıf türlerinde **varsayılan kurucu işlev** *(default constructor)* (Kısım 12.8) çağrılır. | N4861 [dcl.init]/7.1, N4950 [dcl.init.general]/7.1: sınıf türünde varsayılan kurucu işlev seçilip çağrılır. | doğru |
| 80ec4c8e | cümle | Bu, elemanların değer aldığı anlamına gelmez: siz kurucu işlev yazmadıysanız derleyicinin yazdığı varsayılan kurucu işlev, **sınıf içi ilk değeri** *(default member initializer)* (Kısım 12.11) olmayan yerleşik türden elemanlara değer vermez. | [class.default.ctor]/4 ve [class.base.init]/9.1, 9.3: ilk değeri olmayan yerleşik türden eleman default-initialize edilir, değer almaz. | doğru |
| 5ecde299 | cümle | Bir fonksiyonun içinde `struct Nokta { int x; int y; };` türünden `Nokta n;` tanımlarsanız `n.x` ve `n.y` belirsiz değer tutar. | [class.base.init]/9.3 ve [basic.indet]/1. Test: sabit ifadede n.x okuması iki derleyicide de hata. | doğru |
| c08eaddf | cümle | Sınıfın kullanılabilir bir varsayılan kurucu işlevi yoksa sentaks hatası alırsınız. | [dcl.init.general]/7.1 kurucu işlevi overload resolution ile seçer, [class.default.ctor]/5 erişilebilir olmasını ister. Test: kurucu işlev yokken ve private iken hata. | doğru |
| bf5e64c2 | atıf | Cilt I, Kısım 15.1 | 15.1 ömür kategorilerini anlatıyor. | uygun |
| a5fc6253 | atıf | Cilt I, Kısım 12.8 | 12.8 varsayılan kurucu işlevi anlatıyor. | uygun |
| d6a073d0 | atıf | Cilt I, Kısım 12.11 | 12.11 sınıf içi ilk değer vermeyi anlatıyor. | uygun |
| 9ac19b23 | başlık | 3.2 Default-initialization | Giderildi: varsayılan kurucu işlev ve sınıf içi ilk değer 3.2'de İngilizceleriyle tanıtılıyor; sözlük ikisi için de 3.2'yi gösteriyor. | uygun |

## 3.3 Value-initialization

`cilt-1-temel/kisim-03-ilk-deger-verme/03-03-value-initialization.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65f20036 | cümle | Değişken tanımında boş küme parantezi kullanılır. | [dcl.init.list]/3.5 ve /3.11 (n4861 aynı). | doğru |
| 65e3bd8f | cümle | Yerleşik türlerde **her zaman sıfırlama** yapar; ömür kategorisinden bağımsızdır. | [dcl.init.list]/3.11, [dcl.init.general]/9.3: skaler nesne sıfırla ilk değer alır, ömür kategorisi koşulu yok; n4861 aynı. | doğru |
| 7299346b | kod | 4 satır, ilki: `int x{};        // 0` | Skalerler /3.11; dizi [dcl.init.aggr]/5.2 ile boş listeden: hepsi 0; gösterici [conv.ptr] gereği boş. C++20/23, iki derleyicide assert ile sınandı. | uygun |
| 0974ae77 | cümle | Bu, Kısım 3.2'deki çöp değer sorununu ortadan kaldırır. | Bağlam yerleşik türler: [dcl.init.general]/9.3. | doğru |
| 965b3aed | cümle | `int()` gibi bir ifadede boş normal parantez de *value-initialization* yapar; değişken tanımında ise boş normal parantez değişken değil fonksiyon bildirir (Kısım 3.8). | [expr.type.conv]/2 ile [dcl.init.general]/16.4 ve Not 6 (n4861 [dcl.init]/11 ve notu): T() value-initialize eder, `X a();` fonksiyon bildirimidir. | doğru |
| 4239cd39 | atıf | Cilt I, Kısım 3.2 | 3.2 çöp değeri anlatıyor. | uygun |
| 9c9d4f95 | atıf | Cilt I, Kısım 3.8 | 3.8 boş parantez tuzağını anlatıyor. | uygun |
| 88fad3da | başlık | 3.3 Value-initialization | Terimin sözlükte olmaması 3.1 başlığında yazıldı. | uygun |

## 3.4 Direct-initialization

`cilt-1-temel/kisim-03-ilk-deger-verme/03-04-direct-initialization.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 27110df4 | cümle | Normal parantez kullanılır; uygun kurucu işlev doğrudan seçilir. | [dcl.init.general]/15.1, /16.6.2; [over.match.ctor]/1: sınıf türünde bütün kurucu işlevler aday. Aynı ilk değer vermenin öteki yazımları (static_cast, new, küme parantezi) 3.1'de ve 3.6'da ayrı; sadeleştirme yanıltmıyor. | doğru |
| 535bb735 | kod | 2 satır, ilki: `Myclass mx(10);` | Derlendi, çalıştı. | uygun |
| 474dfd23 | başlık | 3.4 Direct-initialization | Terimin sözlükte olmaması 3.1 başlığında yazıldı. | uygun |

## 3.5 Copy-initialization

`cilt-1-temel/kisim-03-ilk-deger-verme/03-05-copy-initialization.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 013d660d | cümle | Eşittir işaretiyle yazılır. | [dcl.init.general]/14 (n4861 [dcl.init]/15). | doğru |
| 0ff64d3b | cümle | İsmi yanıltıcıdır: ortada mutlaka bir kopyalama olmaz. | [dcl.init.general]/16.6.1 ve /16.6.3: C++17'den beri dönüşümün ürettiği prvalue nesneyi doğrudan kurar. | doğru |
| b9381bbc | kod | 1 satır, ilki: `Myclass mx = 10;` | Derlendi. | uygun |
| c1f8b892 | cümle | Aynı ilk değer verme eşittir yazılmadan da olur: bir fonksiyona argüman geçirmek ve bir fonksiyondan değer döndürmek de *copy-initialization*'dır. | [dcl.init.general]/14, [expr.call]/7, [stmt.return]/2; n4861 aynı. Liste eksiksiz olduğunu söylemiyor. | doğru |
| c199f38f | cümle | *Direct-initialization*'dan en önemli farkı şudur: **`explicit` kurucu işlevler bu yazımda devreye giremez.** | [over.match.copy]/1.1 ve [over.match.ctor]/1: yalnızca dönüştüren kurucu işlevler aday; [class.conv.ctor]/1–2. n4861 aynı. | doğru |
| a6ec60a7 | cümle | Kurucu işlev `explicit` ise bu satır sentaks hatası verir (Kısım 12.13). | [over.match.copy]/1.1, [dcl.init.general]/16.6.3; test: `=`, argüman ve dönüş değeri iki derleyicide hata. | doğru |
| a64c958f | cümle | Bu yüzden `explicit` olmayan tek parametreli kurucu işlevlerin yol açtığı istenmeyen dönüşümler tipik olarak bu yazımda, özellikle argüman geçirirken ortaya çıkar. | [class.conv.ctor]/1 ve örneği, [over.match.copy]/1.1. | doğru |
| 3ab5cc1a | atıf | Cilt I, Kısım 12.13 | 12.13 dönüştüren kurucu işlevi ve explicit'i anlatıyor. | uygun |
| 144e29b9 | başlık | 3.5 Copy-initialization | Terimin sözlükte olmaması 3.1 başlığında yazıldı. | uygun |

## 3.6 Direct-list-initialization

`cilt-1-temel/kisim-03-ilk-deger-verme/03-06-direct-list-initialization.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4f951243 | cümle | Küme parantezi ve içinde değer kullanılır. | [dcl.init.list]/1; boş küme parantezi 3.3'te ayrı. | doğru |
| 2ffe56dd | cümle | C++11 ile geldi ve üstünlükleri vardır. | N2672 ve n3337 [dcl.init.list] (C++11); üstünlükleri 3.7–3.9'da. | doğru |
| 1612dddb | kod | 2 satır, ilki: `Myclass mx{10};` | Derlendi; v üç elemanlı. | uygun |
| 1b7e2344 | başlık | 3.6 Direct-list-initialization | Terimin sözlükte olmaması 3.1 başlığında yazıldı. | uygun |

## 3.7 Daraltıcı dönüşüm

`cilt-1-temel/kisim-03-ilk-deger-verme/03-07-daraltici-donusum.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 772d4444 | cümle | Küme parantezinin en önemli üstünlüğü budur. | Değerlendirme; 3.7'nin kendisi gerekçesi. | uygun |
| b349016a | cümle | **Daraltıcı dönüşümlere** *(narrowing conversion)* **izin vermez.** | [dcl.init.list]/3 (3.4, 3.7, 3.8, 3.9), /5, /7; n4861 aynı. | doğru |
| fb379682 | kod | 10 satır, ilki: `int a = 3.14;      // geçerli, a = 3 — bilgi sessizce kayboldu` | [conv.fpint]/1, [conv.integral]/3 (C++20'den beri modulo 2^N, tanımsız değil), [basic.fundamental]/7, [dcl.init.list]/7. Olumlu ve olumsuz satırlar C++20/23, iki derleyicide beklendiği gibi. | uygun |
| fc4556a0 | cümle | Daraltıcı dönüşüm, standardın tek tek saydığı dönüşümlerden biridir; başlıcaları şunlardır: **gerçek sayı türünden** *(floating-point type)* tamsayıya; geniş bir gerçek sayı türünden dar olana (`long double`'dan `double`'a, `double`'dan `float`'a); tamsayıdan gerçek sayıya; hedef türün kaynak türün bütün değerlerini tutamadığı tamsayı dönüşümleri. | [dcl.init.list]/7.1-7.4; n4950 /7.2 kuralı dönüşüm derecesiyle yazar, verilen örnekler aynı kalır. Test: beş dönüşüm de iki derleyicide hata. | doğru |
| f9267c09 | cümle | Gerçek sayıdan tamsayıya dönüşüm her zaman daraltıcıdır. | [dcl.init.list]/7.1: istisnası yok (n4861, n4950). | doğru |
| 8f4bc81d | cümle | Listedeki diğer üç dönüşümde kaynak bir sabit ifadeyse (Kısım 6.5) dönüşüm, değere bağlı olarak daraltıcı sayılmayabilir: gerçek sayılar arasında değerin tam gösterilemese de hedef türün aralığında olması yeterlidir; tamsayılarda ve tamsayıdan gerçek sayıya dönüşümde değerin hedef türde tam gösterilmesi gerekir. | [dcl.init.list]/7.2, /7.3, /7.4.2. Eksik olan bit alanı istisnası iki cümle sonra eklenmiş. | doğru |
| 7c41aa4d | cümle | `char c3{65};` ve `float f{0.1};` geçerlidir. | [dcl.init.list]/7.2 ve /7.4: 65 her char'da gösterilir, 0.1 float aralığında; derlendi. | doğru |
| 0d8da49c | cümle | Tamsayı dönüşümlerinin bir istisnası daha vardır: kaynak, bildirildiği türden daha az bit kaplayan bir **bit alanıysa** *(bit-field)* (Kısım 12.11) ve hedef tür bu bit alanının tutabileceği bütün değerleri tutabiliyorsa dönüşüm, sabit ifade olmasa da daraltıcı değildir. | N4950 [dcl.init.list]/7.4.1; CWG 2627 (kusur raporu olarak kabul, Kasım 2022), N4861 metninde yok. İki derleyici C++20 ve C++23'te kabul etti. | doğru |
| fa66ab12 | cümle | Küme parantezi daraltıcı dönüşüm hatalarını derleme zamanına taşır. | [dcl.init.list]/3: gereken dönüşüm daraltıcıysa program sentaks hatalıdır. | doğru |
| a8534c69 | cümle | Göstericiden `bool`'a dönüşüm de daraltıcıdır; kaynağın sabit ifade (Kısım 6.5) olması bunu değiştirmez: | [dcl.init.list]/7.5: sabit ifade istisnası yok; n4861'de de var (P1957R2, kusur raporu). | doğru |
| eb60f614 | kod | 7 satır, ilki: `int x = 5;` | [conv.bool]/1, [dcl.init.list]/7.5; b2 ve b4 iki derleyicide C++20/23'te hata, b1 ve b3 geçerli. | uygun |
| 04f7ba86 | atıf | Cilt I, Kısım 6.5 | 6.5 derleme zamanında bilinen değeri ve sabit ifade gerektiren yerleri anlatıyor. | uygun |
| d8bcbf63 | atıf | Cilt I, Kısım 12.11 | 12.11 içinde Bit alanları alt başlığı var. | uygun |
| 35d158e5 | başlık | 3.7 Daraltıcı dönüşüm | Giderildi: bit alanı 3.7'de bit-field karşılığıyla tanıtılıyor, sözlük de 3.7'yi gösteriyor. | uygun |

## 3.8 Most vexing parse

`cilt-1-temel/kisim-03-ilk-deger-verme/03-08-most-vexing-parse.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 31547648 | cümle | Varsayılan kurucu işlevle değişken tanımlarken **boş normal parantez kullanmayın.** | Öneri; gerekçesi hemen altta. | uygun |
| 164a60be | kod | 3 satır, ilki: `Myclass mx();      // nesne DEĞİL — parametresiz fonksiyon bildirimi` | [dcl.init.general]/16.4 Not 6; decltype ile sınandı: mx fonksiyon, my ve mz nesne. | uygun |
| 77fa4c35 | cümle | Değişken tanımında boş normal parantez bir ilk değer verme ifadesi sayılmaz; bu yüzden ilk satır, geriye `Myclass` döndüren `mx` adlı bir fonksiyonun bildirimidir. | [dcl.init.general]/16.4 Not 6: () initializer sözdiziminde yok, X a(); fonksiyon bildirimidir; n4861 [dcl.init]/11 notu aynı. | doğru |
| 0d9fe123 | cümle | Ayrıca standardın şu kuralı vardır: bir yazım hem bildirim hem ifade olarak okunabiliyorsa, standart onu bildirim sayar. | [stmt.ambig]/1, [dcl.ambig.res]/1; n4861 aynı. CWG1223/P2915R0 (DR) yalnızca auto'suz sondan yazılan dönüş türünü dışarıda bırakıyor; burada yanıltmıyor. | doğru |
| e57a7fd1 | cümle | Bu kuralın en bilinen tuzağına **en can sıkıcı ayrıştırma** *(most vexing parse)* denir: | [dcl.ambig.res]/1 örneği `S x(int());`; adı standartta yok, cppreference (direct initialization) aynı kuralı bu adla anıyor. | doğru |
| d6a5d04c | kod | 4 satır, ilki: `struct Diger { };` | [dcl.ambig.res]/1; decltype ile sınandı: mx, Kutu(Diger(*)()) türünden fonksiyon; my nesne. | uygun |
| bd84bb82 | cümle | Buradaki `Diger()` geçici bir nesne olarak değil, bir parametre türü olarak okunur: `mx` bir fonksiyon bildirimidir. | [dcl.ambig.res]/1 ve [dcl.fct]/5: parametre fonksiyon türündedir, göstericiye dönüşür; decltype ile doğrulandı. | doğru |
| 28e5c059 | cümle | Küme parantezi iki tuzaktan da korur. | [dcl.ambig.res]/1 Not 1 (list-initialization ile kaçınılır), [dcl.init.list]/3.5. | doğru |
| df11316f | başlık | 3.8 Most vexing parse | Terim sözlükte ve İngilizcesiyle tanıtılmış. | uygun |

## 3.9 Hangisini kullanmalı

`cilt-1-temel/kisim-03-ilk-deger-verme/03-09-hangisini-kullanmali.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6fa8fe3f | cümle | **Varsayılan tercihiniz küme parantezi olsun.** Daraltıcı dönüşümü engeller, en can sıkıcı ayrıştırmadan korur ve bütün türler için aynı biçimde çalışır. | [dcl.init.list]/3 her tür için tanımlı, daraltıcı dönüşüm hatadır; küme parantezi parametre bildirimi olarak okunamaz (test: K my{D()} nesne). std::initializer_list ve auto istisnaları hemen ardından veriliyor. | doğru |
| e754831d | cümle | İki istisnası vardır. | Öneriye iki istisna; ikisi de altta anlatılıyor. | uygun |
| 26c8864f | cümle | **`std::initializer_list` alan kaplar.** `std::initializer_list`, küme parantezi içindeki değerleri taşıyan standart kütüphane türüdür (Kısım 23.27); kaplar Kısım 23.4'te anlatılır. | [support.initlist]: <initializer_list>'te sınıf şablonu, listedeki değerlerin dizisine erişim sağlar. "Taşıyan" sadeleştirme; elemanların sahibi olmadığı 23.27'de. | doğru |
| c578d7e8 | cümle | İlk parametresi `std::initializer_list` olan ve varsa öteki parametrelerinin hepsi varsayılan argümanlı (Kısım 7) bir kurucu işlev, küme parantezli ilk değer vermede öteki kurucu işlevlere tercih edilir; yeter ki değerler listenin eleman türüne dönüştürülebilsin (dönüşüm daraltıcı olsa bile; o zaman sentaks hatasıdır, Kısım 3.7). | [dcl.init.list]/2 (tanım, varsayılan argüman koşulu), [over.match.list]/1.1–1.2, [over.ics.list]/5 (örtülü dönüşüm), [dcl.init.list]/3.7 (daraltma seçimden sonra hata); n4861 aynı, CWG2137/2638 ile uyumlu. Test: (double) ve initializer_list<int> varken P{1.5} hata; int→std::string olmayınca öteki kurucu işlev seçiliyor. | doğru |
| ca7bbf99 | cümle | `std::vector`'ün böyle bir kurucu işlevi vardır. | [vector.overview]/2: vector(initializer_list<T>, const Allocator& = Allocator()); n4861 aynı. | doğru |
| b8bc6339 | cümle | Sınıfın varsayılan kurucu işlevi (Kısım 12.8) varsa boş küme parantezi bu önceliğin dışındadır: varsayılan kurucu işlev çağrılır. | [dcl.init.list]/3.5, [over.match.list]/1.1. Koşul (varsayılan kurucu işlev varsa) da doğru: yoksa liste kurucu işlevi seçiliyor; test edildi. | doğru |
| 11a14fa3 | kod | 3 satır, ilki: `std::vector<int> v1(10, 5);    // 5 değerli 10 eleman` | [vector.cons]/7, [over.match.list]/1; boyut ve değerler assert ile sınandı. | uygun |
| 4f33c261 | cümle | Kaplarda boyut belirtirken normal parantez kullanın. | Öneri; yukarıdaki kuraldan çıkıyor. | uygun |
| e66df13d | cümle | **`auto` ile birlikte.** `auto x{1};` ile `auto x = {1};` farklı türler üretir; ilki `int` (C++17'den itibaren), ikincisi `std::initializer_list<int>`'tir. | [dcl.type.auto.deduct]/2–3; değişiklik n4659 [diff.cpp14.dcl.dcl]: C++17'den itibaren int; is_same ile sınandı. | doğru |
| 8558741c | cümle | `auto` ile küme parantezi yerine eşittir ve tek değer yazın: `auto x = 1;` (Kısım 4.5). | Öneri; 4.5 ile aynı. | uygun |
| 3cf0dbe9 | atıf | Cilt I, Kısım 23.27 | 23.27 std::initializer_list'i anlatıyor. | uygun |
| 153107c7 | atıf | Cilt I, Kısım 23.4 | 23.4 kapları anlatıyor. | uygun |
| 1ff13478 | atıf | Cilt I, Kısım 7 | Kısım 7 varsayılan argümanlar. | uygun |
| 222336e9 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşüm. | uygun |
| 3e9e4135 | atıf | Cilt I, Kısım 12.8 | 12.8 varsayılan kurucu işlevi anlatıyor. | uygun |
| dab1263f | atıf | Cilt I, Kısım 4.5 | 4.5 aynı kuralı anlatıyor. | uygun |
| 1ec7f1cc | başlık | 3.9 Hangisini kullanmalı | Cümle artık en can sıkıcı ayrıştırma diyor; İngilizce terim dosyada geçmiyor, 3.8'deki tanıtım ve sözlükle uyumlu. | uygun |

## 3.10 Bileşik nesnelere ilk değer verme

`cilt-1-temel/kisim-03-ilk-deger-verme/03-10-bilesik-nesnelere-ilk-deger-verme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4591508c | cümle | Kullanıcının bildirdiği kurucu işlevi olmayan, veri elemanları `public` (Kısım 12.3) olan sade yapılar **bileşik tür** *(aggregate)* sayılır ve küme parantezi içinde eleman eleman ilk değer alabilir. | [dcl.init.aggr]/1, /3–4; n4861 ve n4950 aynı (C++23 yalnızca yeniden düzenledi, CWG2610). "Sade yapılar" sınırı ve tam koşullara atıf (II 16.6) var. | doğru |
| fb54f276 | kod | 3 satır, ilki: `struct Nokta { int x; int y; };` | [dcl.init.aggr]/5.2: n2.y == 0; test edildi. | uygun |
| 01b6a02c | cümle | Yazılmayan elemanlar, sınıf içi ilk değerleri (Kısım 12.11) varsa onu, yoksa (referans değillerse, Kısım 8) boş küme parantezinden ilk değer alır; yerleşik türlerde bu sıfırdır. | [dcl.init.aggr]/5: önce sınıf içi ilk değer, yoksa ve referans değilse boş küme parantezi. Test edildi; referans eleman yazılmazsa hata. | doğru |
| 91ab852b | cümle | Sınıf içi ilk değeri olmayan bir referans elemanını yazmamak sentaks hatasıdır. | [dcl.init.aggr]/5.3; test: hata, sınıf içi ilk değerle geçerli. | doğru |
| 0c737851 | cümle | Bileşik tür olmanın tam koşulları ve C++17/20 ile değişen kuralları için: **Cilt II, Kısım 16.6.** | 16.6 tam koşulları ve C++17/C++20 değişikliklerini anlatıyor. | uygun |
| ab94a928 | atıf | Cilt I, Kısım 12.3 | 12.3 public'i anlatıyor. | uygun |
| 610be90f | atıf | Cilt I, Kısım 12.11 | 12.11 sınıf içi ilk değeri anlatıyor. | uygun |
| e38cf4d2 | atıf | Cilt I, Kısım 8 | Kısım 8 referanslar. | uygun |
| f9d258cc | atıf | Cilt II, Kısım 16.6 | 16.6 bileşik türlerin tam koşulları. | uygun |
| 86c3d977 | başlık | 3.10 Bileşik nesnelere ilk değer verme | "bileşik tür (aggregate)" ve "sınıf içi ilk değer" İngilizcesiyle tanıtılmış, sözlükte var. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — e3a07982: örtülü kurucu işlev yerleşik türden elemana değer vermez

`trivial` denetimi kuralı gösterir: örtülü kurucu işlev hiçbir şey yapmaz, bu yüzden otomatik
ömürlü `Nokta n;` tanımında `n.x` belirsiz değerdedir ([class.base.init]/9.3). Değeri okumak
tanımsız davranış olduğundan örnek okumaz.

```cpp
#include <type_traits>

struct Nokta { int x; int y; };
static_assert(std::is_trivially_default_constructible_v<Nokta>);

constexpr Nokta n;      // sentaks hatası
constexpr Nokta m{};
static_assert(m.x == 0);
```

### Test 2 — 8f4bc81d: bit alanından daraltma sayılmayan dönüşüm

CWG 2627, [dcl.init.list]/7.4.1: genişliği hedef türe sığan bit alanı için dönüşüm daraltma
değildir.

```cpp
struct Ayar { unsigned kip : 3; unsigned tam; };

void dene(Ayar a)
{
    int k{a.kip};
    int t{a.tam};      // sentaks hatası
    (void)k;
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 26c8864f | **`std::initializer_list` alan kaplar.** `std::initializer_list`, küme parantezi içindeki değerleri taşıyan standart kütüphane türüdür (Kısım 23.27); kaplar Kısım 23.4'te anlatılır. |  doğru |
| a6ec60a7 | Kurucu işlev `explicit` ise bu satır sentaks hatası verir (Kısım 12.13). |  doğru |
| 965b3aed | `int()` gibi bir ifadede boş normal parantez de value-initialization yapar; değişken tanımında ise boş normal parantez değişken değil fonksiyon bildirir (Kısım 3.8). |  doğru |
| e57a7fd1 | Bu kuralın en bilinen tuzağına **en can sıkıcı ayrıştırma** *(most vexing parse)* denir: |  doğru |
| a8534c69 | Göstericiden `bool`'a dönüşüm de daraltıcıdır; kaynağın sabit ifade (Kısım 6.5) olması bunu değiştirmez: |  doğru |
| 33eba4bb | Yazılmayan elemanlar, **sınıf içi ilk değerleri** *(default member initializer)* (Kısım 12.11) varsa onu, yoksa (referans değillerse, Kısım 8) boş küme parantezinden ilk değer alır; yerleşik türlerde bu sıfırdır. |  doğru |
| c199f38f | Direct-initialization'dan en önemli farkı şudur: **`explicit` kurucu işlevler bu yazımda devreye giremez.** |  doğru |
| 4591508c | Kullanıcının bildirdiği kurucu işlevi olmayan, veri elemanları `public` (Kısım 12.3) olan sade yapılar **bileşik tür** *(aggregate)* sayılır ve küme parantezi içinde eleman eleman ilk değer alabilir. |  doğru |
| f9267c09 | Gerçek sayıdan tamsayıya dönüşüm her zaman daraltıcıdır. |  doğru |
| 0ff64d3b | İsmi yanıltıcıdır: ortada mutlaka bir kopyalama olmaz. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-03.md`'deki 25 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
