# Tam denetim — Cilt I Kısım 9

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-08-09)

`gecisler/cilt-1-temel/kisim-08-09.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5f427911 | cümle | Referans parametreler, bir fonksiyonun argümanını nasıl kullanacağını imzasında ifade etmesini sağlar: okuyacaksa `const T&`, değiştirecekse `T&`. | Tasarım önerisi; 8.5'teki anlatımla uyuşuyor. | uygun |
| 16486a3d | cümle | İmzanın taşıdığı bilgi, aynı isimli fonksiyonları birbirinden ayırmak için de kullanılır. | [dcl.fct]/5 (parametre türü listesi), N4861 [over.load]/3.4: `T&` ile `const T&` farklı parametre türleridir; N4950 [basic.scope.scope]/4.3.1 aynı sonucu verir. | doğru |
| e418f18d | cümle | Hangisinin çağrılacağına derleyicinin nasıl karar verdiği bu bölümün konusu; bu karar, Kısım 2.3'te sırası verilen üç adımın ikincisidir. | N4861 [basic.lookup]/1, N4950 [basic.lookup.general]/1: isim arama, overload resolution, erişim sırası; 2.3'teki listede ikinci adım. | doğru |
| 876a1f9a | atıf | Cilt I, Kısım 2.3 | 2.3 üç adımı sırasıyla veriyor. | uygun |

## Kısım 9 — *Function Overloading* ve *Overload Resolution*

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7604b68a | atıf | Cilt I, Kısım 9 |  | uygun |
| 406a9782 | başlık | Kısım 9 — *Function Overloading* ve *Overload Resolution* | Terimler sözlükteki gibi. | uygun |

## 9.1 Ne zaman *function overloading* vardır

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-01-ne-zaman-function-overloading-vardir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2452891c | cümle | **Aynı kapsamda**, aynı isimli, farklı imzalara (Kısım 9.2) sahip birden fazla fonksiyon bildirilmesine **function overloading** denir; bu fonksiyonların her biri ötekilerin *overload*'udur. | N4861 [over.pre]/1 (aynı kapsamda tek isim için birden çok farklı bildirim), N4950 [over.pre]/1 notu ("overload"); imza farkı: N4861 [over.load]/2-3, N4950 [basic.scope.scope]/4-5. | doğru |
| 0b1a42e1 | kod | 3 satır, ilki: `void func(int);` | Test: clang++ ve g++-16, C++20 ve C++23. | uygun |
| a1ca430c | cümle | "Aynı kapsam" koşulu vurgulanmalıdır. |  | uygun |
| 2232c957 | cümle | Farklı kapsamlardaki aynı isimli fonksiyonlar birbirinin *overload*'u **değildir**; Kısım 2.3'teki isim arama kuralı gereği dıştaki isim gölgelenir. | N4861 [over.dcl]/1-2 (iç kapsamdaki bildirim dıştakini gizler, overload etmez), [basic.scope.hiding]/1; N4950 [over.pre]/1, [basic.lookup.unqual]. ADL istisnası 2.3 ve 9.3'te söyleniyor. | doğru |
| abe4daad | cümle | Aynı durum kalıtımda da geçerlidir (bkz. Kısım 17.5). | N4861 [over.dcl]/1 (B::f ile D::f örneği), [basic.scope.hiding]/3; N4950 [class.member.lookup]/3. Test: clang++ ve g++-16, C++20 ve C++23. | doğru |
| 7efa2a8f | atıf | Cilt I, Kısım 9.2 |  | uygun |
| e4b560b0 | atıf | Cilt I, Kısım 2.3 | 2.3 gölgelenmeyi örnekle anlatıyor. | uygun |
| 127209d9 | atıf | Cilt I, Kısım 17.5 | 17.5 tam bu konu. | uygun |
| 3bd768d0 | başlık | 9.1 Ne zaman *function overloading* vardır | function overloading ve overload sözlükte, ilk geçtiği yer 9.1. | uygun |

## 9.2 İmza neyi içerir

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-02-imza-neyi-icerir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dc733cd5 | cümle | Derleyicinin bir fonksiyonu ötekilerden ayırt ederken baktığı özelliklerin bütününe **imza** *(signature)* denir: | [defns.signature] ve ardındaki tanımlar (N4861 3.20-3.27, N4950 3.48-3.56): imza adı, parametre türlerini, kapsamı ve ötekileri birleştirir. | doğru |
| 1574ad29 | tablo | İmzanın parçası: Fonksiyon ismi ve bulunduğu isim alanı (Kısım 16.2); üye fonksiyonlarda üyesi olduğu sınıf (Kısım 12); İmzanın parçası değil: Geri dönüş türü (şablon olmayan fonksiyonlarda; şablonlar: Kısım 22.2) | [defns.signature] (isim, parametre türü listesi, isim alanı), [defns.signature.member] (sınıf), [defns.signature.templ] (şablonda geri dönüş türü de imzada); N4861 ve N4950 aynı. | doğru |
| 5946bf06 | tablo | İmzanın parçası: Parametre türleri ve sırası; İmzanın parçası değil: Parametre isimleri | [defns.signature]; [dcl.fct]/5: parametre türü listesi türlerden oluşur; parametre isimlerinin bildirimler arasında aynı olması gerekmez (N4861 [dcl.fct]/15). | doğru |
| fa05f835 | tablo | İmzanın parçası: Üye fonksiyonlarda `const`luk (Kısım 12.7); İmzanın parçası değil: Değer parametrelerdeki üst düzey `const` | [defns.signature.member] (cv niteleyicileri), [dcl.fct]/5 (en dıştaki cv niteleyicileri silinir). | doğru |
| 8447b779 | tablo | İmzanın parçası: Üye fonksiyonlarda referans niteleyicisi (Cilt II, Kısım 16.2); İmzanın parçası değil: Varsayılan argümanlar | terim burada yalnızca anılıyor; atıf verilen başlıkta İngilizcesiyle tanıtılıyor, sözlük de orayı gösteriyor. | kapatıldı |
| 6c1396b9 | tablo | İmzanın parçası: Varsa sondaki `requires` cümlesi (Cilt II, Kısım 7.2) | terim burada yalnızca anılıyor; atıf verilen başlıkta İngilizcesiyle tanıtılıyor, sözlük de orayı gösteriyor. | kapatıldı |
| 507a2af2 | cümle | Geri dönüş türünün imzaya dahil olmaması önemlidir: | [defns.signature]; şablonlar için istisna tabloda verilmiş. | doğru |
| e92a88ea | kod | 2 satır, ilki: `int  func(int);` | N4861 [over.load]/2.1; N4950 [basic.scope.scope]/4-5, [basic.link]/11.1. Test: iki derleyicide de hata. | uygun |
| 86df292b | cümle | Değer parametrelerdeki üst düzey `const` da yok sayılır. | [dcl.fct]/5; N4861 [over.load]/3.4. | doğru |
| edfc09d6 | cümle | Aşağıdaki iki bildirim birbirinin *overload*'u değildir; ikisi de aynı fonksiyonu bildirir. | N4861 [over.load]/3.4 (`int f(int); int f(const int);` yeniden bildirim), [over.dcl]/1; N4950 [basic.scope.scope]/4.3.1, [dcl.fct]/5 örneği. | doğru |
| e7c28744 | cümle | **Bu örnekte sentaks hatası ancak aynı fonksiyon ikinci kez tanımlandığında çıkar:** | [basic.def.odr]/1 (N4950'de /2): bir çeviri biriminde ikinci tanım yasak; yeniden bildirim geçerli. Test: clang++ ve g++-16, C++20 ve C++23. | doğru |
| 1b6cbc0b | kod | 4 satır, ilki: `void func(int);` | Test: clang++ ve g++-16, C++20 ve C++23. Yalnızca son satır hata veriyor. | uygun |
| 1bc7feaa | cümle | Tanımdaki `const` yalnızca gövdenin içini ilgilendirir: o gövdede `x` değiştirilemez. | [dcl.fct]/5 notu: niteleyicinin silinmesi parametrenin kendi türünü değiştirmez; gövdedeki atama iki derleyicide de hata. | doğru |
| 2353717e | cümle | Ama referanslarda ve göstericinin gösterdiği nesnede `const` imzanın parçasıdır (göstericinin kendi `const`u üst düzeydir, yok sayılır): | N4861 [over.load]/3.4 (`T*`, `const T*`; `T&`, `const T&` farklı; yalnızca en dıştaki cv yok sayılır), [dcl.fct]/5; N4950 [dcl.fct]/5 örneği (`char* const` aynı fonksiyon). Test: clang++ ve g++-16, C++20 ve C++23. | doğru |
| 78c55676 | kod | 2 satır, ilki: `void func(int&);` | Test: clang++ ve g++-16, C++20 ve C++23. | uygun |
| cc231eed | atıf | Cilt I, Kısım 16.2 |  | uygun |
| 5f7d1179 | atıf | Cilt I, Kısım 12 |  | uygun |
| 1c90fa34 | atıf | Cilt I, Kısım 22.2 | 22.2'nin sonunda geri dönüş türünün şablon imzasına girdiği anlatılıyor. | uygun |
| 1be0b6d8 | atıf | Cilt I, Kısım 12.7 |  | uygun |
| 48313e08 | atıf | Cilt II, Kısım 16.2 |  | uygun |
| 69f70484 | atıf | Cilt II, Kısım 7.2 | Cilt II 7.2 requires cümlesini anlatıyor. | uygun |
| ae8a2318 | başlık | 9.2 İmza neyi içerir; tablo: İmzanın parçası / İmzanın parçası değil | 7.3, 7.4 ve 8.5'te terim burada yalnızca anılıyor; atıf verilen başlıkta İngilizcesiyle tanıtılıyor, sözlük de orayı gösteriyor. | kapatıldı |

## 9.3 Üç aşama

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-03-uc-asama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2f16fb7f | cümle | Bir fonksiyon çağrısı şu sırayla çözülür (Kısım 2.3): | N4861 [basic.lookup]/1, N4950 [basic.lookup.general]/1: önce isim arama, sonra overload resolution, en son erişim. | doğru |
| 4c0d424d | cümle | **İsim arama** — isim hangi kapsamda bulunursa, o kapsamda çağrı noktasında görünen aynı isimli bütün fonksiyonlar listelenir; listedeki her fonksiyona **aday** *(candidate)* denir. | [basic.lookup.unqual] (n4861 /1, n4950 /2): arama, bildirimin bulunduğu ilk kapsamda durur. [over.call.func]/2-3: bulunan fonksiyon bildirimleri aday kümesini oluşturur. | doğru |
| 525c9ee5 | cümle | **Argümana bağlı isim arama** *(argument-dependent name lookup, ADL)* listeye ek adaylar getirebilir (Kısım 16.5). | [basic.lookup.argdep] (n4861 /1 ve /3, n4950 /1): nitelenmemiş çağrıda ADL'nin buldukları kümeye eklenir. Kısım 16.5 konuyu anlatıyor; iki derleyiciyle, C++20 ve C++23'te sınandı. | doğru |
| fb3f09ee | cümle | Bu aşamada parametrelere ve geri dönüş türlerine bakılmaz. | [over.call.func]/3: adaylar isim aramayla bulunur; parametre uyumuna ancak [over.match.viable]'da bakılır. ADL argüman türlerine bakar, adayların parametrelerine değil. | doğru |
| 07a1cec9 | cümle | ***Overload resolution*** — listeden en iyi eşleşen fonksiyon seçilir (Kısım 9.4–9.7). | [over.match]/2-3 (N4950 [over.match.general]). | doğru |
| d04334f2 | cümle | **Erişim kontrolü** — seçilen fonksiyona erişim hakkı var mı bakılır. | N4861 [class.access]/4, N4950 [class.access.general]: erişim denetimi yalnızca overload resolution'ın seçtiği fonksiyona uygulanır. | doğru |
| e81dd15a | cümle | Üçüncü aşamanın en sonda olması şu sonucu doğurur: seçilen *overload*'a çağrının yapıldığı yerden erişilemiyorsa (ör. sınıf dışından `private` (Kısım 12.3) bir üyeye) başka bir *overload* denenmez; çağrı sentaks hatasıdır. | [over.match]/3: en iyi uygun aday erişilebilir değilse program hatalıdır. Test: `private f(int)`, `public f(double)`, `a.f(1)` iki derleyicide de hata. | doğru |
| 0e7f9531 | atıf | Cilt I, Kısım 2.3 |  | uygun |
| 7f599ad9 | atıf | Cilt I, Kısım 16.5 | 16.5 ADL'yi ve aday listesini genişletmesini anlatıyor. | uygun |
| 9d04482d | atıf | Cilt I, Kısım 9.4 | 9.4-9.7 seçimin adımlarını veriyor. | uygun |
| c74be98f | atıf | Cilt I, Kısım 12.3 |  | uygun |
| a454737d | başlık | 9.3 Üç aşama |  | uygun |

## 9.4 Uygun aday listesi

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-04-uygun-aday-listesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4f47ec48 | cümle | İkinci aşamanın ilk adımı, listedeki her fonksiyon için şu sorunun sorulmasıdır: **"Argüman sayısı bu fonksiyona uyuyor mu ve her argüman karşılık gelen parametreye örtülü olarak dönüştürülebiliyor mu?"** | [over.match.viable]/2 (sayı) ve /4 (her argüman için örtülü dönüşüm dizisi). Üçüncü koşul olan kısıtlar (/3) yalnızca şablonlu fonksiyonları ilgilendirir; kısım sonundaki kutu oraya gönderiyor. | doğru |
| 4a663e66 | cümle | Erişim hakkı bu adımda sorulmaz. | [over.best.ics]/2 (N4950 [over.best.ics.general]/2) notu; [over.match]/1 notu. | doğru |
| 4fd10edf | cümle | Cevabı hayır olanlar listeden düşer. | [over.match.viable]/1-4. | doğru |
| 100778b9 | cümle | Kalanlara **uygun aday** *(viable function)* denir. | [over.match.viable]/1 (viable functions); sözlükteki karşılık kullanılmış. | doğru |
| 26594c4a | cümle | Uygun aday yoksa ya da birden fazla uygun aday arasında seçim yapılamazsa çağrı sentaks hatasıdır. | [over.match.best]/3 (N4950 [over.match.best.general]/3): tek bir en iyi aday yoksa çağrı hatalıdır; [over.match]/3. | doğru |
| ccc4af50 | cümle | İkinci duruma **çift anlamlılık** *(ambiguity)* denir. | Terim tanıtımı; sözlükle uyumlu. | uygun |
| c97425ed | başlık | 9.4 Uygun aday listesi |  | uygun |

## 9.5 Dönüşüm hiyerarşisi

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-05-donusum-hiyerarsisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 055ea223 | cümle | Birden fazla uygun aday varsa, argümanlardan parametrelere yapılacak dönüşümler karşılaştırılır. | [over.match.best]/1-2. | doğru |
| 69d1eaba | cümle | Üç kategori vardır ve aralarındaki sıra kesindir: | [over.best.ics]/3 (üç biçim), [over.ics.rank]/2 (aralarındaki sıra); N4861 ve N4950 aynı. | doğru |
| 78f07f4c | kod | 2 satır, ilki: `standart dönüşüm  >  kullanıcı tanımlı dönüşüm  >  variadic dönüşüm` | [over.ics.rank]/2. Test: clang++ ve g++-16, C++20 ve C++23. | uygun |
| 6e8a8e1e | cümle | **Standart dönüşüm** *(standard conversion)* — dilin kendi kurallarıyla yapılan dönüşümler. | [over.best.ics]/3 ve [conv]: standart dönüşümler dilin yerleşik dönüşümleridir. | doğru |
| 7ed05e64 | cümle | **Kullanıcı tanımlı dönüşüm** *(user-defined conversion)* — normalde geçersiz olan bir dönüşümün, bir sınıfın (`std::string` gibi kütüphane sınıfları dahil) dönüştüren kurucu işlevi (Kısım 12.13) veya tür dönüştürme operatör fonksiyonu (Cilt II, Kısım 16.1) sayesinde geçerli hâle gelmesi. | terim burada yalnızca anılıyor; atıf verilen başlıkta İngilizcesiyle tanıtılıyor, sözlük de orayı gösteriyor. | kapatıldı |
| b7457e41 | cümle | **Variadic dönüşüm** *(ellipsis conversion)* — argümanın, C'den gelen ve parametre listesinin sonuna yazılan `...` ile (ör. `int printf(const char*, ...);`) karşılanması. | [over.ics.ellipsis]/1: argümanın üç nokta parametresiyle eşleşmesi. | doğru |
| 1a81df9b | cümle | Değişken sayıda parametre alan şablonlar (Cilt II, Kısım 4.5) bu kategoriye girmez. | [over.ics.ellipsis]/1 yalnızca üç nokta parametresini kapsar; parametre paketi açılınca her argümanın kendi parametresi olur. | doğru |
| 9611fc7e | cümle | Bir argüman için aynı kategoride dönüşüm gerektiren birden fazla uygun aday varsa, kategorinin kendi içindeki sıraya bakılır (standart dönüşümler için Kısım 9.6; aynı sıradaki dönüşümleri ayıran ek kurallar da vardır, ör. referans bağlamada değer kategorisi: Cilt II, Kısım 1.1.6); bunlarla da ayrılamazlarsa o argüman bakımından eşittirler ve çağrının sonucunu Kısım 9.7'deki kural belirler. | [over.ics.rank]/3 (aynı biçimdeki diziler ancak sayılan kurallarla ayrılır), /3.2.3 (değer kategorisi), /4; [over.match.best]/2. Kullanıcı tanımlı dönüşümler ancak aynı dönüştürme fonksiyonunu kullanıyorsa sıralanır (/3.3); cümle bunun tersini söylemiyor. 9.7'deki kuralın eksiği orada yazıldı. | doğru |
| 770c5592 | atıf | Cilt I, Kısım 12.13 |  | uygun |
| 3ef4d592 | atıf | Cilt II, Kısım 16.1 |  | uygun |
| 0a72dd09 | atıf | Cilt II, Kısım 4.5 | Cilt II 4.5 değişken sayıda parametre alan şablonları anlatıyor. | uygun |
| 5060f966 | atıf | Cilt I, Kısım 9.6 |  | uygun |
| c4acf8dc | atıf | Cilt II, Kısım 1.1.6 | 1.1.6'daki tablo referans bağlamadaki tercih sırasını veriyor. | uygun |
| 137999b7 | atıf | Cilt I, Kısım 9.7 |  | uygun |
| 56844195 | başlık | 9.5 Dönüşüm hiyerarşisi | Giderildi: üç kategori adı da 9.5'te İngilizcesiyle tanıtılıyor ve sözlükte 9.5 ile yer alıyor. | uygun |

## 9.6 Standart dönüşümlerin içindeki sıra

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-06-standart-donusumlerin-icindeki-sira.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b497f207 | cümle | Standart dönüşüm kategorisi kendi içinde üçe ayrılır: | [over.ics.scs]/3: Exact Match, Promotion, Conversion. | doğru |
| f8e9a580 | kod | 1 satır, ilki: `tam uyum  >  yükseltme  >  sıradan dönüşüm` | [over.ics.rank]/4. | uygun |
| d04ebf35 | cümle | **Tam uyum** *(exact match)* — dönüşüm gerekmez. | [over.ics.scs] tablosu (Identity); dönüşüm içeren tam uyumlar sonraki cümlede. | doğru |
| 729621ea | cümle | Dizinin göstericiye çürümesi (Kısım 4.3), fonksiyonun fonksiyon göstericisine dönüşmesi ve `const` eklenmesi gibi bazı dönüşümler de tam uyum sayılır. | [over.ics.scs] tablosu: Array-to-pointer, Function-to-pointer, Qualification conversions Exact Match sayılır; N4861 ve N4950 aynı. | doğru |
| c8691970 | cümle | **Yükseltme** *(promotion)* — başlıcaları: `int`'ten küçük tamsayı türlerinin (`char`, `short`, `unsigned char` …) ve `bool`'un `int`'e (değerleri `int`'e sığmıyorsa `unsigned int`'e) dönüşmesi; gerçek sayı türlerinde yalnızca `float` → `double`; `wchar_t`, `char8_t`, `char16_t`, `char32_t` değerlerini temsil edebilen ilk tamsayı türüne (`int`, `unsigned int`, `long` …) yükseltilir; kapsamlandırılmamış numaralandırmalar (Kısım 5) da bir tamsayı türüne yükseltilir: temel türü belirtilmemişse aynı kuralla, belirtilmişse o türe (ve o türün yükseltildiği türe). | [conv.prom]/1-6 ve [conv.fpprom]/1; char, bool, char8_t, temel türü belirtilmiş ve belirtilmemiş enum örnekleri test edildi. | doğru |
| b9fdb6c2 | cümle | **Sıradan dönüşüm** *(conversion)* — tam uyum ya da yükseltme sayılmayan diğer standart dönüşümler: `int` → `double`, `double` → `int`, `int` → `bool`, türemiş sınıf göstericisinden taban sınıf göstericisine dönüşüm (Kısım 17). | [over.ics.scs]/3 tablosu: integral, floating-point, floating-integral, pointer ve boolean dönüşümleri Conversion basamağındadır. | doğru |
| 66b65725 | cümle | Pratikte en sık karşılaşılan sürpriz, `0`'ın hem tamsayı hem gösterici bağlamına uyabilmesidir: `func(int)` ile `func(char*)` varken `func(0)` `int` *overload*'unu seçer (`int` için tam uyum, `char*` için sıradan dönüşüm); `func(long)` ile `func(char*)` varken çağrı çift anlamlıdır (`int` → `long` de `0` → `char*` de sıradan dönüşümdür). | [conv.ptr]/1 (değeri 0 olan tamsayı sabiti boş gösterici sabitidir), [over.ics.scs]/3, [over.ics.rank]/4 (ikisini ayıran kural yok), [over.match.best]/3. Test: clang++ ve g++-16, C++20 ve C++23. | doğru |
| e27bbf3c | cümle | `nullptr` ile ikisinde de gösterici *overload*'u seçilir (`nullptr`'dan tamsayı türündeki bir parametreye örtülü dönüşüm yoktur; tek uygun aday odur). | [lex.nullptr]/1, [conv.ptr]/1, [conv.integral]/1; `bool` için de örtülü dönüşüm yok ([conv.bool]/1, N4950 [dcl.init.general]/16.8 yalnızca doğrudan ilk değer verme). Test: `is_convertible_v<nullptr_t, int>` ve `bool` için false; iki çift de göstericiyi seçiyor. | doğru |
| 48242fc7 | atıf | Cilt I, Kısım 4.3 |  | uygun |
| 21ef90e4 | atıf | Cilt I, Kısım 5 | 5.2-5.3 temel türü anlatıyor. | uygun |
| bcd936fb | atıf | Cilt I, Kısım 17 | Ayrıntısı 17.4'te. | uygun |
| 5291e303 | başlık | 9.6 Standart dönüşümlerin içindeki sıra | Eski sorunların hepsi giderildi; son eksik olan 'sıradan dönüşüm' (conversion) sözlüğe 9.6 yeriyle eklendi. | uygun |

## 9.7 Birden fazla parametre

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-07-birden-fazla-parametre.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 72e4b93e | cümle | Karşılaştırma çağrıdaki her argüman için ayrı ayrı yapılır. | Giderildi: sonraki cümle nesnenin de argüman gibi karşılaştırıldığını ve const seçimini söylüyor ([over.match.funcs]/2-4). | doğru |
| dbe74f50 | cümle | Üye fonksiyon çağrısında, fonksiyonun üzerinde çağrıldığı nesne de bir argüman gibi karşılaştırılır; `const` ve `const` olmayan iki sürümden (Kısım 12.7) hangisinin seçileceğini bu belirler. | [over.match.funcs]/2-4 (N4950 [over.match.funcs.general]): nesne, örtülü nesne parametresiyle karşılaştırılır. Test: const nesne const sürümü seçti. | doğru |
| 78442a15 | cümle | Bir fonksiyonun kazanması için diğer uygun adayların her birine karşı: | Kural maddelerin giriş cümlesi. | uygun |
| 6581964f | cümle | **Hiçbir argümanda o adaydan kötü olmaması** ve | [over.match.best]/2: bütün i'ler için ICSi(F1), ICSi(F2)'den kötü olmamalı. | doğru |
| 7698da07 | cümle | **En az bir argümanda o adaydan iyi olması** ya da bütün argümanlarda eşitlerse ek ölçütlerle öne geçmesi | [over.match.best]/2 (N4950 [over.match.best.general]/2): bir argümanda daha iyi, değilse ek ölçütler. | doğru |
| 4539fc4b | cümle | gerekir. | Cümlenin sonu; eksik 2c911e27'de yazıldı. | uygun |
| 29bb5ed1 | cümle | Ek ölçütlerin başlıcası, şablon olmayan fonksiyonun fonksiyon şablonuna yeğlenmesidir (Kısım 22.2). | [over.match.best]/2 (N4950 [over.match.best.general]/2): şablon olmayan fonksiyon şablon özelleşmesine yeğlenir; test edildi. | doğru |
| d8e2e4e9 | cümle | Ötekilerin her birine karşı bu koşulları sağlayan bir aday yoksa çift anlamlılık oluşur. | [over.match.best]/3: ötekilerin hepsinden iyi tek aday yoksa çağrı hatalıdır; func(int,double) ve func(double,int) ile test edildi. | doğru |
| 429ac0ea | kod | 6 satır, ilki: `void func(int, double);` | [over.match.best]/2-3. Test: clang++ ve g++-16, C++20 ve C++23. | uygun |
| 3ec7a012 | atıf | Cilt I, Kısım 12.7 | 12.7 const üye fonksiyonları ve iki sürümü anlatıyor. | uygun |
| edf74a01 | atıf | Cilt I, Kısım 22.2 | 22.2 şablonlarla overload resolution'ı anlatıyor. | uygun |
| fe66ffe1 | başlık | 9.7 Birden fazla parametre |  | uygun |

## 9.8 Varsayılan argümanlar ve çift anlamlılık

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-08-varsayilan-argumanlar-ve-cift-anlamlilik.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9334a623 | cümle | Varsayılan argüman, *function overloading* ile birlikte kullanılınca çift anlamlılığa yol açabilir (Kısım 7.3): | [over.match.viable]/2.3, [over.match.best]/3. | doğru |
| 73d64e2c | kod | 3 satır, ilki: `void func(int);` | Test: clang++ ve g++-16, C++20 ve C++23. Çağrı satırı hata veriyor. | uygun |
| c5ed4c7a | cümle | İki fonksiyonun imzaları farklıdır (Kısım 9.2). | [defns.signature], [dcl.fct]/5: `(int)` ile `(int, int)`; varsayılan argüman imzaya girmez. | doğru |
| 04091f14 | cümle | Ama varsayılan argüman ikincisini de tek argümanla çağrılabilir kılar; tek argümanlı çağrıda ikisi de uygun adaydır (Kısım 9.4). | [over.match.viable]/2.3: fazla parametrelerin hepsinin varsayılan argümanı varsa aday uygundur. | doğru |
| e878a4b6 | cümle | Yalnızca ilk argüman karşılaştırılır ve argüman iki parametreyle de aynı türde (`int`) olduğu ve ikisinde de dönüşüm gerekmediği için hiçbiri diğerinden iyi değildir (Kısım 9.7). | [over.match.viable]/2.3 (liste m parametreye kısaltılır), [over.best.ics]/8 (özdeşlik dönüşümü), [over.match.best]/2-3. | doğru |
| 3149aaf6 | atıf | Cilt I, Kısım 7.3 |  | uygun |
| f6365e23 | atıf | Cilt I, Kısım 9.2 |  | uygun |
| 6926ca5d | atıf | Cilt I, Kısım 9.4 |  | uygun |
| e3ec275a | atıf | Cilt I, Kısım 9.7 |  | uygun |
| 07a51a33 | başlık | 9.8 Varsayılan argümanlar ve çift anlamlılık |  | uygun |

## 9.9 `extern "C"`

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-09-extern-c.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0b478d67 | cümle | Standart, isimlerin bağlayıcıya nasıl aktarılacağını söylemez; bunun yerine dil bağlantısını (Kısım 1.10) tanımlar. | [dcl.link]/1 ve notu: isimlerin gösterim biçimi gerçeklemeye özgüdür, standart anlatmaz. | doğru |
| 1a6cc087 | cümle | Gerçeklemeler, *overload* edilmiş fonksiyonları bağlayıcıda ayırt edebilmek için C++ fonksiyon isimlerini genellikle imzayla birlikte kodlar; buna **name mangling** denir. | [defns.signature] notu: imza, name mangling ve bağlamanın temelidir; 'genellikle' sözü yöntemi gerçeklemeye bırakıyor. | doğru |
| 1d7cfaf5 | cümle | C'de *function overloading* olmadığı için böyle bir kodlamaya gerek yoktur. | C11 (N1570) 6.7/4: aynı kapsamda aynı fonksiyonun bildirimleri uyumlu türde olmalı; C'de aynı isimle farklı parametreli fonksiyon bildirilemez. | doğru |
| 3ba83c20 | cümle | C ile yazılmış bir kütüphanenin fonksiyonları C++ tarafında C dil bağlantısıyla bildirilmelidir (Kısım 1.10). | [dcl.link]/2-3. | doğru |
| 93fa9141 | cümle | Gerçeklemelerde bu, ismin C++ usulü kodlanmamasını, böylece C tarafında derlenmiş fonksiyonun ismiyle eşleşmesini sağlar. | [dcl.link]/1 notu; gerçeklemelere yüklenmiş. Test: `kare`, C ve C++ nesne dosyalarında aynı isimle görünüyor, program bağlanıp çalışıyor. | doğru |
| d0265482 | cümle | Bunun için bildirimin önüne `extern "C"` yazılır; `extern "C" { … }` biçimiyle birden fazla fonksiyon birlikte C dil bağlantısıyla bildirilir: | [dcl.link]/2 (iki yazım) ve /5. | doğru |
| bb784829 | kod | 5 satır, ilki: `extern "C" void c_islevi(int);` | Test: clang++ ve g++-16, C++20 ve C++23. | uygun |
| 385eb85a | cümle | Belli bir isimde C dil bağlantılı en fazla bir fonksiyon olabilir; bu yüzden iki `extern "C"` fonksiyon birbirini *overload* edemez. | N4861 [dcl.link]/7'nin ilk cümlesi; N4950'de [dcl.link]/7 (aynı varlık) ile [basic.link]/11.1 (aynı tür) aynı sonucu verir. Test: iki derleyicide de hata. | doğru |
| beb8a9b0 | cümle | Aynı isimde C++ dil bağlantılı *overload*'lar ise bildirilebilir: `extern "C" void f(int);` ile `void f(double);` bir arada bulunabilir. | [dcl.link]/3'teki `sqrt` örneği, /6 (yalnızca aynı parametre listesinde farklı bağlantı yasak). Test: clang++ ve g++-16, C++20 ve C++23. | doğru |
| 83ed7502 | cümle | Bir başlık dosyasını hem C hem C++ kaynak dosyaları dahil edecekse `extern "C"` satırları koşullu derlemeyle (Kısım 0.6) yalnızca C++'a gösterilir, çünkü C'de böyle bir yazım yoktur: | C11 (N1570) 6.7.1: `extern`'den sonra yazı sabiti alan bir yazım yok; 6.10.8: `__cplusplus` C'de tanımlanamaz; [cpp.predefined]/1. Test: C17'de `extern "C"` sözdizimi hatası. | doğru |
| f9cd1c44 | kod | 7 satır, ilki: `#ifdef __cplusplus` | C17, C++20 ve C++23 ile derlendi, C ve C++ dosyaları birbirine bağlandı. | uygun |
| 17a6180d | cümle | C++ derlemesinde `kare`, `extern "C" { }` içinde bildirilmiş olur. | [cpp.predefined]/1, [dcl.link]/5. | doğru |
| 161b4ed0 | cümle | C derlemesinde geriye yalnızca `int kare(int x);` kalır. | C11 (N1570) 6.10.8; önişlemci çıktısında yalnızca bu bildirim kalıyor. | doğru |
| 9a11d9f7 | atıf | Cilt I, Kısım 1.10 | Giderildi: 1.10 artık dil bağlantısının ne olduğunu kendisi açıklıyor ([dcl.link]/1), ayrıntı için 9.9'a gönderiyor. | uygun |
| 0a678999 | atıf | Cilt I, Kısım 0.6 | 0.6 `#ifdef` ve `__cplusplus`'ı anlatıyor, 9.9'a karşı atıf veriyor. | uygun |
| 67db0f3b | başlık | 9.9 `extern "C"` | 1.1'de terim burada yalnızca anılıyor; atıf verilen başlıkta İngilizcesiyle tanıtılıyor, sözlük de orayı gösteriyor. | kapatıldı |

