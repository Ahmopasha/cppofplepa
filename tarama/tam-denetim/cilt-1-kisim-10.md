# Tam denetim — Cilt I Kısım 10

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-09-10)

`gecisler/cilt-1-temel/kisim-09-10.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2c1969d4 | cümle | *Overload resolution*, derleyicinin kendiliğinden yaptığı dönüşümleri sıralar ve en iyisini seçer. | Hafif: overload resolution örtülü dönüşüm dizilerini karşılaştırır, ama seçtiği dönüşüm değil fonksiyondur ([over.match]/1 'selecting the best function to call', [over.match.best]/2); argüman sayısı ve şablon olup olmamak gibi ölçütler de vardır. Cümle 'dönüşümleri sıralar ve en iyisini seçer' diyor; Kısım 9.3 doğrusunu söylüyor | eksik |
| 5fca34f5 | cümle | Bu bölüm madalyonun öbür yüzüne bakıyor: dönüşümü programcının açıkça istediği durumlara. | Geçiş cümlesi, iddia yok | uygun |

## Kısım 10 — Tür Dönüştürme Operatörleri

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f8deb356 | atıf | Cilt I, Kısım 10 | Kısım 10 tür dönüştürme operatörleri | uygun |
| 87f1ae80 | başlık | Kısım 10 — Tür Dönüştürme Operatörleri | Hafif: kısmın ana terimi 'tür dönüştürme operatörü' ne burada ne 10.1'de İngilizcesiyle (type conversion operator, cast) tanıtılmış, terim_sozlugu.md'de de yok. 2.4.5 ve 9.5'te geçen 'tür dönüştürme operatör fonksiyonu' (conversion function, Cilt II 16.1) neredeyse aynı ad; farkları söylenmiyor | biçim |

## 10.1 Neden dört ayrı operatör

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-01-neden-dort-ayri-operator.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1d80b22b | cümle | C dilinde tek bir dönüştürme yazımı vardır: | C11 (N1570) 6.5.4/1, /5: tek yazım ( type-name ) cast-expression | doğru |
| 4ae218d7 | kod | 1 satır, ilki: `int* p = (int*)q;` | Test: void* → int* C tarzı dönüşüm iki derleyicide geçerli | uygun |
| a24b6e86 | cümle | Bu yazım her şeyi yapar: `const`luk kaldırır, ilgisiz gösterici türlerini birbirine çevirir, sayısal dönüşüm yapar. | [expr.cast]/4: const_cast, static_cast ve reinterpret_cast'in yaptıklarını kapsar; 'her şeyi' sayılan üç işle açıklanıyor | doğru |
| 232adb86 | cümle | Ne yaptığı okunmaz, aranamaz ve niyeti belirsizdir. | Değerlendirme cümlesi | uygun |
| 6802da73 | cümle | C++ bunu dört ayrı operatöre böldü. | [expr.cast]/2: dynamic_cast, static_cast, reinterpret_cast, const_cast | doğru |
| a3ac3e20 | cümle | Her biri yalnızca belirli bir dönüşüm sınıfını yapar. | [expr.static.cast]/5, [expr.const.cast]/1, [expr.reinterpret.cast]/1: sayılanlar dışında dönüşüm yapılamaz; [expr.dynamic.cast]/1-5 | doğru |
| 35d2917e | cümle | Kazancı üç yönlüdür: niyetiniz koddan okunur, yanlış dönüşüm sentaks hatası verir, ve kod tabanında dönüşümleri arayabilirsiniz. | Hafif: 'yanlış dönüşüm sentaks hatası verir' fazla geniş. Hata veren, operatörün yapamadığı dönüşümdür ([expr.static.cast]/5; test: static_cast<int*>(double*) hata). Yanlış aşağı dönüşüm static_cast ile derlenir ve davranış tanımsızdır ([expr.static.cast]/11 (N4861), /12 (N4950); test: iki derleyicide uyarısız derleniyor), reinterpret_cast de ilgisiz türleri hatasız çevirir; 10.2 ve 10.4 bunu kendileri söylüyor | eksik |
| 1c609990 | başlık | 10.1 Neden dört ayrı operatör | Başlık içerikle uyuşuyor; terim tanıtımı kısım başlığında değerlendirildi | uygun |

## 10.2 `static_cast`

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-02-static-cast.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ef1190b1 | cümle | Dilin normalde örtülü olarak yapabileceği veya birbiriyle ilişkili türler arasındaki dönüşümler için kullanılır. | [expr.static.cast]/4 (örtülü dönüşüm ya da doğrudan ilk değer verme), /7-13 (N4861): ters standart dönüşümler, enum, taban-türemiş, void* | doğru |
| bee17a41 | kod | 5 satır, ilki: `double d = 3.9;` | Test: iki derleyici, C++20 ve C++23; i 3, x 1; [conv.fpint]/1, [expr.static.cast]/9, /13 | uygun |
| 6f365ad8 | cümle | Kalıtım hiyerarşisinde (Kısım 17) taban sınıf göstericisinden ya da referansından türemiş sınıfınkine dönüşümde — **aşağı dönüşüm** *(downcasting)* — de kullanılabilir, ama çalışma zamanında denetim yapmaz: gösterilen nesne gerçekte o türemiş sınıftan değilse davranış tanımsızdır. | [expr.static.cast]/2, /11 (N4861), /12 (N4950): D nesnesinin alt nesnesi değilse tanımsız; denetim yok. Sanal, belirsiz ya da erişilemeyen tabanda dönüşüm ill-formed: derlemede yakalanır (test), 'kullanılabilir' bununla çelişmiyor | doğru |
| 3a967e1e | cümle | Doğru olduğundan emin değilseniz, taban sınıf çok biçimliyse (Kısım 17.6) `dynamic_cast` (Kısım 10.5) kullanın. | [expr.dynamic.cast]/5 çok biçimli tür koşulu, /7-9 çalışma zamanı denetimi | doğru |
| 21d01cd1 | atıf | Cilt I, Kısım 17 | Kısım 17 kalıtım | uygun |
| aa4853ff | atıf | Cilt I, Kısım 17.6 | 17.6 çok biçimli sınıfı tanımlıyor | uygun |
| fcd03b2e | atıf | Cilt I, Kısım 10.5 | 10.5 dynamic_cast | uygun |
| 3ad62bf7 | başlık | 10.2 `static_cast` | downcasting İngilizcesiyle tanıtılmış, sözlükte Cilt I 10.2 | uygun |

## 10.3 `const_cast`

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-03-const-cast.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a9a565a8 | cümle | Yalnızca `const` ve `volatile` niteleyicilerini ekler veya kaldırır. | [expr.const.cast]/1, /3-4: benzer türler, yalnızca cv farkı; CWG 2879 (DR) bunu daraltıyor, cümleyi değiştirmiyor | doğru |
| a3199452 | kod | 2 satır, ilki: `const int* cp = &x;` | Test: iki derleyici; const olmayan nesne const_cast'ten sonra değiştirilebiliyor | uygun |
| 59dc44e4 | cümle | **`const`luğu kaldırıp nesneyi değiştirmek, nesne gerçekten `const` ise tanımsız davranıştır.** Meşru kullanımı, aslında `const` olmayan bir nesneye `const T*` ya da `const T&` türünden bir gösterici ya da referans üzerinden erişildiği ya da, nesne gerçekten `const` olsa bile, dönüşümden sonra nesnenin değiştirilmediği durumlardır; tipik olarak nesneyi değiştirmeyen ama `const` desteklemeyen eski C arayüzlerine çağrı yaparken. | [dcl.type.cv]/4 (N4861, N4950): const nesneyi ömrü içinde değiştirmek tanımsız, const olmayan nesnede tanımlı (örnek: ip); [expr.const.cast]/6. mutable üye istisnası const_cast gerektirmez, yanıltmıyor | doğru |
| 76df513a | başlık | 10.3 `const_cast` | Başlık içerikle uyuşuyor | uygun |

## 10.4 `reinterpret_cast`

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-04-reinterpret-cast.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 39a236ef | cümle | Birbiriyle ilgisiz gösterici ya da referans türleri arasında, ve gösterici ile tamsayı arasında dönüşüm yapar. | [expr.reinterpret.cast]/4-7, /11 (N4861, N4950) | doğru |
| 4c1643de | cümle | Nesneyi değiştirmez; nesne göstericisi ve referansı dönüşümlerinde aynı adresi başka türden bir gösterici ya da referans olarak verir (hedef türün hizalama koşulu (Cilt II, Kısım 17.8) sağlanıyorsa); bu gösterici ya da referans üzerinden erişim aşağıdaki kurala bağlıdır. | [expr.reinterpret.cast]/7, /11 (geçici ya da kopya yok); [expr.static.cast]/13 (N4861), /14 (N4950): hizalama sağlanmıyorsa sonuç belirtilmemiş, yoksa gösterici değeri değişmez | doğru |
| 11be3a22 | kod | 2 satır, ilki: `int x = 65;` | Test: iki derleyici, *p okunabiliyor | uygun |
| 76840e40 | cümle | Gösterici ile tamsayı arasındaki eşleme gerçeklemeye bağlıdır; standart yalnızca yeterince geniş bir tamsayıya çevrilip aynı gösterici türüne geri çevrilen göstericinin özgün değerini koruyacağını güvence altına alır. | [expr.reinterpret.cast]/4-5 (N4861, N4950): gidiş dönüş özgün değeri verir, eşleme bunun dışında gerçeklemeye bağlı | doğru |
| 5bae808f | cümle | Nesneye kendi türünden farklı türde bir gösterici ya da referans üzerinden erişmek, `char`, `unsigned char` ve `std::byte` (Cilt II, Kısım 11.7) gibi istisnalar dışında tanımsız davranıştır (**katı örtüşme kuralı** *(strict aliasing)*, Cilt II, Kısım 11.7); örnekteki `p` üzerinden `x`'i okumak bu istisnalardandır. | [basic.lval]/11 (N4861, N4950): char, unsigned char, std::byte; işaretli/işaretsiz karşılık 'gibi' ile kapsanıyor. CWG 2901 (DR) istisna listesini değiştirmiyor | doğru |
| d3e74d41 | cümle | Donanım kaydı erişimi, seri hâle getirme ve benzeri düşük seviyeli işler dışında gerekmez; bir nesnenin bitlerini başka bir türde okumak için `std::bit_cast` kullanılır (Cilt II, Kısım 11.8). | [bit.cast]/1-2: C++20, N4861'de var; koşulları atıf verilen Cilt II 11.8'de. 'Gerekmez' yazarın önerisi | doğru |
| 873ce87a | atıf | Cilt II, Kısım 17.8 | Cilt II 17.8 hizalamayı anlatıyor | uygun |
| 95c7e088 | atıf | Cilt II, Kısım 11.7 | Cilt II 11.7 std::byte ve örtüşme kuralının istisnasını anlatıyor | uygun |
| b9d66ecd | atıf | Cilt II, Kısım 11.8 | Cilt II 11.8 std::bit_cast | uygun |
| af7a2810 | başlık | 10.4 `reinterpret_cast` | Hafif: 'katı örtüşme kuralı (strict aliasing)' ilk kez burada tanıtılıyor, ama sözlük ilk geçtiği yer olarak Cilt II 11.7'yi gösteriyor. 'Hizalama' da kitapta ilk kez burada geçiyor (sözlükte Cilt II 17.8), İngilizcesi (alignment) verilmiyor, yalnızca ileri atıf var | biçim |

## 10.5 `dynamic_cast`

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-05-dynamic-cast.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 529bcf9d | cümle | Taban sınıfı çok biçimli (Kısım 17.6) olan kalıtım hiyerarşilerinde, taban sınıf göstericisinin ya da referansının gerçekte hangi türemiş sınıfı gösterdiğini **çalışma zamanında denetleyerek** dönüşüm yapar. | [expr.dynamic.cast]/5, /7-8 (N4861, N4950) | doğru |
| 6d4874bb | kod | 5 satır, ilki: `Sekil* s = /* ... */;` | Test: s yerine gerçek bir Daire* konunca iki derleyicide çalışıyor; başlangıç değeri bilerek boş bırakılmış yer tutucu | uygun |
| 8b17feb5 | cümle | Başarısız olursa göstericilerde `nullptr` döndürür, referanslarda `std::bad_cast` gönderir (Kısım 18). | [expr.dynamic.cast]/9: hedef türün boş gösterici değeri; std::bad_cast ile yakalanan hata; test | doğru |
| a40af8c6 | cümle | Ayrıntısı ve maliyeti: **Kısım 19 (RTTI).** | 19.2 ayrıntıyı, 19.4 maliyeti anlatıyor; RTTI açılımı 19.1'de | uygun |
| f06ea0b4 | cümle | Bu denetimli aşağı dönüşüm için taban sınıfın çok biçimli olması, yani en az bir sanal fonksiyonu bulunması gerekir; yoksa sentaks hatası alırsınız. | [expr.dynamic.cast]/5; [class.virtual]/1 çok biçimli sınıf: bildirilen ya da devralınan sanal fonksiyon; test: iki derleyicide hata | doğru |
| 9d81f363 | cümle | Türemiş sınıftan taban sınıfa dönüşümde (Kısım 17.4) bu koşul aranmaz. | [expr.dynamic.cast]/4: çok biçimlilik koşulu /5'te 'Otherwise' ile başlıyor; test: çok biçimli olmayan taban derleniyor | doğru |
| 23e783d7 | atıf | Cilt I, Kısım 17.6 | 17.6 sanal fonksiyon ve çok biçimli sınıf | uygun |
| e6610ee8 | atıf | Cilt I, Kısım 18 | Kısım 18 hata yönetimi; std::bad_cast 18.4'te | uygun |
| 5a42fe2d | atıf | Cilt I, Kısım 19 | Kısım 19 RTTI | uygun |
| 1f31add9 | atıf | Cilt I, Kısım 17.4 | 17.4 upcasting | uygun |
| 46085c9b | başlık | 10.5 `dynamic_cast` | Terimler sözlüğe uygun | uygun |

## 10.6 Hangisini ne zaman

`cilt-1-temel/kisim-10-tur-donusturme-operatorleri/10-06-hangisini-ne-zaman.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8db5e725 | tablo | İhtiyaç: Sayısal dönüşüm, `void*` çözme, ilişkili türler; Operatör: `static_cast` | [expr.static.cast]/4, /9-11, /13 (N4861) | doğru |
| b3cb31c8 | tablo | İhtiyaç: Yalnızca `const` eklemek veya kaldırmak; Operatör: `const_cast` | [expr.const.cast]/1, /3; volatile 10.3'te söyleniyor | doğru |
| f1506df8 | tablo | İhtiyaç: İlgisiz gösterici türleri; Operatör: `reinterpret_cast` | [expr.reinterpret.cast]/6-7; gösterici ile tamsayı arası 10.4'te | doğru |
| f0b5c262 | tablo | İhtiyaç: Hiyerarşide denetimli aşağı dönüşüm; Operatör: `dynamic_cast` | [expr.dynamic.cast]/5-9 | doğru |
| 4f170ec0 | cümle | **C tarzı dönüşüm kullanmayın.** Standart, C tarzı dönüşümün hangi biçimde yorumlanacağını şu sırayla belirler: `const_cast`; `static_cast`; `static_cast` ardından `const_cast`; `reinterpret_cast`; `reinterpret_cast` ardından `const_cast`. | [expr.cast]/4 (N4861, N4950): sıra aynen böyle, listede ilk gelen yorum kullanılır; CWG 2828 (DR) sırayı değiştirmiyor. İlk cümle öneri | doğru |
| 59af48b0 | cümle | Hangisinin uygulandığı koddan okunmaz. | Değerlendirme; hangi yorumun seçildiği türlere bağlı ([expr.cast]/4) | uygun |
| 43fd066d | cümle | Dört C++ tür dönüştürme operatöründen (Kısım 10.2–10.5) birini seçemiyorsanız, muhtemelen o dönüşümü hiç yapmamalısınız. | Öneri cümlesi; 10.2–10.5 atfı doğru başlıkları gösteriyor | uygun |
| 136faf29 | atıf | Cilt I, Kısım 10.2 | 10.2–10.5 dört operatörü sırayla anlatıyor | uygun |
| a97b4459 | başlık | 10.6 Hangisini ne zaman; tablo: İhtiyaç / Operatör | Tablo dört operatörün anlatımıyla uyuşuyor; başvuru tablolarında kayıtlı | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 35d2917e: yanlış aşağı dönüşüm derlenir

