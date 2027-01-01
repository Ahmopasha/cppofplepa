# Tam denetim — Cilt I Kısım 6

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-05-06)

`gecisler/cilt-1-temel/kisim-05-06.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c5ba9bf9 | cümle | Numaralandırıcılar, isimlendirilmiş ve değiştirilemeyen değerlerdi. | [dcl.enum]/1-2: numaralandırıcılar adlandırılmış sabitlerdir. | doğru |
| 6db77c62 | cümle | Bu bölüm aynı fikri nesnelere genişletiyor: `const` her türden nesneyi değiştirilemez kılar; `constexpr` ise, kullanılabildiği türlerde, nesnenin değerinin derleme zamanında bilinmesini sağlar. | [dcl.type.cv]/4 ve [dcl.constexpr]: constexpr nesne literal türden olmalı, ilk değeri sabit ifade olmalıdır. mutable eleman istisnası geçiş paragrafında kabul edilebilir bir sadeleştirme (12.15). | doğru |

## Kısım 6 — Sabitler

`cilt-1-temel/kisim-06-sabitler/06-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 99012d7c | atıf | Cilt I, Kısım 6 |  | uygun |
| 0a028c4a | başlık | Kısım 6 — Sabitler |  | uygun |

## 6.1 `const` değişkenler

