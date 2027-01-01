# Tam denetim — Cilt I Kısım 1

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-00-01)

`gecisler/cilt-1-temel/kisim-00-01.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dc96e5b6 | cümle | İlk programın sözdizimi, C bilen bir okuyucuya tanıdık gelir. | Normatif iddia yok; Kısım 0.5'teki programla uyumlu. | uygun |
| 6cb5f951 | cümle | Bu tanıdıklık iki dilin aynı kurallara uyduğu izlenimini verir; oysa aynı yazılan birçok yapı C++'ta farklı davranır. | [diff.iso] (n4861 C.5, n4950 C.6): [diff.lex]/2 sizeof('x'), [diff.dcl]/6 int f(), [diff.basic]/3 const'un bağlantısı, [diff.expr]/4 sizeof(0, arr) aynı yazılıp farklı davranır. | doğru |

## Kısım 1 — C ve C++ İçindeki C

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 44bd75b3 | atıf | Cilt I, Kısım 1 | Kısım 1 var, başlığı uyuşuyor. | uygun |
| 59c86f08 | başlık | Kısım 1 — C ve C++ İçindeki C | Başlık içerikle uyumlu; yeni terim yok. | uygun |

## 1.1 C++ bir C üst kümesi değildir

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-01-cpp-bir-c-ust-kumesi-degildir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fef5fbb2 | cümle | Yaygın bir yanlış, C++'ın C'yi tamamen kapsadığıdır. | C++'ın C'yi tamamen kapsamadığı [diff.iso]'da madde madde yazılı; yanılgının yaygınlığı yazarın gözlemi. | doğru |
| bdc16884 | cümle | Geçerli birçok C programı C++ derleyicisinden geçmez. | [diff.iso]: [diff.lex]/1, [diff.expr]/1 ve [diff.dcl]/3, /4, /11 geçerli C'yi C++'ta hatalı kılar. Test: void*→int*, int→enum, ilk değersiz const C17'de derlendi, C++20/23'te iki derleyicide de reddedildi. | doğru |
| 4eaaf451 | cümle | Bu bölüm, C bilen okuyucu için farkları toplar; "C" derken C17 kastedilir, C23 bazı farkları kapatmıştır. | C++20 ve C++23'ün başvurduğu C de C17'dir: [intro.refs] ISO/IEC 9899:2018 (n4861, n4950). C23 (N3220): bool ve nullptr anahtar sözcük, () parametresiz demek, enum'a temel tür yazılabilir; clang ve gcc -std=c23 ile sınandı. | doğru |
| f61add74 | cümle | C bilmiyorsanız bölümü atlayabilir, sonraki bölümler buraya atıf verdikçe ilgili alt başlığı okuyabilirsiniz. | Yönlendirme cümlesi; sonraki bölümler (ör. 5.1, 6.2, 6.5, 9.9, 11.4) gerçekten Kısım 1'e atıf veriyor. | uygun |
| deec2ba9 | cümle | En sık gerekecek olanlar: `void*` dönüşümü (Kısım 1.4), `nullptr` (Kısım 1.5), numaralandırıcı ve temel tür terimleri (Kısım 1.8), C başlıklarının C++ karşılıkları ve dil bağlantısı (Kısım 1.10). | Sayılan dört başlık açıldı: 1.4, 1.5, 1.8 ve 1.10 söylenen konuları anlatıyor. | uygun |
| 03972dff | atıf | Cilt I, Kısım 1.4 | Kısım 1.4 void* dönüşümünü anlatıyor. | uygun |
| fd71c509 | atıf | Cilt I, Kısım 1.5 | Kısım 1.5 nullptr'ı anlatıyor. | uygun |
| 377a74c9 | atıf | Cilt I, Kısım 1.8 | Kısım 1.8 numaralandırıcı ve temel tür terimlerini İngilizcesiyle tanıtıyor. | uygun |
| c19b17e5 | atıf | Cilt I, Kısım 1.10 | Kısım 1.10'un ikinci paragrafı C başlıklarının C++ karşılıklarını anlatıyor. | uygun |
| 74cfb8e0 | başlık | 1.1 C++ bir C üst kümesi değildir | Başlık içerikle uyumlu. | uygun |

## 1.2 Tür sistemi farkları

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-02-tur-sistemi-farklari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f9574c9f | cümle | **C++'ta `bool` yerleşik bir türdür.** C'de `bool`, `<stdbool.h>` ile gelen ve `_Bool` türüne genişleyen bir makrodur. | C++: [basic.fundamental]/10 (n4861, n4950), [lex.key]. C: 7.18/2 'The macro bool expands to _Bool' (N1570); C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. C23'te değişti, 1.1 C17'yi söylüyor. | doğru |
| eea567e1 | cümle | **C'den gelen karşılaştırma ve mantık operatörlerinin yerleşik biçimleri (bkz. Kısım 14) `bool` döndürür.** C'de `int` döndürürler. | [expr.rel]/2, [expr.eq]/2, [expr.log.and]/2, [expr.log.or]/2, [expr.unary.op]/9: sonuç bool; n4861 ve n4950 aynı. <=> 'C'den gelen' kaydıyla dışarıda. C: 6.5.8/6, 6.5.9/3, 6.5.13/3, 6.5.14/3, 6.5.3.3/5: int. decltype ile sınandı. | doğru |
| 1baf8877 | kod | 1 satır, ilki: `sizeof(1 == 1);     // C'de sizeof(int), C++'ta sizeof(bool)` | C17 ve C++20/23'te static assert ile sınandı; yorum doğru. | uygun |
| 6fb0fda5 | cümle | **`'A'` gibi temel karakter kümesinden *(basic character set)* tek bir karakter içeren, ön eksiz karakter sabitlerinin türü `char`'dır.** | n4861 [lex.ccon]/1 (yürütme karakter kümesinde gösterilebilen tek c-char: char) ve [lex.charset]/3; n4950 [lex.ccon]/2 Tablo 9 ve [lex.charset] (temel küme tek kod birimiyle kodlanır). Kümenin dışındakiler ve çok karakterliler int olabilir, cümle onları kapsamıyor. 'basic character set' C++23'ün adı, C++20'de 'basic source character set'. | doğru |
| 0889e6c9 | cümle | C'de `int`'tir. | C 6.4.4.4/10: 'An integer character constant has type int'; C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. [diff.lex]/2. | doğru |
| 96d9c6f9 | cümle | Temel karakter kümesi `a`–`z`, `A`–`Z` harflerini, rakamları ve bazı noktalama işaretlerini içerir; Türkçe harfler bu kümede değildir. | n4861 [lex.charset]/1, n4950 [lex.charset]/2 Tablo 1: harfler, rakamlar, noktalama işaretleri (ayrıca boşluk ve denetim karakterleri; 'içerir' bunları dışlamıyor). ç, ğ, ı, ö, ş, ü kümede yok. | doğru |
| a5d26338 | kod | 1 satır, ilki: `sizeof('A');        // C'de sizeof(int), C++'ta 1` | [expr.sizeof]: sizeof(char) 1'dir; C17 ve C++20/23'te sınandı. | uygun |
| e03c97ae | cümle | **`"abc"` gibi ön eksiz yazı sabitlerinin *(string literal)* türü `const char[N]`'dir.** | N4861 [lex.string]/5, N4950 [lex.string]/1 tablosu: ön eksiz yazı sabiti 'array of n const char'. | doğru |
| 7df6b59a | cümle | C'de `char[N]`'dir (bkz. Kısım 6.2). | N4950 [diff.lex]/4 ve C11 taslağı N1570 6.4.5/6: C'de eleman türü char. Kısım 6.2 aynı farkı anlatıyor. | doğru |
| b68dc72b | atıf | Cilt I, Kısım 14 | Kısım 14 kullanıcı tanımlı türler için operator overloading'i anlatıyor; 'yerleşik biçim' ayrımının karşılığı orada. | uygun |
| e60ff6b9 | atıf | Cilt I, Kısım 6.2 | Kısım 6.2 yazı sabitlerinin türünü ve C farkını anlatıyor. | uygun |
| 32df8240 | başlık | 1.2 Tür sistemi farkları | Giderildi: 'yazı sabiti' (string literal) 1.2'de tanıtılıyor ve sözlükte Cilt I 1.2. | uygun |