## Geçiş (9.99)

`cilt-1-temel/kisim-09-function-overloading-ve-overload-resolution/09-99-cilt-ii-ye-gecis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7ddcbe96 | cümle | **Cilt II'ye geçiş** Fonksiyon şablonlarının *overload resolution*'a nasıl katıldığı Kısım 22.2'de. | Yönlendirme; 22.2 bu konuyu anlatıyor. | uygun |
| 360d42fa | cümle | Şablon adaylarının nasıl eleneceği ve kısıtlanacağı için: **Cilt II, Kısım 4.8 ve 7.** | Yönlendirme; Cilt II 4.8 ve Kısım 7 şablon adaylarını eleme ve kısıtlamayı anlatıyor. | uygun |
| 7a890513 | cümle | Nesnenin değer kategorisine göre *overload* seçen referans niteleyicili üye fonksiyonlar için: | Yönlendirme; Cilt II 16.2'nin konusuyla uyumlu. | uygun |
| 2138cb26 | cümle | **Cilt II, Kısım 16.2.** | Cilt II 16.2 referans niteleyicilerini anlatıyor. | uygun |
| 5b7a8203 | atıf | Cilt I, Kısım 22.2 | 22.2 fonksiyon şablonlarının overload resolution'a katılışını anlatıyor. | uygun |
| f9617bf0 | atıf | Cilt II, Kısım 4.8 | Cilt II 4.8 şablon adaylarının elenmesini anlatıyor. | uygun |
| b0213c81 | atıf | Cilt II, Kısım 7 | 7.1 elenmeyi, 7.7 kısıt sıralamasını anlatıyor. | uygun |
| e09bd30d | atıf | Cilt II, Kısım 16.2 |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 2c911e27, 2d8406e6: dönüşümler eşitken de tek aday kazanabilir

```cpp
template <typename T> constexpr int f(T) { return 1; }
constexpr int f(int) { return 2; }
static_assert(f(999) == 2);

