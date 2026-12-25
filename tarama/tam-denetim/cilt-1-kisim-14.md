# Tam denetim — Cilt I Kısım 14

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-13-14)

`gecisler/cilt-1-temel/kisim-13-14.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e063db6f | cümle | Atama fonksiyonu, Kısım 13'te derleyicinin sizin yerinize yazabildiği fonksiyonlardan biri olarak karşınıza çıktı. | [class.copy.assign]/2 ve [special]/1 (n4861, n4950): kopyalayan (ve taşıyan) atama operatörü bildirilmediğinde örtülü bildirilir. Kısım 13.1 tablosunda ikisi de var. | doğru |
| 5f6c744c | cümle | Adındaki `operator=` yazımı rastlantı değildir: atama, kendi türleriniz için *overload* edilebilen operatörlerden yalnızca biridir. | [over.oper]/1 listesinde `=` var, [over.ass]/1 sınıf için overload edilebileceğini söyler; aynı listede başka operatörler de var. | doğru |
| c3a84caa | atıf | Cilt I, Kısım 13 | 13.1 altı özel üye fonksiyonu, ikisi atama olmak üzere anlatıyor. | uygun |

## Kısım 14 — *Operator Overloading*

`cilt-1-temel/kisim-14-operator-overloading/14-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 18fb8f3b | atıf | Cilt I, Kısım 14 | Kısım başlığı; 14.1–14.7 bu konuyu anlatıyor. | uygun |
| b990ad47 | başlık | Kısım 14 — *Operator Overloading* | Terim sözlükte (operator overloading, çevrilmedi, Cilt I 14.1); ilk cümlede açıklanıyor. | uygun |

## 14.1 Amaç