Kod çalıştırılmaz: `f` çağrılıp sonuç kullanılırsa davranış tanımsızdır.

```cpp
struct Taban { };
struct A : Taban { int a = 0; };
struct B : Taban { int b = 0; };

B* f(A* p) { return static_cast<B*>(static_cast<Taban*>(p)); }
B* g(A* p) { return static_cast<B*>(p); }      // sentaks hatası
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| f0b5c262 | İhtiyaç: Hiyerarşide denetimli aşağı dönüşüm; Operatör: `dynamic_cast` |  doğru |
| b3cb31c8 | İhtiyaç: Yalnızca `const` eklemek veya kaldırmak; Operatör: `const_cast` |  doğru |
| 529bcf9d | Taban sınıfı çok biçimli (Kısım 17.6) olan kalıtım hiyerarşilerinde, taban sınıf göstericisinin ya da referansının gerçekte hangi türemiş sınıfı gösterdiğini **çalışma zamanında denetleyerek** dönüşüm yapar. |  doğru |
| ef1190b1 | Dilin normalde örtülü olarak yapabileceği veya birbiriyle ilişkili türler arasındaki dönüşümler için kullanılır. |  doğru |
| 9d81f363 | Türemiş sınıftan taban sınıfa dönüşümde (Kısım 17.4) bu koşul aranmaz. |  doğru |
| f1506df8 | İhtiyaç: İlgisiz gösterici türleri; Operatör: `reinterpret_cast` |  doğru |
| 76840e40 | Gösterici ile tamsayı arasındaki eşleme gerçeklemeye bağlıdır; standart yalnızca yeterince geniş bir tamsayıya çevrilip aynı gösterici türüne geri çevrilen göstericinin özgün değerini koruyacağını güvence altına alır. |  doğru |
| 5bae808f | Nesneye kendi türünden farklı türde bir gösterici ya da referans üzerinden erişmek, `char`, `unsigned char` ve `std::byte` (Cilt II, Kısım 11.7) gibi istisnalar dışında tanımsız davranıştır (**katı örtüşme kuralı** *(strict aliasing)*, Cilt II, Kısım 11.7); örnekteki `p` üzerinden `x`'i okumak bu istisnalardandır. |  doğru |
| 8db5e725 | İhtiyaç: Sayısal dönüşüm, `void*` çözme, ilişkili türler; Operatör: `static_cast` |  doğru |
| 6802da73 | C++ bunu dört ayrı operatöre böldü. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-10.md`'deki 15 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