## 1.3 `const` farkları

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-03-const-farklari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| af389b7d | cümle | Kısım 6'da ayrıntılandırılır. | Yönlendirme cümlesi; Kısım 6 const'u anlatıyor. | uygun |
| 9f4c628d | cümle | Başlıca üç fark şunlardır: | Giriş cümlesi; ardından üç fark sıralanıyor. | uygun |
| 13b278f7 | cümle | C++'ta `const` bir değişken tanımlarken ilk değer vermek zorunludur (Kısım 6.1). | [diff.dcl]: const nesne C++'ta ilk değer almalı, C'de almayabilir. Varsayılan kurucu işlevli sınıf istisnası atıf verilen Kısım 6.1'de. | doğru |
| 427410ce | cümle | Sabit ifadeyle *(constant expression)* ilk değer almış `const` bir tamsayı, C++'ta sabit ifade gerektiren yerlerde kullanılabilir (Kısım 6.5). | [expr.const]/3-4: sabit ifadeyle ilk değer almış const tamsayı değişken sabit ifadelerde kullanılabilir. | doğru |
| 6274e8de | cümle | Bütün blokların dışında yazılan `const int n = 10;` tanımı C'de **dış bağlantılı** *(external linkage)*, C++'ta **iç bağlantılı** *(internal linkage)* bir değişken oluşturur: C'de `n` öteki kaynak dosyalardan da kullanılabilir, C++'ta tanımlandığı çeviri birimine aittir (Kısım 6.5). | [basic.link]/3.2 ve [diff.basic]/3; C tarafı N1570 6.2.2/5. extern gibi istisnalar atıf verilen Kısım 6.5'te. | doğru |
| 55bfa734 | atıf | Cilt I, Kısım 6 | Kısım 6 Sabitler, konuyu anlatıyor. | uygun |
| e58a40a8 | atıf | Cilt I, Kısım 6.1 | Kısım 6.1 ilk değer zorunluluğunu ve C farkını anlatıyor. | uygun |
| ed27e02b | atıf | Cilt I, Kısım 6.5 | Kısım 6.5 const tamsayının sabit ifadede kullanımını ve C farkını anlatıyor. | uygun |
| 30eb8b34 | başlık | 1.3 `const` farkları | Başlık içerikle uyumlu; yeni terim yok. | uygun |