`cilt-1-temel/kisim-06-sabitler/06-01-const-degiskenler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3a66edda | cümle | `const` ile nitelenen bir değişkenin değeri, hayata geldikten sonra değiştirilemez. | [dcl.type.cv]/3-4, [expr.ass]/1; mutable üye istisnası 12.15'te anlatılıyor | doğru |
| 6debdc40 | cümle | Bu yüzden C++'ta **`const` bir değişken tanımlarken ilk değer vermek zorunludur.** | [dcl.init]/7 (n4950 [dcl.init.general]/8), [diff.dcl]: 'Const objects must be initialized in C++'; sınıf türü istisnası iki cümle sonra veriliyor | doğru |
| 2947a3e2 | kod | 2 satır, ilki: `const int x = 10;` | Test: ikinci satır iki derleyicide hata | uygun |
| fb5907b6 | cümle | `extern const int y;` ise tanım değil bildirimdir (bkz. Kısım 2.1). | [basic.def]/2.2: extern var, ilk değer yok -> tanım değil | doğru |
| 682d12f3 | cümle | Bazı sınıf türlerinde ise ilk değeri varsayılan kurucu işlev verebilir (bkz. Kısım 12.8). | const-default-constructible: [dcl.init]/7 (n4950 [dcl.init.general]/8); kullanıcı kurucusu ya da bütün elemanlarda sınıf içi ilk değer. Test: iki biçim de geçerli, int v; elemanlı B hatalı | doğru |
| ddab437b | cümle | C dilinde bu zorunluluk yoktur; orada `const` değişken ilk değer verilmeden tanımlanabilir. | [diff.dcl]: 'can be left uninitialized in C'; C 6.7.3'te böyle bir kısıt yok | doğru |
| 823f7407 | cümle | C++ bu kapıyı kapatmıştır. | Önceki cümlenin özeti; [diff.dcl] | uygun |
| 63fac802 | cümle | `const` bir nesneyi, dilin araçlarını aşarak (C tarzı bir dönüşümle) değiştirmeye çalışmak **tanımsız davranıştır.** | [dcl.type.cv]/4 ve örneği (const_cast ile *iq = 4) | doğru |
| 449e8509 | cümle | Derleyici o değerin değişmeyeceğini varsayarak optimizasyon yapma hakkına sahiptir. | Tanımsız davranışın sonucu: [defns.undefined], [intro.abstract]/5 | doğru |
| 74e29d25 | atıf | Cilt I, Kısım 2.1 | 2.1 extern bildirimini örnekliyor | uygun |
| 362ca305 | atıf | Cilt I, Kısım 12.8 | 12.8 varsayılan kurucu işlevi tanıtıyor | uygun |
| ee145797 | başlık | 6.1 `const` değişkenler |  | uygun |

## 6.2 `const`luğu koruyan iki kural

`cilt-1-temel/kisim-06-sabitler/06-02-cpp-a-ozgu-iki-fark.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b9dff060 | cümle | **`const T*` türünden `T*` türüne örtülü dönüşüm yoktur.** | [conv.qual]/3-4: yalnızca daha çok nitelenmiş türe dönüşüm; ters yön [dcl.type.cv]/4 örneğinde 'cast needed' | doğru |
| 97f2a27b | cümle | Böyle bir dönüşüm `const`luğun sessizce delinmesine yol açardı; bu yüzden sentaks hatasıdır. | [dcl.type.cv]/3 notu: niteleyiciler dönüşüm yazılmadan delinemesin diye tür sistemiyle korunur; test e02 | doğru |
| bab6e04e | cümle | C standardı da bu dönüşüme izin vermez. | C 6.5.16.1p1 (N1570, N2310): soldaki, sağdakinin gösterdiği türün bütün niteleyicilerini taşımalı | doğru |
| 5f910a92 | kod | 2 satır, ilki: `const int* cp = &x;` | Test: ikinci satır iki derleyicide hata | uygun |
| 5164351b | cümle | Aynı şekilde `const T&` türünden `T&` türüne de örtülü dönüşüm yoktur. | [dcl.init.ref]/4-5: reference-compatible değil; [class.conv.fct]/1 dönüşüm fonksiyonunu da dışlar | doğru |
| 9c44f051 | cümle | Bu yüzden `const` bir nesneyi `const` olmayan bir referansa bağlayamazsınız (bkz. Kısım 8.4). | [dcl.init.ref]/4-5; test e03 | doğru |
| c4072a06 | cümle | **`"merhaba"` gibi ön eksiz yazı sabitlerinin türü `const char[N]`'dir** (Kısım 1.2). | n4861 [lex.string]/5, n4950 [lex.string]/1 tablosu. Test: decltype const char(&)[8]. | doğru |
| 03645b46 | cümle | Bu yüzden C++'ta yazı sabitini doğrudan değiştirmeye çalışmak sentaks hatasıdır. | [expr.ass]/1 değiştirilebilir L-Value ister. Test: atama iki derleyicide de hata. | doğru |
| ff3ed4ff | cümle | `const_cast` ile (bkz. Kısım 10.3) denenirse sentaks hatası oluşmaz, ama davranış tanımsızdır. | [lex.string]/9 notu (n4861 /14), [expr.const.cast]/3-4 | doğru |
| 11f7a002 | cümle | C dilinde türü `char[N]`'dir, ama orada da değiştirme girişimi tanımsızdır. | C 6.4.5p6-7 (N1570, N2310): eleman türü char, değiştirme tanımsız | doğru |
| f419881f | kod | 3 satır, ilki: `"merhaba"[0] = 'M';         // C++'ta sentaks hatası` | [expr.ass]/1, [conv.qual], [diff.lex] 'char* p = "abc"; // invalid in C++'; test: ilk iki satır iki derleyicide hata | uygun |
| 965816ee | atıf | Cilt I, Kısım 8.4 | 8.4 const nesne - const olmayan referans örneğini veriyor | uygun |
| 45cbfd9b | atıf | Cilt I, Kısım 1.2 | 1.2 yazı sabitlerinin türünü veriyor. | uygun |
| a65fd67d | atıf | Cilt I, Kısım 10.3 | 10.3 const_cast ve tanımsız davranış | uygun |
| 262bc800 | başlık | 6.2 `const`luğu koruyan iki kural |  | uygun |

## 6.3 Göstericilerde `const`un iki yeri

