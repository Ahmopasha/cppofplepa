# Tam denetim — Cilt II Kısım 9

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-08-09)

`gecisler/cilt-2-ileri/kisim-08-09.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 670dd49c | cümle | Görünümler, değerleri ancak istendiklerinde üretir. | [range.adaptors.general]/1: uyumlandırıcı zincirleri görünüm dolaşıldıkça tembel değerlendirilir; Cilt II 8.5 ile uyumlu. | doğru |
| fdee9b44 | cümle | Aynı fikri bir fonksiyona uygulamak, fonksiyonun bir değer ürettikten sonra durup bir sonraki istekte kaldığı yerden devam etmesini gerektirir. | Geçiş cümlesi; [expr.await]/1 ve [expr.yield]/1 ile uyumlu. | uygun |
| db1b5e89 | cümle | C++20'nin *coroutine*'leri bunu dilin kendisine ekler. | [dcl.fct.def.coroutine] N4861'de var, N4659'da yok (P0912R5). | doğru |

## Kısım 9 — Coroutines

`cilt-2-ileri/kisim-09-coroutines/09-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f0669ce3 | atıf | Cilt II, Kısım 9 | Kısım 9 var ve konusu coroutine'ler. | uygun |
| 0c3f193d | başlık | Kısım 9 — Coroutines | Başlık sözlükle uyumlu (coroutine çevrilmez). | uygun |

## 9.1 Askıya alınabilen fonksiyon

`cilt-2-ileri/kisim-09-coroutines/09-01-askiya-alinabilen-fonksiyon.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5c847604 | cümle | Sıradan bir fonksiyon çağrıldığında baştan sona çalışır ve döner. | Karşılaştırma için genel betimleme; normatif iddia yok. | uygun |
| 18b348b9 | cümle | Otomatik ömürlü yerel değişkenlerinin ömrü fonksiyondan çıkılınca biter ve çalışma noktası korunmaz. | [basic.stc.auto]/1: saklama alanı, değişkenin oluşturulduğu blok bitince sona erer; fonksiyondan çıkışta hepsi bitmiştir. | doğru |
| 38c266b6 | cümle | Yaygın gerçeklemede bu değişkenler çağrı yığınındaki bir çerçevede tutulur; standart bunu belirtmez. | [basic.stc.auto]/1 yalnızca süreyi söyler; yığından ya da çerçeveden söz etmez. | doğru |
| 11d77ef3 | cümle | ***Coroutine***, çalışmasının ortasında **askıya alınabilen** ve daha sonra kaldığı yerden devam edebilen bir fonksiyondur. | [expr.await]/1, [dcl.fct.def.coroutine]/8. | doğru |
| 53075695 | cümle | Askıya alındığında yerel değişkenleri ve çalışma noktası korunur. | [expr.await]/5.1.3: denetim hiçbir kapsamdan çıkılmadan döner; [dcl.fct.def.coroutine]/8. | doğru |
| c497dbd3 | kod | 6 satır, ilki: `Generator sayilar()` | 9.3'teki Generator ile GCC 16 ve Clang'da derlendi, 1 2 3 verdi; yorumlar [expr.yield]/1 ile uyumlu. | uygun |
| 98a9d4d4 | cümle | Kullanım alanları iki gruptur. | Yazarın sınıflaması; normatif iddia yok. | uygun |
| 33b0c0f0 | cümle | **Üreteçler** *(generators)*: değerleri talep edildikçe üretmek, hepsini önceden hesaplayıp bir kaba doldurmak yerine. | [coroutine.generator.overview]/2: öğeler coroutine her sürdürüldüğünde üretilir. Terim İngilizcesiyle tanıtılmış, sözlükte var (generator, 9.1). | doğru |
| a8ac1b67 | cümle | ***Asynchronous* işlemler**: bir kaynağı beklerken iş parçacığını bloklamamak. | Betimleme; [expr.await]/5.1.3 ile uyumlu. | uygun |
| f07b8033 | cümle | C++20'de dile eklendi. | N4861 [dcl.fct.def.coroutine] var, N4659'da bölüm yok (P0912R5). | doğru |
| bef3a98e | cümle | `<coroutine>` başlığının dahil edilmesi gerekir. | [dcl.fct.def.coroutine]/3 std::coroutine_traits'i kullanır, bildirimi <coroutine>'dedir ([coroutine.syn]); başlıksız denemeyi iki derleyici de reddetti. | doğru |
| 59d2aa55 | başlık | 9.1 Askıya alınabilen fonksiyon | Giderildi: 9.1 metninde 'Üreteçler (generators)' diye tanıtılıyor, terim_sozlugu.md'de 'generator (coroutine)' satırı var. | uygun |

## 9.2 Üç anahtar sözcük

`cilt-2-ileri/kisim-09-coroutines/09-02-uc-anahtar-sozcuk.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 05879f98 | cümle | Bir fonksiyonu *coroutine* yapan şey, bildiriminde değil **gövdesindedir**. | [dcl.fct.def.coroutine]/1. | doğru |
| f46b2506 | cümle | Gövdede şu üç anahtar sözcükten biri geçiyorsa, derleyici o fonksiyonu *coroutine* olarak ele alır. | [dcl.fct.def.coroutine]/1; iç içe lambdanın gövdesi ayrı bir fonksiyonun gövdesidir. | doğru |
| bdf83ba0 | tablo | Anahtar sözcük: `co_await`; Ne yapar: Bir sonucu bekler; sonuç hazır değilse akışı askıya alır | [expr.await]/1, /5: await_ready doğruysa askıya alınmaz. | doğru |
| a168d793 | tablo | Anahtar sözcük: `co_yield`; Ne yapar: Bir değer üretir; genellikle akışı da askıya alır | [expr.yield]/1; askıya alma yield_value'nun döndürdüğü nesneye bağlı, "genellikle" doğru. | doğru |
| 1c2a3f4d | tablo | Anahtar sözcük: `co_return`; Ne yapar: Gövdeyi bitirir; ardından `final_suspend` (Kısım 9.3) çalışır | [stmt.return.coroutine]/2: { S; goto final-suspend; }; [dcl.fct.def.coroutine]/5. | doğru |
| 82719ee5 | cümle | `co_yield ifade`, `co_await p.yield_value(ifade)` ifadesine eşdeğerdir; `p`, *coroutine*'in `promise_type` nesnesidir (Kısım 9.3). | [expr.yield]/1; await_transform'un atlandığı 9.5'te söyleniyor ([expr.await]/3.2). | doğru |
| 8d360267 | cümle | Değerin nerede saklanacağına `yield_value`, akışın askıya alınıp alınmayacağına onun döndürdüğü nesne karar verir (Kısım 9.5). | [expr.yield]/1, [expr.await]/3, /5. | doğru |
| 4e8d0ebb | cümle | Bunun bir sonucu, *coroutine* olup olmamanın **arayüzden görünmemesidir.** | [dcl.fct.def.coroutine]/1: ölçüt function-body. | doğru |
| e970784e | cümle | Fonksiyonun bildirimine bakarak anlayamazsınız; tanımını görmeniz gerekir. | [dcl.fct.def.coroutine]/1; aynı türü döndüren sıradan bir fonksiyon da yazılabilir. | doğru |
| 716f3a93 | cümle | Notlarda bu durum *opaque* olarak nitelendirilmiş. | Kaynak betimlemesi; terim_sozlugu.md, "Betimlemeler" ile uyumlu. | uygun |
| b7900a75 | cümle | Ayrıca bazı fonksiyonlar *coroutine* olamaz: `main`, kurucu ve sonlandırıcı işlevler, dönüş türü `auto` ya da `decltype(auto)` (Kısım 1.2.8) ile çıkarılan fonksiyonlar ve C tarzı değişken sayıda argüman alan (`...`) fonksiyonlar. | [basic.start.main]/3, [class.ctor.general]/7, [class.dtor]/20, [dcl.spec.auto.general]/15, [dcl.fct.def.coroutine]/1; N4950'de coroutine yasağı taramasında başka fonksiyon türü çıkmadı (constexpr sonraki cümlede). İki derleyicide sınandı. | doğru |
| e5c0932e | cümle | Şablonlu olmayan (bkz. Kısım 7.2) bir `constexpr` ya da `consteval` fonksiyon da *coroutine* olamaz. | [dcl.constexpr]/3 (CWG 2602 ile): şablonlu olmayan constexpr fonksiyon constexpr-suitable olmalı, coroutine değildir; consteval de constexpr fonksiyondur. | doğru |
| d3bbbbb6 | cümle | *Coroutine*'in gövdesinde `return` deyimi bulunamaz; dönüş `co_return` ile yapılır. | [stmt.return.coroutine]/1; if constexpr ile atılan return de yasak (test). | doğru |
| 69a5b06f | atıf | Cilt II, Kısım 9.3 | 9.3 promise_type'ı ve final_suspend'i anlatıyor. | uygun |
| 4cf6a6b8 | atıf | Cilt II, Kısım 9.5 | 9.5 beklenebilir nesnenin üç fonksiyonunu anlatıyor. | uygun |
| ffe85740 | atıf | Cilt II, Kısım 1.2.8 | 1.2.8 decltype(auto) dönüş türünü anlatıyor. | uygun |
| 69f70484 | atıf | Cilt II, Kısım 7.2 | 7.2 "şablonlu" terimini tanımlıyor. | uygun |
| 6dc57abd | başlık | 9.2 Üç anahtar sözcük; tablo: Anahtar sözcük / Ne yapar | Başlık ve tablo başlıkları sorunsuz. | uygun |