`cilt-1-temel/kisim-14-operator-overloading/14-01-amac.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 67d5daf6 | cümle | *Operator overloading*, kendi yazdığınız türlerin dilin operatörleriyle kullanılabilmesini sağlar. | [over.oper]/1, /7: operatör fonksiyonu sınıf ve numaralandırma türleri için operatörü gerçekler; [over.match.oper]/2 ifade gösterimini fonksiyon çağrısına çevirir. | doğru |
| c552d39a | kod | 3 satır, ilki: `Kesir a{1, 2}, b{1, 3};` | Tam programa konup iki derleyici, C++20 ve C++23 ile çalıştırıldı: 5/6 yazar. Yorumlar doğru. | uygun |
| ab5521ba | cümle | Amaç kurnazlık değil, **okunabilirliktir.** | Tasarım görüşü; dil iddiası yok. | uygun |
| 74c58dd8 | cümle | `a.topla(b)` yerine `a + b` yazabilmek, ancak operatörün o tür için doğal bir anlamı varsa doğrudur: kesirler için toplama, akımlar için yazma gibi. | Tasarım öğüdü; dil iddiası yok. | uygun |
| 99b0518c | cümle | Operatöre beklenmedik bir anlam yüklemek, kodu kısaltır ama okunmaz hâle getirir. | Tasarım öğüdü; dil iddiası yok. | uygun |
| f149057b | başlık | 14.1 Amaç | Terim içermiyor. | uygun |

## 14.2 Kurallar

`cilt-1-temel/kisim-14-operator-overloading/14-02-kurallar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7437cb63 | cümle | ***Overload* edilemeyen operatörler** vardır: `.`, `.*`, `::`, `?:`, `sizeof`, `typeid`, `alignof`, `noexcept`. | Hafif: sayılan sekizi doğru ([over.oper]/3 notu `.` `.*` `::` `?:`; öteki dördü [over.oper]/1'in kapalı listesinde yok), ama liste tam gibi veriliyor ve dört tür dönüştürme operatörünü (`static_cast`, `const_cast`, `dynamic_cast`, `reinterpret_cast`) atlıyor. Standart da ([expr.static.cast]/1: "The static_cast operator") kitabın Kısım 10'u da bunlara operatör diyor; onlar da overload edilemez. | eksik |
| 7032c222 | cümle | **Yeni operatör uyduramazsınız.** `**` diye bir operatör tanımlayamazsınız. | [over.oper]/1: `operator`den sonra gelebilecekler kapalı listedir; [lex.operators]/1'de `**` diye bir simge yok. `operator**` iki derleyicide de reddedildi. | doğru |
| 1a8a5688 | cümle | **Önceliği, birleşme yönünü ve operand sayısını değiştiremezsiniz.** `+` operatörü iki operand alır ve `*`'tan sonra değerlendirilir; *overload* etmek bunu değiştirmez. | İlk cümle doğru ([over.oper]/7). Örnek ise iki yönden yanıltıyor: (1) `+` yalnızca iki operandlı değildir; tekli biçimi de vardır ve ayrıca overload edilebilir ([over.oper]/2), önceliği de `*`'tan yüksektir: `+a * b`'de `+` önce çalışır (testte doğrulandı). (2) Öncelik gruplamayı belirler, değerlendirme sırasını değil: `(a + b) * c`'de `+` önce çalışır, `f() + g() * h()`'de `f` önce çağrılabilir. Kitapta öncelik başka yerde açıklanmadığı için okur bunu değerlendirme sırası sanır. | eksik |
| 1a4867af | cümle | **En az bir operand kullanıcı tanımlı tür olmalıdır.** Yerleşik türler için operatör *overload* edemezsiniz. | Hafif: iddia doğru ([over.oper]/7: üye olmayan operatör fonksiyonunun en az bir parametresi sınıf, enum ya da bunlara referans olmalı; `operator+(int,int)` ve `operator+(S*,S*)` reddedildi; CWG2931 bunu değiştirmiyor). Sorun tanıtımda: sözlük "kullanıcı tanımlı tür"ün (user-defined type) ilk geçtiği yer olarak 14.2'yi gösteriyor, ama terim burada İngilizcesiyle tanıtılmıyor; enum'ların da bu kapsama girdiği söylenmiyor, 14.7 ise buna dayanıyor. | biçim |
| 2058389b | cümle | **Operatör fonksiyonları ya isim alanı kapsamında (Kısım 16) bir fonksiyon, ya da `static` olmayan bir üye fonksiyon olmalıdır.** C++20'de tek istisnası, üye olarak yazıldıklarında örtülü olarak `static` olan `operator new`, `operator delete` ve dizi biçimleri `operator new[]`, `operator delete[]`'tir (Kısım 15); C++23 ayrıca `operator()` ve `operator[]`'in `static` olmasına izin verir. | Hafif: iddia doğru: [over.oper]/7 ve /5 (n4861), [class.free]/1 (açıkça yazılmasa da static), n4950 [over.oper.general]/7, [over.call]/1, [over.sub]/1 (P1169R4, P2589R1); öteki operatörlerde static C++23'te de reddediliyor. Sorun: static `operator()`/`operator[]` kitapta ilk ve tek burada geçiyor, ama Standart Notu — C++23 kutusu yok; 0.2 okura C++23 ile gelenlerin ilk geçtiği yerin kutuyla belirtileceğini söylüyor, BAKIM.md de bunu istiyor. | biçim |
| 72e88624 | cümle | Dördü üye fonksiyon olmak **zorundadır**: `=`, `[]`, `()`, `->`. | [over.ass]/1, [over.sub]/1, [over.call]/1, [over.ref]/1 (n4861 ve n4950: hepsi üye fonksiyon). Dördünün üye olmayan biçimi iki derleyicide de reddedildi; `+=` kabul edildi. | doğru |
| 1f1d58a4 | atıf | Cilt I, Kısım 16 | 16.2 isim alanlarını ve global isim alanını anlatıyor; isim alanı kapsamı 2.2'de tanımlı. | uygun |
| eff248b2 | atıf | Cilt I, Kısım 15 | Hafif: atıf `operator new`/`operator delete` üye fonksiyonları için veriliyor; Kısım 15 ise `new` ve `delete` ifadelerini anlatıyor. `operator new` orada yalnızca 15.5'in son cümlesinde, Cilt II Kısım 17'ye gönderme olarak geçiyor; üye ya da örtülü static oldukları anlatılmıyor (konu Cilt II 17.2'de). | sorun |
| 79d0c921 | başlık | 14.2 Kurallar | Terim içermiyor. | uygun |

## 14.3 Üye mi, global mi

`cilt-1-temel/kisim-14-operator-overloading/14-03-uye-mi-global-mi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2e7922a5 | cümle | Seçim, sol operandın ne olduğuna bakılarak yapılır. | Seçim öğüdü; simetri istisnası aynı bölümde, zorunlu üyeler 14.2'de söyleniyor. | uygun |
| d0e29714 | cümle | **Sol operand kendi sınıfınızsa** üye fonksiyon yazabilirsiniz. | [over.binary]/1, [over.match.oper]/3.1: üye adaylar sol operandın sınıfında aranır. | doğru |
| 7363d014 | cümle | Bu durumda sol operand fonksiyonun çağrıldığı nesne (`*this`), sağ operand parametre olur. | [over.binary]/1: `x @ y`, `x.operator@(y)` olarak yorumlanır. | doğru |
| fe4732e5 | kod | 5 satır, ilki: `class Kesir {` | İki derleyici, C++20 ve C++23 ile derlendi. 12.13 `explicit`i ve dönüştüren kurucu işlevi anlatıyor; yorumdaki atıf doğru. | uygun |
| 41bd3d79 | cümle | **Sol operand başka bir türse** üye fonksiyon yazamazsınız; o türün sınıfına müdahale edemezsiniz. | [over.match.oper]/3.1: üye adaylar yalnızca sol operandın (T1) sınıfında aranır; sınıf değilse küme boştur. `==`/`!=` ve `<=>` için ters çevrilmiş adaylar aynı bölümdeki kutuda söyleniyor. | doğru |
| d0525cba | cümle | Akım operatörleri bu gruptadır: | Geçiş cümlesi; sol operand akımdır. | uygun |
| 6f43d5d6 | kod | 1 satır, ilki: `std::ostream& operator<<(std::ostream& os, const Kesir& k);` | Geçerli bildirim; derlendi. | uygun |
| b882e200 | cümle | Sol operand `std::ostream` olduğu için bu fonksiyon üye olamaz. | [over.binary]/1, [over.match.oper]/3.1: üye olsaydı `std::ostream`in üyesi olması gerekirdi. | doğru |
| 620eb960 | cümle | **Simetri gerektiren aritmetik operatörlerde üye olmayan fonksiyon tercih edilir.** Üye fonksiyon yazarsanız sol operand kullanıcı tanımlı bir dönüşüme (örneğin dönüştüren kurucu işlevle) uğrayamaz. | [over.match.funcs]/5 (n4861; n4950 [over.match.funcs.general]/5): örtülü nesne parametresine kullanıcı tanımlı dönüşüm uygulanamaz. İlk cümle öğüt. | doğru |
| 165dc7ba | cümle | Yukarıdaki kurucu işlev `int`'ten dönüştürdüğü için: | [class.conv.ctor]/1: `explicit` olmayan `Kesir(int = 0, int = 1)` tek `int` ile çağrılabilir, dönüştüren kurucu işlevdir. | doğru |
| 2d8e8089 | kod | 3 satır, ilki: `Kesir k{1, 2};` | Test: üye `operator+` ile `k + 5` geçerli, `5 + k` hata; üye olmayanla ikisi de geçerli (iki derleyici, C++20 ve C++23). | uygun |
| 3126cf42 | not | Standart Notu — C++20 | Kutunun sürümü doğru: ters çevrilmiş adaylar n4861 [over.match.oper]/3.4'te var, n4659'da yok. "Neden değişti" satırı ve önerge numarası verilmemiş. C++23 cümlesindeki sürüm yanlışı 3c5d1448'de. | doğru |
| e6013d76 | cümle | **C++20 öncesi:** `==` ve `!=` için de aynı kısıt vardı; üye `operator==` ile `5 == k` yazılamazdı. | n4659 [over.match.oper]'da yeniden yazılmış aday yok; -std=c++17 ile `5 == k` ve `5 != k` iki derleyicide de hata. | doğru |
| 51089d09 | cümle | **C++20 ile:** `==` ve `!=` ifadelerinde `operator==`'nin operandları yer değiştirmiş biçimi de denenir; üye `bool operator==` ile `5 == k` ve `5 != k` de geçerlidir (Kısım 14.5; Cilt II, Kısım 16.4). | n4861 [over.match.oper]/3.4.3, /3.4.4, /9 (dönüş türü cv bool olmalı): `5 == k` → `k == 5`, `5 != k` → `!(k == 5)`. C++20 ve C++23 ile derlendi. İstisnası sonraki cümlede. | doğru |
| 3c5d1448 | cümle | C++23'ten itibaren, üye `operator==` ile aynı sınıfta ona karşılık gelen bir `operator!=` de bildirilmişse yer değiştirmiş biçim denenmez; `5 == k` ve `5 != k` sentaks hatasıdır. | Kural doğru (n4950 [over.match.oper]/3.4.3, /3.4.4, /4), sürüm yanlış: "C++23'ten itibaren" değil. P2468R2 kusur raporu olarak kabul edildi (N4918, CWG poll 3: "Accept as a Defect Report"; önergenin 3. bölümü C++20'ye karşı DR olmasını istiyor), yani C++20'ye de uygulanır. Üye `operator!=` de varken `5 == k` ve `5 != k`, -std=c++20 ile iki derleyicide de hata. | düzeltilmeli |
| a22b5600 | cümle | Üye `operator<` gibi sıralama operatörlerinde kısıt sürer (`<=>` için: Kısım 14.5; Cilt II, Kısım 16.4). | [over.match.oper]/3.4.1, /3.4.2: ilişkisel operatörler yalnızca `<=>` adaylarıyla yeniden yazılır. Yalnızca üye `operator<` varken `5 < k` C++20 ve C++23'te hata. | doğru |
| b3f79218 | atıf | Cilt II, Kısım 16.4 | 16.4 yeniden yazılmış ve ters çevrilmiş adayları (`b == a`, `!(b == a)`, `0 < (b <=> a)`) anlatıyor. | uygun |
| c79656c0 | atıf | Cilt I, Kısım 14.5 | 14.5 `!=`'nin `==` ile, sıralamanın `<=>` ile yeniden yazılmasını söylüyor; ayrıntı için birlikte verilen Cilt II 16.4 var. | uygun |
| 4195cc17 | başlık | 14.3 Üye mi, global mi | Başlık anlaşılır. "Global" sözcüğünün "üye olmayan" yerine kullanılmasının yarattığı sorun 057c6a56 ve 5dfd527e'de. | uygun |

## 14.4 `friend` ve ADL bağlantısı

`cilt-1-temel/kisim-14-operator-overloading/14-04-friend-ve-adl-baglantisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1fa223b9 | cümle | Global operatör fonksiyonlarının sınıfın `private` bölümüne erişmesi gerekir. | Hafif: her zaman gerekmez. Üye olmayan bir operatör fonksiyonu `private` üyeleri kullanmak zorunda değildir ([class.access]/1 yalnızca kullanabilenleri sınırlar); 14.5'in önerdiği `+=` üzerine kurulan `+` hiçbir `private` üyeye dokunmaz. Sonraki cümlenin ilk yolu (`public` arayüz) da `private` bölüme erişim değildir. | eksik |
| 8ccf9219 | cümle | İki yol vardır: sınıfın `public` arayüzünü kullanmak, veya fonksiyonu `friend` bildirmek. | [class.access]/1.1, /1.3, [class.friend]/1: `private` isimleri yalnızca üyeler ve friend'ler kullanabilir; ötekine `public` arayüz kalır. | doğru |
| 6b31630b | cümle | `friend` bildirimini **sınıf içinde tanımlayarak** yapmak yaygın bir uygulamadır: | [class.friend]/6: fonksiyon, yerel olmayan bir sınıfın friend bildiriminde tanımlanabilir. Yaygınlık bir gözlemdir. | doğru |
| 4fd64236 | kod | 9 satır, ilki: `class Kesir {` | İki derleyici, C++20 ve C++23 ile derlendi; matematik doğru. | uygun |
| 4ce9552e | cümle | Bu `operator+` fonksiyonu sınıfın üyesi **değildir**; sınıfın bulunduğu isim alanının (burada global isim alanının) bir fonksiyonudur. | n4861 [namespace.memdef]/3 ve n4950 [dcl.meaning.general]/2.3: friend en içteki kuşatan isim alanının üyesidir; [class.friend]/6 örneği. | doğru |
| af08e28c | cümle | Ama ismi yalnızca argümana bağlı isim arama yoluyla, örneğin argümanlardan biri `Kesir` türündeyse, bulunur (Kısım 12.16, 16.5). | n4861 [namespace.memdef]/3, [basic.lookup.argdep]/4.3; n4950 [dcl.meaning.general]/2.1, [basic.lookup.argdep]/4.2. Örnekte isim alanı kapsamında ayrı bildirim yok, "yalnızca" doğru; ayrı bildirim durumu 12.16'da. | doğru |
| a7af33dd | cümle | Yani `a + b` ya da `operator+(a, b)` yazınca bulunur; `::operator+(a, b)` gibi nitelenmiş bir çağrıyla bulunmaz. | [basic.lookup.argdep]/1, [over.match.oper]/3.2. Test: `a + b` ve `operator+(a, b)` derlendi, `::operator+(a, b)` iki derleyicide de hata. | doğru |
| ab583252 | cümle | Sınıfın üyesi olmadığı için `Kesir::operator+` diye bir isim de yoktur. | Fonksiyon isim alanının üyesi ([namespace.memdef]/3); test: `Kesir::operator+(a, b)` iki derleyicide de hata. | doğru |
| 16b8837a | cümle | ADL'in *operator overloading*'deki asıl rolü budur: Kısım 16.5'te göreceğiniz gibi ADL, operatörlerin `a + b` biçiminde, nitelenmeden yazılabilmesini sağlar. | [over.match.oper]/3.2: operatör ifadesinde üye olmayan adaylar ADL ile de bulunur. 16.5 aynı şeyi `std::operator+` örneğiyle anlatıyor. "Asıl rolü" yazarın değerlendirmesi, yanıltmıyor. | doğru |
| 2550cf52 | atıf | Cilt I, Kısım 12.16 | 12.16 sınıf içinde bildirilen friend'in yalnızca ADL ile bulunduğunu söylüyor. | uygun |
| 33b9e0cd | atıf | Cilt I, Kısım 16.5 | 16.5 ADL'i, operatörleri ve friend fonksiyonları anlatıyor. | uygun |
| 6330769a | başlık | 14.4 `friend` ve ADL bağlantısı | Hafif: ADL kısaltması kitapta ilk kez bu başlıkta (ve bölümün son paragrafında) geçiyor, ama açılımı verilmiyor; bölümdeki "argümana bağlı isim arama" ile aynı şey olduğu söylenmiyor. Açılım ancak 16.5'te. Sözlük kısaltmaların açılımının ilk geçişte verildiğini söylüyor. | biçim |

## 14.5 Sık *overload* edilen operatörler

`cilt-1-temel/kisim-14-operator-overloading/14-05-sik-overload-edilen-operatorler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 057c6a56 | cümle | **Aritmetik operatörler.** Global yazın, `const` referans alın, değer döndürün. | "Global yazın" gereğinden dar: istenen üye olmaması; doğru yeri sınıfın kendi isim alanıdır. 16.2 "global"i hiçbir isim alanının içinde olmayan diye tanımlıyor. Sınıfı isim alanında olan okur operatörü global yazarsa ADL onu bulmaz ([basic.lookup.argdep]/2-4; 16.5); olağan arama da, kullanan kodun isim alanındaki aynı adlı operatörler global olanı gölgelediğinde bulamaz (5dfd527e'deki test). | eksik |
| 85fbb227 | kod | 1 satır, ilki: `Kesir operator+(const Kesir&, const Kesir&);` | Geçerli bildirim; anlatılan imzaya uyuyor. | uygun |
| b7a4d0de | cümle | `+=` biçimini üye fonksiyon olarak yazıp `+`'yı ona dayandırmak yaygın bir düzendir; tek yerde mantık, iki operatör. | Yaygın düzen; dil iddiası yok. | uygun |
| 69573197 | cümle | **Karşılaştırma operatörleri.** C++20 öncesinde altı karşılaştırma operatörünün her biri ayrı yazılırdı; `==` ve `<` yazıp diğerlerini bunlar cinsinden tanımlamak yaygındı. | n4659 [over.match.oper]'da yeniden yazma yok, her operatör ayrı fonksiyondu; altı operatör [expr.rel] ve [expr.eq]'dekilerdir. Yaygınlık bir gözlemdir. | doğru |
| 057cc760 | cümle | C++20'de `!=` ifadeleri `==` kullanılarak, sıralama ifadeleri de **üç yollu karşılaştırma operatörü** *(three-way comparison operator)* `<=>` tanımlıysa o kullanılarak yeniden yazılabilir; operatörü ayrıca yazdıysanız hangisinin kullanılacağına *overload resolution* (Kısım 9) karar verir: **Cilt II, Kısım 16.4.** | n4861 [over.match.oper]/3.4.1-3.4.3, /8, /9; [over.match.best]/2.8: ötekiler eşitse yeniden yazılmamış aday seçilir. n4950'de de böyle. Terim İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| 6856a128 | cümle | **İndisleme operatörü.** Üye fonksiyon olmak zorundadır. | [over.sub]/1 (n4861: static olmayan üye; n4950: üye fonksiyon). Üye olmayan `operator[]` iki derleyicide de hata. | doğru |
| 242cabe9 | cümle | `const` ve `const` olmayan iki sürüm yazılır: | Yaygın yazım öğüdü; dil iddiası yok. | uygun |
| b0baa4d4 | kod | 2 satır, ilki: `int&       operator[](std::size_t i);` | Sınıf içinde iki derleyici, C++20 ve C++23 ile derlendi. | uygun |
| febe98b4 | cümle | Köşeli parantezin içine parantezsiz bir virgül operatörü yazmak C++20'de artık önerilmiyordu; C++23'te ise buradaki virgül argümanları ayırır. | n4861 [depr.comma.subscript]/1, [expr.sub]/2; n4950 [expr.sub]/1, [expr.comma]/2 notu. | doğru |
| c85d429e | cümle | Virgül operatörü gerçekten isteniyorsa ifade parantez içine alınır: | [expr.comma]/2; n4861 [depr.comma.subscript]/1 notu: parantezli biçim artık önerilmeyenler arasında değil. | doğru |
| d9c31b6b | kod | 2 satır, ilki: `int a[5]{};` | Çalıştırıldı: iki standartta ve iki derleyicide `a[2]` 31 oldu. | uygun |
| e099978b | not | Standart Notu — C++23 | P2128R6 C++23'e girdi (n4950 [over.sub]/1, [expr.sub]/1), P1161R3 C++20'de artık önerilmiyor yaptı (n4861 [depr.comma.subscript]). "Neden değişti" önergelerde yazıyor (d53a0b27). | doğru |
| 883486c5 | cümle | **C++23 öncesi:** `a[1, 2]` içindeki virgül, virgül operatörüydü; soldaki operandın değerini atıp sağdakini verdiği için ifade `a[2]` demekti. | n4861 [expr.comma]/1: sol ifade değeri atılan ifadedir, sonuç sağ operandın değeridir. C++20 ile çalıştırıldı: `a[1, 2]` `a[2]`'dir. | doğru |
| 54346703 | cümle | C++20'de bu yazım artık önerilmiyordu. | n4861 [depr.comma.subscript]/1. | doğru |
| cb5dc8e9 | cümle | **C++23 ile:** Virgül argümanları ayırır; yerleşik `[]` ve tek parametreli bir `operator[]` tek argüman aldığı için aynı ifade sentaks hatasıdır. | n4950 [expr.sub]/1, /2 (yerleşik `[]` tek atama ifadesi ister), [over.sub]/2 örneği. C++23 ile dizide ve tek parametreli `operator[]`'de iki derleyicide de hata. | doğru |
| d53a0b27 | cümle | **Neden değişti:** Köşeli parantezdeki virgül operatörü kafa karıştırıyor ve hataya yol açıyordu; bu yazım çok boyutlu erişim için daha yararlıydı (P1161R3, P2128R6). | P1161R3 §3: "it is confusing when encountered and error-prone when used" ve sözdiziminin çok boyutlu sınıfları indislemeye daha uygun olduğu; P2128R6 özet ve gerekçe bölümü çok boyutlu erişimi anlatıyor. | doğru |
| 5dfd527e | cümle | **Akım operatörleri.** Global olmak zorundadır. | Zorunlu olan global olmak değil, sınıfın üyesi olmamaktır ([over.oper]/7: "non-member function"; hangi isim alanında olduğu serbest, 14.4'teki gibi sınıf içinde friend de olabilir). Yanlış genelleme zarar verir: sınıfı `mat` isim alanında, `operator<<`'ı global yazılan örnek `std::cout << x` ile derlendi, `std::ostream_iterator` ile iki derleyicide de derlenmedi; operatör `mat`'a alınınca derlendi. Aynı cümle 26.7'de de var. | eksik |
| 581eaf57 | cümle | Akımı referansla alır ve referansla döndürür; zincirleme kullanım bu sayede çalışır. | [expr.shift]/1: `<<` soldan sağa gruplanır; [ostream.inserters], [ostream.formatted.reqmts]: standart operatörler de akımı referansla döndürür. `std::cout << c << ' ' << c` çalıştırıldı. | doğru |
| 0db42e24 | kod | 4 satır, ilki: `std::ostream& operator<<(std::ostream& os, const Kesir& k)` | Kısmın kendi `Kesir`'iyle derlenmiyor: 14.4'te `pay` ve `payda` `private`, sınıf bu `operator<<`'ı friend bildirmiyor. İki derleyicide de "private" hatası. 14.4 iki yolu (public arayüz, friend) saymışken burada ikisi de kullanılmıyor ve söylenmiyor. Yalnızca üyeleri açık bir `Kesir` ile derlenir. | sorun |
| a02f2ac1 | atıf | Cilt I, Kısım 9 | 9.3–9.7 overload resolution'ı anlatıyor. | uygun |
| 3080700b | atıf | Cilt II, Kısım 16.4 | 16.4 yeniden yazmayı ve `= default` ile `<=>`'yi anlatıyor. | uygun |
| fd36e8be | başlık | 14.5 Sık *overload* edilen operatörler | overload yazımı sözlüğe uygun. | uygun |

## 14.6 Önek ve sonek ayrımı

`cilt-1-temel/kisim-14-operator-overloading/14-06-onek-ve-sonek-ayrimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9e56cbce | cümle | `++` ve `--` operatörlerinin iki biçimi vardır ve imzaları ayırt edilmelidir. | [over.inc]/1, /2: önek ve sonek aynı adlı, parametreleriyle ayrılan iki fonksiyondur. | doğru |
| 7092da04 | cümle | Sonek biçimi, hiçbir işe yaramayan bir `int` parametre alır; bu parametre yalnızca ayırt etme amaçlıdır. | [over.inc]/1: sonek biçimi `int` türünde ek parametre alır, operatörle çağrıldığında değeri sıfırdır. | doğru |
| dd598f1d | kod | 5 satır, ilki: `class Sayac {` | [over.inc]/1 örneğiyle aynı biçim; gövdeleriyle derlenip çalıştırıldı. | uygun |
| c429c460 | cümle | Geri dönüş türleri de geleneksel olarak farklıdır ve yerleşik operatörleri, dolayısıyla Kısım 2.4'teki değer kategorilerini taklit eder: önek biçimi L-Value üretir, bu yüzden referans döndürür; sonek biçimi PR-Value üretir, bu yüzden değer döndürür. | [expr.pre.incr]/1: sonuç L-Value; [expr.post.incr]/1: sonuç PR-Value. [expr.call]: referans döndüren çağrı L-Value, değer döndüren PR-Value. "Geleneksel" denmiş. | doğru |
| e75d9a9b | cümle | Standart geri dönüş türünü belirlemez; bu bir gelenektir. | [over.inc] geri dönüş türü için koşul koymaz; `void` döndüren iki biçim iki derleyicide de derlendi. | doğru |
| 981bf3f1 | cümle | Sonek biçimi eski değerin bir kopyasını döndürmek zorunda olduğu için daha pahalıdır. | Hafif: "zorunda" standartta yok ve bir önceki cümleyle ("standart geri dönüş türünü belirlemez") çelişiyor; standart kütüphanede bile `void operator++(int)` var ([range.istream.iterator]). "Daha pahalıdır" da koşulsuz: standart maliyet söylemez; fark kopyalanması pahalı türlerde önem kazanır. | gerçekleme |
| 6a3105b6 | cümle | Dönüş değerini kullanmıyorsanız önek biçimini tercih edin. | Yazım öğüdü; iki biçim de geçerli. | uygun |
| 0dd4eea5 | atıf | Cilt I, Kısım 2.4 | 2.4.4 `++x`'i L-Value, `x++`'ı R-Value (PR-Value) olarak listeliyor. | uygun |
| 7bf79820 | başlık | 14.6 Önek ve sonek ayrımı | Terimler bölümde açıklanıyor. | uygun |

## 14.7 Bit bayrakları

`cilt-1-temel/kisim-14-operator-overloading/14-07-bit-bayraklari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 34ef20c5 | cümle | Kısım 5.3'te, kapsamlandırılmamış `enum` kullanmak için "bilinçli bir sebep" gerektiğini ve bit bayraklarının o sebeplerden biri olduğunu söylemiştik. | 5.3'ün son kutusu aynen bunu söylüyor ("bilinçli bir sebep", bit bayrakları). | uygun |
| 541e2ada | cümle | Sebep şudur: | Geçiş cümlesi. | uygun |
| 2a4e9718 | kod | 2 satır, ilki: `enum Yetki { Oku = 1, Yaz = 2, Calistir = 4 };` | [expr.or]/1 ve [conv.prom]/3: kapsamlandırılmamış enum tamsayıya yükseltilir. Derlendi; yorum doğru. | uygun |
| 1adba5e3 | cümle | `enum class` ile aynı şeyi yazmak, `\|`, `&` ve `~` operatörlerini *overload* etmeyi gerektirir: | [expr.or]/1, [expr.bit.and]/1, [expr.unary.op]/10: operand tamsayı ya da kapsamlandırılmamış enum olmalı; [dcl.enum]/10 `enum class`'ta örtülü dönüşüm yok. Test: `operator\|` yazılmadan `Yetki::Oku \| Yetki::Yaz` hata. | doğru |
| 62a792f5 | kod | 5 satır, ilki: `enum class Yetki : unsigned { Oku = 1, Yaz = 2, Calistir = 4 };` | İki derleyici, C++20 ve C++23 ile derlendi; temel tür belli olduğu için birleşik değerler `Yetki`'nin değer aralığındadır ([dcl.enum]/8). | uygun |
| 8f924739 | cümle | Karşılığında tür güvenliğini kazanırsınız; `Yetki` ile başka bir `enum class` yanlışlıkla birleştirilemez. | [dcl.enum]/10: `enum class`'tan örtülü dönüşüm yok; `Yetki::Oku \| Renk::K` iki derleyicide de hata. | doğru |
| 37a32c20 | cümle | Birkaç satır *operator overloading*, bunun makul bir bedelidir. | Yazarın değerlendirmesi. | uygun |
| 65e7ae22 | cümle | Bit sayısı derleme zamanında belliyse standart kütüphanedeki `std::bitset` de kullanılabilir (Kısım 23.28). | [template.bitset]: `template<size_t N> class bitset`; N derleme zamanı sabiti. | doğru |
| 819fe9f4 | atıf | Cilt I, Kısım 5.3 | 5.3 `enum class`'ı ve bit bayrakları istisnasını anlatıyor. | uygun |
| b164236c | atıf | Cilt I, Kısım 23.28 | 23.28 `std::bitset`'i anlatıyor, "Bayraklar" başlığı 14.7'ye bağlanıyor. | uygun |
| 4d28369d | başlık | 14.7 Bit bayrakları | Konu bölümde örnekle açıklanıyor. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 3c5d1448: üye `operator!=` varken `5 == k` C++20'de de geçersizdir

Kural P2468R2 ile kusur raporu olarak kabul edildi (N4918, CWG 3. oylama).

```cpp
struct Sayi {
    int v;
    Sayi(int x) : v(x) {}
    bool operator==(const Sayi& o) const { return v == o.v; }
    bool operator!=(const Sayi& o) const { return v != o.v; }
};

bool dene(const Sayi& k) { return 5 == k; }      // sentaks hatası
```

### Test 2 — 5dfd527e: üye olmayan akım operatörü sınıfın isim alanında olabilir

```cpp
#include <iostream>
#include <iterator>

namespace mat {
    struct Kesir { int pay, payda; };
    std::ostream& operator<<(std::ostream& os, const Kesir& k) { return os << k.pay << '/' << k.payda; }
}

void dene(mat::Kesir k)
{
    std::ostream_iterator<mat::Kesir> it{std::cout};
    *it = k;
}
```

### Test 3 — 0db42e24: `private` elemanlara friend olmayan fonksiyondan erişilemez

```cpp
#include <ostream>

class Kesirli { int pay = 1, payda = 2; };
std::ostream& operator<<(std::ostream& os, const Kesirli& k)
{
    return os << k.pay;      // sentaks hatası
}
```

### Test 4 — 981bf3f1: sonek biçimi kopya döndürmek zorunda değildir

```cpp
struct Sayac {
    int n = 0;
    Sayac& operator++() { ++n; return *this; }
    void operator++(int) { ++n; }
};
void dene(Sayac s) { s++; ++s; }
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 7363d014 | Bu durumda sol operand fonksiyonun çağrıldığı nesne (`*this`), sağ operand parametre olur. |  doğru |
| 581eaf57 | Akımı referansla alır ve referansla döndürür; zincirleme kullanım bu sayede çalışır. |  doğru |
| 057cc760 | C++20'de `!=` ifadeleri `==` kullanılarak, sıralama ifadeleri de **üç yollu karşılaştırma operatörü** *(three-way comparison operator)* `<=>` tanımlıysa o kullanılarak yeniden yazılabilir; operatörü ayrıca yazdıysanız hangisinin kullanılacağına *overload resolution* (Kısım 9) karar verir: **Cilt II, Kısım 16.4.** |  doğru |
| af08e28c | Ama ismi yalnızca argümana bağlı isim arama yoluyla, örneğin argümanlardan biri `Kesir` türündeyse, bulunur (Kısım 12.16, 16.5). |  doğru |
| 16b8837a | ADL'in *operator overloading*'deki asıl rolü budur: Kısım 16.5'te göreceğiniz gibi ADL, operatörlerin `a + b` biçiminde, nitelenmeden yazılabilmesini sağlar. |  doğru |
| e099978b | Standart Notu — C++23 |  doğru |
| e063db6f | Atama fonksiyonu, Kısım 13'te derleyicinin sizin yerinize yazabildiği fonksiyonlardan biri olarak karşınıza çıktı. |  doğru |
| 69573197 | **Karşılaştırma operatörleri.** C++20 öncesinde altı karşılaştırma operatörünün her biri ayrı yazılırdı; `==` ve `<` yazıp diğerlerini bunlar cinsinden tanımlamak yaygındı. |  doğru |
| e6013d76 | **C++20 öncesi:** `==` ve `!=` için de aynı kısıt vardı; üye `operator==` ile `5 == k` yazılamazdı. |  doğru |
| d0e29714 | **Sol operand kendi sınıfınızsa** üye fonksiyon yazabilirsiniz. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-14.md`'deki 18 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 3 ayrılık çıktı. 3 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, 3c5d1448 (satır 9; yeni denetim haklı): Eşleşen operator!= koşulu
  eskiden yazar kararıyla bilerek "C++23'ten itibaren" diye yazıldı (N4861'de yok, N4950'de var;
  karar notunda DR durumunun doğrulanmadığı da yazılı). Yeni liste koşulun kusur raporu olduğunu,
  C++20'ye de uygulandığını söylüyor; bulgu kabul edilirse bu karar geri alınır.
- **Eski kararı etkiliyor**, 1a4867af (satır 4; kuralda ayrılık yok, seçim): Eski tablo "en az
  bir operand kullanıcı tanımlı tür olmalı" cümlesinin numaralandırma türlerini anmadığını görmüş
  ve bunu bilerek basitleştirme saymıştı ("doğru (basitleştirme)"). Yeni liste aynı boşluğu
  (enum'ların kapsama girdiğinin söylenmemesi, 14.7'nin buna dayanması) ve terimin İngilizcesiyle
  tanıtılmamasını düzeltilecek "biçim" sorunu saymış. Kural hakkında ayrılık yok.
- **İki denetim çelişiyor**, 5dfd527e (satır 15; yeni denetim haklı): Eski tablo "akım
  operatörleri global" iddiasına doğru demiş; yeni liste "Global olmak zorundadır" cümlesini
  yanlış genelleme saymış: zorunlu olan sınıfın üyesi olmamaktır, hangi isim alanında olduğu
  serbesttir. Eski satır 13'ün "global yazın" öğüdündeki (057c6a56) sorun da aynı kökten; eski
  satır 10 bu ayrımı 14.4 için zaten yapmıştı.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
