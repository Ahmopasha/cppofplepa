# Tam denetim — Cilt I Kısım 29

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-28-29)

`gecisler/cilt-1-temel/kisim-28-29.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9396a78c | cümle | Bir işin süresi ölçüldüğünde sonuç her çalışmada biraz farklı çıkabilir, ama bu istenen bir şey değildir. | geçiş cümlesi; yanıltıcı iddia yok | uygun |
| 9a7e86f9 | cümle | Bu bölümde ise amaç rastgele görünen sayılar üretmek: oyunlar, benzetimler ve gerektiğinde aynen tekrarlanabilen test verileri için. | geçiş cümlesi; tekrarlanabilirlik 29.1'de anlatılıyor | uygun |

## Kısım 29 — Rastgele Sayı Üretimi

`cilt-1-temel/kisim-29-rastgele-sayi-uretimi/29-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8e3c3d20 | atıf | Cilt I, Kısım 29 | Kısım 29 başlığı var | uygun |
| d7cbf564 | başlık | Kısım 29 — Rastgele Sayı Üretimi | başlık; yeni terim yok | uygun |

## 29.1 Rastgele Sayı Motorları

`cilt-1-temel/kisim-29-rastgele-sayi-uretimi/29-01-rastgele-sayi-motorlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d32837d1 | cümle | **`<random>` kütüphanesinde rastgele sayıları iki ayrı bileşen üretir: motor ve dağılım.** Bu kütüphane C++11'den itibaren vardır. | n3337 [rand] (C++11'de var); [rand.req.eng]/1, [rand.req.dist]/1 | doğru |
| af358638 | cümle | Bir **rastgele sayı motoru** *(random number engine)* her çağrıldığında belirli bir aralıkta işaretsiz bir tamsayı verir; aralıktaki her değerin gelme olasılığı (ideal olarak) eşittir. | [rand.req.urng]/1 ("ideally equal probability"), [rand.req.eng]/1; n4861 = n4950 | doğru |
| 93284692 | cümle | Bir **dağılım** *(distribution)* ise motorun verdiği sayıları istenen aralığa ve olasılıklara göre dönüştürür (örneğin 1 ile 6 arasında bir zar değeri). | [rand.req.dist]/1, 3 (d(g)) | doğru |
| 54ba574d | cümle | Bu bölüm önce motorları, ardından dağılımları anlatıyor. | yol gösterici cümle; 29.1 ve 29.2 bu sırada | uygun |
| d82155f3 | cümle | **`std::mt19937` gibi sınıf şablonunu ve parametrelerini standardın belirlediği motorların algoritması standartta yazılıdır; böyle bir motor aynı başlangıçtan her gerçeklemede aynı sayıları üretir.** Motor bir **durum** *(state)* tutar: her çağrıda durumunu bir sonrakine ilerletir ve durumundan bir sayı hesaplar. | [rand.req.eng]/2, 3.2, 3.3 (TA ve GA); şablon ve parametreler [rand.eng], [rand.predef] | doğru |
| e27d0a70 | cümle | Böyle bir motorda ikisinin de nasıl yapılacağı standartta yazılıdır. | [rand.req.eng]/3.2-3.3; örnek [rand.eng.mers]/2-3 | doğru |
| 93dc1991 | cümle | Dağılımlarda böyle bir zorunluluk yoktur: dağılımların algoritması gerçeklemeye bağlıdır; bu yüzden böyle bir motor aynı başlangıçtan çalışsa bile bir dağılımın verdiği değerler gerçeklemeden gerçeklemeye değişebilir (dağılımlar bölümün devamında anlatılıyor). | [rand.dist.general]/3 (algoritmalar implementation-defined) | doğru |
| bf241282 | cümle | Bu bölümün örnekleri `std::mt19937` motorunu kullanır (Mersenne Twister algoritması). | [rand.eng.mers]/2-3, [rand.predef]/3; örneklerin hepsi std::mt19937 kullanıyor | doğru |
| 553e117d | cümle | `std::mt19937`, `std::mersenne_twister_engine` sınıf şablonunun belirli parametrelerle tür eş ismidir ve 0 ile 2³² − 1 arasında (ikisi dahil) sayı üretir. | [rand.predef]/3 (w = 32), [rand.eng.mers]/1: kapalı aralık [0, 2^w - 1] | doğru |
| ea50d056 | cümle | Varsayılan kurucu işlevle kurulan bir `std::mt19937`'nin 10000. çağrısının 4123659995 değerini vermesi standartta yazılı bir koşuldur: | [rand.predef]/3 (Required behavior) | doğru |
| 80c90428 | kod | 6 satır, ilki: `std::mt19937 eng;                    // varsayılan kurucu işlevle` | iki derleyici, C++20/23: 3499211612, 0, 4294967295, 4123659995 çıktı; 1 + 9998 + 1 = 10000. çağrı | uygun |
| 63dae291 | cümle | Motor bir fonksiyon nesnesidir: sayıyı çağrı operatörü (`eng()`) verir. | [rand.req.urng]/1 (function object), [rand.req.eng] tablosu e() | doğru |
| d2de4ec2 | cümle | `discard(z)` motorun durumunu `z` kez çağrılmış gibi ilerletir. | [rand.req.eng] tablosu e.discard(z) | doğru |
| a8ede429 | cümle | Statik üye fonksiyonlar `min` ve `max` üretilebilecek en küçük ve en büyük değeri verir. | [rand.req.urng]/1 (G::min(), G::max()), /2.1-2.2; [rand.eng.mers] özeti: static constexpr | doğru |
| 8809dd29 | cümle | Motorun ürettiği işaretsiz tamsayı türü, sınıfın `result_type` tür eş ismiyle verilir (örneğin `std::mt19937::result_type`). | [rand.req.urng]/3, [rand.eng.mers] özeti | doğru |
| 151b9e22 | cümle | `<random>` başka motorlar da tanımlar; 64 bitlik sayılar için `std::mt19937_64` vardır. | [rand.predef]/1-9; mt19937_64: w = 64 | doğru |
| a41c8fbb | cümle | `std::default_random_engine` de bir tür eş ismidir, ama hangi motoru gösterdiği gerçeklemeye bağlıdır; bu yüzden ürettiği sayılar gerçeklemeden gerçeklemeye değişebilir. | [rand.predef]/10 ve Not 1 | doğru |
| 0cbe1628 | cümle | **Motorun ilk durumunu tohum değeri belirler.** Bir **tohum** *(seed)* değeri motorun kurucu işlevine ya da `seed` üye fonksiyonuna verilir. | [rand.req.eng]/2 ve tablo: E(s), e.seed(s); [rand.eng.mers]/6. Tohum dizisi (seed sequence) biçimi söylenmiyor, yanıltmıyor | doğru |
| 7558d50f | cümle | Tohum verilmezse motor, o türün varsayılan ilk durumuyla kurulur (`std::mt19937` için bu, `std::mt19937::default_seed`, yani 5489 tohumuyla kurulmak demektir). | [rand.req.eng] tablosu E(); [rand.eng.mers] özeti: default_seed = 5489u, kurucu işlev ona devrediyor; testte 5489 | doğru |
| faffae86 | cümle | Aynı türden ve aynı tohumla kurulan iki motor aynı sayı dizisini üretir; program her çalıştığında aynı diziyi üretmek (örneğin bir testi tekrarlanabilir kılmak) için tohum sabit tutulur. | [rand.req.eng] tablosu E(s), x == y; /3 (TA, GA) | doğru |
| 93393324 | cümle | Her çalışmada başka bir dizi isteniyorsa tohum değişen bir kaynaktan alınır: | yol gösterici cümle | uygun |
| 93f52ff7 | kod | 5 satır, ilki: `std::mt19937 e1{76324u};             // sabit tohum: her çalışmada aynı dizi` | iki derleyicide C++20/23 derlendi; seed(s): e == E(s) sınandı | uygun |
| d7b13603 | cümle | Saat tohumlu satır, `std::chrono::steady_clock`'un tik türünün (Kısım 28.3'e göre belirtilmemiştir) bir tamsayı türü olduğunu varsayar; tamsayıdan işaretsiz bir türe dönüşüm her değer için tanımlıdır. | [time.clock.steady] (rep = unspecified), [time.clock.req] (aritmetik tür ya da ona öykünen sınıf), [conv.integral]/3 | doğru |
| 9ca2e720 | cümle | `std::random_device` belirlenimci olmayan *(nondeterministic)* rastgele sayılar üretmek için tasarlanmış bir sınıftır; her çağrısı `unsigned int` türünden bir değer verir. | [rand.device]/1 ve özet (result_type = unsigned int), /6 | doğru |
| abab5d8c | cümle | Ancak standart, değerlerin belirlenimci olmayan biçimde üretileceğine güvence vermez; değerlerin nasıl üretildiği gerçeklemeye bağlıdır: gerçeklemenin olanakları yetmiyorsa `std::random_device` de bir motorla gerçeklenebilir ve o zaman her çalışmada aynı değerleri verebilir. | [rand.device]/2 (motor kullanılabilir), /6 (nasıl üretildiği implementation-defined) | doğru |
| 180b3455 | cümle | `std::random_device` de bir motor gibi işaretsiz tamsayılar verir, ama bir motor değildir: tohum almaz, `discard` gibi motor üye fonksiyonları yoktur; bu bölümde motorlara tohum vermek için kullanılır. | [rand.device] özeti: seed, discard, == yok; kurucu işlevin token parametresi tohum değil (/3-4) | doğru |
| d211df82 | cümle | `std::random_device` kopyalanamaz; örnekteki `std::random_device{}()` geçici bir nesne kurar ve onun çağrı operatörünü çağırır. | [rand.device] özeti: kopyalayan kurucu işlev = delete; [expr.type.conv]; static_assert ile sınandı | doğru |
| 552cd8ae | cümle | `std::random_device` kurulamazsa ya da bir sayı alamazsa `std::exception`'dan türemiş, gerçeklemeye bağlı türde bir hata gönderir (Kısım 18.4). | [rand.device]/3 ve /7 (n4861'de /4 ve /7) | doğru |
| 4fe6a20d | cümle | **Aynı türden iki motor, gelecekte üretecekleri sayılar aynıysa eşittir.** `==` bunu karşılaştırır. | [rand.req.eng] tablosu x == y | doğru |
| b3519687 | cümle | Motorun durumu `<<` ile bir akıma yazılıp `>>` ile geri okunabilir; okunan durum, yazıldığı andaki sayı dizisini sürdürür: | [rand.req.eng] tablosu os << x, is >> v; akım türü ve locale önkoşulu tek akımlı örnekte sağlanıyor | doğru |
| 92432132 | kod | 11 satır, ilki: `std::mt19937 m1, m2;` | yorumlardaki true/false değerleri ve a == b iki derleyicide sınandı | uygun |
| e9d87b2c | cümle | **Motor kopyalandığında durumu da kopyalanır.** Kopya, aslının üreteceği sayıların aynısını üretir. | [rand.req.eng] tablosu E(x) (x'e eşit), x == y, /5 | doğru |
| 6b70815b | cümle | Bu yüzden bir motoru değerle alan bir fonksiyona vermek, motorun kendisini ilerletmez. | [rand.req.eng] tablosu E(x); [dcl.init]; testte m3 == yedek kaldı | doğru |
| 8458e487 | cümle | `std::generate` ve `std::generate_n` (Kısım 23.19) çağrılabiliri değerle alır: | [alg.generate] imzaları: Generator gen (std) ve F gen (ranges) değerle | doğru |
| b564ccfa | kod | 8 satır, ilki: `std::mt19937 m3;` | yorumlar iki derleyicide sınandı: v1 == v2 == v3, m3 yalnız sonda üç adım ilerledi | uygun |
| 71f1f40b | cümle | Lambda ifadesi motoru referansla yakaladığı için (Kısım 24.3) `v3`'ü dolduran satırda `m3`'ün kendisi ilerler. | [expr.prim.lambda.capture]/12; testte m3 üç adım ilerledi | doğru |
| 56d2d714 | cümle | `v3` de `v1` ile aynı üç değeri alır: kopyalar, `m3`'ün kendisinin üreteceği sayıları üretmişti. | [rand.req.eng] tablosu E(x), x == y; testte v3 == v1 | doğru |
| 10c9e07b | cümle | Motor değerle aktarılırsa her kopya, kopyalandığı andaki durumdan başlayarak aynı diziyi üretir; programın farklı yerlerinden tek bir dizinin devamını almak için tek bir motor paylaşılabilir. | [rand.req.eng] tablosu E(x), x == y | doğru |
| 5b4b9b17 | cümle | Bunun bir yolu, `static` ömürlü bir motoru referansla döndüren bir fonksiyondur (Kısım 8.6): | [stmt.dcl]/3 (blok kapsamlı static bir kez ilklenir), [basic.stc.static]/1 | doğru |
| 892bdbeb | kod | 6 satır, ilki: `std::mt19937& motor()` | iki derleyicide derlendi ve çalıştı | uygun |
| 39ed6207 | atıf | Cilt I, Kısım 28.3 | 28.3 steady_clock'un tik türünün belirtilmediğini söylüyor | uygun |
| dadc1f48 | atıf | Cilt I, Kısım 18.4 | 18.4 std::exception hiyerarşisini anlatıyor | uygun |
| 74baeb50 | atıf | Cilt I, Kısım 23.19 | 23.19 std::generate ve std::generate_n'i anlatıyor | uygun |
| 2d647c59 | atıf | Cilt I, Kısım 24.3 | 24.3 referansla yakalamayı anlatıyor | uygun |
| 7fe44325 | atıf | Cilt I, Kısım 8.6 | 8.6 static ömürlü nesneye referans döndürmenin geçerli olduğunu söylüyor | uygun |
| 418abcbf | başlık | 29.1 Rastgele Sayı Motorları | Hafif: 29.1 "belirlenimci olmayan *(nondeterministic)*" karşılığını tanıtıyor ama terim terim_sozlugu.md'de yok (kitapta başka yerde de geçmiyor); BAKIM.md, "Terimler" yeni terimin kalın yazılıp sözlüğe eklenmesini istiyor. Öteki terimler (motor, dağılım, durum, tohum) sözlükte var | biçim |

## 29.2 Dağılımlar

`cilt-1-temel/kisim-29-rastgele-sayi-uretimi/29-02-dagilimlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 255d99e0 | cümle | **Dağılım, motordan aldığı sayıları belirli bir olasılık kuralına göre dönüştüren bir fonksiyon nesnesidir.** Çağrı operatörü bir motor alır: `zar(eng)` biçiminde çağrılır ve sonucu dağılımın `result_type` türünden verir. | [rand.req.dist]/1, tablo d(g): T | doğru |
| 93c8e7d0 | cümle | Dağılım, motoru değerle alan `std::generate_n`'in (Kısım 29.1) tersine, motoru kopyalamaz, referansla alır; motordan sayı çektiğinde ilerleyen, motorun kendisidir. | [rand.dist.uni.int] özeti: operator()(URBG& g); [alg.generate]: Generator gen | doğru |
| e305f241 | cümle | Bir çağrının motordan kaç sayı çektiği gerçeklemeye bağlıdır. | [rand.dist.general]/3; [rand.req.dist] tablosu d(g) yalnızca "amortized constant number of invocations" ister | doğru |
| 63c234a3 | cümle | Geçici bir motor verilemez (Kısım 2.4.5): | URBG& parametre, [dcl.init.ref]/5; iki derleyici de reddetti | doğru |
| ea9279f5 | kod | 12 satır, ilki: `std::mt19937 eng;` | z2 satırı iki derleyicide sentaks hatası; kalanı derlendi, sayımlar 100000 çevresinde | uygun |
| 653b9ed0 | cümle | Aynı motor birden çok dağılıma sayı verebilir. | [rand.req.dist] tablosu d(g), /3.6: g herhangi bir motorun L-Value'su | doğru |
| 3adfe72c | cümle | Dağılımların algoritması gerçeklemeye bağlı olduğu için (Kısım 29.1) aynı tohumla bile bir dağılımın verdiği değerler gerçeklemeden gerçeklemeye değişebilir; standart yalnızca değerlerin hangi olasılık kuralına uyduğunu belirler. | [rand.dist.general]/3, [rand.req.dist]/1; iki kütüphanede aynı tohumla farklı sayımlar çıktı | doğru |
| 5e574b1c | cümle | Standart kütüphanede başka dağılımlar da vardır; burada en sık kullanılan dördü anlatılıyor. | [rand.dist] başka dağılımlar da tanımlıyor; bölümde dört dağılım anlatılıyor; "en sık kullanılan" yazarın yorumu | uygun |
| f458aa23 | cümle | **`std::uniform_int_distribution` kapalı bir aralıktaki tamsayıları eşit olasılıkla verir.** `std::uniform_int_distribution<T>{a, b}`, `a` ile `b` arasındaki (ikisi dahil) her tamsayıyı eşit olasılıkla üretir; `a ≤ b` olmalıdır (dağılımların önkoşulları sağlanmazsa davranış tanımsızdır). | [rand.dist.uni.int]/1-2; [structure.specifications]/3.3 (n4950), [res.on.expects]/1 (n4861) | doğru |
| 291e5cb0 | cümle | `b` verilmezse `T`'nin en büyük değeri, `a` da verilmezse 0 olur; şablon argümanının varsayılanı `int`'tir. | [rand.dist.uni.int] özeti | doğru |
| 5d328abe | cümle | `T` yalnızca `short`, `int`, `long`, `long long` ya da bunların `unsigned` biçimlerinden biri olabilir; bunların dışındaki bir türle (örneğin `char` ya da `bool`) kullanmak tanımsız davranıştır; aynı kısıt `std::discrete_distribution` için de geçerlidir. | [rand.req.genl]/1.5, [rand.dist.samp.discrete] özeti (IntType); n4861 = n4950. LWG 4109 P4037R1 ile çözüldü (2026-03): çalışma taslağında signed/unsigned char destekleniyor, öteki türler sentaks hatası ya da gerçeklemeye bağlı. N5047 LWG Poll 21'de kusur raporu diye değil düz değişiklik diye kabul edildiği için C++26 sayıldı | doğru |
| e0348180 | cümle | `a()` ve `b()` üye fonksiyonları aralığın uçlarını verir. | [rand.dist.uni.int]/4-5 | doğru |
| 6c2f0fce | cümle | **`std::uniform_real_distribution` yarı açık bir aralığa düzgün yayılmış gerçek sayılar verir.** Aralığın eşit uzunluktaki parçalarına düşme olasılıkları eşittir. | [rand.dist.uni.real]/1 (sabit yoğunluk 1/(b - a)) | doğru |
| 703b6ee2 | cümle | `std::uniform_real_distribution<T>{a, b}` `a ≤ x < b` koşulunu sağlayan `x` değerleri üretir: `a` aralığa dahildir, `b` dahil değildir. | [rand.dist.uni.real]/1 | doğru |
| 7d724e39 | cümle | `a ≤ b` olmalı ve `b − a`, `T`'nin en büyük değerini aşmamalıdır. | [rand.dist.uni.real]/2; a == b önkoşula uyar ama yoğunluk tanımsızdır (Not 1, LWG 2168) | doğru |
| db091327 | cümle | `b` verilmezse 1.0, `a` da verilmezse 0.0 olur; bu yüzden 1.0'dan büyük tek bir argüman `a ≤ b` önkoşulunu çiğner. | [rand.dist.uni.real] özeti (a, b = 1.0; varsayılan 0.0) ve /2 | doğru |
| c1a17a08 | cümle | Şablon argümanının varsayılanı `double`'dır; `T` yalnızca `float`, `double` ya da `long double` olabilir; başka bir türle (örneğin `int`) kullanmak tanımsız davranıştır. | [rand.dist.uni.real] özeti, [rand.req.genl]/1.4; n4950'de de yalnız üç tür (P4037R1 C++26 değişikliği, bkz. 5d328abe) | doğru |
| 5ae3c0b7 | cümle | Aynı kısıt `std::normal_distribution` için de geçerlidir. | [rand.dist.norm.normal] özeti (RealType), [rand.req.genl]/1.4 | doğru |
| 1e7ba6fa | cümle | **`std::normal_distribution` değerleri ortalama çevresinde çan eğrisi biçiminde verir.** `std::normal_distribution<T>{ortalama, sapma}` (`sapma`, standart sapmadır) normal dağılıma uyan gerçek sayılar üretir; değerlerin çoğu ortalamaya yakındır, ortalamadan uzaklaştıkça sıklık azalır. | [rand.dist.norm.normal]/1 | doğru |
| 682fccdd | cümle | Standart sapma pozitif olmalıdır. | [rand.dist.norm.normal]/2 (0 < stddev) | doğru |
| c88b09c4 | cümle | Varsayılanlar ortalama için 0.0, standart sapma için 1.0'dır; şablon argümanının varsayılanı `double`'dır: | [rand.dist.norm.normal] özeti | doğru |
| 36052d5c | kod | 4 satır, ilki: `std::normal_distribution<> boy{175.0, 7.0};    // ortalama 175, standart sapma 7` | iki derleyicide derlendi; eng önceki bloktan | uygun |
| f1f870b3 | cümle | `std::lround` (`<cmath>`) bir gerçek sayıyı en yakın tamsayıya yuvarlayıp `long` türünden verir. | [cmath.syn] (long int lround), C 7.12.9.7 (cppreference üzerinden) | doğru |
| 508709c3 | cümle | Döngüden sonra en büyük sayımların 175 ve çevresindeki anahtarlarda olması beklenir. | testte en büyük sayımlar 172-178 arasında | uygun |
| 656ad2b2 | cümle | **Şablon argümanı yazılmazsa varsayılanı kullanılır ya da argümanlardan çıkarılır.** Boş açılı parantez varsayılan şablon argümanını seçer. | [temp.arg.general]/5 (n4950; boş <> varsayılanı seçer), [over.match.class.deduct] | doğru |
| 649d317b | cümle | C++17'den itibaren CTAD (Kısım 22.4) şablon argümanını kurucu işlevin argümanlarından da çıkarabilir: | [over.match.class.deduct]/1; C++17'de geldi (n4659) | doğru |
| 710e1769 | kod | 5 satır, ilki: `std::uniform_int_distribution<> d1;            // int; 0 ile int'in en büyük değeri arası` | CTAD türleri static_assert ile, varsayılan parametreler assert ile sınandı | uygun |
| 327a0c2e | cümle | Gerçek sayı dağılımlarında CTAD kullanılırken argümanlar gerçek sayı olarak yazılmalıdır: `{0, 1}` yazılırsa şablon argümanı `int` çıkarılır ve bu tanımsız davranıştır. | [over.match.class.deduct], [rand.req.genl]/1.4 (P4037R1 C++26 değişikliği, bkz. 5d328abe) | doğru |
| 67856bb5 | cümle | **`std::discrete_distribution` her değerin gelme olasılığını ağırlıklarla belirler.** `n` tane ağırlık verilirse 0 ile `n − 1` arasındaki (ikisi dahil) tamsayıları üretir; `i` değerinin gelme olasılığı, `i` indisli ağırlığın (ilk ağırlığın indisi 0) bütün ağırlıkların toplamına oranıdır. | [rand.dist.samp.discrete]/1-2 | doğru |
| e68872e1 | cümle | Ağırlıklar sonlu (NaN ya da sonsuz olmayan) ve negatif olmayan sayılar olmalı, toplamları sıfırdan büyük olmalıdır. | [rand.dist.samp.discrete]/2 | doğru |
| d39faf3a | cümle | Ağırlıklar bir iteratör aralığıyla ya da küme parantezi içinde verilebilir. | [rand.dist.samp.discrete]/4-7 | doğru |
| 6b02c58d | cümle | Hiç ağırlık verilmezse dağılım her zaman 0 verir. | [rand.dist.samp.discrete]/3 ve Not 1, /5 (boş aralıkta n = 1); testte 0 | doğru |
| f45436a2 | cümle | Şablon argümanının varsayılanı `int`'tir. | [rand.dist.samp.discrete] özeti | doğru |
| 13076eee | cümle | `probabilities` üye fonksiyonu olasılıkları bir `std::vector<double>` olarak döndürür: | [rand.dist.samp.discrete]/12 | doğru |
| 9bb858ba | kod | 8 satır, ilki: `std::array<double, 6> agirlik{10, 10, 10, 10, 10, 12};` | iki derleyicide derlendi; p[5] = 12.0 / 62, d3: 0-3 sınandı | uygun |
| e768cf4a | cümle | **`std::shuffle` bir aralığın elemanlarını bir motor kullanarak rastgele sıraya koyar.** `std::shuffle(first, last, eng)` (`<algorithm>`) her sıralamanın eşit olasılıkla çıkacağı biçimde elemanların yerini değiştirir. | [alg.random.shuffle]/2 | doğru |
| 1b6371bc | cümle | Rastgele erişimli iteratör ister (Kısım 23.2). | [alg.random.shuffle] imzası (RandomAccessIterator), [algorithms.requirements] | doğru |
| 66e76532 | cümle | Motoru kopyalamaz; verilen motor değişkeninin kendisini kullanır. | [alg.random.shuffle] imzası (UniformRandomBitGenerator&& g) ve /5 | doğru |
| 5b304baf | cümle | Dağılımlardan farklı olarak geçici bir motor da kabul eder. | [alg.random.shuffle] imzası (UniformRandomBitGenerator&& g); geçici motorla derlendi | doğru |
| f111bcda | cümle | Standart karıştırmanın yöntemini belirtmez; aynı tohumla bile sonuç gerçeklemeden gerçeklemeye değişebilir: | [alg.random.shuffle]/2, 4, 5: yöntem söylenmiyor | doğru |
| 1ca38b80 | kod | 2 satır, ilki: `std::vector<int> deste{1, 2, 3, 4, 5, 6, 7, 8};` | iki derleyicide derlendi | uygun |
| b21eac5f | cümle | Geçici motor (örneğin `std::mt19937{}`) her çağrıda yeniden kurulur ve çağrı bitince yok olur; aynı girdi her seferinde aynı biçimde karışabilir. | [class.temporary]/4, [rand.req.eng] tablosu E() (aynı ilk durum) | doğru |
| d8b38f2c | cümle | Karıştırmada adlandırılmış bir motor kullanın. | öneri cümlesi | uygun |
| 7ec57811 | atıf | Cilt I, Kısım 29.1 | 29.1 std::generate_n'i ve dağılım algoritmasının gerçeklemeye bağlı olduğunu anlatıyor | uygun |
| 3ed7ddfc | atıf | Cilt I, Kısım 2.4.5 | 2.4.5 T&'nin R-Value'ya bağlanmadığını anlatıyor | uygun |
| b3d95cde | atıf | Cilt I, Kısım 22.4 | 22.4 CTAD'ı tanıtıyor | uygun |
| 50fc7cee | atıf | Cilt I, Kısım 23.2 | 23.2 rastgele erişimli iteratörü tanıtıyor | uygun |
| ed900720 | başlık | 29.2 Dağılımlar | dağılım 29.1'de tanıtılmış, sözlükte var; CTAD 22.4'te | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 93284692 | Bir **dağılım** *(distribution)* ise motorun verdiği sayıları istenen aralığa ve olasılıklara göre dönüştürür (örneğin 1 ile 6 arasında bir zar değeri). |  doğru |
| f1f870b3 | `std::lround` (`<cmath>`) bir gerçek sayıyı en yakın tamsayıya yuvarlayıp `long` türünden verir. |  doğru |
| 553e117d | `std::mt19937`, `std::mersenne_twister_engine` sınıf şablonunun belirli parametrelerle tür eş ismidir ve 0 ile 2³² − 1 arasında (ikisi dahil) sayı üretir. |  doğru |
| f458aa23 | **`std::uniform_int_distribution` kapalı bir aralıktaki tamsayıları eşit olasılıkla verir.** `std::uniform_int_distribution<T>{a, b}`, `a` ile `b` arasındaki (ikisi dahil) her tamsayıyı eşit olasılıkla üretir; `a ≤ b` olmalıdır (dağılımların önkoşulları sağlanmazsa davranış tanımsızdır). |  doğru |
| faffae86 | Aynı türden ve aynı tohumla kurulan iki motor aynı sayı dizisini üretir; program her çalıştığında aynı diziyi üretmek (örneğin bir testi tekrarlanabilir kılmak) için tohum sabit tutulur. |  doğru |
| ea50d056 | Varsayılan kurucu işlevle kurulan bir `std::mt19937`'nin 10000. çağrısının 4123659995 değerini vermesi standartta yazılı bir koşuldur: |  doğru |
| 327a0c2e | Gerçek sayı dağılımlarında CTAD kullanılırken argümanlar gerçek sayı olarak yazılmalıdır: `{0, 1}` yazılırsa şablon argümanı `int` çıkarılır ve bu tanımsız davranıştır. |  doğru |
| d39faf3a | Ağırlıklar bir iteratör aralığıyla ya da küme parantezi içinde verilebilir. |  doğru |
| 291e5cb0 | `b` verilmezse `T`'nin en büyük değeri, `a` da verilmezse 0 olur; şablon argümanının varsayılanı `int`'tir. |  doğru |
| a8ede429 | Statik üye fonksiyonlar `min` ve `max` üretilebilecek en küçük ve en büyük değeri verir. |  doğru |

## Akıcılık notları