## 9.3 Geri dönüş türü sözleşmesi

`cilt-2-ileri/kisim-09-coroutines/09-03-geri-donus-turu-sozlesmesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1fddbd2e | cümle | *Coroutine*'in geri dönüş türü, derleyicinin makineyi kurabilmesi için **belirli bir sözleşmeye** bağlanmış olmalıdır; `int` gibi sıradan bir tür kendiliğinden bu sözleşmeyi sağlamaz. | [dcl.fct.def.coroutine]/3 ve [coroutine.traits.primary]/1: promise_type coroutine_traits ile bulunur, int için birincil şablonda üye yoktur. int döndüren coroutine iki derleyicide de reddedildi. | doğru |
| 540cb09e | cümle | *Coroutine*'in davranışını `promise_type` adlı bir tür belirler. | [dcl.fct.def.coroutine]/3, /5. | doğru |
| 517f02e0 | cümle | Bu tür `std::coroutine_traits<R, P...>::promise_type` ile bulunur (`R` dönüş türü, `P...` parametre türleridir; statik olmayan üye fonksiyonlarda `P...` listesinin başına, fonksiyonun `const`, `volatile` ve referans niteleyicisine göre `Myclass&`, `const Myclass&` ya da `Myclass&&` gibi bir tür gelir; ilk parametresi `this` ile bildirilmiş fonksiyonlarda ise o parametrenin türü gelir ve listede ikinci kez yer almaz (bkz. Kısım 16.3)). | [dcl.fct.def.coroutine]/3, [dcl.fct]/8-9, [over.match.funcs.general]/4; const, volatile, && ve açık nesne parametreli üyelerle sınandı (&& durumunda Clang standartla uyuşuyor). | doğru |
| 969f8a91 | cümle | `std::coroutine_traits`'in asıl şablonu `R::promise_type`'ı kullandığından en yaygın yol, dönüş türünün içinde `promise_type` tanımlamaktır; `promise_type`'ın dönüş türünün içinde tanımlanması zorunlu değildir; `std::coroutine_traits` özelleştirilerek `promise_type` dışarıdan da verilebilir. | [coroutine.traits.primary]/1 asıl şablonun R::promise_type'ı kullandığını, /2 program tanımlı özelleştirmenin kendi promise_type'ını vereceğini söylüyor. int döndüren, promise_type'ı özelleştirmeyle verilen coroutine iki derleyicide de çalıştı. | doğru |
| 8b856abf | cümle | Özelleştirme, standart kütüphanenin ya da gerçeklemenin değil programın tanımladığı en az bir türe bağlı olmalıdır (böyle türlere program tanımlı tür denir; bkz. Kısım 14.7). | [namespace.std]/2, [defns.prog.def.type]. | doğru |
| 014b5f90 | kod | 12 satır, ilki: `struct Generator {` | get_return_object tanımlanınca iki derleyicide derlendi ve çalıştı; final_suspend noexcept ([dcl.fct.def.coroutine]/15). | uygun |
| 94d7a6b6 | cümle | Her üyenin bir görevi vardır: | Tabloyu tanıtan cümle. | uygun |
| 4013f502 | tablo | Üye: `get_return_object`; Ne zaman çağrılır: *Coroutine* çağrıldığında, çağırana dönecek nesneyi oluşturmak için; `initial_suspend`'den önce ve en çok bir kez | [dcl.fct.def.coroutine]/7; çağrı sırası testte de görüldü. | doğru |
| 228a58be | tablo | Üye: `initial_suspend`; Ne zaman çağrılır: Gövde çalışmaya başlamadan önce | [dcl.fct.def.coroutine]/5. | doğru |
| ba31afa2 | tablo | Üye: `final_suspend`; Ne zaman çağrılır: Gövde bittikten sonra | [dcl.fct.def.coroutine]/5, [stmt.return.coroutine]/2. | doğru |
| eda3bae8 | tablo | Üye: `unhandled_exception`; Ne zaman çağrılır: Gövdede yakalanmamış hata oluştuğunda | [dcl.fct.def.coroutine]/5: catch bloğunda, initial await-resume çağrıldıktan sonra. | doğru |
| 016809d2 | tablo | Üye: `yield_value`; Ne zaman çağrılır: `co_yield` kullanıldığında | [expr.yield]/1. | doğru |
| e3e0816d | tablo | Üye: `return_value` / `return_void`; Ne zaman çağrılır: `co_return` kullanıldığında; `return_void` varsa gövdenin sonuna ulaşmak da `co_return;` sayılır | [stmt.return.coroutine]/2-3, CWG 2556 (DR): ölçüt return_void adının bulunması. | doğru |
| 41b633cf | cümle | `return_value` ile `return_void`'in ikisi birden `promise_type` kapsamında bulunursa sentaks hatasıdır. | [dcl.fct.def.coroutine]/6; iki derleyici de reddetti. | doğru |
| 98ba0f24 | cümle | `return_void` yoksa akışın gövdenin sonuna ulaşması tanımsız davranıştır. | [stmt.return.coroutine]/3, CWG 2556. | doğru |
| 6a8e47d3 | cümle | `initial_suspend`'in `std::suspend_always` döndürmesi, *coroutine*'in **tembel** çalışacağı anlamına gelir; ilk `resume` çağrısına kadar gövde işlemez. | [dcl.fct.def.coroutine]/5 (gövde, initial_suspend beklemesinden sonra) ve [coroutine.trivial.awaitables]. Test: gövdedeki çıktı ilk resume'dan sonra geldi. | doğru |
| bc47e511 | cümle | `std::suspend_never` döndürürse hemen başlar. | [dcl.fct.def.coroutine]/5, [coroutine.trivial.awaitables]: suspend_never::await_ready true döner. | doğru |
| 1c29dbbb | cümle | Bu sözleşme, C++'ın "kütüphane yazarına mekanizma ver, politikayı ona bırak" yaklaşımının belki en uç örneğidir. | Yazarın yorumu; "belki" ile sunulmuş. | uygun |
| 8e578021 | cümle | Dil *coroutine* makinesini sağlar; o makinenin nasıl davranacağını `promise_type` belirler. | [dcl.fct.def.coroutine]/5, [expr.await]/3. | doğru |
| f42c2f9d | atıf | Cilt II, Kısım 16.3 | 16.3 açık nesne parametresini anlatıyor. | uygun |
| 2f06a88e | atıf | Cilt II, Kısım 14.7 | 14.7 program tanımlı türü ve özelleştirme koşulunu anlatıyor. | uygun |
| ff207101 | başlık | 9.3 Geri dönüş türü sözleşmesi; tablo: Üye / Ne zaman çağrılır | Terimler sorunsuz; "tembel" 8.5'te tanıtılmış. | uygun |

## 9.4 *Coroutine frame*

`cilt-2-ileri/kisim-09-coroutines/09-04-coroutine-frame.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0b1080ae | cümle | *Coroutine*'in otomatik ömürlü yerel değişkenleri ve çalışma noktası, sıradan bir fonksiyonunkilerden farklı olarak, askıya alındığında da korunmalıdır. | [expr.await]/5.1: askıya alınırken denetim hiçbir kapsamdan çıkmadan döner, yani otomatik ömürlü değişkenlerin ömrü sürer. | doğru |
| 5bd7505b | cümle | Bunun için *coroutine* çağrıldığında bir ***coroutine state*** oluşturulur; yaygın gerçeklemede değişkenler de çalışma noktası da onun içinde durur, standart bunu belirtmez. | [dcl.fct.def.coroutine]/9 ve /11: coroutine state tanımlı, içinde neyin durduğu belirtilmemiş; metin bunu 'yaygın gerçeklemede' diye ayırıyor. | doğru |
| 5015195a | cümle | Yaygın adı ***coroutine frame***'dir; çağrı yığınındaki çerçeveyle (Kısım 9.1) aynı şey değildir. | Adı standart da notlarında kullanır ([coro.generator.members]/4 "coroutine frame"); çağrı çerçevesinden ayrımı [expr.await]/5.1.3. | doğru |
| 407dc033 | cümle | Standart, gerçeklemenin *coroutine state* için ek bellek ayırması gerekebileceğini söyler. | [dcl.fct.def.coroutine]/9: "may need to allocate additional storage". | doğru |
| bcf657ba | cümle | Gerekirse bellek bir ayırma fonksiyonuyla alınır: önce `promise_type`'ın kapsamında `operator new` aranır, bulunmazsa global `operator new` kullanılır (bkz. Kısım 17.1). | [dcl.fct.def.coroutine]/9.1-9.2 (CWG 2585 işlenmiş). | doğru |
| 84f11c93 | cümle | Böylece `promise_type` içinde kendi `operator new`'ünüzü tanımlayarak ayırmayı değiştirebilirsiniz; belleği geri veren `operator delete` de önce `promise_type`'ın kapsamında aranır, bulunmazsa global olanı kullanılır. | [dcl.fct.def.coroutine]/9, /12. | doğru |
| a3c57d92 | cümle | Belleğin ne zaman gerekmediğini standart belirtmez; gerçekleme ayırmayı kimi durumlarda yapmayabilir, ama buna güvenilemez. | [dcl.fct.def.coroutine]/9: "may need"; koşul verilmiyor. | doğru |
| 78ce2684 | cümle | `std::coroutine_handle`, *coroutine frame*'e erişim sağlayan **tutamaçtır** *(handle)*. | [coroutine.handle.general]/1: coroutine_handle nesnesi askıdaki ya da çalışan bir coroutine'i gösteren tutamaçtır. Terim İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| 429ea4f2 | cümle | `resume()` *coroutine*'i devam ettirir, `destroy()` *coroutine frame*'i yok eder. | [coroutine.handle.resumption]/3 ve /5; destroy'un durumu yok etmesi [dcl.fct.def.coroutine]/11. | doğru |
| eaf7db3c | cümle | `done()` ise askıdaki bir *coroutine*'in gövdesini bitirip aşağıda anlatılan son askıya alma noktasında durup durmadığını söyler; durumu yok edilmiş ya da o anda çalışan bir *coroutine* için çağırmak tanımsız davranıştır. | [coroutine.handle.observers]/2-3: önkoşul askıdaki bir coroutine, sonuç son askıya alma noktasında olup olmadığıdır; önkoşulun çiğnenmesi tanımsız davranıştır. | doğru |
| bd0c940c | cümle | **Tutamaç bir akıllı gösterici değildir.** *Coroutine state* iki yoldan yok edilir: `final_suspend` askıya almıyorsa akış *coroutine*'in sonuna ulaşınca kendiliğinden, ya da tutamacın `destroy()` fonksiyonu çağrıldığında. | [dcl.fct.def.coroutine]/11: durum, akış coroutine'in sonundan çıkınca ya da destroy çağrılınca yok edilir. Standart başka yol saymıyor (CWG 2935 hâlâ açık). | doğru |
| 292367c4 | cümle | `destroy()` yalnızca askıdaki bir *coroutine* için çağrılabilir; durumu zaten yok edilmiş ya da o anda çalışan bir *coroutine* için çağırmak tanımsız davranıştır. | [dcl.fct.def.coroutine]/11, [coroutine.handle.resumption]/4. | doğru |
| 790e3865 | cümle | *Coroutine* sonuna ulaşmadan bırakılırsa ya da `final_suspend` askıya aldığı (ör. `std::suspend_always` döndürdüğü) için **son askıya alma noktasında** *(final suspend point)* durursa durumu yok etmek sizin sorumluluğunuzdadır; bu genellikle *coroutine*'in dönüş türünün sonlandırıcı işlevinde yapılır. | [dcl.fct.def.coroutine]/5.9 ve /11: askıdaki coroutine'in durumu ancak destroy ile yok olur. Standardın /10'daki örneği de bunu sonlandırıcı işlevde yapıyor. | doğru |
| 66a17f89 | cümle | Kopyalama da kapatılır, yoksa iki kopya aynı durumu iki kez yok etmeye çalışır; kopyalamayı kapatmak bile bir kurucu işlev bildirmek sayıldığından `get_return_object`'in nesneyi kuracağı, tutamaç alan bir kurucu işlev de gerekir: | [dcl.init.aggr]/1.1: kullanıcının bildirdiği (silinmiş de olsa) kurucu işlev sınıfı aggregate olmaktan çıkarır. Test: kopyalama silinince {tutamac} ile kurma iki derleyicide de reddedildi. | doğru |
| 0b3a9756 | kod | 4 satır, ilki: `explicit Generator(std::coroutine_handle<promise_type> h) : tutamac{h} { }` | Üyeler 9.3'teki Generator'a eklenip get_return_object tanımlandığında iki derleyicide C++23 ile uyarısız derlendi. 1 2 3 üretip done() true verdi, adres denetimi temiz. | uygun |
| 88fff9e7 | atıf | Cilt II, Kısım 9.1 | 9.1 çağrı yığınındaki çerçeveyi anlatıyor. | uygun |
| 2a3b580f | atıf | Cilt II, Kısım 17.1 | 17.1 global operator new'ü anlatıyor. | uygun |
| 01cc7a52 | başlık | 9.4 *Coroutine frame* | Giderildi: 9.4'te 'tutamaçtır (handle)' diye tanıtılıyor, sözlükte 'handle (coroutine)' satırı var. Kitapta 'tutamak' kalmamış, Cilt I 23.13 ile aynı terim. | uygun |

## 9.5 `co_await` ve beklenebilir nesneler

`cilt-2-ileri/kisim-09-coroutines/09-05-co-await-ve-beklenebilir-nesneler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3419b614 | cümle | `co_await` operatörünün operandı bir **beklenebilir** *(awaitable)* ifadedir. | [expr.await]/1, /3; terim [coro.generator.promise]/3'te "awaitable object" olarak geçiyor. | doğru |
| 93b8e345 | cümle | Açıkça yazılmış bir `co_await`'te operand önce, `promise_type` kapsamında `await_transform` bulunursa ona verilir (`co_yield`'in ve `initial_suspend`/`final_suspend`'in örtük `co_await`'lerinde bu adım atlanır); ortaya çıkan nesne için uygulanabilir bir `operator co_await` varsa onun sonucu, yoksa nesnenin kendisi kullanılır. | [expr.await]/3.2-3.3. | doğru |
| 3149cbe9 | cümle | Elde edilen nesne üç üye fonksiyon sunmalıdır: | [expr.await]/3.6-3.8. | doğru |
| 97ad8f59 | kod | 5 satır, ilki: `struct Bekleyici {` | İki derleyicide derlendi; yorumlar [expr.await]/5 ile uyumlu. | uygun |
| c9e3325e | cümle | Sıra şudur. | Tanıtma cümlesi. | uygun |
| fe52195c | cümle | Önce `await_ready` çağrılır; doğru dönerse askıya alma hiç olmaz. | [expr.await]/5, /5.2. | doğru |
| a26623d7 | cümle | Yanlış dönerse *coroutine* askıya alınmış sayılır ve ardından `await_suspend` çağrılır; tutamaç bu fonksiyona verilir, *coroutine* askıda kaldığı sürece daha sonra bu tutamaçla devam ettirilebilir; son askıya alma noktasındaki bir *coroutine*'i devam ettirmek tanımsız davranıştır. | [expr.await]/5.1: await_ready yanlışsa coroutine askıda sayılır, sonra await_suspend değerlendirilir. Son askıya alma noktasındakini sürdürme yasağı [coroutine.handle.resumption]/2. | doğru |
| db97e509 | cümle | `await_suspend` `void`, `bool` ya da bir `std::coroutine_handle` döndürebilir: `void` döndürürse ya da `bool` olarak `true` verirse denetim *coroutine*'i çağırana ya da devam ettirene döner; `bool` döndürür ve `false` verirse *coroutine* hemen devam eder; tutamaç döndürürse o tutamacın gösterdiği *coroutine* devam ettirilir. | [expr.await]/3.7 ve /5.1.1-5.1.3 üç dönüş türünü ve sonuçlarını aynen verir. bool true ve false iki derleyicide çalıştırıldı. | doğru |
| e32668ff | cümle | *Coroutine* devam ettiğinde (ya da hiç askıya alınmadıysa hemen) `await_resume` çağrılır ve döndürdüğü değer `co_await` ifadesinin değeri olur. | [expr.await]/4, /5.2. | doğru |
| 4a5a68b5 | cümle | C++20 iki hazır beklenebilir sunar: `std::suspend_always` her zaman askıya alır, `std::suspend_never` hiç almaz. | N4861 ve N4950 [coroutine.trivial.awaitables]. | doğru |
| ea88c9f4 | cümle | `operator co_await` *overload* edilerek, bir türün `co_await` operandı olması da sağlanabilir. | [expr.await]/3.3 ve /6'daki örnek. | doğru |
| 8ec08886 | başlık | 9.5 `co_await` ve beklenebilir nesneler | "Beklenebilir (awaitable)" ilk geçtiği yerde tanıtılmış, sözlükte var. | uygun |

## 9.6 İş parçacıklarıyla ilişki

`cilt-2-ileri/kisim-09-coroutines/09-06-is-parcaciklariyla-iliski.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a165d56c | cümle | *Coroutine* ile iş parçacığı farklı şeylerdir. | [intro.multithread.general]/1 ile [dcl.fct.def.coroutine]/8 ayrı kavramlar. | doğru |
| 1a5d742a | cümle | *Coroutine* tek başına *concurrency* sağlamaz; yalnızca akışı bölmenin bir yoludur. | [dcl.fct.def.coroutine]/8: sürdürme, çağıran değerlendirmenin içinde olur; yeni iş parçacığı oluşmaz. | doğru |
| a185c633 | cümle | Ama ikisi birlikte kullanılabilir ve asıl güçlü yanı buradadır: **bir iş parçacığında askıya alınan *coroutine*, başka bir iş parçacığında devam ettirilebilir.** | [coroutine.handle.resumption]/1; koşulu 869dcbea'da veriliyor. | doğru |
| 6a174461 | cümle | `await_suspend` fonksiyonuna verilen tutamaç başka bir iş parçacığına aktarılabilir. | [expr.await]/3.5 ve 3.7, [coroutine.handle.resumption]/1 (başka iş parçacığında sürdürme; koşulu sonraki cümlede). Test: tutamaç std::thread'e verildi, gövde orada sürdü. | doğru |
| 869dcbea | cümle | Standart bunu, askıya alan ve devam ettiren iş parçacıklarının her biri `std::thread` ya da `std::jthread` (Kısım 15.2) ile oluşturulmuşsa ya da `main`'i çalıştıran iş parçacığıysa güvenceye alır; öteki durumlarda davranış gerçeklemeye bağlıdır. | [coroutine.handle.resumption]/1; N4861'de de aynı. | doğru |
| b45b50fa | cümle | Aynı *coroutine*'i iki iş parçacığının aynı anda devam ettirmesi *data race* doğurabilir. | [coroutine.handle.resumption]/1, Not 2. | doğru |
| e031e83f | cümle | *Asynchronous* giriş–çıkış kütüphaneleri bu mekanizmayı kullanır: *coroutine* bir kaynağı beklerken askıya alınır, iş parçacığı serbest kalıp başka iş yapar, kaynak hazır olduğunda *coroutine* uygun bir iş parçacığında devam eder. | Kütüphane kullanımının genel betimlemesi; normatif iddia yok. | uygun |
| c6662cd4 | cümle | Bloklayan bekleme ile karşılaştırması şudur: `std::future::get` (bkz. Kısım 15.5) iş parçacığını bloklar; `co_await` bloklamaz, yalnızca *coroutine*'i askıya alır. | [futures.unique.future]/16.1: paylaşılan durum hazır olana kadar bekler; [expr.await]/5.1.3. | doğru |
| 9ac22a71 | atıf | Cilt II, Kısım 15.2 | 15.2 std::jthread'i anlatıyor, std::thread'e değiniyor. | uygun |
| a9e05a22 | atıf | Cilt II, Kısım 15.5 | 15.5 get()'in blokladığını anlatıyor. | uygun |
| d51b958b | başlık | 9.6 İş parçacıklarıyla ilişki | Terimler (concurrency, data race) sözlükle uyumlu. | uygun |

## 9.7 C++20'de eksik olan

`cilt-2-ileri/kisim-09-coroutines/09-07-cpp20-de-eksik-olan.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 762bac18 | cümle | C++20 *coroutine* **mekanizmasını** dile ekledi ama kullanıma hazır **tür** eklemedi. | N4861 [coroutine.syn]: yalnızca traits, tutamak ve suspend_* türleri var; dönüş türü olarak kullanılacak tür yok. | doğru |
| 07149c07 | cümle | Yani `promise_type` sözleşmesini sağlayan sınıfları kendiniz yazmanız gerekir. | N4861 [coroutine.syn], [dcl.fct.def.coroutine]/3. | doğru |
| 999e2a42 | cümle | Bu yüzden C++20'de *coroutine* yazmak, en basit durumda bile Kısım 9.3'teki gibi bir altyapı kodu gerektirir. | N4861 [coroutine.syn]; 9.3'teki kod. | doğru |
| 758ed005 | cümle | C++23 bir üreteç türü ekledi: | N4950 [coro.generator]; N4861'de yok (P2502R2). | doğru |
| c69c4cc7 | kod | 8 satır, ilki: `#include <generator>` | GCC 16 ile derlendi, 12 yazdı. Parça kod, yalnızca konunun başlığını gösteriyor (<iostream> de yazılmamış). | uygun |
| f7c31b76 | cümle | `std::generator`, kopyalanamayan ve yalnızca `std::ranges::input_range` olan bir aralıktır. | [coro.generator.class]: kopyalayan kurucu işlev silinmiş; /3: view ve input_range modeller. g++-16'da static_assert ile forward_range olmadığı doğrulandı. | doğru |
| 9d6ea156 | cümle | Kısım 8'deki `std::views::filter`, `std::views::transform` ve `std::views::take` gibi uyumlandırıcılarla zincirlenebilir; daha güçlü bir aralık isteyen `std::views::reverse` ya da `std::views::slide` ile zincirlenemez. | [range.reverse.view] bidirectional_range, [range.slide.view] forward_range ister. g++-16'da filter, transform ve take zinciri çalıştı, reverse ve slide reddedildi. | doğru |
| b890a018 | cümle | Bir değişkende duruyorsa zincire `std::move` ile verilir. | [range.all.general]/2.1: view olan türde views::all decay-copy yapar, kopyalanamayan L-Value generator verilemez. g++-16'da L-Value reddedildi, std::move ile çalıştı. | doğru |
| c56898e2 | cümle | *Asynchronous* işler için gereken *task* türleri ise hâlâ standart dışıdır; üçüncü parti kütüphanelerden alınır ya da elle yazılır (Kısım 9.8). | N4950'de task türü yok; cildin ufku C++23. C++26'nın std::execution::task'ı ufkun dışında. | doğru |
| f29c8061 | not | Standart Notu — C++23 | Sürüm doğru: <generator> N4950'de var, N4861'de yok (P2502R2). Kutuda "Neden değişti" satırı yok. | doğru |
| fe09ac3b | cümle | **C++23 öncesi:** Standart kütüphanede hazır bir üreteç türü yoktur; C++20'de `promise_type` sözleşmesini sağlayan tür elle yazılır (Kısım 9.3). | N4861'de [generator.syn] yok; N4861 [dcl.fct.def.coroutine]/3. | doğru |
| 9a6b6f4c | cümle | **C++23 ile:** `<generator>` başlık dosyası ve `std::generator` eklendi. | N4950 [generator.syn], P2502R2. | doğru |
| a223e16c | not | Standart Notu — C++20 | Sürüm: N4861 [dcl.fct.def.coroutine], P0912R5. Gerekçe N3858'in giriş bölümünde yazıyor. | doğru |
| 0e3a9faf | cümle | **C++20 öncesi:** Askıya alınabilen fonksiyon yoktu. | N4659'da coroutine bölümü yok. | doğru |
| 6274dfb9 | cümle | Üreteç yazmak için ya bütün değerleri önceden bir kaba doldurmak, ya durumu elle taşıyan bir iteratör sınıfı yazmak gerekiyordu. | Eski yöntemlerin betimlemesi; normatif iddia yok. | uygun |
| 843d70a0 | cümle | *Asynchronous* işlemler, kütüphane düzeyinde birbirine bağlanan devam fonksiyonlarıyla birleştiriliyordu. | N3858, giriş: .then() ile bağlanan devam fonksiyonları. | doğru |
| c176943d | cümle | **C++20 ile:** `co_await`, `co_yield` ve `co_return` ile akış bölünebilir; *asynchronous* kod, sıradan sıralı kod gibi yazılabilir. | [expr.await], [expr.yield], [stmt.return.coroutine]; N3858: kod senkron yazıma neredeyse özdeş. | doğru |
| 0ace01e4 | cümle | **Neden değişti:** *Asynchronous* işlemleri yalnızca kütüphaneyle, devam fonksiyonları zinciriyle birleştirmek, döngü ve koşul gibi alışılmış denetim akışı araçlarının kullanılmasını engelliyordu; bir devam fonksiyonunda hata ayıklarken oraya nasıl gelindiğine dair pek az bilgi bulunuyordu. | N3858: döngü ve koşulu taklit eden üst düzey yapılar gerekiyor; devam lambdasında oraya nasıl gelindiğine dair çok az bilgi var. | doğru |
| 8c12d8c1 | atıf | Cilt II, Kısım 9.3 | 9.3 altyapı kodunu veriyor. | uygun |
| 8473359f | atıf | Cilt II, Kısım 8 | Kısım 8 görünümleri anlatıyor. | uygun |
| 159e88b3 | atıf | Cilt II, Kısım 9.8 | 9.8 elle yazılmış task türünü veriyor. | uygun |
| c4fccf84 | başlık | 9.7 C++20'de eksik olan | Terimler sorunsuz. | uygun |

## 9.8 *Coroutine* tabanlı *task* türü ve *cooperative multitasking*

`cilt-2-ileri/kisim-09-coroutines/09-08-task-turu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| af13564f | cümle | Üreteç, `co_yield` ile birçok değer verir. | [expr.yield]/1, [coroutine.generator.overview]/2. | doğru |
| 461b4f5b | cümle | ***Task***, sonucunu `co_return` ile bir kez veren ve başka bir *coroutine*'den `co_await` ile beklenebilen dönüş türüdür. | Kütüphane kavramının tanımı; standartta C++23'e kadar task yok, metin bunu 9.7'de söylüyor. | uygun |
| d173a68c | cümle | Böylece *coroutine*'ler birbirini sıradan fonksiyonlar gibi çağırabilir: | Kodu tanıtan cümle. | uygun |
| fb7c40f2 | kod | 55 satır, ilki: `template<typename T>` | İki derleyicide -pedantic-errors -Wall ile uyarısız derlendi, 25 verdi; hata yolu ve std::string sonucu da sınandı. Kopyalama silinmiş. | uygun |
| bde62d98 | cümle | Akış şöyledir. | Tanıtma cümlesi. | uygun |
| b95cd2d2 | cümle | `co_await kare(a)`, bekleyen *coroutine*'in tutamacını `kare`'nin `promise_type` nesnesine yazar ve `kare`'yi başlatır. | Örnekteki Task::await_suspend bekleyen'e h'yi yazıp kendi tutamacını döndürüyor; [expr.await]/5.1.1 gereği kare sürdürülür. Kod iki derleyicide 25 verdi. | doğru |
| f08719b8 | cümle | `kare` bitince `final_suspend`'in döndürdüğü nesne o tutamacı verir; bekleyen *coroutine* kaldığı yerden sürer ve `await_resume` sonucu döndürür. | Devret::await_suspend h.promise().bekleyen'i döndürüyor; [expr.await]/5.1.1 ve /5.2 gereği bekleyen sürer, await_resume sonucu ifadenin değeri olur. | doğru |
| ad3b8c28 | cümle | İki geçişte de `await_suspend` bir tutamaç döndürür (Kısım 9.5). | Koddaki iki await_suspend de std::coroutine_handle<> döndürüyor; 9.5 bu dönüş türünü anlatıyor. | doğru |
| f4240c85 | cümle | Tutamaç döndürmenin amacı, istenen sayıda *coroutine*'i iç içe çağrı yapmadan art arda sürdürebilmektir. | [expr.await]/5 Not 1: istenen sayıda coroutine böyle art arda sürdürülebilir. P0913R1 (coroutine'den coroutine'e doğrudan geçiş) ve P1745R0 (resume çağrısına karşı simetrik geçiş) amacı destekliyor. | doğru |
| 72c479cd | cümle | `await_suspend` içinde `resume()` çağrılsaydı iç içe çağrılar, yaygın gerçeklemede çağrı yığınını büyütürdü; standart, tutamaç döndürüldüğünde de yığın için bir güvence vermez. | [expr.await]/5.1.1 yalnızca await-suspend.resume() değerlendirilir der, yığın hakkında güvence yok; büyüme 'yaygın gerçeklemede' diye sınırlanmış. | doğru |
| 17cd115d | cümle | `kare`'den çıkan hata saklanır ve `co_await` ifadesinde yeniden gönderilir (Kısım 13.4). | [dcl.fct.def.coroutine]/5 (unhandled_exception), [propagation]; testte hata co_await noktasında yakalandı. | doğru |
| 867021f3 | cümle | En dıştaki *task*'ı bekleyen yoktur; `std::noop_coroutine()` sürdürüldüğünde hiçbir şey yapmayan bir tutamaç verir, denetim `calistir`'daki `resume`'a döner. | [coroutine.handle.noop.resumption]/1-2: resume'un gözlenebilir etkisi yok. Denetimin sürdürene dönmesi [expr.await]/5 Not 1; örnek iki derleyicide çalıştı. | doğru |
| d8f3910b | cümle | Bu sınıf mekanizmayı göstermek içindir. | Kapsam bildirimi. | uygun |
| 3f9512ab | cümle | `calistir` yalnızca zincirdeki her `co_await` yine bir `Task` bekliyorsa doğrudur: içlerinden biri dış bir olayı beklemek üzere askıya alınırsa `resume`, sonuç hazır olmadan döner; bu durumda `calistir` boş `sonuc`'u okur, bu da tanımsız davranıştır. | [expr.await]/5.1.3: denetim resume'u çağırana döner; [optional.observe]: *'ın ön koşulu değer içermesi. | doğru |
| c5f10724 | cümle | Her *task* yalnızca bir kez beklenebilir ya da çalıştırılabilir; bunu ikinci kez yapmak tanımsız davranıştır. | await_ready hep false, tutamak son askıya alma noktasında; [coroutine.handle.resumption]/2 ihlal edilir. | doğru |
| 599ecdea | cümle | **Parametreyi referansla alırken dikkat edin.** *Task* tembeldir, gövdesi `co_await` edilince ya da `calistir` çağrılınca çalışır. | Kod: initial_suspend suspend_always döndürüyor; [dcl.fct.def.coroutine]/5. | doğru |
| 85660a78 | cümle | Parametre referanssa ve argüman geçici bir nesneyse, *task* bir değişkende saklanıp sonra beklendiğinde ya da çalıştırıldığında geçici çoktan yok olmuştur; gövdenin ona erişmesi tanımsız davranıştır. | [class.temporary]/6.9, [dcl.fct.def.coroutine]/13 Not 3; ASan ile görüldü. | doğru |
| 200eb875 | cümle | *Task* döndüren *coroutine*'lerde parametreyi değerle ve verinin sahibi olan bir türle alın (ör. `std::string`); `std::string_view` aynı tehlikeyi taşır. | [dcl.fct.def.coroutine]/13: değerle alınan parametrenin kopyası coroutine'e aittir; string_view veriyi sahiplenmez. | doğru |
| 7d83b15a | cümle | Aynı kural, çağrıldığı ifade bittikten sonra sürdürülebilen bütün *coroutine*'ler için geçerlidir; aşağıdaki `Zamanlayici::Is` türünü döndürenler de böyledir. | [dcl.fct.def.coroutine]/13 Not 3; Is de suspend_always ile başlıyor. | doğru |
| 5e0cebaf | cümle | Üye *coroutine*'de nesnenin, yakalama yapan lambda *coroutine*'de lambda nesnesinin *coroutine* bitene kadar yaşaması gerekir; nesne, C++23'ün açık nesne parametresiyle (Kısım 16.3) değerle alınırsa *coroutine* kendi kopyasını kullanır ve bu koşul kalkar; referansla yakalanan değişkenlerin ve nesnenin gösterdiği başka nesnelerin ise yine yaşaması gerekir. | [dcl.fct.def.coroutine]/4 (q1, *this'i gösterir) ve /13 (her parametrenin kopyası oluşturulur). Açık nesne parametresi değerle alınan üye ve lambda coroutine'ler iki derleyicide adres denetimiyle temiz çalıştı. | doğru |
| 0bec3f60 | cümle | İş parçacıklarında bir işin ne zaman durdurulup ötekine geçileceğine program karar vermez. | [thread.thread.this]/2: yield yalnızca yeniden zamanlama fırsatı sunar; [intro.progress]/7: ilerlemeyi gerçekleme sağlar. | doğru |
| 2eb2587f | cümle | *Coroutine*'in gövdesi ise çalışmaya başladıktan sonra yalnızca kendi yazdığı askıya alma noktalarında durur. | [expr.await]/5: askıya alma yalnızca await ifadesinde olur ([expr.yield]/1 ile co_yield de). | doğru |
| f55c16b4 | cümle | Birden çok işin, sırayı kendi istekleriyle birbirine bırakarak ilerlemesine **cooperative multitasking** denir. | Terim tanımı; sözlükte var. | uygun |
| 59a9f3f3 | cümle | Bunun için askıdaki *coroutine*'leri bir kuyrukta tutup sırayla sürdüren bir zamanlayıcı *(scheduler)* yeter: | Kodu tanıtan cümle; "zamanlayıcı (scheduler)" tanıtılmış, sözlükte var. | uygun |
| 9fc5780f | kod | 45 satır, ilki: `class Zamanlayici {` | İki derleyicide uyarısız derlendi; çıktı yorumdaki gibi: a1 b1 a2 b2 a3. | uygun |
| e9cce230 | cümle | Örnek sade tutulmuştur, çerçeveleri yalnızca `calistir` yok eder; kuyruğa eklenmeyen ya da `calistir` çağrılmadan kuyrukta kalan işlerin çerçevesi sızar. | Kod; [dcl.fct.def.coroutine]/11: durum yalnızca sondan akışla ya da destroy() ile yok edilir, son askıya alma noktasında durulur. | doğru |
| 2944b0dc | cümle | Aynı `Is` nesnesi kuyruğa yalnızca bir kez eklenmelidir; ikinci kez eklenirse yok edilmiş bir çerçeve sürdürülür, bu da tanımsız davranıştır. | [coroutine.handle.resumption]/2; kod izlendi, kuyrukta kalan ikinci tutamak destroy() sonrasında sürdürülür. | doğru |
| 31af4104 | cümle | Gerçek bir uygulamada `Is` kopyalanamayan, yalnızca taşınabilen bir türdür; çerçevenin sahibi önce `Is` nesnesi olur, `ekle` bu sahipliği zamanlayıcıya devreder, zamanlayıcı da kuyrukta kalan çerçeveleri sonlandırıcı işlevinde yok eder (Kısım 9.4). | Tasarım önerisi; 9.4 ile uyumlu. | uygun |
| f850afe2 | cümle | Kuyrukta yalnızca dıştaki işin tutamacı bulunduğundan, bu zamanlayıcıyla çalışan bir işin beklediği `Task` sırayı bırakmamalıdır; bırakırsa dıştaki iş sonuç hazır olmadan sürdürülür, bu da tanımsız davranıştır. | Örnekteki calistir dıştaki tutamacı yeniden sürdürür, await_resume boş optional'ı okur (operator* önkoşulu). İki derleyicinin kütüphane denetimi de bu durumu yakaladı. | doğru |
| 79e06166 | cümle | Bütün işler tek iş parçacığında çalışır; ikisi aynı anda çalışmaz ve iki askıya alma noktası arasındaki kod öteki işlerce bölünmez. | Kod: tek döngü; [intro.execution]/11: sürdürme, iki askıya alma arasında bölünmez. | doğru |
| 7e9f4d65 | cümle | Bu yüzden işlerin yalnızca kendi aralarında paylaştığı veri için `std::mutex` gerekmez. | [intro.races]/21: potansiyel eşzamanlılık farklı iş parçacığı ister; askıya alma noktaları arasındaki sınır önceki cümlede verilmiş. | doğru |
| daa61e3f | cümle | Bedeli şudur: sırayı uzun süre bırakmayan ya da iş parçacığını bloklayan bir iş ötekilerin hepsini bekletir. | Kod: calistir, h.resume() dönmeden öteki tutamaklara geçemez; [expr.await]/5.1.3. | doğru |
| 6ffc6321 | atıf | Cilt II, Kısım 9.5 | 9.5 tutamak döndüren await_suspend'i anlatıyor. | uygun |
| 6297b2d2 | atıf | Cilt II, Kısım 13.4 | 13.4 std::exception_ptr ile saklayıp yeniden göndermeyi anlatıyor. | uygun |
| e9fa65ba | atıf | Cilt II, Kısım 16.3 | 16.3 açık nesne parametresini ve değer türündeki parametrenin nesneden ilk değer alan ayrı bir nesne olduğunu anlatıyor. | uygun |
| 0cc81221 | atıf | Cilt II, Kısım 9.4 | 9.4 destroy() sorumluluğunu ve sonlandırıcı işlevi anlatıyor. | uygun |
| b8ce464b | başlık | 9.8 *Coroutine* tabanlı *task* türü ve *cooperative multitasking*; *Task* türü; *Cooperative multitasking* | Task, cooperative multitasking ve scheduler sözlükte, ilk geçiş 9.8. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 32b01fec: `std::generator` yalnızca `input_range`'dir ve kopyalanamaz

```cpp
#include <generator>
#include <ranges>

std::generator<int> say(int n) { for (int i = 0; i < n; ++i) co_yield i; }

static_assert(std::ranges::input_range<std::generator<int>>);
static_assert(!std::ranges::forward_range<std::generator<int>>);

int f()
{
    int t = 0;
    for (int x : say(5) | std::views::take(2)) t += x;
    return t;
}

auto g() { return say(5) | std::views::reverse; }      // sentaks hatası
```

### Test 2 — c54b7ed5: `std::coroutine_traits` özelleştirilirse coroutine `int` döndürebilir

```cpp
#include <coroutine>

struct Etiket { };

template <>
struct std::coroutine_traits<int, Etiket> {
    struct promise_type {
        int get_return_object() { return 7; }
        std::suspend_never initial_suspend() noexcept { return {}; }
        std::suspend_never final_suspend() noexcept { return {}; }
        void return_void() { }
        void unhandled_exception() { }
    };
};

int f(Etiket) { co_return; }
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| fe52195c | Önce `await_ready` çağrılır; doğru dönerse askıya alma hiç olmaz. |  doğru |
| daa61e3f | Bedeli şudur: sırayı uzun süre bırakmayan ya da iş parçacığını bloklayan bir iş ötekilerin hepsini bekletir. |  doğru |
| a165d56c | *Coroutine* ile iş parçacığı farklı şeylerdir. |  doğru |
| b45b50fa | Aynı *coroutine*'i iki iş parçacığının aynı anda devam ettirmesi *data race* doğurabilir. |  doğru |
| a168d793 | Anahtar sözcük: `co_yield`; Ne yapar: Bir değer üretir; genellikle akışı da askıya alır |  doğru |
| c5f10724 | Her *task* yalnızca bir kez beklenebilir ya da çalıştırılabilir; bunu ikinci kez yapmak tanımsız davranıştır. |  doğru |
| 540cb09e | *Coroutine*'in davranışını `promise_type` adlı bir tür belirler. |  doğru |
| 670dd49c | Görünümler, değerleri ancak istendiklerinde üretir. |  doğru |
| d2e63c28 | **Tutamak bir akıllı gösterici değildir.** *Coroutine state* iki yoldan yok edilir: `final_suspend` askıya almıyorsa akış *coroutine*'in sonuna ulaşınca kendiliğinden, ya da tutamağın `destroy()` fonksiyonu çağrıldığında. |  doğru |
| 999e2a42 | Bu yüzden C++20'de *coroutine* yazmak, en basit durumda bile Kısım 9.3'teki gibi bir altyapı kodu gerektirir. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-09.md`'deki 23 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 1 ayrılık çıktı. 4 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski sorun duruyordu**, 4e8d0ebb ("İşlem" paragrafı; eski denetim haklı): Eski tablo 9.2'deki
  "Bunun bir sonucu" cümlesinin göndergesinin `co_yield` paragrafına kaydığını açık bırakıp
  akıcılık aşamasına devretmişti. Metin aynen duruyor; yeni liste cümleye "doğru" demiş ve
  akıcılık notu düşmemiş, yani kayıt kaybolabilir. Cümlenin iddiası doğru, sorun yalnızca
  göndergede.

## Akıcılık notları

- 9.2, 4e8d0ebb: "Bunun bir sonucu" sözünün neyi gösterdiği belirsiz; araya giren `co_yield`
  paragrafına bağlanıyor. 2026-10 panelinden devreden kayıt (I-033).
