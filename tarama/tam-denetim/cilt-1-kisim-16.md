# Tam denetim — Cilt I Kısım 16

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-15-16)

`gecisler/cilt-1-temel/kisim-15-16.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d8384506 | cümle | Program büyüdükçe isimlerin yönetimi ayrı bir sorun hâline gelir: uzun tür isimleri okunmaz olur, farklı kütüphanelerden gelen aynı isimler çakışır. | Konuya giriş; normatif iddia yok. | uygun |
| 05202e4c | cümle | Bu bölüm bu iki soruna karşılık gelen iki aracı ele alıyor: tür eş isimleri ve isim alanları. | Kısmın içeriğini doğru özetliyor (16.1; 16.2-16.6). | uygun |
| d9bf44b9 | cümle | Kısım 2.3'te kurulan isim arama kuralları da burada, argümana bağlı isim arama ile genişliyor. | [basic.lookup.argdep]/1 (N4861, N4950): ADL, nitelenmemiş aramanın sonucuna eklenir; 2.3 de 16.5'e gönderiyor. | doğru |
| 9e3955d3 | atıf | Cilt I, Kısım 2.3 | 2.3 "İsim arama" bu kuralları kuruyor ve ADL için 16.5'e gönderiyor. | uygun |

## Kısım 16 — Tür Eş İsimleri ve İsim Alanları

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7ef7998b | atıf | Cilt I, Kısım 16 | Geçişin yer alacağı kısım var, başlığı aynı. | uygun |
| 0b004fe3 | başlık | Kısım 16 — Tür Eş İsimleri ve İsim Alanları | Terimler sözlükteki karşılıklarla aynı. | uygun |

## 16.1 Tür eş isimleri

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-01-tur-es-isimleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6d187f9b | cümle | Var olan bir türe ikinci bir isim vermenin iki yazımı vardır. | [dcl.typedef]/1-2: typedef-name yalnızca typedef belirleyicisiyle ya da alias-declaration ile tanıtılır. | doğru |
| 95b7f237 | cümle | Bu ikinci isme **tür eş ismi** *(type alias)* denir. | [dcl.typedef]/1: typedef-name başka bir türün eş anlamlısıdır (synonym). Terim sözlükte: type alias, ilk geçiş 16.1. | doğru |
| 12b44b13 | kod | 2 satır, ilki: `typedef unsigned long ulong;       // C'den gelen yazım` | İki bildirim aynı kapsamda birlikte geçerli (aynı türe yeniden bildirim); is_same_v ile sınandı, iki derleyici, C++20/23. | uygun |
| 56379522 | cümle | İkisi de aynı işi yapar. | [dcl.typedef]/2: alias-declaration ile tanıtılan isim, typedef ile tanıtılmış gibi aynı anlamı taşır. Şablon farkı hemen ardından söyleniyor. | doğru |
| 7d848cf0 | cümle | `using` yazımı iki yerde açıkça üstündür. | Yazarın değerlendirmesi; iki gerekçe ayrı maddelerde denetlendi. | uygun |
| 7c031ab3 | cümle | **Fonksiyon göstericisi ve dizi türlerinde okunabilir.** `typedef`'te tür ismi, bildirilen değişken gibi yazılır ve eş isim ortada kalır: | [dcl.typedef]/1: isim bildirimcinin (declarator) içindedir; /2: alias-declaration'da using'den hemen sonradır. | doğru |
| 2b6d02f1 | kod | 4 satır, ilki: `typedef void (*Geri)(int, int);        // Geri nerede?` | Dört satır birlikte derlendi; typedef ve using çiftleri aynı türü adlandırıyor (iki derleyici, C++20/23). | uygun |
| 8dbfee94 | cümle | **Şablonlaştırılabilir.** `typedef` ile şablon yazılamaz, `using` ile yazılabilir (şablonlar Kısım 22'de anlatılır). | [temp.pre]/2.5: şablon bildirimi alias-declaration olabilir; typedef listede yok. Test: template<class T> typedef ... iki derleyicide sentaks hatası. | doğru |
| ec9a9bea | cümle | Bu konu Cilt II, Kısım 4.10'da. | Cilt II 4.10 eş isim şablonlarını anlatıyor ve 16.1'e geri gönderiyor. | uygun |
| 22e1398b | cümle | Yeni kodda `using` kullanın. | Öneri. | uygun |
| 26d05535 | cümle | `typedef`, mevcut kodu okuyabilmek için bilmeniz gereken bir yazımdır. | Öneri; iddia yok. | uygun |
| 3c966a56 | cümle | Tür eş ismi **yeni bir tür oluşturmaz.** | [dcl.typedef]/1 (typedef-name yeni bir tür tanıtmaz) ve /2 (using için de aynı). | doğru |
| dc5b8820 | cümle | `ulong` ile `unsigned long` aynı türdür; *function overloading*'de ayırt edici değildir. | [dcl.typedef]/1; [over.load]/3.1 (N4861), [basic.scope.scope]/4.3.1 (N4950). Test: void f(ulong){} ile void f(unsigned long){} yeniden tanım hatası. | doğru |
| 7651f5e7 | atıf | Cilt I, Kısım 22 | Kısım 22 şablonları anlatıyor. | uygun |
| dc5a8053 | atıf | Cilt II, Kısım 4.10 | Cilt II 4.10 "Eş isim ve değişken şablonları". | uygun |
| 4ad40da2 | başlık | 16.1 Tür eş isimleri | Terim sözlükte ve ilk geçişte İngilizcesiyle tanıtılmış. | uygun |

## 16.2 İsim alanları

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-02-isim-alanlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 302cca31 | cümle | Büyük projelerde ve kütüphanelerde aynı ismin farklı anlamlarda kullanılması kaçınılmazdır. | Gerekçe cümlesi; normatif iddia yok. | uygun |
| ef9f26e6 | cümle | **İsim alanı** *(namespace)*, isimleri gruplayarak çakışmayı önler. | [basic.namespace]/1 ([basic.namespace.general]/1): isim alanı, üyelerine ismiyle erişilen isteğe bağlı isimli bir varlık/bildirim bölgesidir; farklı alanlardaki aynı isimler ayrı varlıklardır ([basic.scope.namespace]). | doğru |
| 3a601904 | kod | 6 satır, ilki: `namespace grafik {` | Derlendi ve çalıştırıldı (iki derleyici, C++20/23). | uygun |
| 919d3137 | cümle | İsim alanları iç içe yazılabilir. | [namespace.def]/3. | doğru |
| 2e10e556 | cümle | C++17 bunun için kısa bir yazım ekledi: | nested-namespace-definition N4659 [namespace.def] dilbilgisinde var, N4140'ta yok; N4230. | doğru |
| b7e750ea | kod | 1 satır, ilki: `namespace a::b::c { /* ... */ }      // C++17` | Derlendi (iki derleyici, C++20/23). | uygun |
| d309231c | cümle | Aynı isim alanı **birden fazla yerde açılabilir**; parçalar birleşir. | [basic.namespace]/1: tanım bir ya da birkaç çeviri biriminde parçalara bölünebilir; [namespace.def]/2: sonraki tanım öncekini genişletir. | doğru |
| 5d539b55 | cümle | Standart kütüphane de bu şekilde, `std` isim alanını onlarca başlık dosyasına dağıtarak çalışır. | [contents], [headers]: kütüphane adları std içinde, başlıklara dağılmıştır. Eski sorun hemen ardından gelen cümleyle (std açılıp bildirim eklenemez) giderildi ([namespace.std]/1-2). | doğru |
| 812ff5fe | cümle | Ama `std`'yi siz açıp içine kendi bildirimlerinizi ekleyemezsiniz: standardın açıkça izin verdiği durumlar dışında (ör. standardın yasaklamadığı bir sınıf şablonunu, şablonun gereklerine uyarak kendi türünüz için özelleştirmek; Cilt II, Kısım 14.7) bu, tanımsız davranıştır. | [namespace.std]/1-2 (iki sürüm): std içine bildirim ya da tanım eklemek aksi belirtilmedikçe tanımsızdır; açıkça yasaklanmamış sınıf şablonu, program tanımlı türe bağlı ve asıl şablonun gereklerini karşılayan özelleştirmeyle genişletilebilir. | doğru |
| b8c7205c | cümle | İsim alanına **isim alanı eş ismi** *(namespace alias)* verilebilir: | [namespace.alias]/1-2. | doğru |
| 75c12278 | kod | 1 satır, ilki: `namespace gfx = grafik::ileri_seviye;` | Derlendi; grafik::ileri_seviye okura görünmeyen bağlamda tanımlı. | uygun |
| 34aa3605 | cümle | Dosyanın en dış kapsamında, hiçbir isim alanının içinde olmadan bildirilen isimler **global isim alanı** *(global namespace)* içindedir ve `::` ile nitelenebilir (bkz. Kısım 2.2). | [basic.namespace.general]/3 ve [basic.scope.namespace] (N4950), [basic.scope.namespace]/4 (N4861): en dış kapsam global isim alanının kapsamıdır; ::ad ile nitelenir ([namespace.qual], [basic.lookup.qual]). Test: ::gl. | doğru |
| 04344050 | cümle | Yerel değişkenler ve sınıf üyeleri global isim alanında değildir. | [basic.scope.block], [basic.scope.class]: bu isimler blok ve sınıf kapsamındadır; [basic.scope.namespace]. | doğru |
| ef0cddb8 | atıf | Cilt II, Kısım 14.7 | Cilt II, Kısım 14.7 std::hash özelleştirmesini ve iznin koşullarını (yasaklanmamış olmak, program tanımlı tür, şablonun gerekleri) anlatıyor. | uygun |
| 90181f94 | atıf | Cilt I, Kısım 2.2 | 2.2 global isim alanı kapsamını ve ::x yazımını anlatıyor. | uygun |
| a7f30d04 | başlık | 16.2 İsim alanları | Terim sözlükte; İngilizcesi ilk paragrafta. | uygun |

## 16.3 `using` bildirimi ve `using` direktifi

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-03-using-bildirimi-ve-using-direktifi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8174ac6d | cümle | İki ayrı araçtır ve karıştırılmaları yaygındır. | [namespace.udecl] ve [namespace.udir] ayrı yapılardır; yaygınlık yazarın gözlemi. | uygun |
| 3896122c | cümle | **`using` bildirimi** *(using declaration)* adını açıkça yazdığınız ismi mevcut kapsama taşır (C++17'den itibaren virgülle birden fazla isim yazılabilir): | [namespace.udecl]/1 (N4861: bildirimleri bulunduğu bildirim bölgesine tanıtır; N4950/2: isim using bildiriminin kapsamında bağlanır). Virgüllü liste N4659 dilbilgisinde var, N4140'ta yok; P0195R2. | doğru |
| 91e2a6d9 | kod | 2 satır, ilki: `using std::cout;` | Derlendi (iki derleyici, C++20/23). | uygun |
| cc17196b | cümle | **`using` direktifi** *(using directive)* isim alanındaki bütün isimleri görünür kılar: | [namespace.udir]/2: isimler direktiften sonra, bulunduğu kapsamda kullanılabilir; /5: sonradan eklenenler de. | doğru |
| 89d5c699 | kod | 1 satır, ilki: `using namespace std;` | Geçerli yazım; [namespace.udir]. | uygun |
| cc17dab6 | cümle | **Başlık dosyasında isim alanı kapsamında (global ya da bir isim alanı içinde) `using namespace` direktifini asla kullanmayın.** Direktif bulunduğu kapsama isim eklemez, ama isim alanındaki bütün isimleri o kapsamda ve o kapsamdan yapılan aramalarda görünür kılar. | [namespace.udir]/2-3 (iki sürüm): direktif bulunduğu bildirim bölgesine üye eklemez, ama adları orada kullanılabilir kılar ve niteliksiz aramada en yakın ortak isim alanındaymış gibi görünürler. Öğüt kısmı normatif değil. | doğru |
| cb4fa717 | cümle | Global kapsamdaki direktiften, o başlığı dahil eden her dosya etkilenir; bir isim alanının içindeki direktiften (ör. `L` isim alanında `using namespace std;`), `L`'nin içindeki kod, ismi `L::cout` diye niteleyerek arayan kod ve kendi kapsamında `using namespace L;` yazan kod etkilenir. | [namespace.udir]/4 (geçişlilik) ve [namespace.qual] (n4861 /2, n4950 /1: ad bulunmazsa direktifle anılan isim alanlarına bakılır). L::c, L içi ve using namespace L durumları iki derleyicide sınandı; direktifsiz dış kod adı bulmadı. | doğru |
| ffb4d965 | cümle | Bu, isim alanlarının varlık sebebini ortadan kaldırır ve çözülmesi zor çakışmalara yol açar. | [namespace.udir]/6: iki isim alanında bulunan ve fonksiyon olmayan aynı ismin kullanımı sentaks hatasıdır; /7 çift anlamlı fonksiyonlar. Test: using namespace std ile global count. | doğru |
| 9599e5f9 | cümle | Kaynak dosyalarda ve fonksiyon gövdelerinde kullanımı kabul edilebilir, ama `using` bildirimi neredeyse her zaman daha iyidir: neyi getirdiğiniz koddan okunur. | Öneri; direktif blok kapsamında yazılabilir ([namespace.udir]/1). | uygun |
| 04097ad8 | başlık | 16.3 `using` bildirimi ve `using` direktifi | Terimler sözlükte; İngilizceleri ilk geçişte. | uygun |

## 16.4 İsimsiz isim alanları

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-04-isimsiz-isim-alanlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 53f2fd9c | cümle | İsim verilmeden açılan isim alanına **isimsiz isim alanı** *(unnamed namespace)* denir. | [namespace.def] unnamed-namespace-definition; [namespace.unnamed]/1. | doğru |
| 93c5112f | cümle | İçindeki isimler yalnızca o çeviri biriminden kullanılabilir; başka bir çeviri birimindeki aynı isimle çakışmaz. | [basic.link]/4, /4.7 (iç bağlantı) ve /2.3; [namespace.unnamed]/1. CWG 2872 (DR) sonucu değiştirmiyor: iç bağlantılı ismin bütün bildirimleri aynı çeviri birimindedir. | doğru |
| 90f0d47d | kod | 5 satır, ilki: `namespace {` | Derlendi ve çalıştırıldı (iki derleyici, C++20/23). | uygun |
| 3512e292 | cümle | C dilinde bu iş, değişken ve fonksiyonlara uygulanan `static` anahtar sözcüğüyle yapılır; `static` C++'ta da bu anlamda geçerlidir, ama isimsiz isim alanı önerilen yoldur. | C: N1570 6.2.2/3. C++: [basic.link]/3.1; static için "artık önerilmiyor" kaydını CWG 1012 C++11'de kaldırdı. Öneri: C++ Core Guidelines SF.22. | doğru |
| d2ebbd70 | cümle | Üstünlüğü, değişken ve fonksiyonların yanı sıra **türleri** (sınıflar, numaralandırmalar) de kapsayabilmesidir. | [basic.link]/4.3, 4.4, 4.7: isimsiz isim alanındaki sınıf ve numaralandırma iç bağlantılıdır; [dcl.stc]/4: static yalnızca değişken, fonksiyon, yapısal bağlama ve anonim birliğe uygulanır. | doğru |
| 8e16dda3 | cümle | Kullanım amacı, bir kaynak dosyaya ait yardımcı öğelerin dışarıya sızmasını ve bağlayıcı düzeyinde çakışmasını engellemektir. | [basic.link]/4.7: iç bağlantı; başka çeviri birimindeki aynı isim ayrı varlıktır ([basic.link]/8, N4950). | doğru |
| 39a4be25 | başlık | 16.4 İsimsiz isim alanları | Terim sözlükte ve ilk cümlede tanıtılmış. | uygun |

## 16.5 Argümana bağlı isim arama

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-05-argumana-bagli-isim-arama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1f413fbf | cümle | Aşağıdaki kod niçin derlenir? | Soru cümlesi. | uygun |
| cefa20a0 | kod | 3 satır, ilki: `std::string s1, s2;` | using olmadan derlendi ve çalıştırıldı (iki derleyici, C++20/23); [string.op.plus], [string.io]. | uygun |
| 0d0704d6 | cümle | `std::operator+` ve `std::getline`, `std` isim alanının içindedir ama nitelenmeden kullanılmışlardır. | [string.op.plus], [string.io]: ikisi de std içinde bildirilir ([contents]/2). | doğru |
| a2133b06 | cümle | Çalışmalarının sebebi argümana bağlı isim arama (ADL) mekanizmasıdır. | [basic.lookup.argdep], [over.match.oper]/3.2: operator+ ve getline std isim alanında argüman türleri sayesinde bulunur. ADL terimi Kısım 9.3te İngilizcesiyle tanıtılmış. | doğru |
| 521947e4 | cümle | Kural şudur: nitelenmemiş bir fonksiyon çağrısında ve operatör ifadelerinde, isim yalnızca normal kapsamlarda değil, **argümanların türlerinin ait olduğu isim alanlarında da** aranır. | Giderildi: hemen ardından gelen paragraf ADLnin yapılmadığı üç durumu, önceki cümle taban sınıf ve şablon argümanlarını ekliyor. Dayanak [basic.lookup.argdep] (n4861 /1-3, n4950 /1-4) ve [over.match.oper]/3.2. | doğru |
| 8a71ca9a | cümle | Argümanın türü bir sınıfsa taban sınıflarının (Kısım 17), bir şablondan üretilmişse (Kısım 22) tür olan şablon argümanlarının isim alanları da buna dahildir. | [basic.lookup.argdep] n4861 /2.2, n4950 /3.2: doğrudan ve dolaylı taban sınıflar ile tür şablon argümanlarının ilişkili isim alanları kümeye girer. İkisi de iki derleyicide sınandı. | doğru |
| 8fc70aa5 | cümle | Bu ek arama her nitelenmemiş fonksiyon çağrısında yapılmaz. | [basic.lookup.argdep] n4861 /3, n4950 /1: niteliksiz arama belirli bildirimleri bulursa argümana bağlı arama yapılmaz ya da boş küme verir. | doğru |
| ca936f5d | cümle | Normal arama bir sınıf üyesi, blok içinde yazılmış bir fonksiyon bildirimi (`using` bildirimi bunun dışındadır) ya da fonksiyon veya fonksiyon şablonu olmayan bir şey (ör. bir değişken) bulursa argümanların isim alanlarına bakılmaz. | [basic.lookup.argdep] n4861 /3.1-3.3, n4950 /1.1-1.3: üç durum ve using bildirimi istisnası metinle aynı. Üye, yerel bildirim ve değişken durumları iki derleyicide sentaks hatası verdi. | doğru |
| d8821eac | cümle | Örneğin `swap` adlı bir üye fonksiyonun içinden, gövdede `using std::swap;` gibi bir bildirim yokken nitelenmeden yazılan `swap(a, b)`, argümanların isim alanındaki `swap`'i bulmaz. | [basic.lookup.argdep] n4861 /3.1, n4950 /1.1: sınıf üyesi bulununca ADL yapılmaz. Üye swap içinden swap(a, b) iki derleyicide derlenmedi, using std::swap; eklenince N::swap çağrıldı. | doğru |
| ad4e3a9d | cümle | Operatör ifadelerinde ise sınıfın üye operatör fonksiyonları bu aramayı engellemez. | [over.match.oper]/3.2 (iki sürüm): üye olmayan adaylar aranırken bütün üye fonksiyonlar yok sayılır. Üye operator+ içinden a + b iki derleyicide N::operator+ fonksiyonunu buldu. | doğru |
| 49d053c6 | cümle | `std::cin`'in türü `std::istream` olduğu için `getline` ismi `std` isim alanında da aranır ve bulunur. | [narrow.stream.objects] istream cin; [istream.syn] istream = basic_istream<char>, std içinde; [basic.lookup.argdep]/2.2 (N4950 /3.2, /4). | doğru |
| 4fe46d70 | cümle | Argüman yerleşik bir türdense ya da yerleşik türden bir göstericiyse, ADL'in bakacağı bir isim alanı yoktur. | [basic.lookup.argdep]/2.1 ve 2.4 (N4950 /3.1, 3.4): temel türün ilişkili kümesi boştur, gösterici U*'ınki U'nunkidir. Öteki argümanların katkısı ayrı hesaplanır; cümle yalnızca o argümandan söz ediyor. | doğru |
| f0e056bc | cümle | Bu yüzden `std::vector<int> v;` için `sort(v.begin(), v.end())` yazımının derlenmesi garanti değildir (`v.begin()` ve `v.end()`, öğelerin konumunu gösteren, göstericiye benzer nesneler, yani iteratör döndürür; `std::sort` bu aralığı sıralar; bkz. Kısım 23.2 ve 23.7): `std::vector`'ün iteratör türü gerçeklemeye bağlıdır ve `int*` olabilir. | [vector.overview]: iterator = implementation-defined; göstericiler iteratördür ([iterator.requirements.general]; "pointer to int" örneği /Note 3), [container.reqmts]/6. Test: int* ile nitelenmemiş sort iki derleyicide bulunmadı. | doğru |
| 1821657d | cümle | `std::sort` yazın. | Öneri. | uygun |
| 740b2f8c | cümle | ADL olmasaydı, başka bir isim alanında bildirilmiş bir operatör fonksiyonunu `a + b` biçiminde kullanmak için önce bir `using` bildirimi ya da direktifi gerekirdi; yoksa her seferinde `std::operator+(a, b)` gibi bir fonksiyon çağrısı yazardınız, çünkü operatör ifadesine isim alanı yazılamaz. | [over.match.oper]/3.2: üye olmayan adaylar nitelenmemiş aramayla bulunur, ifadede niteleme yeri yoktur; using bildirimi operator-function-id alabilir ([namespace.udecl], unqualified-id). std::operator+(a, b) derlendi. | doğru |
| 540e0086 | cümle | ADL, operatörlerin nitelenmeden yazılabilmesini sağlar (bkz. Kısım 14.4). | [over.match.oper]/3.2 nitelenmemiş aramayı [basic.lookup.argdep] ile yapar. | doğru |
| eed21dee | cümle | İki ek nokta. | Bağlayıcı cümle. | uygun |
| 585d1c4f | cümle | Sınıf içinde `friend` olarak bildirilen fonksiyonların isimleri de, argümanlardan biri o sınıf türündeyse, ADL yoluyla bulunur; operatör fonksiyonlarını sınıf içinde `friend` olarak tanımlamak bu sayede mümkündür (bkz. Kısım 12.16 ve 14.4). | [class.friend]/6-7; [basic.lookup.argdep]/4.3 (N4861), /4.2 (N4950). Test: sınıf içinde tanımlı friend operator+ a + b ile bulunuyor, ::h(a) ile bulunmuyor. | doğru |
| e36887af | cümle | Ve ADL, *function overloading*'in aday listesini genişletir; Kısım 9.3'teki birinci aşamanın bir parçasıdır. | [over.call.func]/3 adayları [basic.lookup]'ın (ADL dahil) bulduklarıdır; 9.3'ün 1. adımı bunu söylüyor. | doğru |
| f1b15dca | cümle | ADL'i şablonlarla birlikte kullanan bir deyim: **Cilt II, Kısım 14.4.** | Cilt II 14.4 "ADL Fallback" başlığı deyimi anlatıyor. | uygun |
| 69536910 | atıf | Cilt I, Kısım 17 | Kısım 17 (17.1) taban sınıfı tanıtıyor. | uygun |
| 269ea555 | atıf | Cilt I, Kısım 22 | Kısım 22 şablonları, sınıf şablonlarını ve tür parametrelerini (22.1-22.4) anlatıyor. | uygun |
| 8d03501e | atıf | Cilt I, Kısım 23.2 | 23.2 iteratörleri ve begin/end'i anlatıyor. | uygun |
| 945dda4a | atıf | Cilt I, Kısım 23.7 | 23.7 algoritmaları ve std::sort'u anlatıyor. | uygun |
| 2e362d90 | atıf | Cilt I, Kısım 14.4 | 14.4 friend ve ADL bağlantısını anlatıyor. | uygun |
| 7aa0e62d | atıf | Cilt I, Kısım 12.16 | 12.16 friend isminin ADL ile bulunmasını anlatıyor. | uygun |
| 32c549ba | atıf | Cilt I, Kısım 9.3 | 9.3'ün birinci aşaması isim arama; ADL adaylarını ve 16.5'i anıyor. | uygun |
| de402e44 | atıf | Cilt II, Kısım 14.4 | Cilt II 14.4, 16.5'e geri gönderen ADL Fallback deyimini içeriyor. | uygun |
| 170fea98 | başlık | 16.5 Argümana bağlı isim arama | Terim sözlükte; İngilizcesi ve kısaltması ilk geçişte. | uygun |

## 16.6 `inline` isim alanları

`cilt-1-temel/kisim-16-tur-es-isimleri-ve-isim-alanlari/16-06-inline-isim-alanlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 905ad63d | cümle | **`inline` isim alanı** *(inline namespace)* içindeki isimler, çoğu bakımdan dıştaki isim alanına aitmiş gibi kullanılabilir. | [namespace.def]/7 (N4861), [namespace.def.general]/6 (N4950): "in most respects as though they were members of the ... enclosing namespace". | doğru |
| 45d1a7e6 | kod | 10 satır, ilki: `namespace kutuphane {` | Çalıştırıldı: v2, v1 (iki derleyici, C++20/23); [namespace.qual]/1. | uygun |
| 3841a13d | cümle | Kullanım amacı sürümlemedir: kütüphanenin güncel sürümü varsayılan olur, eski sürüm niteleyerek erişilebilir kalır. | Gerekçe önergede: N2535 "The Problem" kütüphane sürümlemesi; P1094R2 "inline versioning namespace"; [contents]/2 dipnotu. Erişim: [namespace.qual]. | doğru |
| 77754422 | cümle | Uygulama kodunda nadiren gerekir. | Yazarın değerlendirmesi. | uygun |
| c80e2727 | cümle | Hangi sürümün varsayılan olacağı koşullu derlemeyle (Kısım 0.6) de seçilebilir: | Kısım 0.6 koşullu derlemeyi anlatıyor; örnekle sınandı. | uygun |
| 7b9ce1fb | kod | 10 satır, ilki: `namespace hesap {` | İki durumda da çalıştırıldı: ESKI_SURUM tanımlıyken 100, değilken 1000 (iki derleyici, C++20/23). | uygun |
| ab6670f9 | cümle | `ESKI_SURUM` programın çeviri birimlerinin ya hepsinde tanımlı ya da hepsinde tanımsız olmalıdır; yoksa aynı `hesap::sinir()` çağrısı farklı dosyalarda farklı fonksiyonlara gider. | [namespace.def]/5, 7: inline, isim alanının o çeviri birimindeki ilk tanımına bağlıdır; [namespace.qual]/1. Test: makrosu farklı iki çeviri birimi bağlandı, aynı çağrı 100 ve 1000 döndürdü. | doğru |
| 3ee84200 | cümle | C++20'den itibaren `inline`, iç içe isim alanlarının kısa yazımında da (Kısım 16.2) kullanılabilir. | N4861 [namespace.def] dilbilgisi (:: inline_opt identifier) ve /9; N4659'da yok; P1094R2. | doğru |
| a1f58fa3 | cümle | İlk isim dışındaki her ismin önüne yazılabilir; bildirimin başına yazılamaz: | [namespace.def] dilbilgisi: enclosing-namespace-specifier ilk isimde inline almaz, nested-namespace-definition inline ile başlamaz. Test: inline namespace a::b ve namespace inline a::b iki derleyicide hata. | doğru |
| c745b3cc | kod | 4 satır, ilki: `namespace sirket::ag::inline v3 {      // namespace sirket::ag { inline namespace v3 {` | Derlendi ve çalıştırıldı; yorumdaki açılım [namespace.def]/9'a (N4950 /8) uyuyor. | uygun |
| 0ea5d5e5 | atıf | Cilt I, Kısım 0.6 | 0.6 "Koşullu derleme". | uygun |
| a85f06e6 | atıf | Cilt I, Kısım 16.2 | 16.2 iç içe kısa yazımı anlatıyor. | uygun |
| d7fdd36b | başlık | 16.6 `inline` isim alanları | Terim sözlükte; ilk cümlede tanıtılmış. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 521947e4: sıradan arama sınıf üyesi bulursa ADL yapılmaz

```cpp
namespace mat {
    struct Nokta { int x; };
    void swap(Nokta&, Nokta&);
}

struct Kutu {
    mat::Nokta p;
    void swap(Kutu& o)
    {
        swap(p, o.p);      // sentaks hatası
    }
};

void dene(mat::Nokta a, mat::Nokta b) { swap(a, b); }
```

### Test 2 — 521947e4: blok kapsamındaki fonksiyon bildirimi de ADL'i kapatır

```cpp
namespace mat {
    struct Nokta { int x; };
    void yaz(Nokta);
}

void dene(mat::Nokta n)
{
    void yaz(int);
    yaz(n);      // sentaks hatası
}
```

### Test 3 — 259e7b4a: direktif isim eklemez, yalnızca aramada görünür kılar

```cpp
namespace a { int sayi = 1; }
namespace b { using namespace a; int sayi = 2; }
static_assert(&b::sayi != &a::sayi);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 540e0086 | ADL, operatörlerin nitelenmeden yazılabilmesini sağlar (bkz. Kısım 14.4). |  doğru |
| 3896122c | **`using` bildirimi** *(using declaration)* adını açıkça yazdığınız ismi mevcut kapsama taşır (C++17'den itibaren virgülle birden fazla isim yazılabilir): |  doğru |
| 95b7f237 | Bu ikinci isme **tür eş ismi** *(type alias)* denir. |  uygun |
| 919d3137 | İsim alanları iç içe yazılabilir. |  doğru |
| 585d1c4f | Sınıf içinde `friend` olarak bildirilen fonksiyonların isimleri de, argümanlardan biri o sınıf türündeyse, ADL yoluyla bulunur; operatör fonksiyonlarını sınıf içinde `friend` olarak tanımlamak bu sayede mümkündür (bkz. Kısım 12.16 ve 14.4). |  doğru |
| d9bf44b9 | Kısım 2.3'te kurulan isim arama kuralları da burada, argümana bağlı isim arama ile genişliyor. |  uygun |
| b8c7205c | İsim alanına **isim alanı eş ismi** *(namespace alias)* verilebilir: |  doğru |
| e36887af | Ve ADL, *function overloading*'in aday listesini genişletir; Kısım 9.3'teki birinci aşamanın bir parçasıdır. |  doğru |
| 3ee84200 | C++20'den itibaren `inline`, iç içe isim alanlarının kısa yazımında da (Kısım 16.2) kullanılabilir. |  doğru |
| dc5b8820 | `ulong` ile `unsigned long` aynı türdür; *function overloading*'de ayırt edici değildir. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-16.md`'deki 21 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 2 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, 521947e4 (satır 15; yeni denetim haklı): ADL'in yapılmadığı durumlar
  ve ilişkili isim alanlarının tam listesi eskiden bilerek metne alınmadı, Aşama 3 kapsam
  envanterine bırakıldı (satır 15 ve sondaki not); metin bugün de bunları söylemiyor. Yeni liste
  "Kural şudur" cümlesini tam bu ikisi yüzünden eksik saymış.
- **Eski kararı etkiliyor**, 259e7b4a (satır 10; yeni denetim haklı): Başlık dosyası öğüdündeki
  "(direktif bir isim alanı içindeyse, o isim alanını kullanan her kod)" kapsamı panelin bilerek
  eklediği sözdür (İşlem paragrafı); direktifin isimleri nerede gösterdiği de satır 9'da
  basitleştirme sayılmıştı. Yeni liste bu sözü geniş, "kapsamına almış olur" gerekçesini de
  yanlış bulmuş: direktif isim eklemez, yalnızca aramada görünür kılar. Öğüdün kendisinde ayrılık
  yok.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