## 1.4 `void*` dönüşümleri

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-04-void-donusumleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 89173df5 | cümle | C'de `void*` türünden herhangi bir nesne göstericisine örtülü dönüşüm vardır. | C 6.3.2.3/1 ve 6.5.16.1/1: void* ile nesne göstericisi arasında örtülü dönüşüm (niteleyiciler korunarak); C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. | doğru |
| e9f5e552 | cümle | C++'ta yoktur. | [conv.ptr]/2 yalnızca T*→void* yönünü verir; [diff.expr]/1. n4861 ve n4950 aynı; iki derleyicide sınandı. | doğru |
| aef16384 | kod | 3 satır, ilki: `void* vp = malloc(100);` | [diff.expr]/1 ve [conv.ptr]: void*'dan örtülü dönüşüm yok. İki derleyicide ikinci satır hata, static_cast geçerli. | uygun |
| c0c064af | cümle | Bu, `malloc` kullanan C kodunun C++'ta derlenmemesinin sık görülen sebeplerindendir. | Sıklık gözlemi, normatif iddia yok; gerekçesi [diff.expr]/1 ile uyumlu. | uygun |
| 4d84826e | başlık | 1.4 `void*` dönüşümleri | Başlık içerikle uyumlu. | uygun |

## 1.5 `NULL` ve `nullptr`

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-05-null-ve-nullptr.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e7889892 | cümle | C'de `NULL`, gerçeklemeye bağlı (bkz. Kısım 2.5) bir **boş gösterici sabitine** *(null pointer constant)* genişleyen bir makrodur; `0` ya da `(void*)0` gibi bir sabit olabilir. | C 7.19/3 (NULL: implementation-defined null pointer constant) ve 6.3.2.3/3 (0 değerli tamsayı sabit ifadesi ya da onun void*'a dönüştürülmüşü); C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. | doğru |
| 7eb0cb5a | cümle | C++'ta da gerçeklemeye bağlıdır, ama `(void*)0` olamaz (bkz. Kısım 1.4); `0` ya da `0L` gibi bir tanım alır. | [support.types.nullptr]/2 ve dipnotu: '0 and 0L, but not (void*)0'; [conv.ptr]/1. n4861 ve n4950 aynı. Standart NULL'ın nullptr olmasına da izin verir; 'gibi' ve sonraki cümledeki 'seçilmeyebilir' bunu dışlamıyor. | doğru |
| 990b2c8c | cümle | Bu, *function overloading*'de (bkz. Kısım 9) sorun yaratır; sonuç `NULL`'ın tanımına bağlıdır ve niyet edilen `func(char*)` seçilmeyebilir. | [conv.ptr]/1, [over.ics.scs]/3, [over.ics.rank]/4; NULL 0, 0L ve nullptr varsayılarak sınandı, sonuç tanıma göre değişiyor. N2431 §1 aynı sorunu anlatıyor. | doğru |
| 44582e28 | cümle | `NULL` `0` ise `func(NULL)` çağrısı `func(0)` gibi, `0L` ise `func(0L)` gibi davranır; ikincisi **çift anlamlıdır** *(ambiguous)*, yani iki aday arasında seçim yapılamaz (Kısım 9.4): | [conv.ptr]/1, [over.ics.scs]/3; test: func(0L) iki derleyicide de çift anlamlı. Sözlükte ambiguity satırının ilk yeri artık Cilt I 1.5. | doğru |
| d9ce5b1e | kod | 4 satır, ilki: `void func(int);` | func(0) int overload'unu seçti, func(0L) iki derleyicide de çift anlamlılık hatası verdi; yorumlar doğru. | uygun |
| 999117cf | cümle | C++11 bu sorunu çözmek için `nullptr` anahtar sözcüğünü ekledi. | nullptr C++03'te yoktu: n3337 ve n4950 [diff.cpp03.lex] yeni anahtar sözcükler arasında sayıyor. Amaç N2431 §1'de: f(int)/f(char*) örneği, 0 ile boş göstericinin ayrılamaması. | doğru |
| 564e1d19 | cümle | Türü `std::nullptr_t`'dir; göstericilere örtülü dönüşümü vardır, tamsayılara yoktur. | [lex.nullptr]/1, [conv.ptr]/1 (n4861, n4950): boş gösterici sabiti her gösterici türüne dönüşür. Tamsayıya dönüşüm [conv]'da yok; is_convertible ile int, long ve bool için sınandı (bool'a yalnızca doğrudan ilk değer vermede geçilir, örtülü değil). | doğru |
| 2c08ad3b | kod | 1 satır, ilki: `func(nullptr);     // func(char*) — çift anlamlılık yok` | func(nullptr) iki derleyicide func(char*) seçti; nullptr'dan int'e dönüşüm yok. | uygun |
| 0bf24489 | cümle | Yeni kodda `NULL` kullanmayın. | Tavsiye; normatif iddia yok. | uygun |
| 42682542 | cümle | `nullptr`, hem bu çift anlamlılığı ortadan kaldırır hem niyeti açıkça yazar. | [conv.ptr]/1: std::nullptr_t göstericiye dönüşür, tamsayıya dönüşmez; int ile char* arasındaki çift anlamlılık doğmaz (test edildi). | doğru |
| d21520a0 | atıf | Cilt I, Kısım 2.5 | Kısım 2.5 gerçeklemeye bağlı davranışı anlatıyor. | uygun |
| bc7bee08 | atıf | Cilt I, Kısım 1.4 | Kısım 1.4 void*'dan örtülü dönüşüm olmadığını söylüyor; (void*)0'ın neden olamayacağını destekliyor. | uygun |
| 4a22443c | atıf | Cilt I, Kısım 9 | Kısım 9 function overloading'i anlatıyor. | uygun |
| 774e4073 | atıf | Cilt I, Kısım 9.4 | Kısım 9.4 seçim yapılamayan durumu çift anlamlılık diye tanımlıyor. | uygun |
| ee4f36e7 | başlık | 1.5 `NULL` ve `nullptr` | Başlık uygun; 'boş gösterici sabiti' tanıtılmış ve sözlükte var. 'belirsiz' sorunu kendi maddelerinde. | uygun |

## 1.6 Fonksiyon bildirimleri

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-06-fonksiyon-bildirimleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d51ead4e | cümle | C'de tanım olmayan boş parantezli bir bildirim "parametreleri bilinmiyor" demektir ve dil böyle bildirilmiş bir fonksiyonun çağrılarında argüman sayısı ile türleri için denetim şart koşmaz; argümanlar tanımla uyuşmazsa davranış tanımsızdır (bkz. Kısım 2.5). | C 6.7.6.3/14 (tanım olmayan boş liste: bilgi verilmez), 6.5.2.2/2, /6 ve /8 (sayı ve türler karşılaştırılmaz; uyuşmazlık tanımsız, işaretli/işaretsiz ve void*/char* istisnaları dışında); C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. C23'te kalktı, 1.1 C17'yi söylüyor. | doğru |
| ddece82f | cümle | C++'ta "parametre almıyor" demektir. | [dcl.fct]/4: liste boşsa fonksiyon argüman almaz (n4861, n4950); [diff.dcl]/6. | doğru |
| 8892deaa | kod | 2 satır, ilki: `void func();` | gcc -std=c17 -pedantic-errors ile derlendi, clang yalnızca uyarıyor; C++20/23'te iki derleyici de reddediyor. | uygun |
| 711ab994 | cümle | C++'ta **örtülü fonksiyon bildirimi** *(implicit function declaration)* yoktur: bildirimi bulunamayan bir fonksiyonun çağrılması sentaks hatasıdır. | n4861 [diff.expr]/2 'Implicit declaration of functions is not allowed', [basic.lookup.unqual]/1 (bildirim bulunamazsa program hatalı); n4950'de Ek C maddesi yok, kural [basic.lookup]'ta aynı: 'ill-formed if no declarations are found'. İki derleyicide sınandı. | doğru |
| f11b02cf | cümle | C'de de örtülü bildirim C99 ile kalkmıştır. | C99 (N1256) önsözü, önceki baskıya göre değişiklikler: 'remove implicit function declaration'. gcc ve clang -std=c17 -pedantic-errors reddediyor. | doğru |
| 7668b9e4 | atıf | Cilt I, Kısım 2.5 | Kısım 2.5 tanımsız davranışı anlatıyor. | uygun |
| 893279ca | başlık | 1.6 Fonksiyon bildirimleri | Başlık uygun; 'örtülü fonksiyon bildirimi' tanıtılmış ve sözlükte var. | uygun |

## 1.7 Operatörlerin değer kategorileri

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-07-operatorlerin-deger-kategorileri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2b20a3c9 | cümle | Kısım 2.4.4'te ayrıntılandırılır. | Yönlendirme cümlesi; 2.4.4 bu operatörlerin kategorilerini anlatıyor. | uygun |
| 1780d178 | cümle | `++x`, `--x`, atama, virgül ve koşul operatörü C'de R-Value üretirken C++'ta L-Value üretebilir. | C++: [expr.pre.incr]/1, [expr.ass]/1, [expr.comma]/1, [expr.cond]/5 (n4861, n4950); [diff.expr]. C: 6.5.16/3 'is not an lvalue', 6.5.3.1/2 (++E, E+=1 demektir), 6.5.15 ve 6.5.17 dipnotları; C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. decltype ile sınandı. Koşul ve virgülde sonuç operandlara bağlı, 'üretebilir' doğru. | doğru |
| a926a3d2 | cümle | Bu, C'de geçersiz olan bazı yazımları C++'ta geçerli kılar: | Örneğe giriş; ++x=5, (x=1)=2, (x,y)=2, (1?x:y)=2 C'de reddedildi, C++'ta geçerli. | uygun |
| 006c5f6b | kod | 2 satır, ilki: `int x = 0;` | C17'de sentaks hatası, C++20/23'te geçerli ve x 5 oluyor; [expr.ass]/1 sıralaması nedeniyle tanımsız davranış yok. | uygun |
| cb8a4f64 | atıf | Cilt I, Kısım 2.4.4 | Kısım 2.4.4 beş operatörün C ve C++ farkını ayrıntısıyla veriyor. | uygun |
| 0a22f506 | başlık | 1.7 Operatörlerin değer kategorileri | Başlık uygun; değer kategorisi, L-Value ve R-Value için ilk cümlede 2.4.4'e atıf var. | uygun |

## 1.8 `enum` farkları

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-08-enum-farklari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c2514316 | cümle | Kısım 5'te ayrıntılandırılır. | Yönlendirme cümlesi; Kısım 5 enum'u anlatıyor. | uygun |
| bb7dae4b | cümle | C'de **numaralandırıcıların** *(enumerator)* türü `int`'tir; `enum` türünün temel aldığı tamsayı türü gerçeklemeye bağlıdır ve aritmetik türlerden `enum` türlerine örtülü dönüşüm vardır. | C 6.7.2.2/3 (sabitler int), /4 (uyumlu tür implementation-defined), 6.2.5/17-18 (enum aritmetik türdür) ve 6.5.16.1/1 (aritmetikten aritmetiğe atama); C17 metni yerine onu iki yandan saran N1570 (C11) ve N2310 (Kasım 2018) aynı şeyi söylüyor. C23'te numaralandırıcı türü değişti, 1.1 C17'yi söylüyor. | doğru |
| 1ec82eb7 | cümle | C++'ta **kapsamlandırılmamış** *(unscoped)* bir `enum`'un, yani `enum class` olmayanın (bkz. Kısım 5.2), **temel türünü** *(underlying type)* siz belirtebilirsiniz; belirtmezseniz gerçeklemeye bağlıdır. | [dcl.enum]/2, /5 ve /7: enum-base ile belirtilebilir; belirtilmezse hangi tamsayı türü olduğu gerçeklemeye bağlıdır. | doğru |
| 80d5664f | cümle | Aritmetik türlerden `enum` türlerine örtülü dönüşüm ise C++'ta hiçbir `enum` için yoktur. | [dcl.enum] örneği (color c = 1 hata) ve [diff.dcl] (C'de geçerli, C++'ta değil). Kapsamlandırılmış ve temel türü belirtilmiş enum da iki derleyicide hata verdi. | doğru |
| b7a224f3 | atıf | Cilt I, Kısım 5 | Kısım 5 enum'u anlatıyor. | uygun |
| febbcd0d | atıf | Cilt I, Kısım 5.2 | Kısım 5.2 kapsamlandırılmamış enum'u anlatıyor. | uygun |
| 1db08ce8 | başlık | 1.8 `enum` farkları | Giderildi: 'kapsamlandırılmamış' (unscoped) 1.8'de tanıtılıyor; sözlükte unscoped enumeration, Cilt I 1.8. | uygun |

## 1.9 Etiket isimleri

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-09-etiket-isimleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2d60db6d | cümle | C'de `struct`, `union` ve `enum` isimlerine **etiket** *(tag)* denir. | C11 taslağı N1570 6.2.3: yapı, birlik ve numaralandırma adları tag diye anılır. | doğru |
| 56d0855b | cümle | Etiketler ayrı bir isim uzayındadır ve kullanırken anahtar sözcüğü tekrarlamak gerekir. | N1570 6.2.3: etiketler ayrı bir name space'tedir ve struct, union ya da enum sözcüğüyle ayırt edilir. | doğru |
| e9f1043c | cümle | (`goto` hedefi olan etiketle, *label*, karıştırmayın.) | goto etiketi (label) ile ayrım açık; N1570 6.2.3 ikisini ayrı isim uzaylarında sayar. | uygun |
| 78f954bd | kod | 2 satır, ilki: `struct Nokta { int x, y; };` | C17'de geçerli; struct yazılmayınca gcc ve clang reddediyor. | uygun |
| d6e43cd5 | cümle | C++'ta tür ismi doğrudan kullanılır: | [class.name]/1, [dcl.enum]/1; [diff.dcl]/3 gerekçesi. Aynı kapsamda aynı adlı değişken ya da fonksiyon varsa anahtar sözcük yine gerekir ([class.name]/2); seyrek, genel kuralı bozmuyor. | doğru |
| b33d3898 | kod | 1 satır, ilki: `Nokta n;               // C++'ta yeterli` | Önceki bloktaki Nokta ile geçerli; sınandı. | uygun |
| b24cc7c0 | cümle | Bu yüzden C kodunda sık görülen `typedef struct Nokta Nokta;` yazımı C++'ta gereksizdir. | [dcl.typedef] ve [diff.dcl]/3: C++'ta geçerli ama ad zaten tür adı; sınandı. | doğru |
| 8c48dcdd | başlık | 1.9 Etiket isimleri | Giderildi: 'etiket' (tag) 1.9'da tanıtılıyor, label ile karışmaması söyleniyor; sözlükte Cilt I 1.9. | uygun |

## 1.10 C kütüphanesini C++'tan çağırmak

`cilt-1-temel/kisim-01-c-ve-cpp-icindeki-c/01-10-c-kutuphanesini-cpp-tan-cagirmak.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 50747d99 | cümle | C ile yazılmış bir kütüphanenin fonksiyonlarını kullanırken bu fonksiyonların C++ tarafında C **dil bağlantısıyla** *(language linkage)* bildirilmesi gerekir. | [dcl.link]/1: adların varsayılan bağlantısı C++'tır; C fonksiyonuna bağlanmak için C dil bağlantısı bildirilir. Kısım 9.9 yazımı anlatıyor. | doğru |
| 98aaf6f6 | cümle | Gerçeklemeler, bir fonksiyonun adının nesne dosyasında nasıl yer aldığı ve nasıl çağrıldığı gibi, dilden dile değişebilen özellikleri dil bağlantısına göre belirleyebilir. | n4861 ve n4950 [dcl.link]/1 notu: dil bağlantısı, isimlerin belli bir gösterim biçimiyle ya da belli bir çağrı düzeniyle ilişkilendirilebilir ve bu özellikler gerçeklemeye özgüdür. Cümledeki 'belirleyebilir' kipi bununla örtüşüyor, 9.9 ile çelişmiyor. | doğru |
| 72f64d1f | cümle | Bunun sebebi ve yazımı Kısım 9.9'da (`extern "C"`) anlatılır. | Kısım 9.9 sebebi (name mangling) ve extern "C" yazımını anlatıyor. | uygun |
| 528e548b | cümle | C başlık dosyalarının C++ karşılıkları da vardır: `<stdio.h>` yerine `<cstdio>`, `<stdlib.h>` yerine `<cstdlib>`. | [headers]/3 tablosu: <cstdio>, <cstdlib> (n4861 Tablo 22, n4950 Tablo 25). Her C başlığının karşılığı yok (ör. <cstdbool> C++20'de kaldırıldı, [diff.cpp17.library]); cümle 'her' demiyor. | doğru |
| 42e78442 | cümle | Bu biçimdeki başlıklar makrolar dışındaki isimleri `std` isim alanına (bkz. Kısım 16.2) yerleştirir; bu isimlerin global isim alanında (Kısım 2.2), yani `std::` yazılmadan da bulunup bulunmayacağı belirtilmemiştir (bkz. Kısım 2.5). | [headers]/5: C'de makro olanlar dışındaki bildirimler std içindedir; önce global isim alanında bildirilip bildirilmedikleri belirtilmemiştir. | doğru |
| 538b30ec | atıf | Cilt I, Kısım 9.9 | Kısım 9.9 extern "C"yi anlatıyor. | uygun |
| 9c38c840 | atıf | Cilt I, Kısım 16.2 | Kısım 16.2 isim alanlarını anlatıyor. | uygun |
| 1a6840c1 | atıf | Cilt I, Kısım 2.2 | Kısım 2.2 global isim alanını tabloda tanıtıyor. | uygun |
| cb5f828c | atıf | Cilt I, Kısım 2.5 | Kısım 2.5 belirtilmemiş davranışı anlatıyor. | uygun |
| 02d1ea1a | başlık | 1.10 C kütüphanesini C++'tan çağırmak | Başlık içerikle uyumlu; terim sorunları bbbd586e ve bc7640ea maddelerinde. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 9a332f4e: ön ekli yazı sabitlerinin türü

```cpp
#include <type_traits>

static_assert(std::is_same_v<decltype("ab"),   const char(&)[3]>);
static_assert(std::is_same_v<decltype(L"ab"),  const wchar_t(&)[3]>);
static_assert(std::is_same_v<decltype(u8"ab"), const char8_t(&)[3]>);
static_assert(std::is_same_v<decltype(u"ab"),  const char16_t(&)[3]>);
static_assert(std::is_same_v<decltype(U"ab"),  const char32_t(&)[3]>);
```

### Test 2 — 3b4f7b06: `func(0L)` çağrısı

Standart böyle bir çağrıya "ambiguous" der ([over.match.general]/3); kitabın karşılığı "çift
anlamlı"dır.

```cpp
void func(int);
void func(char*);

void dene()
{
    func(0);
    func(nullptr);
    func(0L);      // sentaks hatası
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| ddece82f | C++'ta "parametre almıyor" demektir. |  doğru |
| f11b02cf | C'de de örtülü bildirim C99 ile kalkmıştır. |  doğru |
| 89173df5 | C'de `void*` türünden herhangi bir nesne göstericisine örtülü dönüşüm vardır. |  doğru |
| b24cc7c0 | Bu yüzden C kodunda sık görülen `typedef struct Nokta Nokta;` yazımı C++'ta gereksizdir. |  doğru |
| 564e1d19 | Türü `std::nullptr_t`'dir; göstericilere örtülü dönüşümü vardır, tamsayılara yoktur. |  doğru |
| bdc16884 | Geçerli birçok C programı C++ derleyicisinden geçmez. |  doğru |
| f9574c9f | **C++'ta `bool` yerleşik bir türdür.** C'de `bool`, `<stdbool.h>` ile gelen ve `_Bool` türüne genişleyen bir makrodur. |  doğru |
| 6fb0fda5 | **`'A'` gibi temel karakter kümesinden *(basic character set)* tek bir karakter içeren, ön eksiz karakter sabitlerinin türü `char`'dır.** |  doğru |
| 4eaaf451 | Bu bölüm, C bilen okuyucu için farkları toplar; "C" derken C17 kastedilir, C23 bazı farkları kapatmıştır. |  doğru |
| 96d9c6f9 | Temel karakter kümesi `a`–`z`, `A`–`Z` harflerini, rakamları ve bazı noktalama işaretlerini içerir; Türkçe harfler bu kümede değildir. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-01.md`'deki 26 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 1 ayrılık çıktı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, b2e7f294 (satır 9-11; kuralda ayrılık yok, seçim): Yeni liste 1.3'ün
  'başlıca iki fark' cümlesinde isim alanındaki `const` değişkenin iç bağlantılı olmasını eksik
  sayıyor. Panel bu farkı görmüş, 'iki fark vardır'ı bu yüzden 'başlıca iki fark şunlardır'
  yapmış ve 'yeni fark ekleme' demişti. Fark doğru, ama 'başlıca' eksiksizlik iddiası taşımıyor;
  C++ kuralı zaten 6.5'te.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