`cilt-1-temel/kisim-06-sabitler/06-03-gostericilerde-const-un-iki-yeri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 90571f7a | cümle | `const` anahtar sözcüğünün gösterici bildirimlerindeki yeri anlamı değiştirir. | [dcl.ptr]/1-2; const int* ile int const* aynı tür (test), bunu bir sonraki okuma kuralı karşılıyor | doğru |
| 5132261f | kod | 4 satır, ilki: `int x = 5;` | Üç bildirimin yorumları doğru, derleniyor ([dcl.type.cv]/3). | uygun |
| 3353045d | cümle | `const int*` yazmak, gösterilen nesneyi `const` yapmaz; yalnızca nesnenin **o gösterici üzerinden** değiştirilmesini engeller. | [dcl.type.cv]/3: const erişim yolu nesneyi const yapmaz, yalnızca o yoldan değiştirmeyi engeller. | doğru |
| 81a88a11 | cümle | Örnekteki `x` `const` değildir ve `x = 1;` geçerlidir. | [dcl.type.cv]/3. Test: x = 1; derleniyor. | doğru |
| 90fc3354 | cümle | Okuma kuralı: `const`, kendisinden hemen soldaki şeyi niteler; solunda bir şey yoksa sağındakini niteler. | [dcl.ptr]/1 (* sonrası niteleyici göstericiye), [dcl.type.cv]/1; test: int const* ile const int* aynı | doğru |
| 73372c38 | cümle | Kendisi `const` olan göstericiye ilk değer vermek zorunludur ve sonradan başka bir nesneye yönlendirilemez; bu yönüyle referansa benzer. | [dcl.init]/7 (n4950 [dcl.init.general]/8), [dcl.ptr]/2 'cannot be changed after initialization', referans [dcl.init.ref]/1-2; test e12 | doğru |
| b8ee124d | başlık | 6.3 Göstericilerde `const`un iki yeri |  | uygun |

## 6.4 Okuma / yazma ayrımı

`cilt-1-temel/kisim-06-sabitler/06-04-okuma-yazma-ayrimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a0ee63d4 | cümle | **Yalnızca okumak için kullandığınız referans `const T&`, gösterici `const T*` olmalıdır; yazmak için kullandıklarınız `T&` ve `T*`.** | Öneri; 8.5'teki kuralla uyumlu. | uygun |
| 72e992ae | cümle | Göstericinin kendisinin `const` olması (`T* const`, Kısım 6.3) yazmayı engellemez; burada söz konusu olan, gösterilen türün `const`luğudur. | [dcl.ptr]/1: T* const göstericinin kendisini niteler. Test: *p2 = 3; derleniyor. | doğru |
| 17725c96 | cümle | Kuralın en sık uygulandığı yer fonksiyon parametreleridir (Kısım 8.5), ama kapsamı daha geniştir: bir nesneyi değiştirmeyecek her referans ve gösterici ona uymalıdır. | Kullanım önerisi; 8.5 aynı kuralı parametreler için veriyor. | uygun |
| 638a9256 | cümle | Kazancı iki yönlüdür. | İki kazanç ardından sayılıyor | uygun |
| f108dee3 | cümle | Derleyici, yanlışlıkla yazma girişimlerini yakalar. | [dcl.type.cv]/3, [expr.ass]/1 (modifiable lvalue) | doğru |
| 9f9cf48f | cümle | Ve kodu okuyan kişi, bildirime bakarak niyeti anlar. | Yorum cümlesi | uygun |
| 2017adab | cümle | `const`'u baştan yazın; sonradan eklemek zordur. | Öneri; gerekçesi sonraki cümlede. | uygun |
| 32d8d475 | cümle | Nesneyi değiştirmediği hâlde `T&` alan bir fonksiyona `const` nesne, `T*` alan bir fonksiyona da `const` nesnenin adresi geçirilemez; onu çağıran kod da `const` olmayan nesnelerle çalışmak zorunda kalır ve zincir büyür. | [dcl.init.ref]/5 ve [conv.qual]/3: const nesne T& parametreye bağlanamaz, const T* örtülü olarak T* olmaz. Test: ikisi de hata. | doğru |
| 4ca12ef1 | cümle | Üye fonksiyonlardaki karşılığı Kısım 12.7'de. | 12.7 const üye fonksiyonları ve aynı zincir etkisini anlatıyor. | uygun |
| e6b1f8c0 | atıf | Cilt I, Kısım 6.3 | 6.3 T* const biçimini anlatıyor. | uygun |
| 2a23ce10 | atıf | Cilt I, Kısım 8.5 | 8.5 aynı kuralı içeriyor; zaman kipi sorunu 97d6b307'de | uygun |
| f271ee2f | atıf | Cilt I, Kısım 12.7 | 12.7 const üye fonksiyonları anlatıyor. | uygun |
| 1ff58f78 | başlık | 6.4 Okuma / yazma ayrımı |  | uygun |

