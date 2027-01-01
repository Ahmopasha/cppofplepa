# Tam denetim — Cilt I Kısım 14

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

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
| 0e72fc15 | cümle | ***Overload* edilemeyen operatörler** vardır: `.`, `.*`, `::`, `?:`, `sizeof`, `typeid`, `alignof`, `noexcept` ve Kısım 10'daki dört tür dönüştürme operatörü (`static_cast`, `const_cast`, `reinterpret_cast`, `dynamic_cast`). | [over.oper]/1 dilbilgisinde sizeof, typeid, alignof, noexcept ve dört dönüştürme operatörü yok, /3 notu . .* :: ?: için açıkça yasaklar (n4861, n4950). Atıf verilen Kısım 10 dört operatörü anlatıyor. | doğru |
| 7032c222 | cümle | **Yeni operatör uyduramazsınız.** `**` diye bir operatör tanımlayamazsınız. | [over.oper]/1: `operator`den sonra gelebilecekler kapalı listedir; [lex.operators]/1'de `**` diye bir simge yok. `operator**` iki derleyicide de reddedildi. | doğru |
| d1034b80 | cümle | **Önceliği, birleşme yönünü ve operand sayısını değiştiremezsiniz.** İki operandlı `+`'nın önceliği `*`'ınkinden düşüktür, yani `a + b * c` ifadesi `a + (b * c)` demektir; *overload* etmek bunu değiştirmez. | n4861 [over.oper]/7 ve n4950 [over.oper.general]/7; öncelik [expr.add]/1 ve [expr.mul]/1 dilbilgisinden, testte a+b*c, a+(b*c) diye gruplandı. Eski eksik hemen ardından gelen operator() ve operator[] cümlesiyle (9a0f5a6b) giderildi. | doğru |
| 9a0f5a6b | cümle | `operator()` (Kısım 14.5) ve C++23'ten itibaren `operator[]` (Cilt II, Kısım 16.8) ise istediğiniz sayıda parametreyle tanımlanabilir. | operator(): n4861 ve n4950 [over.call]/1, istenen sayıda parametre; operator[]: n4861 [over.sub]/1 tam bir parametre, n4950 [over.sub]/1 istenen sayıda. Test: sıfır ve iki parametreli operator[] iki derleyicide de C++20'de hata, C++23'te geçerli. | doğru |
| a8e40793 | cümle | **En az bir operand kullanıcı tanımlı tür, yani bir sınıf ya da `enum` türü olmalıdır.** Yerleşik türler için operatör *overload* edemezsiniz. | [over.oper]/7 (n4950 7.2): üye olmayan operatör fonksiyonunun en az bir parametresi sınıf, enum ya da bunlara referans olmalı; üye fonksiyonda nesnenin kendisi sınıftır. Test: operator+(int, int) iki derleyicide hata; new ve delete'i ayrı tutan /5 cümleyi yanıltıcı kılmıyor. | doğru |
| da0c1cfa | cümle | **Operatör fonksiyonları ya isim alanı kapsamında (Kısım 16) bir fonksiyon, ya da `static` olmayan bir üye fonksiyon olmalıdır.** C++20'de tek istisnası, üye olarak yazıldıklarında örtülü olarak `static` olan `operator new`, `operator delete` ve dizi biçimleri `operator new[]`, `operator delete[]`'tir (Cilt II, Kısım 17.2); C++23'ten itibaren `operator()` ve `operator[]` de `static` olabilir. | n4861 [over.oper]/7 static üyeyi dışlar, [class.free]/1 ve sonrası new ile delete biçimlerini örtülü static yapar; n4950 [over.oper]/7.1, [over.call]/1 ve [over.sub]/1 yalnız () ve [] için static'e izin verir. Test: static operator() ve operator[] C++23'te derlendi, C++20'de ve static operator+ her ikisinde hata. | doğru |
| 72e88624 | cümle | Dördü üye fonksiyon olmak **zorundadır**: `=`, `[]`, `()`, `->`. | [over.ass]/1, [over.sub]/1, [over.call]/1, [over.ref]/1 (n4861 ve n4950: hepsi üye fonksiyon). Dördünün üye olmayan biçimi iki derleyicide de reddedildi; `+=` kabul edildi. | doğru |
| 09f9c91f | atıf | Cilt I, Kısım 10 | Kısım 10 dört tür dönüştürme operatörünü anlatıyor. | uygun |
| 632e1e5e | atıf | Cilt I, Kısım 14.5 | Cilt I 14.5'te çağrı operatörü anlatılıyor; parametre sayısını yazanın seçtiği orada da söyleniyor. | uygun |
| 5bbc8790 | atıf | Cilt II, Kısım 16.8 | Cilt II 16.8'in konusu birden çok parametreli operator[]; C++23 ile istenen sayıda parametre orada anlatılıyor. | uygun |
| 1f1d58a4 | atıf | Cilt I, Kısım 16 | 16.2 isim alanlarını ve global isim alanını anlatıyor; isim alanı kapsamı 2.2'de tanımlı. | uygun |
| 6660c4b2 | atıf | Cilt II, Kısım 17.2 | Cilt II 17.2 sınıf düzeyindeki operator new ve delete'in örtülü static olduğunu ve dizi biçimlerini anlatıyor. | uygun |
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
| 081a2e3f | cümle | Ancak üye `operator==` ile aynı sınıfta ona karşılık gelen bir `operator!=` de bildirilmişse yer değiştirmiş biçim denenmez; `5 == k` ve `5 != k` sentaks hatasıdır (sonradan yapılan ve C++20'ye de uygulanan bir düzeltme, P2468R2). | n4950 [over.match.oper]/4: aynı sınıfta karşılık gelen operator!= bulunursa operator== yer değiştirmiş aday vermez; N4918'deki CWG 3. oylaması P2468R2'yi kusur raporu olarak kabul etti. Test: 5 == k ve 5 != k, operator!= varken iki derleyicide C++20 ve C++23'te hata, yokken geçerli. | doğru |
| a22b5600 | cümle | Üye `operator<` gibi sıralama operatörlerinde kısıt sürer (`<=>` için: Kısım 14.5; Cilt II, Kısım 16.4). | [over.match.oper]/3.4.1, /3.4.2: ilişkisel operatörler yalnızca `<=>` adaylarıyla yeniden yazılır. Yalnızca üye `operator<` varken `5 < k` C++20 ve C++23'te hata. | doğru |
| c79656c0 | atıf | Cilt I, Kısım 14.5 | 14.5 `!=`'nin `==` ile, sıralamanın `<=>` ile yeniden yazılmasını söylüyor; ayrıntı için birlikte verilen Cilt II 16.4 var. | uygun |
| b3f79218 | atıf | Cilt II, Kısım 16.4 | 16.4 yeniden yazılmış ve ters çevrilmiş adayları (`b == a`, `!(b == a)`, `0 < (b <=> a)`) anlatıyor. | uygun |
| 4195cc17 | başlık | 14.3 Üye mi, global mi | Başlık anlaşılır. "Global" sözcüğünün "üye olmayan" yerine kullanılmasının yarattığı sorun 057c6a56 ve 5dfd527e'de. | uygun |

## 14.4 `friend` ve ADL bağlantısı

`cilt-1-temel/kisim-14-operator-overloading/14-04-friend-ve-adl-baglantisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0294c534 | cümle | Üye olmayan bir operatör fonksiyonu çoğu zaman sınıfın `private` bölümündeki bilgiye gerek duyar. | Normatif iddia yok; ardından iki yol (public arayüz, friend) doğru sayılıyor. | uygun |
| 8ccf9219 | cümle | İki yol vardır: sınıfın `public` arayüzünü kullanmak, veya fonksiyonu `friend` bildirmek. | [class.access]/1.1, /1.3, [class.friend]/1: `private` isimleri yalnızca üyeler ve friend'ler kullanabilir; ötekine `public` arayüz kalır. | doğru |
| 6b31630b | cümle | `friend` bildirimini **sınıf içinde tanımlayarak** yapmak yaygın bir uygulamadır: | [class.friend]/6: fonksiyon, yerel olmayan bir sınıfın friend bildiriminde tanımlanabilir. Yaygınlık bir gözlemdir. | doğru |
| 4fd64236 | kod | 9 satır, ilki: `class Kesir {` | İki derleyici, C++20 ve C++23 ile derlendi; matematik doğru. | uygun |
| 4ce9552e | cümle | Bu `operator+` fonksiyonu sınıfın üyesi **değildir**; sınıfın bulunduğu isim alanının (burada global isim alanının) bir fonksiyonudur. | n4861 [namespace.memdef]/3 ve n4950 [dcl.meaning.general]/2.3: friend en içteki kuşatan isim alanının üyesidir; [class.friend]/6 örneği. | doğru |
| 4a52a3a7 | cümle | Ama ismi yalnızca argümana bağlı isim arama (ADL) yoluyla, örneğin argümanlardan biri `Kesir` türündeyse, bulunur (Kısım 12.16, 16.5). | n4861 [namespace.memdef]/3 ve [basic.lookup.argdep]/4, n4950 [dcl.meaning.general]/2.1 ve [basic.lookup.argdep]/4.2. Test: a + b bulunuyor, ::operator+(a, b) hata. | doğru |
| a7af33dd | cümle | Yani `a + b` ya da `operator+(a, b)` yazınca bulunur; `::operator+(a, b)` gibi nitelenmiş bir çağrıyla bulunmaz. | [basic.lookup.argdep]/1, [over.match.oper]/3.2. Test: `a + b` ve `operator+(a, b)` derlendi, `::operator+(a, b)` iki derleyicide de hata. | doğru |
| ab583252 | cümle | Sınıfın üyesi olmadığı için `Kesir::operator+` diye bir isim de yoktur. | Fonksiyon isim alanının üyesi ([namespace.memdef]/3); test: `Kesir::operator+(a, b)` iki derleyicide de hata. | doğru |
| 16b8837a | cümle | ADL'in *operator overloading*'deki asıl rolü budur: Kısım 16.5'te göreceğiniz gibi ADL, operatörlerin `a + b` biçiminde, nitelenmeden yazılabilmesini sağlar. | [over.match.oper]/3.2: operatör ifadesinde üye olmayan adaylar ADL ile de bulunur. 16.5 aynı şeyi `std::operator+` örneğiyle anlatıyor. "Asıl rolü" yazarın değerlendirmesi, yanıltmıyor. | doğru |
| 2550cf52 | atıf | Cilt I, Kısım 12.16 | 12.16 sınıf içinde bildirilen friend'in yalnızca ADL ile bulunduğunu söylüyor. | uygun |
| 33b9e0cd | atıf | Cilt I, Kısım 16.5 | 16.5 ADL'i, operatörleri ve friend fonksiyonları anlatıyor. | uygun |
| 6330769a | başlık | 14.4 `friend` ve ADL bağlantısı | Giderildi: bölümün metni 'argümana bağlı isim arama (argument-dependent name lookup, ADL)' diye açılımı veriyor. Sözlükteki 'ilk geçtiği yer' sütunu için 1e4d8820'ye bakın. | uygun |

## 14.5 Sık *overload* edilen operatörler

`cilt-1-temel/kisim-14-operator-overloading/14-05-sik-overload-edilen-operatorler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f020297b | cümle | **Aritmetik operatörler.** Üye olmayan fonksiyon olarak, sınıfın bulunduğu isim alanında (Kısım 16.2) yazın; `const` referans alın, değer döndürün. | Öğüt cümlesi; isim alanı gerekçesi [basic.lookup.argdep]/4 ile uyumlu, atıf 16.2 isim alanlarını anlatıyor. | uygun |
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
| a255e589 | cümle | **Akım operatörleri.** Sınıfın üyesi olamazlar (Kısım 14.3). | [over.binary]/1: üye seçilirse ifade x.operator@(y) demektir; sol operand std::ostream ya da std::istream olduğu için fonksiyon kullanıcının sınıfının üyesi olamaz (14.3 bunu açıklıyor). | doğru |
| 7b582637 | cümle | Sınıfın bulunduğu isim alanında yazın; argümana bağlı isim arama onları orada bulur (Kısım 16.5). | [basic.lookup.argdep]/4 (n4861 /2-/4) ve [over.match.oper]/3: üye olmayan adaylar argüman türünün en içteki isim alanında da aranır; sınıfın isim alanındaki operatör böyle bulunur. | doğru |
| b3bd0e0b | cümle | Akımı referansla alır ve referansla döndürürler; zincirleme kullanım bu sayede çalışır. | [ostream.formatted.reqmts] ve [istream.formatted.reqmts]/1 kütüphanedeki biçimle aynıdır (*this döner); os << a << b ifadesi (os << a) << b diye gruplanır, dönen referans bir sonraki sol operanddır. | doğru |
| d8db89e6 | cümle | `private` bölüme erişmeleri gerekiyorsa Kısım 14.4'teki gibi `friend` yapılırlar: | [class.friend]/1 ile uyumlu; 'erişmeleri gerekiyorsa' koşulu public arayüz seçeneğini açık bırakıyor. | uygun |
| 108279f4 | kod | 23 satır, ilki: `class Kesir {` | İki derleyicide C++20 ve C++23 ile uyarısız derlendi; 3/4 ve boşluklu 5 / 6 okundu, 3/0, 3-4, abc, 3/, 3/x ve boş girdide akım başarısız, nesne 1/2 olarak değişmeden kaldı. Yorumlar doğru. | uygun |
| 132cda6f | cümle | `operator>>` okuduğu değeri nesneye yazacağı için onu `const` olmayan referansla alır. | const nesneye bağlı referansla üyelerine yazılamaz ([dcl.type.cv]); R-Value'ya yazmayı da önleyen Kesir& biçimi örnektekiyle aynı. | doğru |
| a52f87f4 | cümle | Okuma başarısız olursa nesneyi değiştirmez; çağıran kod başarısızlığı akımın durumundan (Kısım 26.3) anlar: `if (std::cin >> k)`. | Örnekte yazma yalnız üç okuma ve denetim başarılıysa yapılıyor; [iostate.flags]/1: akım bool bağlamında !fail() verir. Test: yedi bozuk girdide nesne değişmedi, if (is >> k) yanlış oldu. | doğru |
| 8e067cb4 | cümle | **Çağrı operatörü** *(function call operator)*. | [over.call]; sözlükte function call operator, Cilt I 14.5. | uygun |
| 8c70aa27 | cümle | Üye fonksiyon olmak zorundadır; Kısım 14.2'deki operand sayısı kuralı ona uygulanmaz, parametre sayısını siz seçersiniz. | [over.call]/1: üye fonksiyondur, parametre sayısı serbesttir (n4861 ve n4950). Test: sıfır ve üç parametreli biçim derleniyor, üye olmayan biçim hata. | doğru |
| 2d6d6e6d | cümle | `operator()` tanımlayan bir sınıfın nesnesi fonksiyon gibi çağrılabilir. | [over.call]/1: postfix-expression sınıf türündeyse ifade nesne.operator()(argümanlar) diye yorumlanır. | doğru |
| 869ff1ae | cümle | Böyle çağrılabilen nesnelere **fonksiyon nesnesi** *(function object)* denir: | [function.objects.general]/1 (n4861 [function.objects]/1): fonksiyon çağrısında kullanılabilen nesne fonksiyon nesnesidir. Terim ilk geçtiği yerde İngilizcesiyle, sözlükte 14.5 satırıyla var. | doğru |
| 5d9ab3d5 | kod | 11 satır, ilki: `class Buyuktur {` | İki derleyicide C++20 ve C++23 ile çalıştırıldı; b(15) true veriyor, yorumdaki b.operator()(15) açılımı [over.call]/1 ile aynı. | uygun |
| 6f4e35dc | cümle | Fonksiyondan farkı, veri elemanlarında bilgi taşıyabilmesidir; buradaki `esik` böyledir. | Örnekteki esik elemanı söyleneni gösteriyor; yanıltıcı değil. | uygun |
| 19d7a3b3 | cümle | Lambda ifadeleri (Kısım 24) böyle bir sınıfı sizin yerinize yazdırmanın kısa yoludur. | [expr.prim.lambda.closure]/1 ve sonrası: lambda, operator() üyesi olan adsız bir sınıf türü ve o türden nesne üretir; atıf verilen Kısım 24 bunu anlatıyor. | doğru |
| bec3c954 | cümle | **`*` ve `->` operatörleri.** | Paragraf başlığı; iddia yok. | uygun |
| 295fcb3d | cümle | Gösterici gibi kullanılan sınıflarda, örneğin akıllı göstericilerde (Kısım 25) ve iteratörlerde (Kısım 23.2) çoğunlukla birlikte *overload* edilir. | 'Çoğunlukla' diye sınırlı gözlem; 25.1'deki örnek ikisini birlikte overload ediyor, ileri atıflar verilmiş. | uygun |
| 79a7b4de | cümle | `operator->` üye fonksiyon olmak zorundadır ve bir gösterici ya da kendisi de `->` ile kullanılabilen bir nesne döndürür: `p->f()` ifadesi `(p.operator->())->f()` demektir. | [over.ref]/1 (n4861, n4950): static olmayan üye fonksiyon olmalı ve p->f() ifadesi (p.operator->())->f() diye yorumlanır; bu yorum dönen değerin gösterici ya da yine -> uygulanabilen nesne olmasını gerektirir. Test: gösterici yerine YaziGosterici döndüren sınıfla zincir çalıştı. | doğru |
| 51b850a7 | kod | 14 satır, ilki: `class YaziGosterici {` | İki derleyicide C++20 ve C++23 ile çalıştırıldı; s 'selam', n 5 oldu, yorumlar doğru. | uygun |
| 36b6923e | cümle | İkisi de `const` üye fonksiyondur, çünkü `YaziGosterici` nesnesinin kendisini değiştirmezler; gösterilen nesnenin değiştirilebilmesi bundan etkilenmez. | n4861 [class.this]/1, n4950 [expr.prim.this]/2 gereği const üye fonksiyonda *this const'tur ve gösterici değiştirilemez, ama p'nin gösterdiği std::string const değildir; test const üye fonksiyonla *yp = ... atamasını derledi. | doğru |
| c7afbe5d | atıf | Cilt I, Kısım 16.2 | 16.2 isim alanlarını anlatıyor. | uygun |
| a02f2ac1 | atıf | Cilt I, Kısım 9 | 9.3–9.7 overload resolution'ı anlatıyor. | uygun |
| 3080700b | atıf | Cilt II, Kısım 16.4 | 16.4 yeniden yazmayı ve `= default` ile `<=>`'yi anlatıyor. | uygun |
| 43d97f77 | atıf | Cilt I, Kısım 14.3 | 14.3 sol operand std::ostream olduğu için fonksiyonun üye olamayacağını açıklıyor. | uygun |
| 74df1b64 | atıf | Cilt I, Kısım 16.5 | 16.5 argümana bağlı isim aramayı ve operatörlerdeki rolünü anlatıyor. | uygun |
| 3aa53bb1 | atıf | Cilt I, Kısım 14.4 | 14.4 operatör fonksiyonunun sınıf içinde friend olarak tanımlanmasını gösteriyor. | uygun |
| 5c5bc624 | atıf | Cilt I, Kısım 26.3 | 26.3 akım durumunu ve akımın bool bağlamında kullanılmasını anlatıyor. | uygun |
| 9cd5c0c5 | atıf | Cilt I, Kısım 14.2 | 14.2 operand sayısının değiştirilemeyeceği kuralını içeriyor. | uygun |
| d04d5d2b | atıf | Cilt I, Kısım 24 | Kısım 24 lambda ifadelerini, 24.1 kapanış türünün operator() üyesini anlatıyor. | uygun |
| 40101f5c | atıf | Cilt I, Kısım 25 | Kısım 25 akıllı göstericileri anlatıyor; 25.1'deki örnek * ve -> operatörlerini overload ediyor. | uygun |
| 7ccac5bb | atıf | Cilt I, Kısım 23.2 | 23.2 iteratörü göstericiye benzer davranan nesne olarak tanıtıyor. | uygun |
| fd36e8be | başlık | 14.5 Sık *overload* edilen operatörler | overload yazımı sözlüğe uygun. | uygun |

## 14.6 Ön ek ve son ek ayrımı

`cilt-1-temel/kisim-14-operator-overloading/14-06-onek-ve-sonek-ayrimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9e56cbce | cümle | `++` ve `--` operatörlerinin iki biçimi vardır ve imzaları ayırt edilmelidir. | [over.inc]/1, /2: önek ve sonek aynı adlı, parametreleriyle ayrılan iki fonksiyondur. | doğru |
| 02aabc1e | cümle | **Son ek** *(postfix)* biçimi, hiçbir işe yaramayan bir `int` parametre alır; bu parametre yalnızca ayırt etme amaçlıdır. | [over.inc]/1: ikinci biçimin parametresi int olmalıdır, operatörle çağrıldığında değeri sıfırdır. | doğru |
| 0e3a374e | kod | 5 satır, ilki: `class Sayac {` | [over.inc]/1 Örnek 1 ile aynı bildirimler; tanımları eklenip derlendi, ++x L-Value, x++ PR-Value verdi. | uygun |
| 77fbd1fa | cümle | Geri dönüş türleri de geleneksel olarak farklıdır ve yerleşik operatörleri, dolayısıyla Kısım 2.4'teki değer kategorilerini taklit eder: ön ek biçimi L-Value üretir, bu yüzden referans döndürür; son ek biçimi PR-Value üretir, bu yüzden değer döndürür. | [expr.pre.incr]/1 sonucu L-Value, [expr.post.incr]/1 PR-Value der; kullanıcı tanımlısında dönüş türü gelenektir ve metin bunu bir sonraki cümlede söylüyor. 2.4.4 bu kategorileri veriyor. | doğru |
| e75d9a9b | cümle | Standart geri dönüş türünü belirlemez; bu bir gelenektir. | [over.inc] geri dönüş türü için koşul koymaz; `void` döndüren iki biçim iki derleyicide de derlendi. | doğru |
| 9c1388f8 | cümle | Bu geleneğe uyan son ek biçimi eski değerin bir kopyasını döndürür; kopyalanması pahalı türlerde bu daha pahalıdır. | [expr.post.incr]/1 Not 1: elde edilen değer eski değerin kopyasıdır; geleneğe uyan biçim bir kopya ister, ön ek biçimi istemez. | doğru |
| 6d98a20a | cümle | Dönüş değerini kullanmıyorsanız ön ek biçimini tercih edin. | Öğüt cümlesi; önceki cümledeki gerekçeyle uyumlu. | uygun |
| 0dd4eea5 | atıf | Cilt I, Kısım 2.4 | 2.4.4 `++x`'i L-Value, `x++`'ı R-Value (PR-Value) olarak listeliyor. | uygun |
| 7dac6f19 | başlık | 14.6 Ön ek ve son ek ayrımı | Ön ek 2.4.4'te, son ek burada İngilizcesiyle tanıtılıyor; sözlük aynı yerleri gösteriyor. | uygun |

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
