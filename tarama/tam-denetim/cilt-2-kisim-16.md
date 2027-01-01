# Tam denetim — Cilt II Kısım 16

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-15-16)

`gecisler/cilt-2-ileri/kisim-15-16.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3b84762d | cümle | Bu bölüm, Cilt I'deki sınıf ve *operator overloading* konularına (Cilt I Kısım 12 ve Cilt I Kısım 14) geri dönüyor. | Cilt I Kısım 12 "Sınıflar", Kısım 14 "Operator Overloading"; başlıklar ve konu tutuyor. | uygun |
| 0c331d9e | cümle | Ele alınan araçların çoğu C++11 ve sonrasında eklendi; bir kısmı, daha önce birkaç ayrı fonksiyonla yazılan kodu tek bir bildirime indirir. | Ref-qualifier N3337 [dcl.fct]/1, literal operatörü N3337 [over.literal], explicit dönüşüm N3337 [dcl.fct.spec]; <=>, explicit(bool), belirteçli ilk değer N4861; açık nesne parametresi [dcl.fct]/6 ve çok parametreli [] [over.sub]/1 N4950. C++11 öncesinden kalanlar: dönüşüm fonksiyonu, bileşik tür | doğru |
| fd73e96e | atıf | Cilt I, Kısım 12 | Cilt I Kısım 12 başlığı "Sınıflar"; söylenen konu orada. | uygun |
| de23507c | atıf | Cilt I, Kısım 14 | Cilt I Kısım 14 başlığı "Operator Overloading"; söylenen konu orada. | uygun |

## Kısım 16 — Sınıfların ve Operatörlerin İleri Araçları

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b046e8e3 | atıf | Cilt II, Kısım 16 | Kısmın kendi başlığı | uygun |
| 8677841f | başlık | Kısım 16 — Sınıfların ve Operatörlerin İleri Araçları |  | uygun |

## 16.1 Tür dönüştürme operatör fonksiyonları

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-01-tur-donusturme-operator-fonksiyonlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fa2ce1c3 | cümle | Cilt I Kısım 12.13'te, dönüştüren kurucu işlevin **başka türden sizin türünüze** dönüşüm sağladığını görmüştük. | [class.conv.ctor]/1; Cilt I 12.13 bunu anlatıyor | doğru |
| 4f0a4863 | cümle | Ters yön, yani **sizin türünüzden başka türe** dönüşüm, tür dönüştürme operatör fonksiyonuyla sağlanır. | [class.conv.fct]/1-2 | doğru |
| 57f1fec0 | kod | 8 satır, ilki: `class Kesir {` | İki derleyiciyle çalıştırıldı, d == 0.5 | uygun |
| d261eb9a | cümle | Yazımın üç özelliği vardır: geri dönüş türü **yazılmaz** (isimden anlaşılır), nesne parametresi dışında parametre almaz ve `static` olamaz. | [class.conv.fct]/2 (nesne parametresi dışında parametre yok, static olmayan üye fonksiyon, bildirim belirleyicilerinde tür yok) ve /3 | doğru |
| 9dea2f72 | cümle | Neredeyse her zaman `const` olmalıdır. | Tavsiye | uygun |
| 792132c0 | cümle | C++23'ten itibaren nesne parametresi açıkça da yazılabilir (Kısım 16.3). | [class.conv.fct]/2 "no non-object parameters", [dcl.fct]/6-7; test: operator int(this K4) | doğru |
| 1a320c4a | cümle | Hedef tür bir referans da olabilir: `operator int&()` tanımlayan bir sınıfın nesnesiyle ilk değer alan `int&` türünden bir referans, fonksiyonun döndürdüğü `int` nesnesine doğrudan bağlanır; geçici bir `int` oluşmaz. | [dcl.init.ref]/5.1.2 ve [over.match.ref]/1: referans, dönüşümün L-Value sonucuna doğrudan bağlanır. İki derleyicide adresin aynı nesneye ait olduğu doğrulandı. | doğru |
| 0c7b7e78 | cümle | Bu fonksiyonlar örtülü dönüşüm zinciri oluşturur ve beklenmedik yerlerde devreye girer: | [conv.general]/7, [over.ics.user]/1-2, [class.conv.fct]/5 | doğru |
| b5b0578b | kod | 2 satır, ilki: `if (k) { }             // double'a dönüşür, sonra bool'a` | [conv.general]/4, [over.match.oper]/3.3; test: decltype(k + 1) double | uygun |
| bd296f86 | cümle | **Tür dönüştürme operatör fonksiyonlarını `explicit` yapın.** Dönüştüren kurucu işlevler için verilen tavsiyenin (Cilt I 12.13) aynısı; sebep de aynı. | Tavsiye; Cilt I 12.13'teki tavsiyeyle aynı gerekçe | uygun |
| fc3f352b | kod | 3 satır, ilki: `explicit operator double() const;` | [class.conv.fct]/5; ikinci satır iki derleyicide de hata | uygun |
| 71d0a894 | cümle | `explicit operator bool()` özel bir durumdur: örneğin `if` ve `while` koşullarında, yerleşik `!`, `&&` ve `\|\|` operatörlerinin operandlarında **açık çağrı olmadan** devreye girer. | [stmt.pre]/4, [stmt.while], [expr.unary.op]/9, [expr.log.and]/1, [expr.log.or]/1 | doğru |
| 7d4bcf79 | cümle | Bu konumlardaki ifade, `bool t(e);` bildirimindeki gibi doğrudan ilk değer verilerek `bool`'a dönüştürülür; buna **`bool`'a bağlamsal dönüşüm** *(contextual conversion to bool)* denir. | [conv.general]/4: bool t(E); terim sözlükte (16.1) | doğru |
| 0ca8fadf | cümle | Bu dönüşümde `explicit` bir tür dönüştürme operatör fonksiyonu da kullanılabilir, ama yalnızca `bool`'a dönüştürüyorsa; `explicit operator double()` bu yoldan da devreye girmez. | [conv.general]/4, [class.conv.fct]/5, [over.match.conv]/1.1: doğrudan ilk değer vermede explicit işlev ancak T türüne nitelik dönüşümüyle varıyorsa aday. Test: explicit operator double ile if (a) ve bool t(a) iki derleyicide hata, explicit operator bool ile geçerli. | doğru |
| d3c8517a | cümle | Akıllı göstericiler ve akım sınıfları bu mekanizmayı kullanır; `if (p)` ve `while (std::cin >> x)` böyle çalışır. | [unique.ptr.single.observers]/8, [iostate.flags]/1: explicit operator bool; [stmt.pre]/4 | doğru |
| 8bb9e3bf | atıf | Cilt I, Kısım 12.13 | 12.13 dönüştüren kurucu işlev ve explicit tavsiyesi | uygun |
| a3a8b294 | atıf | Cilt II, Kısım 16.3 | 16.3 açık nesne parametresini anlatıyor | uygun |
| fea2179a | başlık | 16.1 Tür dönüştürme operatör fonksiyonları | Giderildi: terim Cilt I 2.4.5 içinde kalın ve (conversion function) ile tanıtılmış, sözlükte satırı var; cast operator ayrı satırda. | uygun |

## 16.2 Referans niteleyicili üye fonksiyonlar

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-02-referans-niteleyicili-uye-fonksiyonlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5c1ffdb9 | cümle | Cilt I Kısım 12.7'de `const` üye fonksiyonlar anlatılmıştı. | Cilt I 12.7 | uygun |
| 6c0fcd73 | cümle | `const`luk, `this`'in türünü (`const Myclass*`) ve dolayısıyla fonksiyonun `const` nesneler için seçilip seçilemeyeceğini belirler. | [expr.prim.this]/3, [class.mfct.non.static]/3, [over.match.funcs.general]/4 | doğru |
| 452ee0f3 | cümle | **Referans niteleyicisi** *(ref-qualifier)* ise üye fonksiyonun hangi **değer kategorisindeki** nesne ifadeleri için seçilebileceğini belirler: `const` olmayan `&` sürümü yalnızca L-Value, `&&` sürümü yalnızca R-Value nesneler için seçilir. | [over.match.funcs.general]/4-5, [dcl.init.ref]/5; terim sözlükte (16.2) | doğru |
| d7ae6ccd | cümle | `const&` sürümü R-Value nesnelere de bağlanabilir; `&&` sürümü de varsa `const` olmayan R-Value nesnede o tercih edilir. | [over.match.funcs.general]/4, [over.ics.rank]/3.2.3 | doğru |
| 6ef46f0f | kod | 9 satır, ilki: `class Myclass {` | İki derleyicide de yorumlardaki çıktı | uygun |
| 69a3054b | cümle | Adı, parametreleri ve `const` nitelemesi aynı olan iki sürümden birini referans niteleyicili, ötekini referans niteleyicisiz bildiremezsiniz: `void func();` ile `void func() &;` bir arada sentaks hatasıdır. | N4861 [over.load]/2.3; N4950 [basic.scope.scope]/3.1, /4.3.1, /5 ve örnekteki g() ile g() & satırı ("error: redeclaration"). | doğru |
| 1818b38f | cümle | `const` nitelemesi farklıysa, örneğin `void func() const;` ile `void func() &&;`, C++23'ten itibaren ikisi bir arada bildirilebilir. | N4861 [over.load]/2.3 const farkına bakmadan yasaklıyordu (örnekteki i() & ile i() const); N4950 [basic.scope.scope]/3.1 nesne parametresi türleri farklıysa izin veriyor. Test: clang++ c++20 hata, c++23 iki derleyicide derleniyor. | doğru |
| 0aa8c85a | cümle | Asıl kullanım yeri, içerideki kaynağı döndüren fonksiyonlardır. | Yaygın kullanım değerlendirmesi | uygun |
| f76cd1a4 | cümle | Nesne bir R-Value ise kaynağı kopyalamak yerine taşıyabilirsiniz: | [over.ics.rank]/3.2.3; [container.reqmts] taşıyarak kurma | doğru |
| 6cce5d9d | kod | 6 satır, ilki: `class Sarmal {` | Test: R-Value nesnede std::vector<int>, const R-Value nesnede const std::vector<int>& | uygun |
| f1766463 | cümle | Birinci sürüm kopyalamayı önler, ikincisi geçici nesnenin kaynağını devralır. | [dcl.init.ref]/5 (kopya yok), [container.reqmts] (taşıyarak kurma, sabit zaman) | doğru |
| 8aedadab | cümle | Bu, Kısım 2'deki taşıma semantiğinin üye fonksiyon düzeyindeki karşılığıdır. |  | uygun |
| 6a40db0e | cümle | Bir kullanım daha vardır: atama operatörünü R-Value nesnelerde kapatmak. | [over.match.funcs.general]/4 | uygun |
| 76d637f3 | kod | 1 satır, ilki: `Myclass& operator=(const Myclass&) & ;    // yalnızca L-Value nesnelere atama` | Test: R-Value nesneye atama geçersiz, L-Value nesneye geçerli | uygun |
| a2d8a713 | cümle | Bu olmadan `Myclass{} = m;` yazımı geçerlidir ve hiçbir anlamı yoktur. | [class.copy.assign]/2 örtülü atamada referans niteleyicisi yok, [over.match.funcs.general]/5: niteleyicisiz üye R-Value nesnede de seçilir; test | doğru |
| 89a9e2b6 | atıf | Cilt I, Kısım 12.7 | 12.7 const üye fonksiyonlar | uygun |
| 0c60da63 | atıf | Cilt II, Kısım 2 | Cilt II Kısım 2 taşıma semantiği | uygun |
| 68c9ff46 | başlık | 16.2 Referans niteleyicili üye fonksiyonlar |  | uygun |

## 16.3 Açık nesne parametresi

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-03-acik-nesne-parametresi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 289eb9ca | cümle | C++23, `this`'in gizli parametre olmaktan çıkıp **açıkça yazılabilmesini** sağladı. | [dcl.fct]/6-8. "Gizli this parametresi" sadeleştirmesinin N4950 [expr.call]/6'da "the this parameter" olarak karşılığı var; açıkça yazılan nesne parametresidir, sonraki cümleler bunu açıklıyor | doğru |
| 420dc93d | cümle | İngilizcede *deducing this* olarak anılır. | P0847R7'nin başlığı "Deducing this" | doğru |
| 29aa1789 | kod | 4 satır, ilki: `class Myclass {` | [dcl.fct]/6 örneğiyle aynı biçim | uygun |
| b7d28651 | cümle | Parametre listesinin ilk parametresi `this` ile bildirilirse o parametre, üye fonksiyonun çağrıldığı nesneyle sıradan bir parametre gibi ilk değer alır: türü referanssa nesnenin kendisine bağlanır, değer türündense nesneden ilk değer alan ayrı bir nesnedir: L-Value nesneden kopyalanır, R-Value nesneden taşınabilir (Kısım 2). | Hafif: PR-Value nesnede söylenen olmaz. Myclass{}.f() çağrısında değerle alınan nesne parametresini PR-Value doğrudan kurar; ayrı bir nesne yoktur, kopyalama da taşıma da yapılmaz ([dcl.init.general]/16.6.1; CWG2813, DR, Mart 2024: [expr.ref]/2 artık nesne ifadesini materialization'a zorlamıyor). Kitabın kendi 3.3'ü de sıradan parametre için bunu söylüyor. L-Value ve X-Value için cümle doğru. Test: kopyalaması silinmiş türle NoCopy{}.g() derlendi. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2813), işlenmeyecek. | kapatıldı |
| 19aed831 | cümle | Gövdede `this` göstericisi kullanılamaz; üyelere bu parametre üzerinden erişilir (`self` yalnızca örneklerde seçilen addır). | [expr.prim.this]/3, [class.mfct.non.static]/2 (CWG2771 sonrası [expr.prim.id.general]) | doğru |
| fa3bdf86 | cümle | Çözdüğü problemlerden biri, Kısım 16.2'deki sürüm tekrarıdır. | P0847R7, 3 ve 5.1 (Deduplicating Code) | doğru |
| 6cc2c037 | cümle | `const` olan ve olmayan, L-Value ve R-Value nesneler için ayrı sürümler yazmak yerine tek şablon yazılır: | P0847R7; [dcl.fct]/6 örneği; test | doğru |
| 64d816d5 | kod | 6 satır, ilki: `class Sarmal {` | Dört çağrı biçimi static_assert ile sınandı | uygun |
| a868cfc1 | cümle | `Self`, nesnenin kategorisini ve `const`luğunu taşır; bu, Kısım 1.2'deki *forwarding reference* mekanizmasının üye fonksiyonlara uygulanmış hâlidir. | [dcl.fct], [temp.deduct.call]/3: this Self&& sıradan forwarding reference olarak çıkarılır. Dört nesne türü static_assert ile sınandı; Kısım 1.2 bu mekanizmayı anlatıyor. | doğru |
| d1ddbf3b | cümle | Nesne ifadesinin **türünü** de taşır: `al`, statik türü `Sarmal`'dan türeyen bir sınıf olan bir ifadeyle çağrılırsa `Self` türemiş sınıfa göre çıkarılır (L-Value nesnede türemiş sınıfa referans olarak) ve `self.veri` türemiş sınıfta aranır; orada da `veri` adlı bir eleman varsa `Sarmal`'ınki yerine o bulunur: erişilebiliyorsa o döndürülür, erişilemiyorsa (ör. `private` ise) çağrı sentaks hatası olur. | [over.match.funcs.general], [temp.deduct.call]/3, [class.member.lookup], [class.access.base]. Test: türemişte veri yoksa Sarmal elemanı, varsa türemişinki dönüyor; private ise iki derleyicide hata. | doğru |
| 70e6ce02 | cümle | Bu şablon Kısım 16.2'deki iki sürümle aynı şeyi yapmaz: `const` olmayan L-Value nesnede `const std::vector<int>&` yerine `std::vector<int>&` döndürür, yani `veri` değiştirilebilir. | [temp.deduct.call]/3, [expr.ref]/6.2, [dcl.spec.auto]; test | doğru |
| 82de5c7b | cümle | `const` olmayan R-Value nesnede `veri`'yi değer olarak değil `std::vector<int>&&` olarak döndürür (`const` R-Value nesnede `const std::vector<int>&&`). | [forward]/1-3, [expr.ref]/6.2; test | doğru |
| e24d9a67 | cümle | Dönen referans nesnenin `veri` elemanını gösterir; nesne geçiciyse `veri` de onunla birlikte ömrünü yitirir; `auto&& r = Sarmal{}.al();` satırından sonra `r` ömrü bitmiş bir nesneyi gösterir ve onu kullanmak tanımsız davranıştır. | [class.temporary]/4 ve /6 (fonksiyondan dönen referans ömrü uzatmaz), [basic.life]/8; AddressSanitizer testi stack-use-after-scope verdi | doğru |
| d1da412c | cümle | İkinci kullanımı, özyinelemeli lambda ifadeleridir (bkz. Kısım 12.6). | P0847R7 5.3; [dcl.fct]/6.2 | doğru |
| 34614c62 | cümle | Üçüncüsü, CRTP deyimini `static_cast` yazmadan kurabilmektir (bkz. Kısım 6.13). | P0847R7 5.2 | doğru |
| afbf947b | not | Standart Notu — C++23 | P0847R7, C++23; N4861 [dcl.fct]'te açık nesne parametresi yok, N4950 [dcl.fct]/6'da var. Kutuda "Neden değişti" yok | doğru |
| b3a21fea | cümle | **C++23 öncesi:** Açık nesne parametresi yoktur; `const` ve referans nitelikli sürümler ayrı ayrı yazılır (Kısım 16.2). | N4861 [dcl.fct], [over.load]/2 | doğru |
| 3a60bdbb | cümle | **C++23 ile:** Nesne parametresi açıkça yazılabilir ve tek şablonla bütün sürümler karşılanabilir. | [dcl.fct]/6-7; test | doğru |
| 05890ea3 | atıf | Cilt II, Kısım 2 | Kısım 2 taşıma semantiği | uygun |
| 534860ef | atıf | Cilt II, Kısım 16.2 |  | uygun |
| 42ca8caa | atıf | Cilt II, Kısım 1.2 | 1.2 Forwarding Reference | uygun |
| 6e073645 | atıf | Cilt II, Kısım 12.6 | 12.6 this auto&& self ile özyineleme | uygun |
| 107ea4c4 | atıf | Cilt II, Kısım 6.13 | 6.13 CRTP ve static_cast'li biçimi | uygun |
| 08985133 | başlık | 16.3 Açık nesne parametresi | Terim sözlükte (12.6) | uygun |

## 16.4 Üç yollu karşılaştırma

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-04-uc-yollu-karsilastirma.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 47394003 | cümle | Cilt I Kısım 14.5'te, karşılaştırma operatörlerinin altısını yazmak yerine `==` ve `<` yazıp kalanını türetmenin yaygın olduğu söylenmişti. | Cilt I 14.5 bunu söylüyor | doğru |
| 18de5f9e | cümle | C++20 bu tekrarı tamamen ortadan kaldırdı. | [over.match.oper]/3.4, [class.compare.default]/4 | doğru |
| 07b45f28 | kod | 5 satır, ilki: `class Surum {` | [class.compare.default], [class.spaceship]. Test: C++20 ve C++23 ile iki derleyicide derlenip altı operatör doğru sonuç verdi. | uygun |
| 2b77a0ba | cümle | Bu tek satır, altı karşılaştırma operatörünü birden sağlar. | [class.compare.default]/4, [over.match.oper]/3.4; altı operatör test edildi | doğru |
| fb6e24e3 | cümle | Derleyici önce doğrudan taban sınıf alt nesnelerini, sonra `static` olmayan veri elemanlarını bildirim sırasına göre sırayla karşılaştırır. | [class.compare.default]/5, [class.spaceship]/3 | doğru |
| 8cbd3fb2 | cümle | `<=>` operatörü `bool` değil, bir **sıralama kategorisi** *(comparison category)* döndürür: | [expr.spaceship]/4, [cmp.categories.pre]/1; terim sözlükte (16.4) | doğru |
| d77692eb | tablo | Kategori: `std::strong_ordering`; Anlamı: Eşit olanlar birbirinin yerine geçebilir | [cmp.strongord]/1, [cmp.categories.pre]/4 | doğru |
| 8ec089b8 | tablo | Kategori: `std::weak_ordering`; Anlamı: Eşdeğer ama ayırt edilebilir (büyük/küçük harf duyarsız yazı gibi) | [cmp.weakord]/1; örnek P0515R0'da da var | doğru |
| 281aa222 | tablo | Kategori: `std::partial_ordering`; Anlamı: Bazı çiftler karşılaştırılamaz (`double` ve `NaN` gibi) | [cmp.partialord]/1, [expr.spaceship]/4.3; test: NaN ile unordered | doğru |
| 6101b9dc | cümle | Derleyici, `a < b` gibi ifadeleri `(a <=> b) < 0` biçimine yeniden yazar; argümanların yeri değiştirilerek `0 < (b <=> a)` biçimi de aday olur. | [over.match.oper]/3.4.1-3.4.2, /9 | doğru |
| f0fea4a2 | cümle | `operator<=>` burada bir **yeniden yazılmış aday** *(rewritten candidate)* olarak değerlendirilir. | [over.match.oper]/3.4 | doğru |
| 05e4b04d | cümle | Aynı biçimde `a == b` için `b == a`, `a <=> b` için de `0 <=> (b <=> a)` ters çevrilmiş aday olur. | [over.match.oper]/3.4.2, /3.4.4. Eski sorun aynı paragrafın sonuna eklenen "Bir istisnası vardır" cümlesiyle giderildi (o cümlenin kendi eksiği 3fd10547 maddesinde). | doğru |
| 00b24880 | cümle | Böylece `<=>` dört ilişkisel operatörü karşılar; `!=` ise `!(a == b)` ya da `!(b == a)` biçiminde `==` ile yeniden yazılır. | [over.match.oper]/3.4.1-3.4.4, /9-10. operator!= ayrıca bildirildiğinde uygulanan istisna (/4) 05e4b04d'ye yazıldı | doğru |
| 29676e99 | cümle | Bir istisnası vardır: `operator==` üyeyse üzerinde çağrılacağı nesnenin sınıfında (taban sınıfları dahil), değilse ait olduğu isim alanında `operator!=` adı da aranır. | [over.match.oper]/4 (N4950): F üyeyse ilk operandın sınıf kapsamında, değilse F’nin isim alanında operator!= aranır; sınıf kapsamında arama tabanları da kapsar ([class.member.lookup]). Üye, taban sınıf ve isim alanı durumları iki derleyicide doğrulandı. | doğru |
| 7aca7dd3 | cümle | Arama, üye `operator==`'de `a == b` ve `b == a` sıralarının her biri için ilk operandın sınıfında ayrı yapılır; üye olmayanda aranan isim alanı iki sıra için de aynıdır. | [over.match.oper]/3.4.3, /3.4.4 ve /4: x == y için ilk operand x, y == x için y; üye olmayanda S, F’nin isim alanıdır. Standardın c1 ve c2 örnekleri iki derleyicide beklenen sonucu verdi. | doğru |
| 4fdc36cd | cümle | Arama ona karşılık gelen bir `operator!=` bulursa o `operator==`'den o sıra için yeniden yazılmış aday üretilmez. | [over.match.oper]/3.4.3, /3.4.4 ve /4: karşılık gelen bildirim bulunursa F o ilk operand için rewrite target değildir. Parametresi farklı operator!= engellemedi, aynı olan engelledi. | doğru |
| 25d8ba98 | cümle | İki sırada da bulursa (üye olmayan `operator==`'de ya da iki operand aynı sınıftansa iki sıranın sonucu aynıdır) o `operator==`'den ne `a == b` için `b == a` ne de `!=` için `!(a == b)` ve `!(b == a)` adayları üretilir (Cilt I, Kısım 14.3). | [over.match.oper]/3.4.3, /3.4.4 ve /4; 5 == k ve 5 != k iki derleyicide hata, const olmayan üye == ile a == b operator!= varken belirsiz değil. Cilt I 14.3 notu aynı kuralı anlatıyor. | doğru |
| 5a87acac | cümle | Sınıf içinde `friend` olarak bildirilmiş, isim alanında ayrıca bildirilmemiş bir `operator!=` bu aramada bulunmaz. | [dcl.meaning.general]/2.1 ve [class.friend]: friend bildirimi isim bağlamaz, arama onu bulmaz; CWG 2804 bunu açık kayıt olarak doğruluyor. Testte yalnız friend iken 0 == A() geçti, isim alanında yeniden bildirilince hata verdi. | doğru |
| 87e85a11 | cümle | `==` operatörü ayrıdır ve `<=>`'den türetilmez; eşitlik denetimi çoğu zaman sıralamadan ucuzdur. | [over.match.oper]/3.4.3-3.4.4 (<=> eşitlik için aday değil); gerekçe P1185R2 | doğru |
| 1e71ec5f | cümle | **Ancak `<=>` operatörü `= default` ile bildirilmişse ve sınıf üye ya da friend olarak hiçbir `operator==` bildirmemişse, derleyici `==` operatörünü de örtülü olarak bildirir.** | [class.compare.default]/4 | doğru |
| ffcce41f | cümle | Üye üye karşılaştırma her türe uymaz: `1/2` ile `2/4` eşdeğer kesirlerdir, ama elemanları farklıdır. | Örnek doğru: 1*4 == 2*2, elemanlar farklı. | uygun |
| 933f0f43 | cümle | Böyle bir türde, örneğin elemanları `int pay, payda;` olan bir `Kesir` sınıfında, `<=>` elle yazılır; aşağıda üye fonksiyon olarak verilmiştir. | Aşağıdaki kod söylenen elemanlarla üye fonksiyon olarak derleniyor. | uygun |
| 0c99b951 | cümle | Eşdeğer kesirler elemanlarına bakılarak ayırt edilebildiği için dönüş türü `std::weak_ordering`'dir: | [cmp.weakord]/1: weak_ordering eşdeğerlerin birbirinin yerine geçmesini gerektirmez; bölümün tablosuyla tutarlı. | doğru |
| 291c5b21 | kod | 7 satır, ilki: `/*` | Test: 1/2 ile 2/4 eşdeğer, 1/2 < 2/3; C++20 ve C++23 ile iki derleyicide uyarısız. strong_ordering sonucu weak_ordering türüne örtülü dönüşür ([cmp.strongord]); yorumdaki koşullar doğru. | uygun |
| 5274369d | cümle | **Elle yazılan `<=>` yalnızca dört ilişkisel operatörü sağlar; `==` örtülü olarak bildirilmez, gerekiyorsa `<=>` ile aynı ölçütle ayrıca yazılır.** | [class.compare.default]/4 (yalnızca defaulted <=>), [over.match.oper]/3.4.3; test: elle yazılan <=> ile a == b hata | doğru |
| 16b9311a | not | Standart Notu — C++20 | C++20; P0515R0 ve kabul edilen P0515R3, P1185R2; N4659 [over.match.oper]'de yeniden yazılmış aday yok, N4861'de var | doğru |
| 50d4adfb | cümle | **C++20 öncesi:** Bir sınıfı tam karşılaştırılabilir yapmak için altı operatörü elle yazmak veya `boost::operators` gibi yardımcı kütüphanelere başvurmak gerekirdi. | N4659 [over.match.oper]: yeniden yazma yok; standart kütüphanenin std::rel_ops şablonları da (N4659 [operators]) bu yardımcı seçeneklerdendir | doğru |
| edf3245c | cümle | Operatörlerin birbiriyle tutarlı olması programcının sorumluluğundaydı. | N4659 [over.match.oper]: operatörler arasında dilin kurduğu bir bağ yok | doğru |
| e2c542fd | cümle | **C++20 ile:** Derleyici `<`, `>`, `<=` ve `>=` ifadelerini `<=>` ile, `!=` ifadesini `==` ile yeniden yazar; `<=>`'den türetilen dört işlem kendi aralarında, `!=` de `==` ile tutarlıdır; `==` ile `<=>`'nin tutarlılığı programcıya kalır. | [over.match.oper]/3.4, /9-10 | doğru |
| 0aa11dc3 | cümle | `<=>` `= default` ile bildirilirse ve sınıf hiçbir `operator==` bildirmemişse `==` operatörü de örtülü olarak bildirilir ve tek satır altısını birden sağlar. | [class.compare.default]/4 | doğru |
| 6e5ce5d6 | cümle | **Neden değişti:** Önergenin (P0515R0) amacı, tür yazarının tek bir fonksiyon yazarak bütün karşılaştırmaları elde etmesi; varsayılanların doğru, sonucun da elle yazılmış kadar verimli olmasıydı. | P0515R0, özet: "a type author just writes one function to opt into all comparisons", varsayılanların "sound" olması, "as efficient as a programmer could write by hand" | doğru |
| 7b45a584 | atıf | Cilt I, Kısım 14.5 | 14.5 karşılaştırma operatörleri | uygun |
| ef602868 | atıf | Cilt I, Kısım 14.3 | Cilt I 14.3 Standart Notu aynı sınıftaki operator!= istisnasını anlatıyor. | uygun |
| 6585c5a5 | başlık | 16.4 Üç yollu karşılaştırma; tablo: Kategori / Anlamı | Terimler sözlükte (14.5, 16.4) | uygun |

## 16.5 Kullanıcı tanımlı literal operatörleri

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-05-kullanici-tanimli-literal-operatorleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b3946c6a | cümle | Sayı, karakter ve yazı sabitlerine kendi son eklerinizi tanımlayabilirsiniz. | [lex.ext]: tamsayı, gerçek sayı, yazı ve karakter sabitleri ud-suffix alabilir. | doğru |
| 620d87f6 | cümle | Böyle bir son ekle yazılan sabite **kullanıcı tanımlı literal** *(user-defined literal)*, son eki tanımlayan fonksiyona **literal operatörü** *(literal operator)* denir. | [lex.ext], [over.literal]/2; terimler İngilizceleriyle tanıtılmış, sözlükte var. | doğru |
| 5543931a | kod | 2 satır, ilki: `constexpr long double operator""_km(long double d) { return d * 1000.0; }` | static_assert(2.5_km == 2500.0L) | uygun |
| bfd5885e | cümle | **Son ek alt çizgiyle başlamalıdır.** Alt çizgiyle başlamayan son ekler gelecekteki standartlaştırmaya ayrılmıştır; böyle bir son ek bildirmek derleyicinin bildirmek zorunda olmadığı hatadır. | [usrlit.suffix]/1, [over.literal]/1: "ill-formed, no diagnostic required" | doğru |
| 0107c158 | cümle | Standart kütüphanenin `1s`, `2h`, `"abc"s` gibi literallerdeki `s` ve `h` son ekleri bu ayrılmış alandan gelir. | [time.duration.literals]/1, [basic.string.literals], [usrlit.suffix]/1 | doğru |
| e3e0480f | cümle | Şablon olmayan bir literal operatöründe parametre listesi yalnızca aşağıdaki biçimlerden biri olabilir; başkası sentaks hatasıdır ve parametreye varsayılan argüman verilemez. | [over.literal]/3: liste kapalı, varsayılan argüman sentaks hatası; char türevleri hemen sonraki paragrafta sayılıyor. Test: int ve double parametre iki derleyicide hata. | doğru |
| 8c43adb6 | cümle | Geri dönüş türü serbesttir; aşağıda `R` ile gösterildi: | [over.literal]/3 yalnızca parametreleri sınırlar | doğru |
| 390cf1c8 | kod | 5 satır, ilki: `R operator""_x(unsigned long long);        // tamsayı sabitleri` | [lex.ext]/3-6; beş biçim de çağrılarak sınandı | uygun |
| d6feab3c | cümle | Karakter ve yazı sabitlerinde `char` yerine `wchar_t`, `char8_t` (C++20'den itibaren), `char16_t` ve `char32_t` de kullanılabilir. | [over.literal]/3; N4659'da char8_t yok, N4861'de var | doğru |
| e78606c5 | cümle | **Ham biçim** *(raw literal operator)* sabiti işlenmemiş metin olarak alır; sayı tabanı dönüşümünü kendiniz yapmak istediğinizde kullanılır. | [over.literal]/4, [lex.ext]/3-4. Test: 0x1'0_y operatöre olduğu gibi "0x1'0" metniyle geldi. | doğru |
| 660a9afc | cümle | Standart kütüphanede örneğin `std::chrono` süreleri, `std::string` ve `std::complex` için tanımlanmış son ekler vardır. | [time.duration.literals], [basic.string.literals], [complex.literals]. Test: 1s, "abc"s, 2.0i derlendi. | doğru |
| 665ceadc | cümle | Kendi kodunuzda birim taşıyan değerler için yararlıdır. | Öneri cümlesi; yanıltmıyor. | uygun |
| f96c2359 | cümle | Yukarıdaki `_km` yine sıradan bir `long double` döndürür, birim türde kalmaz; operatör birime özgü bir tür döndürürse ölçü birimi tür sistemine de taşınmış olur (Kısım 14.10). | Örnekte dönüş türü long double; Kısım 14.10 birime özgü türü ve _kg operatörünü gösteriyor. | doğru |
| 3e2e5954 | atıf | Cilt II, Kısım 14.10 | 14.10 "Strong type" birim türünü ve literal operatörünü anlatıyor. | uygun |
| 9847c1e7 | başlık | 16.5 Kullanıcı tanımlı literal operatörleri | Giderildi: üç terim metinde İngilizcesiyle tanıtılıyor, sözlükte satırları var; bitişik "sonek" yazımı iki ciltte de kalmamış. | uygun |

## 16.6 Bileşik türler

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-06-bilesik-turler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f7511f47 | cümle | Cilt I Kısım 3.10'da, sade yapıların küme parantezi içinde eleman eleman ilk değer alabildiği söylenmiş ve tam koşullar buraya bırakılmıştı. | Cilt I 3.10 böyle söylüyor ve buraya gönderiyor | uygun |
| d69d2f7f | cümle | Bir sınıfın bileşik tür sayılması için (C++20'den itibaren): | N4861 ve N4950 [dcl.init.aggr]/1 | doğru |
| fbfde920 | cümle | Kullanıcının **bildirdiği** ya da kalıtımla alınan **kurucu işlevi olmamalı**; `= default` ya da `= delete` ile bildirilen kurucu işlev de sayılır | [dcl.init.aggr]/1.1; test | doğru |
| 17d87ccf | cümle | Doğrudan `private` veya `protected` **static olmayan veri elemanı olmamalı** | [dcl.init.aggr]/1.2 | doğru |
| f50eeb0f | cümle | **Sanal fonksiyonu** ve **sanal taban sınıfı olmamalı** | [dcl.init.aggr]/1.4 | doğru |
| 051eb056 | cümle | Doğrudan `private` veya `protected` **taban sınıfı olmamalı** | [dcl.init.aggr]/1.3 | doğru |
| 27d21cb8 | kod | 4 satır, ilki: `struct A { int x; int y; };                 // bileşik` | std::is_aggregate_v ile dördü de sınandı | uygun |
| e991f79e | cümle | Koşullar standarttan standarda gevşedi. | [dcl.init.aggr]/1: N3337 (sınıf içi ilk değer ve taban yasak), N4140 (sınıf içi ilk değer serbest), N4659 (public taban serbest); C++20'deki sıkılaşma aşağıda söyleniyor | doğru |
| 7544c050 | cümle | C++11'de taban sınıfı olan hiçbir sınıf bileşik değildi; C++17 `public` taban sınıfa izin verdi ve ilk değer verme listesinde taban sınıf kısmı ilk sırada yazılır hâle geldi: | [dcl.init.aggr]/1: N3337 ve N4140 "no base classes", N4659 /1.4; sıra N4659 /2.2 | doğru |
| 5304946d | kod | 1 satır, ilki: `D d{{1, 2}, 3};       // A kısmı {1,2}, z ise 3` | static_assert ile sınandı | uygun |
| cc520a98 | cümle | C++20 bileşik türlere başlıca üç değişiklik getirdi (şablon argümanı çıkarımı için bkz. Kısım 14.4). | N4659 ile N4861 [dcl.init.aggr] ve [dcl.init] karşılaştırması; CTAD N4861 [over.match.class.deduct]/1 | doğru |
| c660f562 | cümle | İlki koşulu bu kez sıkılaştırdı: kullanıcının bildirdiği bir kurucu işlev, `= default` ya da `= delete` ile bildirilse bile, sınıfı bileşik tür olmaktan çıkarır hâle geldi (C++17'de yalnızca kullanıcının sağladığı, `explicit` ya da kalıtımla alınan kurucu işlev sınıfı bileşik tür olmaktan çıkarıyordu). | N4659 [dcl.init.aggr]/1.1 "no user-provided, explicit, or inherited"; N4861 ve N4950 /1.1 "no user-declared or inherited". Test: = default ve = delete C++17 ile bileşik, C++20 ile değil. | doğru |
| 56901b48 | cümle | Belirteçli ilk değer verme (Kısım 14.14) eklendi: | N4861 [dcl.init.aggr]/3.1, [dcl.init.list]/3.1; N4659 metninde yok. Atıf ve terim 14.14 ile uyuşuyor. | doğru |
| 87a4426b | kod | 2 satır, ilki: `struct Nokta { int x; int y; };` |  | uygun |
| 80af61c1 | cümle | Adlar bildirim sırasıyla yazılmak zorundadır; C dilindeki karşılığı bu kısıtı taşımaz. | [dcl.init.list]/3.1 (sıralı alt dizi); [diff.dcl]: sıra dışı yazım C dilinde geçerli, C++ dilinde değil. | doğru |
| ac54ae2e | cümle | Üçüncü olarak bileşik türlere parantezle de ilk değer verilebilir oldu: `Nokta m(3, 5);` geçerlidir. | N4861 [dcl.init]/17.6.2.2, N4950 [dcl.init.general]/16.6.2.2; test | doğru |
| 3661f6d1 | atıf | Cilt I, Kısım 3.10 | 3.10 bileşik türü tanıtıyor | uygun |
| ffb01e0d | atıf | Cilt II, Kısım 14.4 | 14.4 Overloader bölümünde C++20 bileşik tür çıkarımı anlatılıyor | uygun |
| b4cb290a | atıf | Cilt II, Kısım 14.14 | 14.14 belirteçli ilk değer vermeyi tanıtıp 16.6 başlığına gönderiyor. | uygun |
| 591e4b91 | başlık | 16.6 Bileşik türler | Giderildi: sözlükte satırı var (14.14, ayrıntısı 16.6), İngilizcesi ilk geçtiği 14.14 içinde veriliyor. | uygun |

## 16.7 Koşullu `explicit`

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-07-kosullu-explicit.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d58fbf98 | cümle | C++20'den itibaren `explicit` bir koşula bağlanabilir: **`explicit(koşul)`**. | N4861 ve N4950 [dcl.fct.spec]; N4659'da yok; P0892R2 | doğru |
| 75ce3a39 | cümle | Koşul, `noexcept(koşul)`'da olduğu gibi, daraltıcı dönüşüm (Cilt I, Kısım 3.7) olmadan `bool`'a dönüştürülebilen bir sabit ifadedir. | [dcl.fct.spec]/4, [except.spec]/2, [expr.const]/12; test: explicit(2) hata, explicit(1) geçerli | doğru |
| 6ff99298 | cümle | Sonuç `true` ise fonksiyon `explicit`'tir, `false` ise değildir. | [dcl.fct.spec]/4 | doğru |
| c114162c | cümle | Koşulsuz yazılan `explicit`, `explicit(true)` ile aynıdır. | [dcl.fct.spec]/4 | doğru |
| b407a410 | kod | 8 satır, ilki: `template<typename T>` | Hata satırı iki derleyicide de hata, ötekiler geçerli | uygun |
| fe1f6733 | cümle | Asıl kullanım yeri, başka bir türden nesneyi sarmalayan sınıf şablonlarıdır. | P0892R2'nin gerekçesi de bu | uygun |
| 4ec5b59c | cümle | Sarmalanan tür örtülü dönüşüme izin vermiyorsa sarmalayan sınıf da vermemelidir: | Tasarım tavsiyesi (P0892R2) | uygun |
| 3113921a | kod | 18 satır, ilki: `class Metre {` | Hata satırı iki derleyicide de hata, ötekiler geçerli | uygun |
| 81688903 | cümle | `std::is_convertible_v<U, T>`, `U` türünden bir değerin `T`'ye örtülü olarak dönüşüp dönüşmediğini söyler; `std::is_constructible_v<T, U>` ise `explicit` kurucu işlevleri de hesaba katar. | [meta.rel]/5, [meta.unary.prop]/9 | doğru |
| d0cbea0d | cümle | `requires` cümlesi (Kısım 7.2), `T`'nin `U`'dan hiç kurulamadığı durumda kurucu işlevi aday olmaktan çıkarır. | [temp.deduct.general]/5, [over.match.viable]/3; test | doğru |
| 79853e42 | cümle | `std::pair` ve `std::tuple` gibi kütüphane türlerinin kurucu işlevleri de böyle davranır: | [pairs.pair]/11-13, [tuple.cnstr]; test | doğru |
| 1518728c | kod | 2 satır, ilki: `std::pair<int, Metre> p1{1, 2.5};         // geçerli` | p2 iki derleyicide de hata | uygun |
| a8b0a279 | cümle | C++20'den önce aynı sonuç için biri `explicit` olan, öteki olmayan iki kurucu işlev yazılır, hangisinin aday olacağını SFINAE (Kısım 4.8) belirlerdi. | P0892R2 (C++17'deki iki kuruculu std::pair örneği) | doğru |
| 149efb56 | cümle | Koşul, `explicit`'in yazılabildiği öteki yerlerde, yani tür dönüştürme operatör fonksiyonlarında (Kısım 16.1) ve *deduction guide*'larda (Kısım 4.7) da kullanılabilir. | [dcl.fct.spec]/3, [temp.deduct.guide]/1; test | doğru |
| 0eb85ad8 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşüm | uygun |
| ec303975 | atıf | Cilt II, Kısım 7.2 | 7.2 requires cümlesi | uygun |
| 2e5cd851 | atıf | Cilt II, Kısım 4.8 | 4.8 SFINAE | uygun |
| 051b3eee | atıf | Cilt II, Kısım 16.1 |  | uygun |
| 084a4e1d | atıf | Cilt II, Kısım 4.7 | 4.7 CTAD ve deduction guide | uygun |
| e9ce3d30 | başlık | 16.7 Koşullu `explicit` |  | uygun |

## 16.8 Birden çok parametreli `operator[]`

`cilt-2-ileri/kisim-16-siniflarin-ve-operatorlerin-ileri-araclari/16-08-cok-parametreli-kose-parantez.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1ba71eac | cümle | C++23'ten itibaren `operator[]` istenen sayıda parametre alabilir. | N4950 [over.sub]/1; N4861'de tek parametre; P2128R6 | doğru |
| 8054b4f6 | cümle | Çok boyutlu bir yapının elemanına tek bir köşeli parantezle erişilir: |  | uygun |
| 392edd38 | kod | 18 satır, ilki: `class Matris {` | İki derleyicide de çalıştırıldı | uygun |
| f9a01268 | cümle | Parametre sayısı çağrı operatöründeki gibi serbesttir: sıfır da olabilir, parametreler varsayılan argüman alabilir, paket de yazılabilir. | [over.sub]/1 ve örneği; test (sıfır parametre, varsayılan argüman, paket) | doğru |
| f14d8b64 | cümle | Aynı sınıfta parametre sayısı farklı birden çok `operator[]` *overload* edilebilir. | [over.sub]/1, [basic.scope.scope]/4.3; test | doğru |
| 229f1101 | cümle | Değişmeyen kural, `operator[]`'nin üye fonksiyon olmak zorunda olmasıdır (Cilt I, Kısım 14.2). | N4861 [over.sub]/1 ve N4950 [over.sub]/1: ikisinde de üye fonksiyon. Test: üye olmayan operator[] iki derleyicide hata; Cilt I 14.2 ile tutarlı. | doğru |
| 2e5a5e76 | cümle | Yerleşik `[]` birden çok argüman alma olanağını kazanmaz, tek argüman almayı sürdürür; parantezsiz virgül C++23'ten itibaren yerleşik `[]` içinde sentaks hatasıdır (Cilt I, Kısım 14.5). | [expr.sub]/2, [over.sub]/2 örneği; test | doğru |
| 16322049 | cümle | İki boyutlu bir dizinin elemanına `[]` art arda yazılarak erişilir: | [expr.sub]/2, [dcl.array] | doğru |
| ca9d0a7c | kod | 3 satır, ilki: `int a[3][4]{};` | Hata satırı iki derleyicide de hata | uygun |
| aff9dd11 | not | Standart Notu — C++23 | P2128R6, C++23; N4861 ve N4950 [over.sub]/1 | doğru |
| 098c090b | cümle | **C++23 öncesi:** `operator[]` tam olarak bir parametre alır. | N4861 [over.sub]/1 | doğru |
| b3b435cd | cümle | Çok boyutlu erişim için çağrı operatörü *overload* edilir (`m(1, 2)`) ya da `operator[]` satırı temsil eden bir vekil nesne (Kısım 14.15) döndürür ve `m[1][2]` yazılır. | N4861 [over.sub]/1 tek parametre ister; iki yol da bu sınırla uyumlu. 14.15 vekil nesneyi anlatıyor. | doğru |
| fa3476dd | cümle | `m[1, 2]` içindeki virgül, virgül operatörüdür (Cilt I, Kısım 14.5). | N4861 [expr.sub]/2, [expr.comma], [depr.comma.subscript]/1 | doğru |
| a46b580a | cümle | **C++23 ile:** `operator[]` sıfır da dahil istenen sayıda parametreyle *overload* edilebilir, `m[1, 2]` iki argüman geçirir. | [over.sub]/1-2; test | doğru |
| 34a1a267 | cümle | **Neden değişti:** `[]` dizi erişiminin alışılmış yazımıdır; tek parametre sınırı yüzünden kütüphaneler birbirinden farklı yazımlara başvuruyordu (P2128R6). | P2128R6, Motivation: "C++ uses operator[] for array access"; kütüphanelerin değişik yazımlara başvurması | doğru |
| ec4a097f | atıf | Cilt I, Kısım 14.2 | Cilt I 14.2 "Dördü üye fonksiyon olmak zorundadır" listesinde [] var. | uygun |
| 72391237 | atıf | Cilt I, Kısım 14.5 | 14.5 köşeli parantezdeki virgülü ve C++23 değişikliğini anlatıyor | uygun |
| d93ed236 | atıf | Cilt II, Kısım 14.15 | 14.15 "Vekil nesne (proxy)"; operator[] örneği orada. | uygun |
| 1bed08d4 | başlık | 16.8 Birden çok parametreli `operator[]` |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 6fdee267: `Kesir` için `= default` matematikçe yanlış sıralar

```cpp
#include <compare>

struct Kesir {
    int pay, payda;
    auto operator<=>(const Kesir&) const = default;
};

static_assert(Kesir{1, 2} != Kesir{2, 4});      // eşit olmaları beklenir
static_assert(Kesir{2, 3} > Kesir{1, 1});       // küçük olması beklenir
```

### Test 2 — 0822bad7: farklı `const`'lukta niteleyicili ve niteleyicisiz biçim bir arada olabilir (C++23)

```cpp
struct S {
    void f() const;
    void f() &&;
};
```

### Test 3 — 05e4b04d: karşılık gelen `operator!=` varsa ters çevrilmiş aday yoktur (P2468R2)

```cpp
struct A { };
struct B { };
bool operator==(A, B);
bool operator!=(A, B);

struct C { };
struct D { };
bool operator==(C, D);

bool x = D{} == C{};
bool y = B{} == A{};      // sentaks hatası
```

### Test 4 — fac2883e: `Self`, türemiş sınıfın kendi elemanını bulur

```cpp
#include <string>
#include <type_traits>
#include <utility>

struct Taban {
    int veri = 0;
    template <typename Self>
    auto&& al(this Self&& self) { return std::forward<Self>(self).veri; }
};
struct Turemis : Taban { std::string veri; };

static_assert(std::is_same_v<decltype(std::declval<Turemis&>().al()), std::string&>);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 1ea0bacf | **Belirteçli ilk değer verme** *(designated initializers)* eklendi: |  doğru |
| a46b580a | **C++23 ile:** `operator[]` sıfır da dahil istenen sayıda parametreyle *overload* edilebilir, `m[1, 2]` iki argüman geçirir. |  doğru |
| 18de5f9e | C++20 bu tekrarı tamamen ortadan kaldırdı. |  doğru |
| 6cc2c037 | `const` olan ve olmayan, L-Value ve R-Value nesneler için ayrı sürümler yazmak yerine tek şablon yazılır: |  doğru |
| 0107c158 | Standart kütüphanenin `1s`, `2h`, `"abc"s` gibi literallerdeki `s` ve `h` son ekleri bu ayrılmış alandan gelir. |  doğru |
| 5588ba2a | Ham biçim sabiti işlenmemiş metin olarak alır; sayı tabanı dönüşümünü kendiniz yapmak istediğinizde kullanılır. |  doğru |
| 19aed831 | Gövdede `this` göstericisi kullanılamaz; üyelere bu parametre üzerinden erişilir (`self` yalnızca örneklerde seçilen addır). |  doğru |
| 281aa222 | Kategori: `std::partial_ordering`; Anlamı: Bazı çiftler karşılaştırılamaz (`double` ve `NaN` gibi) |  doğru |
| 4def4a32 | İlki koşulu bu kez sıkılaştırdı: kullanıcının bildirdiği bir kurucu işlev, `= default` ya da `= delete` ile bildirilse bile, sınıfı bileşik tür olmaktan çıkarır hâle geldi (C++17'de yalnızca **kullanıcının sağladığı** *(user-provided)*, `explicit` ya da kalıtımla alınan kurucu işlev sınıfı bileşik tür olmaktan çıkarıyordu). |  doğru |
| f1766463 | Birinci sürüm kopyalamayı önler, ikincisi geçici nesnenin kaynağını devralır. |  doğru |

Seçilenlerin dışında bir gözlem, bfd5885e (16.5, hafif): içinde çift alt çizgi (`__`) bulunan son
ekler gerçeklemeye ayrılmıştır ([usrlit.suffix]/2). Cümle doğru, ama bu ikinci sınırı söylemiyor.
İkinci gözün 16.2 (0822bad7), 16.4 (6fdee267) ve 16.5'in `sv` son eki (91a38561) için yazdıkları
ana tabloda zaten işaretli.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-16.md`'deki 40 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 1 ayrılık çıktı. 5 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, 91a38561 (satır 34; kuralda ayrılık yok, seçim): Hafif. Eski satır
  std::chrono, std::string ve std::complex sayımını bilerek "örnek olarak doğru" kabul etmiş.
  Yeni liste aynı sayımı tam liste gibi okuyup std::string_view'ın sv son ekini eksik sayıyor.
  Kural üzerinde ayrılık yok; cümlenin örnek mi tam liste mi okunduğu ayrı.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