## 6.5 `constexpr` değişkenler

`cilt-1-temel/kisim-06-sabitler/06-05-constexpr-degiskenler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 60e022b7 | cümle | `const`, değerin **değişmeyeceğini** söyler. | [dcl.type.cv]/4 | doğru |
| 9a96ba52 | cümle | `constexpr` ise değerin **derleme zamanında biliniyor olduğunu** söyler. | [dcl.constexpr]/10 (n4950 /6): ilk değer tam ifadesi sabit ifade olmalı | doğru |
| d34daaf2 | cümle | İkisi aynı şey değildir. | Bir sonraki kod gösteriyor; [dcl.constexpr]/10'a göre constexpr nesne ayrıca const'tur | uygun |
| b4f821ce | kod | 5 satır, ilki: `int oku();` | Test: d satırı iki derleyicide hata, ötekiler geçerli | uygun |
| 52d9de92 | cümle | Dilin bazı yerleri **sabit ifade** *(constant expression)*, yani standardın koşullarına uyan ve derleme zamanında değerlendirilebilen bir ifade ister: dizi bildirimlerindeki boyutlar, `case` etiketleri, tür olmayan şablon parametrelerine (Kısım 22.3) verilen argümanlar, `static_assert` koşulları. | [expr.const]/1, [dcl.array]/1, [stmt.switch]/2, [temp.arg.nontype]/2, [dcl.pre] (static_assert). | doğru |
| 3ffe2c4f | cümle | `constexpr` bu yerlerde kullanılabilecek bir değer tanımladığınızı garantiler. | [expr.const]/4.1 ve [dcl.constexpr]/10 (n4950 /6); test: dizi, case, şablon argümanı, static_assert | doğru |
| d7d0702c | cümle | C dilinde `const int` bir değişken, sabit ifade gerektiren noktalarda kullanılamaz. | C 6.6p6 (N1570, N2310): tamsayı sabit ifadesinin işlenenleri arasında const değişken yok. 6.6p10 gerçeklemeye başka biçimleri kabul etme izni verir, taşınabilir kodda güvenilemez | doğru |
| 5a964d42 | cümle | C++'ta, sabit ifadeyle ilk değer verilmişse kullanılabilir. | [expr.const]/3-4: const nitelikli tamsayı, constant-initialized; n4950 volatile olmayanla sınırlıyor (cümle 'const int' diyor) | doğru |
| 8ddbc6ac | cümle | `constexpr` bu imkânı niyetinizi açıkça yazarak sağlar. | [dcl.constexpr]/10 (n4950 /6): sabit ifade değilse hata, const'ta sessizce çalışma zamanına düşer (test b ile d) | doğru |
| e81eaf59 | cümle | İsim alanı kapsamındaki (Kısım 2.2) `const` değişkenler C++'ta örtülü olarak iç bağlantılıdır (Kısım 1.3): her çeviri biriminin kendi değişkeni olur. | [basic.link]/3.2; istisnaları aynı paragrafın son cümlesi sayıyor. | doğru |
| 2f82dcad | cümle | Bu sayede başlık dosyasında tanımlanabilirler. | [basic.link]/3.2: iç bağlantılı ad her çeviri biriminde ayrı varlıktır, bu yüzden [basic.def.odr] çok tanım yasağına girmez. | doğru |
| 24fd6872 | cümle | `volatile` ya da `inline` (bkz. Kısım 11.4) olanlar, açıkça `extern` bildirilenler, daha önce iç bağlantılı olmayan bir bildirimi bulunanlar, değişken şablonları (bkz. Cilt II, Kısım 4.10) ve modüllerde bildirilen bazı değişkenler örtülü iç bağlantı kuralının dışındadır. | [basic.link]/3.2: n4861 'inline or exported', n4950 modül arayüzü/bölümü purview'ü; ikisi de 'modüllerde bildirilen bazı değişkenler'e giriyor. volatile, inline, extern, önceki bildirim, değişken şablonu (CWG2387) tamam | doğru |
| 7bd4372e | atıf | Cilt I, Kısım 22.3 | 22.3 tür olmayan şablon parametrelerini anlatıyor. | uygun |
| 6f0f4ace | atıf | Cilt I, Kısım 2.2 | 2.2 isim alanı kapsamını tanımlıyor. | uygun |
| 148c8d5b | atıf | Cilt I, Kısım 1.3 | 1.3 iç bağlantıyı İngilizcesiyle tanıtıyor. | uygun |
| a958e1cd | atıf | Cilt I, Kısım 11.4 | 11.4 inline değişkenler | uygun |
| e6f4a405 | atıf | Cilt II, Kısım 4.10 | 4.10 değişken şablonunu tanıtıyor | uygun |
| bddbeb5c | başlık | 6.5 `constexpr` değişkenler | İç bağlantı 1.3'te, sabit ifade 1.3'te ve burada İngilizcesiyle tanıtılıyor; ikisi de sözlükte. | uygun |

## 6.6 `constexpr` fonksiyonlar

`cilt-1-temel/kisim-06-sabitler/06-06-constexpr-fonksiyonlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fe5d65a4 | cümle | `constexpr` olarak nitelenen bir fonksiyon **sabit ifadelerde (Kısım 6.5) de çağrılabilir**: çağrı, argümanlarıyla birlikte sabit ifadenin koşullarına uyuyorsa (başlıcaları aşağıda) sonucu da derleme zamanında hesaplanabilir. | [expr.const]/5: constexpr olmayan fonksiyon çağrısı sabit ifadeyi bozar, constexpr çağrı öteki koşullara bağlıdır. | doğru |
| d62bb31c | kod | 4 satır, ilki: `constexpr int kare(int x) { return x * x; }` | Test: iki derleyici, C++20 ve C++23 | uygun |
| df412ae6 | cümle | Aynı fonksiyon her iki şekilde de kullanılabilir. | [dcl.constexpr]/8 (n4950 /4) | doğru |
| 178ab95e | cümle | `constexpr`, "her zaman derleme zamanında çalış" demek değil, "gerekirse çalışabil" demektir. | [dcl.constexpr]/8 (n4950 /4): sabit ifadede yer alabilir, sonuç aynı | doğru |
| 380b0df8 | cümle | `constexpr` fonksiyonlar örtülü olarak `inline`'dır (bkz. Kısım 11.3). | [dcl.constexpr]/1: 'implicitly an inline function' (n4950 aynı) | doğru |
| cdd1d505 | cümle | **Sabit ifadede neler yapılamaz?** Sabit ifadenin değerlendirilmesi sırasında `constexpr` ya da `consteval` olmayan bir fonksiyon çağrılamaz. | [expr.const]/5.2 (n4950 /5.3); consteval fonksiyon da constexpr fonksiyondur, [dcl.constexpr]/2; örtülü constexpr olanlar da bu sayıma girer | doğru |
| 11a8db84 | cümle | Değeri çalışma zamanında belli olan bir değişken de okunamaz; yukarıdaki `kare(n)` bu yüzden sabit ifade değildir. | n4861 [expr.const]/5.8, n4950 /5.9. Test: constexpr int b = kare(n); hata. | doğru |
| 333798b9 | cümle | `constexpr` bir fonksiyon sabit ifade içinde çağrıldığında ise o çağrıda yürütülen kodun yapabilecekleri de sınırlıdır. | [expr.const]/5 listesi | doğru |
| 7d4ca8cf | cümle | Giriş-çıkış gibi çalışma zamanına ait işler yapılamaz. | [expr.const]/5.2 (n4950 /5.3) ve [constexpr.functions]/1: kütüphane fonksiyonu yalnızca açıkça belirtildiğinde constexpr'dır | doğru |
| 24d75592 | cümle | C++20'den itibaren dinamik bellek de ayrılabilir, ama aynı sabit ifadenin değerlendirilmesi bitmeden geri verilmelidir. | [expr.const]/5.17-5.20 (n4950 /5.18-5.21); C++17'de new-expression'a izin yok. Test: delete[] atlanınca iki derleyicide hata | doğru |
| fdd74fee | cümle | Dilin tanımsız davranış saydığı bir işlemin (Kısım 2.5), örneğin işaretli tamsayı taşmasının yapıldığı bir çağrı da sabit ifade olamaz. | [expr.const]/5.7 (N4861), /5.8 (N4950): [intro]-[cpp] bölümlerinin tanımsız bıraktığı işlem, notta işaretli taşma da sayılarak, sabit ifadeyi bozar. constexpr int a = arttir(INT_MAX) iki derleyicide C++20 ve C++23 ile hata verdi. | doğru |
| 5dc310f7 | cümle | Bu kuralın taşmayı kapsamayan dar istisnaları vardır; standart kütüphanenin tanımsız bıraktığı işlemler için ise böyle bir güvence yoktur (ikisi için Cilt II, Kısım 18.5). | İstisnalar [[assume]] ([expr.const]/5.8 ve /5.33, N4950) ve [[noreturn]] (CWG 2763, DR); kütüphanenin tanımsız bıraktığı işlemde sonuç belirtilmemiştir (N4861 /5 sonu, N4950 /5.31). Cilt II 18.5 ikisini de anlatıyor. | doğru |
| 0490f5ff | cümle | Bu sınırların C++11'den C++23'e kadar nasıl gevşediği ve `consteval` ile `constinit` anahtar sözcükleri: **Cilt II, Kısım 18.** | Cilt II 18.1 C++11'den C++23'e gevşemeyi, 18.3 consteval'i, 18.4 constinit'i anlatıyor | doğru |
| 515daa23 | atıf | Cilt I, Kısım 6.5 | 6.5 sabit ifadeyi tanımlıyor. | uygun |
| d1e936c4 | atıf | Cilt I, Kısım 11.3 | 11.3 constexpr fonksiyonları sayıyor | uygun |
| c5a87a8b | atıf | Cilt I, Kısım 2.5 | 2.5 tanımsız davranış | uygun |
| 5997f4a8 | atıf | Cilt II, Kısım 18.5 | 18.5 'Sabit ifadede tanımsız davranış' | uygun |
| 27b04aba | atıf | Cilt II, Kısım 18 | 18.1, 18.3, 18.4 | uygun |
| 3e1480cc | başlık | 6.6 `constexpr` fonksiyonlar |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 636290ef: `const` yalnızca `static` olmayan üye fonksiyona yazılabilir