template <typename T> constexpr int g(T) { return 1; }
template <typename T> constexpr int g(T*) { return 2; }
constexpr int x = 0;
static_assert(g(&x) == 2);
```

### Test 2 — 72e4b93e: nesne de argüman gibi karşılaştırılır

```cpp
struct Kutu {
    constexpr int al() { return 1; }
    constexpr int al() const { return 2; }
};

constexpr int dene() { Kutu k; return k.al(); }
constexpr Kutu sabit{};
static_assert(dene() == 1);
static_assert(sabit.al() == 2);
```

### Test 3 — 8447b779: sondaki `requires` cümlesi üye fonksiyon imzasına girer

```cpp
template <typename T>
struct Sarmal {
    int f() requires (sizeof(T) > 1) { return 1; }
    int f() requires (sizeof(T) == 1) { return 2; }
};
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| d04ebf35 | **Tam uyum** *(exact match)* — dönüşüm gerekmez. |  doğru |
| a0eb8e36 | Gerçeklemeler, *overload* edilmiş fonksiyonları bağlayıcıda ayırt edebilmek için C++ fonksiyon isimlerini genellikle imzayla birlikte kodlar; buna *name mangling* denir. |  doğru |
| 26594c4a | Uygun aday yoksa ya da birden fazla uygun aday arasında seçim yapılamazsa çağrı sentaks hatasıdır. |  doğru |
| 1574ad29 | İmzanın parçası: Fonksiyon ismi ve bulunduğu isim alanı (Kısım 16.2); üye fonksiyonlarda üyesi olduğu sınıf (Kısım 12); İmzanın parçası değil: Geri dönüş türü (şablon olmayan fonksiyonlarda; şablonlar: Kısım 22.2) |  doğru |
| 83ed7502 | Bir başlık dosyasını hem C hem C++ kaynak dosyaları dahil edecekse `extern "C"` satırları koşullu derlemeyle (Kısım 0.6) yalnızca C++'a gösterilir, çünkü C'de böyle bir yazım yoktur: |  doğru |
| d04334f2 | **Erişim kontrolü** — seçilen fonksiyona erişim hakkı var mı bakılır. |  doğru |
| 33dc2f44 | Parametrelerine ve geri dönüş türlerine bakılmaz. |  doğru |
| 4fd10edf | Cevabı hayır olanlar listeden düşer. |  doğru |
| 66b65725 | Pratikte en sık karşılaşılan sürpriz, `0`'ın hem tamsayı hem gösterici bağlamına uyabilmesidir: `func(int)` ile `func(char*)` varken `func(0)` `int` *overload*'unu seçer (`int` için tam uyum, `char*` için sıradan dönüşüm); `func(long)` ile `func(char*)` varken çağrı çift anlamlıdır (`int` → `long` de `0` → `char*` de sıradan dönüşümdür). |  doğru |
| 5946bf06 | İmzanın parçası: Parametre türleri ve sırası; İmzanın parçası değil: Parametre isimleri |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-09.md`'deki 27 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 2 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, 2c911e27 (satır 22; yeni denetim haklı): Eski tablo "kazanmak için
  hiçbir parametrede kötü olmamak ve en az birinde iyi olmak" iddiasına "doğru" demiş; yeni liste
  ikinci koşulun zorunlu olmadığını söylüyor. Dönüşümler eşitken şablon olmayan, daha özel ya da
  daha kısıtlı aday da kazanır; cümle aynı cildin 22.2'siyle (`yaz(999)`) çelişiyor. Eşitlik
  bozan kurallar panelde bilerek Cilt II'ye bırakılmıştı, ama cümle bu hâliyle "gerekir" dediği
  için yanlış.
- **İki denetim çelişiyor**, 2d8406e6 (satır 23; yeni denetim haklı): Eski tablo doğru biçimi
  "hiçbir aday iki koşulu birlikte sağlamıyorsa çift anlamlılık" diye vermiş ve kitap buna göre
  düzeltilmiş; yeni liste bugünkü cümleyi ("bu iki koşulu sağlayan bir aday yoksa çift anlamlılık
  oluşur") "eksik" sayıyor. İki koşulu sağlayan aday yokken de sonraki ölçütler tek bir en iyi
  aday verebilir; eski düzeltmenin kendisi yanlış.

## Akıcılık notları