```cpp
struct Sayac { int oku() const; };
int oku() const;      // sentaks hatası
```

### Test 2 — 1adeba82: göstericinin kendisinin `const` olması yazmayı engellemez

```cpp
void sifirla(int* const p) { *p = 0; }
void oku(const int* p)
{
    *p = 0;      // sentaks hatası
}
```

### Test 3 — 4372cb11: ön ekli yazı sabitlerinin eleman türü `char` değildir

```cpp
#include <type_traits>

static_assert(std::is_same_v<decltype("a"), const char (&)[2]>);
static_assert(std::is_same_v<decltype(u8"a"), const char8_t (&)[2]>);
static_assert(std::is_same_v<decltype(L"a"), const wchar_t (&)[2]>);
```

### Test 4 — 58671a30: bilinen argüman tek başına yetmez

```cpp
constexpr int bol(int a, int b)
{
    if (b == 0) throw 0;
    return a / b;
}

template <int B, int = bol(6, B)>
constexpr bool sabit_mi(int) { return true; }
template <int B>
constexpr bool sabit_mi(...) { return false; }

static_assert(sabit_mi<3>(0));
static_assert(!sabit_mi<0>(0));
```

### Test 5 — 1412ded1: `constexpr` değişken literal tür ister

```cpp
struct Kayit { Kayit(); ~Kayit(); };
constexpr Kayit k;      // sentaks hatası
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 63fac802 | `const` bir nesneyi, dilin araçlarını aşarak (C tarzı bir dönüşümle) değiştirmeye çalışmak **tanımsız davranıştır.** |  doğru |
| 90fc3354 | Okuma kuralı: `const`, kendisinden hemen soldaki şeyi niteler; solunda bir şey yoksa sağındakini niteler. |  doğru |
| 7d4ca8cf | Giriş-çıkış gibi çalışma zamanına ait işler yapılamaz. |  doğru |
| ddab437b | C dilinde bu zorunluluk yoktur; orada `const` değişken ilk değer verilmeden tanımlanabilir. |  doğru |
| b9dff060 | **`const T*` türünden `T*` türüne örtülü dönüşüm yoktur.** |  doğru |
| ed3962bc | Derleme zamanında bilinen değer gerektiren yerler vardır: dizi boyutları, `case` etiketleri, şablon argümanları, `static_assert` koşulları. |  doğru |
| 3ffe2c4f | `constexpr` bu yerlerde kullanılabilecek bir değer tanımladığınızı garantiler. |  doğru |
| 97f2a27b | Böyle bir dönüşüm `const`luğun sessizce delinmesine yol açardı; bu yüzden sentaks hatasıdır. |  doğru |
| 8ddbc6ac | `constexpr` bu imkânı niyetinizi açıkça yazarak sağlar. |  doğru |
| 9c44f051 | Bu yüzden `const` bir nesneyi `const` olmayan bir referansa bağlayamazsınız (bkz. Kısım 8.4). |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-1-kisim-06.md`'deki 24 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 2 ayrılık çıktı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, f8c0cd20 (satır 10; yeni denetim haklı): Eski tablo `const int* p1`
  için "gösterilen nesneyi `const` yapar" iddiasına "doğru" demiş; yeni liste 6.3'teki aynı kod
  yorumunu ("gösterilen nesne const", "ikisi de const") sorunlu saymış. Gösterici nesneyi `const`
  yapmaz; yalnızca o gösterici üzerinden değiştirmeyi engeller (aynı blokta `x` `const`
  değildir). Hafif.
- **İki denetim çelişiyor**, 58671a30 (satır 19; yeni denetim haklı): 6.6'nın kalın cümlesi
  ("argümanları derleme zamanında biliniyorsa sonucu da derleme zamanında hesaplanabilir") için
  eski tablo "'hesaplanabilir' ihtiyatı yerinde" deyip "doğru" yazmış; yeni liste aynı sözü
  koşulsuz ve fazla geniş bulmuş. Argümanların bilinmesi yetmez: o argümanlarla yapılan çağrı
  sabit ifade olmayabilir. Hafif.

## Akıcılık notları
