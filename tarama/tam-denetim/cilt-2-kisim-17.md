# Tam denetim — Cilt II Kısım 17

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** sürüyor

## Geçiş (kisim-16-17)

`gecisler/cilt-2-ileri/kisim-16-17.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6d1cbfb3 | cümle | Bu bölüm nesnelerin bellekteki varlığını ele alıyor: belleğin nasıl ayrılıp geri verildiği, statik ömürlü nesnelerin hangi sırayla hayata geldiği, geçici nesnelerin ömrünün hangi durumlarda uzamadığı ve nesnelerin bellekte nasıl hizalandığı. |  |  |
| b4cc606a | cümle | Kısım 15.10'da sözü edilen ayırıcı arayüzü de burada, 17.7'de. |  |  |
| ab50c7de | atıf | Cilt II, Kısım 15.10 |  |  |

## Kısım 17 — Nesne Ömrü ve Bellek Yönetimi

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b1f3d253 | atıf | Cilt II, Kısım 17 |  |  |
| 2108002b | başlık | Kısım 17 — Nesne Ömrü ve Bellek Yönetimi |  |  |

## 17.1 `new` ifadesi ile `operator new` farkı

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-01-new-ifadesi-ile-operator-new-farki.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 94901da0 | cümle | Cilt I Kısım 15.2'de `new` ifadesinin iki iş yaptığı söylenmişti: bellek ayırmak ve nesneyi hayata getirmek. |  |  |
| 2b791d07 | cümle | Bu iki işin **ayrı ayrı** özelleştirilebilir olması, bölümün konusudur. |  |  |
| ceb33bea | tablo | Yazım: `new T`; Ne yapar: *new ifadesi* — bellek ayırır **ve** kurucu işlevi çağırır |  |  |
| 0c0a8df5 | tablo | Yazım: `operator new`; Ne yapar: Yalnızca ham bellek ayırır; kurucu işlev çağırmaz |  |  |
| 7003766f | cümle | `operator new`, imzası `void* operator new(std::size_t)` olan sıradan bir fonksiyondur. |  |  |
| bca32a73 | cümle | `new` ifadesi arka planda onu çağırır. |  |  |
| 90bb7416 | cümle | `std::malloc`'a benzer, ama ondan başlıca üç farkı vardır: ayırma başarısız olursa, kurulu bir *new handler* varsa onu çağırıp yeniden dener; new handler yoksa boş gösterici döndürmez, `std::bad_alloc` gönderir (bkz. Kısım 17.4); program da kendi tanımıyla onun yerini alabilir. |  |  |
| 8a318d10 | cümle | Aynı şekilde `delete` ifadesi önce sonlandırıcı işlevi çağırır, sonra bir `operator delete` fonksiyonunu çağırır: `void operator delete(void*)` ya da boyutu da alan `void operator delete(void*, std::size_t)`. |  |  |
| 95afb0f3 | cümle | Global boyutlu biçim C++14'ten itibaren vardır. |  |  |
| b670f04e | cümle | Global fonksiyonlarda, tür tamsa tek nesne silinirken boyutlu biçim seçilir; dizi silmede (`operator delete[]` biçimleri arasında) bu, elemanlar trivial olmayan sonlandırıcı işlevli bir sınıf türündense geçerlidir. |  |  |
| 007daafe | cümle | Diğer durumlarda (ör. bir `int` dizisinin `delete[]` ile silinmesi) hangisinin seçileceği belirtilmemiştir. |  |  |
| 898a19c8 | cümle | Sınıf düzeyindeki biçimler için bkz. Kısım 17.2. |  |  |
| 5923760f | atıf | Cilt I, Kısım 15.2 |  |  |
| 51635450 | atıf | Cilt II, Kısım 17.4 |  |  |
| 5855cbcd | atıf | Cilt II, Kısım 17.2 |  |  |
| cd52812d | başlık | 17.1 `new` ifadesi ile `operator new` farkı; tablo: Yazım / Ne yapar |  |  |

## 17.2 Sınıf düzeyinde *overloading*

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-02-sinif-duzeyinde-overloading.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c38dc073 | cümle | Bir sınıf, kendi nesneleri için bellek ayırma biçimini değiştirebilir. |  |  |
| 88b506e3 | kod | 14 satır, ilki: `class Myclass {` |  |  |
| 059b60f0 | cümle | Üç nokta önemlidir. |  |  |
| 6f507c85 | cümle | **Bu fonksiyonlar örtülü olarak `static`'tir.** `static` yazmasanız da öyledirler; `operator new` nesne henüz yokken, `operator delete` ise nesne yok edildikten sonra çağrıldığı için `this` göstericileri olamaz. |  |  |
| 05ca5fc0 | cümle | **İkisi eşleştirilmelidir.** Yalnızca `operator new`'u *overload* edip `operator delete`'i etmezseniz, hem `delete` ifadesi hem de kurucu işlev hata gönderdiğinde yapılan temizlik global `operator delete`'i çağırır. |  |  |
| e3c8300d | cümle | Örnekteki gibi bellek `std::malloc` ile ayrılmışsa bu, eşleşmeyen ayırma ve bırakmadır; tanımsız davranıştır. |  |  |
| 28812590 | cümle | **Dizi biçimleri ayrıdır.** `operator new[]` ve `operator delete[]` ayrıca *overload* edilmelidir. |  |  |
| 06818804 | cümle | Sınıf düzeyindeki `operator delete`, boyut bilgisini ikinci parametre olarak da alabilir: |  |  |
| 058e3b78 | kod | 1 satır, ilki: `static void operator delete(void* p, std::size_t n) noexcept;` |  |  |
| a5ac30e9 | cümle | Sınıfta yalnızca bu biçim varsa `delete` ifadesi nesnenin boyutunu ona geçirir; ayırıcının boyutu ayrıca saklamasına gerek kalmaz. |  |  |
| 71766b87 | cümle | İki biçim birlikte bildirilirse boyutsuz olan seçilir. |  |  |
| 946700e7 | cümle | Kullanım alanı, çok sayıda küçük nesne üreten sınıflarda havuz ayırıcı kurmaktır. |  |  |
| 2e9c0c50 | cümle | Havuz ayırıcı bir kez büyük bir blok alıp onu aynı boyutlu parçalara böler. |  |  |
| 99d72d83 | başlık | 17.2 Sınıf düzeyinde *overloading* |  |  |

## 17.3 `placement new`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-03-placement-new.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a3ebbbe5 | cümle | Bellek **ayırmadan**, verilen adreste nesne oluşturur. |  |  |
| a9380721 | kod | 3 satır, ilki: `#include <new>` |  |  |
| 1434c226 | cümle | `new` anahtar sözcüğünden sonra parantez içinde adres verilir. |  |  |
| 800e2426 | cümle | Bellek ayırma adımı atlanır; yalnızca kurucu işlev çağrılır. |  |  |
| bd474828 | cümle | **Sonlandırıcı işlevi elle çağırmanız gerekir.** `delete` yazamazsınız, çünkü ortada `operator new` ile ayrılmış bellek yoktur: |  |  |
| e1f433b8 | kod | 1 satır, ilki: `p->~Myclass();      // yıkımı elle yapın` |  |  |
| 46a30ad2 | cümle | Kullanım alanları: kapların ayırdıkları ham bellekte eleman oluşturması, `std::optional` ve `std::variant` gibi türlerin içlerindeki nesneyi yönetmesi, gömülü sistemlerde sabit adreslere nesne yerleştirmek. |  |  |
| 19ac3159 | cümle | `alignas` niteleyicisi, tamponun hizalamasının nesne için uygun olmasını sağlar; onsuz hizalama hatası oluşabilir. |  |  |
| c9c0fbc7 | cümle | Uygulama kodunda doğrudan yazmanız nadiren gerekir. |  |  |
| 4332b464 | cümle | Kütüphane yazarken ve standart kütüphanenin kaynak kodunu okurken karşınıza çıkar. |  |  |
| 8dff41bd | başlık | 17.3 `placement new` |  |  |

## 17.4 `std::set_new_handler`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-04-std-set-new-handler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d65478b9 | cümle | `operator new` bellek ayıramadığında, hata göndermeden önce kurulu bir fonksiyonu çağırır. |  |  |
| 997e5d42 | cümle | Bu fonksiyona *new handler* denir. |  |  |
| 507d803f | kod | 10 satır, ilki: `#include <new>` |  |  |
| 139b9f76 | cümle | Mekanizma bir **döngüdür**: ayırma başarısız olursa handler çağrılır, sonra ayırma tekrar denenir. |  |  |
| 57285997 | cümle | Handler hiçbir şey yapmazsa döngü sonsuza gider. |  |  |
| a5e672fd | cümle | Bu yüzden bir handler şu üçünden birini yapmak zorundadır: kullanılabilir bellek sağlamak (önceden ayrılmış bir rezervi serbest bırakmak gibi), `std::bad_alloc` göndermek, ya da programı sonlandırmak. |  |  |
| 414da1e7 | cümle | `std::set_new_handler`, önceki handler'ı döndürür; geçici olarak değiştirip geri koymak bu sayede mümkündür. |  |  |
| d029d6a9 | başlık | 17.4 `std::set_new_handler` |  |  |

## 17.5 Statik ömürlü nesnelerin hayata gelme sırası

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-05-statik-omurlu-nesnelerin-hayata-gelme-sirasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 17208d9f | cümle | Cilt I Kısım 15.1'deki dört ömür kategorisinden statik olanı, iki aşamada hayata gelir. |  |  |
| fccb1853 | cümle | **Statik ilk değer verme**, her dinamik ilk değer vermeden önce tamamlanır. |  |  |
| 4142074d | cümle | İlk değer verme işleminin tamamı (çağrılan kurucu işlev dâhil) sabit ifade olan nesneler bu yolla, **sabit ilk değer verme** *(constant initialization)* ile hayata gelir; geri kalan statik ömürlü nesneler de bu aşamada sıfırla ilk değer alır; buna **sıfırla ilk değer verme** *(zero-initialization)* denir. |  |  |
| f81080f8 | cümle | **Dinamik ilk değer verme**, statik ilk değer verme dışında kalan her ilk değer vermedir. |  |  |
| 633ad7a0 | cümle | Sabit ifade olmayan bir ilk değer verme gerektiren nesneler bu aşamaya kalır. |  |  |
| 522a0abb | cümle | Ancak gerçekleme, belirli koşullar sağlanıyorsa böyle bir ilk değer vermeyi de statik olarak yapabilir. |  |  |
| 0bd6db50 | cümle | Blok dışındaki, `inline` olmayan bir değişkende dinamik ilk değer vermenin `main`'in ilk deyiminden önce mi yapılacağı, yoksa ertelenip mi yapılacağı gerçeklemeye bağlıdır; ertelenirse, aynı çeviri biriminde tanımlı, `inline` olmayan bir fonksiyonun ya da değişkenin ilk değer verme dışındaki ilk **ODR kullanımı** *(odr-use)* gerçekleşmeden önce yapılır (ODR için bkz. Cilt I, Kısım 2.7). |  |  |
| 335996f1 | cümle | Blok dışındaki statik ya da iş parçacığı ömürlü bir değişkenin ilk değer verilmesinden (doğrudan ya da dolaylı) kaynaklanan kullanımlar bu garantiye girmez. |  |  |
| 89bbac44 | kod | 3 satır, ilki: `int oku();` |  |  |
| aac7c5bc | cümle | Sorun ikincisindedir. |  |  |
| 7e58f31d | cümle | **Aynı çeviri birimindeki** nesnelerin sırası tanımlıdır: tanım sırasına göre hayata gelirler. |  |  |
| f1f7e58a | cümle | Şablonların örneklenmiş özelleştirmeleri (sınıf şablonlarının statik veri elemanları ve değişken şablonları) bu kuralın dışındadır; bunlar **sırasızdır** *(unordered)*; sıraları garanti edilmez. |  |  |
| 928ea90f | cümle | Örneklenmiş özelleştirme olmayan `inline` değişkenler (açık özelleştirmeler dâhil) ise yalnızca **kısmen sıralıdır** *(partially-ordered)*; geri kalanlar **sıralıdır** *(ordered)*. |  |  |
| 7f5b1448 | cümle | Örneğin bir başlıkta tanımlı `inline` değişken, o başlığı içeren çeviri biriminde ondan sonra tanımlanan sıralı değişkenlerden önce hayata gelir. |  |  |
| 3648f1bf | cümle | Aralarında **arayüz bağımlılığı** *(interface dependency)* (modül içe aktarma) olmayan **farklı çeviri birimlerindeki** nesnelerin sırası ise belirtilmemiştir; bkz. Cilt I Kısım 2.5. |  |  |
| ea23ba20 | cümle | Bir nesnenin kurucu işlevi, başka bir çeviri birimindeki, ilk değeri henüz verilmemiş bir nesneye erişirse sonuç o nesnenin türüne bağlıdır: kurucu işlevi henüz çalışmamış bir sınıf nesnesine erişim tanımsız davranıştır; skaler bir nesnede ise sıfır değeri okunabilir; gerçekleme o nesnenin ilk değerini statik olarak vermişse son değeri de okunabilir. |  |  |
| fa7ba0ea | cümle | Hangisinin okunacağı belirtilmemiştir. |  |  |
| c1d30978 | cümle | Bu duruma İngilizcede *static initialization order fiasco* denir. |  |  |
| 4d29ff33 | cümle | Üç çözüm vardır. |  |  |
| 09805cff | cümle | **Sabit ifadeyle ilk değer verin.** `constexpr` veya `constinit` kullanarak nesneyi statik ilk değer verme aşamasına taşırsanız sorun ortadan kalkar (bkz. Kısım 18.4). |  |  |
| e4462c24 | cümle | **Nesneyi fonksiyon içine taşıyın.** Dinamik ilk değer alan yerel `static` nesneler, denetim bildirimden ilk kez geçtiğinde hayata gelir; sıra, erişim sırasına bağlanmış olur. |  |  |
| f5bfefdd | kod | 5 satır, ilki: `Ayarlar& ayarlar()` |  |  |
| 15454c85 | cümle | Buna *Meyers singleton* denir (*Singleton* kalıbı: Kısım 14.9). |  |  |
| c2284ac2 | cümle | C++11'den itibaren bu ilk değer verme **iş parçacığı güvenlidir**: ilk değer verme sürerken başka bir iş parçacığı bildirime ulaşırsa, ilk değer verme bitene kadar bekler. |  |  |
| 6f1ea1c7 | cümle | Her nesne için ayrı ayrı bir kez yapılacak işlerde `std::call_once` kullanılır (Kısım 15.11). |  |  |
| 8fe07494 | cümle | **Nifty Counter deyimini kullanın.** Nesnenin gerçekten global olması gerekiyorsa, Kısım 14.5'teki deyim uygulanır. |  |  |
| 1b75316c | cümle | Standart, `std::cout` ve öteki akım nesneleri için de benzer bir davranış ister; ayrıntısı Kısım 14.5'tedir. |  |  |
| 39f70c09 | cümle | Hayatın sonlanma sırası, hayata gelme sırasının tersidir. |  |  |
| 24188284 | cümle | Aynı belirsizlik orada da geçerlidir; bir sonlandırıcı işlev, çoktan yok edilmiş bir global nesneye erişebilir. |  |  |
| 78c1c787 | atıf | Cilt I, Kısım 15.1 |  |  |
| 3068038e | atıf | Cilt I, Kısım 2.7 |  |  |
| 83ac50c3 | atıf | Cilt I, Kısım 2.5 |  |  |
| 8e25d2d7 | atıf | Cilt II, Kısım 18.4 |  |  |
| 10f54778 | atıf | Cilt II, Kısım 14.9 |  |  |
| 88187e11 | atıf | Cilt II, Kısım 15.11 |  |  |
| d13c9526 | atıf | Cilt II, Kısım 14.5 |  |  |
| 260561fd | başlık | 17.5 Statik ömürlü nesnelerin hayata gelme sırası |  |  |

## 17.6 Ömrün uzatılmasının iki istisnası

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-06-omrun-uzatilmasinin-iki-istisnasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 795a0c37 | cümle | Cilt I Kısım 8.3'te, `const` bir referansa bağlanan geçici nesnenin ömrünün referans kadar uzadığı söylenmiş, iki istisnası kural olarak verilmişti. |  |  |
| def3fe95 | cümle | Gerekçeleri şunlardır. |  |  |
| b3839e71 | cümle | **Fonksiyondan döndürülen referans için geçerli değildir.** |  |  |
| 916dbab0 | kod | 4 satır, ilki: `const std::string& bozuk()` |  |  |
| b49a49e3 | cümle | Uzatma, referansın **bağlandığı kapsamla** sınırlıdır. |  |  |
| c30a6af1 | cümle | Referans fonksiyondan döndüğünde o kapsam kapanır ve geçici nesne yok edilir; çağırana bir *dangling reference* döner. |  |  |
| f5e06e15 | cümle | **Kurucu işlevle ilk değer alan referans veri elemanı için geçerli değildir.** Küme parantezli bileşik tür ilk değer vermesinde ise, `new` ifadesi dışında, ömür uzar (bkz. Kısım 16.6). |  |  |
| 91ed5fa2 | kod | 6 satır, ilki: `class Sarmal {` |  |  |
| 872e1cd0 | cümle | Geçici nesne, kurucu işlevin `s` parametresine bağlanır. |  |  |
| 00a5caf1 | cümle | Bir fonksiyon çağrısında referans parametreye bağlanan geçici nesne, çağrıyı içeren tam ifadenin sonuna kadar yaşar; burada bu, `x`'in bildiriminin sonudur. |  |  |
| f7955f3e | cümle | `r{s}` ile `r` de aynı geçici nesneye bağlanır, ama geçici nesneyi oluşturan ifadeyle değil, `s` referansı üzerinden. |  |  |
| a6551b90 | cümle | **Var olan bir referans üzerinden yapılan bağlama ömrü uzatmaz.** Bildirim bittiğinde geçici nesne yok olur ve `x.r` bir *dangling reference* olur; onu (ör. bir üye fonksiyonda) kullanmak tanımsız davranıştır. |  |  |
| 418b00b8 | cümle | Geçici nesneyi doğrudan ilk değer verme listesinde bağlamak ise sentaks hatasıdır: |  |  |
| bc628572 | kod | 5 satır, ilki: `class Bozuk {` |  |  |
| 8cdd5327 | cümle | C++14 dahil önceki standart metinleri bu bağlamaya izin veriyor ve geçici nesneyi kurucu işlevin sonuna kadar yaşatıyordu. |  |  |
| d2bbd360 | cümle | CWG 1696 sorununun C++17 metnine giren çözümüyle bağlama sentaks hatası oldu; çözüm bir **kusur raporu** *(defect report)* olduğundan eski dil kiplerine de uygulanır. |  |  |
| 9b103563 | cümle | İkisinin ortak nedeni şudur: ömür uzatma, derleyicinin **yerel olarak** görebildiği bir bağlamda çalışır. |  |  |
| cfe11aaf | cümle | Fonksiyon sınırını veya nesne sınırını aştığında, geçici nesnenin ne kadar yaşaması gerektiğini belirleyemez. |  |  |
| 89ac6fea | cümle | **Referans türünden veri elemanı tutmaktan kaçının.** Kaçınamıyorsanız, bağlanan nesnenin sınıf nesnesinden uzun yaşadığını belgeleyin. |  |  |
| cf2562e9 | cümle | Aynı uyarı `std::string_view` ve `std::span` için de geçerlidir (bkz. Kısım 11.2). |  |  |
| f934777d | atıf | Cilt I, Kısım 8.3 |  |  |
| 90113c25 | atıf | Cilt II, Kısım 16.6 |  |  |
| 85893791 | atıf | Cilt II, Kısım 11.2 |  |  |
| 3b33b684 | başlık | 17.6 Ömrün uzatılmasının iki istisnası |  |  |

## 17.7 `std::allocator`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-07-std-allocator.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e39b408d | cümle | Kapların bellek ayırma biçimini değiştirmeye yarayan ilke sınıfıdır. |  |  |
| 53b65d84 | cümle | 17.2'deki `operator new` *overload*'undan farkı, **kap düzeyinde** çalışmasıdır; sınıfı değil, kabı özelleştirir. |  |  |
| c3406779 | kod | 1 satır, ilki: `std::vector<int, KendiAyiricim<int>> v;` |  |  |
| 26a1d5be | cümle | Bir ayırıcının sunması gereken asgari arayüz şunlardır: `value_type` tür üyesi, `allocate` ve `deallocate` üye fonksiyonları, `==` karşılaştırması, başka bir türe yeniden bağlanmış ayırıcıdan dönüştüren kurucu işlev ve kopyalama ile taşıma (çoğu zaman örtülü olanlar yeter); bu kurucu işlevler, `==` ve `deallocate` hata göndermemelidir. |  |  |
| 4ee3ddc9 | cümle | Kalanını `std::allocator_traits` varsayılan değerlerle tamamlar. |  |  |
| 20b20784 | cümle | Yalnızca `rebind` için varsayılan, ayırıcının tür parametreleri alan ve ilk parametresi `value_type` olan bir şablon olmasına bağlıdır. |  |  |
| 9a2654d0 | cümle | Değilse (ör. tür olmayan bir şablon parametresi varsa) `rebind` üye şablonunu ayırıcı sağlamalıdır. |  |  |
| 47e62c21 | cümle | Ayırıcılar, Kısım 6.8'deki boş taban sınıf optimizasyonunun tipik kullanım alanıdır: kap, durumsuz bir ayırıcıyı bu yolla tutarak boyutunu artırmayabilir. |  |  |
| fc4c863b | cümle | Standart bunu zorunlu kılmaz. |  |  |
| b20b7e78 | cümle | Özel ayırıcı yazmanın üç tipik gerekçesi vardır: çok sayıda küçük nesne için havuz kurmak, gömülü sistemlerde sabit bir bellek bölgesiyle çalışmak, ve *concurrent* kodda genel amaçlı ayırıcının oluşturduğu darboğazı kaldırmak (bkz. Kısım 15.10). |  |  |
| 8af14b2b | atıf | Cilt II, Kısım 6.8 |  |  |
| decaa7fc | atıf | Cilt II, Kısım 15.10 |  |  |
| 2779edbd | başlık | 17.7 `std::allocator` |  |  |

## 17.8 Hizalama

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-08-hizalama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3ca7bb02 | cümle | Her türün, nesnelerinin bellekte hangi adreslerde durabileceğini belirleyen bir **hizalama** *(alignment)* değeri vardır. |  |  |
| 2e9061bf | cümle | Adres, bu değerin katı olmak zorundadır. |  |  |
| 681f583c | cümle | `alignof` operatörü bir türün hizalamasını verir: |  |  |
| 57075ff6 | kod | 3 satır, ilki: `alignof(char);        // 1` |  |  |
| d94b5960 | cümle | Bir sınıfın hizalaması, en az, en katı hizalamalı statik olmayan veri elemanınınki kadardır. |  |  |
| 0a703062 | cümle | Bit alanları ve referans türündeki elemanlar bu alt sınırın dışındadır: bit alanlarının hizalaması gerçeklemeye bağlıdır, bir referansın yer kaplayıp kaplamadığı ise belirtilmemiştir. |  |  |
| de55afe2 | cümle | Derleyici, elemanlar arasına gerektiğinde **dolgu** *(padding)* ekler; bu yüzden `sizeof`, elemanların boyutları toplamından büyük olabilir. |  |  |
| 69cf1b39 | cümle | `alignas` niteleyicisi, hizalamayı artırmak için kullanılır: |  |  |
| 4e3f19af | kod | 2 satır, ilki: `alignas(16) int dizi[4];              // 16 baytlık sınıra hizalı` |  |  |
| 10bf4f81 | cümle | 16, `alignof(std::max_align_t)`'den büyükse bir **genişletilmiş hizalama** *(extended alignment)* olur; desteklenip desteklenmediği gerçeklemeye bağlıdır. |  |  |
| 39a6cecd | cümle | Yalnızca **artırabilirsiniz**; türün doğal hizalamasından küçük bir değer vermek sentaks hatasıdır. |  |  |
| 043e0e8e | cümle | İki kullanım alanı vardır. |  |  |
| 75952d16 | cümle | **Ham tampon üzerinde nesne oluşturmak.** 17.3'teki `placement new` örneğinde tampon `alignas(Myclass)` ile nitelenmişti; onsuz, nesne için uygun olmayan bir adrese yerleştirme yapılabilir ve sonuç tanımsız davranıştır. |  |  |
| 4816d523 | kod | 2 satır, ilki: `alignas(Myclass) unsigned char tampon[sizeof(Myclass)];` |  |  |
| af39b46f | cümle | **Yanlış paylaşımdan kaçınmak.** *Concurrent* kodda, farklı iş parçacıklarının sık yazdığı iki değişken aynı önbellek satırına düşerse, mantıksal olarak bağımsız oldukları hâlde birbirlerini yavaşlatırlar. |  |  |
| 37e63006 | cümle | Buna *false sharing* denir. |  |  |
| 5e399ec2 | kod | 4 satır, ilki: `struct Sayaclar {` |  |  |
| 4f030c44 | cümle | `std::hardware_destructive_interference_size`, C++17 ile eklenen ve önbellek satırı boyutunu bildiren sabittir. |  |  |
| afaa833c | başlık | 17.8 Hizalama |  |  |

## 17.9 Özel silici, kontrol bloğu ve `enable_shared_from_this`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-09-ozel-silici-kontrol-blogu-ve-enable-shared-from-this.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dab0514f | cümle | Cilt I Kısım 25'te akıllı göstericilerin kullanımı anlatılmış, üç ayrıntı buraya bırakılmıştı. |  |  |
| 7c7b4a11 | cümle | Üçü de akıllı göstericinin nesnenin ömrünü nasıl bitirdiğiyle ilgilidir. |  |  |
| 8a03c9ff | cümle | Akıllı gösterici, sahip olduğu nesnenin ömrünü varsayılan olarak `delete` ile bitirir. |  |  |
| 5c0c36f9 | cümle | Kaynak `delete` ile geri verilmiyorsa, örneğin bir C kütüphanesinin açma–kapama fonksiyon çiftiyle yönetiliyorsa, bu iş bir **özel silici** *(custom deleter)* ile yapılır: göstericiyi alıp kaynağı geri veren bir çağrılabilir. |  |  |
| d0126514 | cümle | `std::unique_ptr`'da silici **türün parçasıdır**; silicinin türü ikinci şablon parametresidir. |  |  |
| e30fbcb1 | cümle | Varsayılanı `std::default_delete<T>`'dir. |  |  |
| c99bd6ef | kod | 4 satır, ilki: `struct DosyaKapat {` |  |  |
| 4cd8023d | cümle | Fonksiyon ya da lambda da silici olabilir; türü `decltype` ile yazılır ve silicinin kendisi kurucu işleve verilir: |  |  |
| 8a9c84cf | kod | 4 satır, ilki: `void kapat(std::FILE* f) { if (f) std::fclose(f); }` |  |  |
| 9be151c8 | cümle | Fonksiyon göstericisinde silici kurucuya verilmek zorundadır, çünkü tür yalnızca imzayı belirtir, hangi fonksiyonun çağrılacağını belirtmez. |  |  |
| 46051c3b | cümle | C++20'den itibaren *stateless lambda* (Kısım 12.8) varsayılan olarak kurulabildiğinden `d2` silici verilmeden de kurulabilir. |  |  |
| 91823ff1 | cümle | Silicinin türün parçası olmasının iki sonucu vardır. |  |  |
| 88aca918 | cümle | Silici türleri farklı iki `std::unique_ptr` farklı türlerdir; silici türü, tutulduğu kabın ve geçirildiği arayüzün türüne de girer. |  |  |
| 220046ac | cümle | Taşıyarak atama silici türlerinin birbirine atanabilmesine bağlıdır: *stateless lambda* fonksiyon göstericisine dönüştüğü için `d1 = std::move(d2);` derlenir, `DosyaKapat` ile fonksiyon göstericisi arasında böyle bir dönüşüm olmadığı için `d1 = std::move(dosya);` derlenmez. |  |  |
| d4c1d78d | cümle | İkincisi, silici `std::unique_ptr` nesnesinin içinde saklanır. |  |  |
| 44670e79 | cümle | Yaygın gerçeklemelerde durumsuz bir fonksiyon nesnesi ya da *stateless lambda* `std::unique_ptr`'ın boyutunu büyütmez (bkz. Kısım 6.8), fonksiyon göstericisi ise bir gösterici kadar büyütür. |  |  |
| 8ac6d451 | cümle | `std::shared_ptr`'da silici **türün parçası değildir**; şablon argümanı olarak değil, kurucu işleve argüman olarak verilir: |  |  |
| ca4012ec | kod | 1 satır, ilki: `std::shared_ptr<std::FILE> dosya{std::fopen("veri.txt", "r"), DosyaKapat{}};` |  |  |
| 5ad3234d | cümle | Silici, aşağıda anlatılan kontrol bloğunda saklanır. |  |  |
| 5c01f577 | cümle | Bu yüzden silicileri farklı iki `std::shared_ptr<std::FILE>` aynı türdendir ve aynı kapta tutulabilir; silicinin türü type erasure ile gizlenir (bkz. Kısım 14.3). |  |  |
| fbdad502 | cümle | `std::make_shared` özel silici kabul etmez; silici gerekiyorsa `std::shared_ptr` doğrudan kurulur. |  |  |
| 08c7a746 | cümle | Örneklerdeki `if (f)` denetimi `std::shared_ptr` için gereklidir. |  |  |
| 2fd4c322 | cümle | `std::unique_ptr` boş bir göstericiyi siliciye vermez; `std::shared_ptr` ise silicisini boş gösterici için de çağırır ve `std::fclose`'a boş gösterici vermek tanımsız davranıştır. |  |  |
| 3d95aeb9 | cümle | Silici çağrısı hata göndermemelidir. |  |  |
| 26f0abd8 | cümle | Bu yüzden `std::fclose`'un bildirdiği kapatma hatası silicide kaybolur; hatanın kullanıcıya iletilmesi gerekiyorsa ayrıca açık bir kapatma fonksiyonu sunulur. |  |  |
| 4214de8d | cümle | Cilt I Kısım 25.3'te, `std::shared_ptr`'ın sayacı ve öteki yönetim bilgilerini tuttuğu yapıya kontrol bloğu dendiği ve standardın bu bilgilerin nerede tutulacağını belirtmediği söylenmişti. |  |  |
| 438be0b6 | cümle | Standart davranışı belirler: sahipliği kaç `std::shared_ptr`'ın paylaştığı `use_count` ile sorulabilir, son sahip yok olunca silici çağrılır (göstericiden silici verilmeden kurulmuşsa `delete`; `std::make_shared`'de nesne yok edilir), bir `std::weak_ptr` ise sahipliğin sona erip ermediğini `expired()` ile sorabilir (Cilt I Kısım 25.4). |  |  |
| e208103f | cümle | Bu yüzden yaygın gerçeklemelerde blokta iki sayaç bulunur: bu sahipliği paylaşan `std::shared_ptr`'ların ve onu gözleyen `std::weak_ptr`'ların sayısı. |  |  |
| fdbdb898 | cümle | Göstericiden kurulan bir `std::shared_ptr`'da silinecek gösterici ve (verilmişse) silici de bu blokta tutulur; `std::make_shared` ise nesneyi genellikle kontrol bloğuyla aynı bellek ayırmasında kurar (aşağıya bakın). |  |  |
| c531d0d6 | cümle | Son sahip yok olduktan sonra kontrol bloğu, son `std::weak_ptr` da yok olana kadar yaşar. |  |  |
| a170bca0 | cümle | Yalnızca gösterici alan kurucu, verilen göstericiyi statik türüyle sahiplenir ve son sahip yok olurken `delete` bu gösterici üzerinden yapılır. |  |  |
| 11d99052 | cümle | Bu yüzden `std::shared_ptr<Base> p{new Derived}`, `Base`'in sonlandırıcı işlevi sanal olmasa da nesneyi `Derived` olarak yok eder. |  |  |
| 290af608 | cümle | Kurucuya önceden `Base*`'a dönüştürülmüş bir adres verilirse silme `Base*` üzerinden yapılır. |  |  |
| 76f58b66 | cümle | `std::unique_ptr<Derived>`'dan `std::unique_ptr<Base>`'e dönüşümde de silici `std::default_delete<Base>` olur; dönüşüm derlenir, ama `Base`'in sonlandırıcı işlevi sanal değilse nesnenin `Base*` üzerinden silinmesi tanımsız davranıştır (bkz. Cilt I Kısım 17.7). |  |  |
| 621bb697 | cümle | Göstericiden kurulan bir `std::shared_ptr` yeni bir kontrol bloğu oluşturur ve sahipliği o anda var olan hiçbir `std::shared_ptr` ile paylaşmaz; `use_count` değeri 1'dir. |  |  |
| b9ed0738 | cümle | Aynı çıplak adresten iki ayrı `std::shared_ptr` kurmak bu yüzden Cilt I Kısım 25.5'teki çifte yıkıma yol açar: ikisi de kendini tek sahip sayar ve ikisi de nesneyi siler; ikinci silme tanımsız davranıştır. |  |  |
| 2c297386 | cümle | Standart, `std::make_shared`'in en fazla bir bellek ayırması yapmasını önerir (Cilt I Kısım 25.3); yaygın gerçeklemeler nesneyi ve kontrol bloğunu tek bir bellek bloğunda ayırır. |  |  |
| 9b273e0f | cümle | Bunun bir bedeli vardır: nesne son `std::shared_ptr` ile yok edilir, ama ortak bellek bloğu son `std::weak_ptr` da yok olana kadar geri verilemez. |  |  |
| ded3b760 | cümle | `sizeof`'u büyük bir nesne uzun yaşayan `std::weak_ptr`'larla gözleniyorsa, `std::shared_ptr`'ı `new` ile oluşturulan nesneden kurmak nesnenin belleğinin daha erken geri verilmesini sağlar; geç geri verilen yalnızca nesnenin kendi belleğidir, nesnenin sonlandırıcı işlevinde geri verdiği kaynaklar (ör. bir `std::vector` üyesinin elemanları) son `std::shared_ptr` ile birlikte geri verilir. |  |  |
| e0cdca96 | cümle | Bir üye fonksiyonun içinde, fonksiyonun çağrıldığı nesneyi gösteren bir `std::shared_ptr` gerekebilir; örneğin nesne kendisini, sonra çalışacak bir işe vermek istediğinde. |  |  |
| a4b0efb1 | cümle | `std::shared_ptr<Gorev>(this)` yazmak aynı adres için ikinci bir kontrol bloğu oluşturur ve çifte yıkıma yol açar. |  |  |
| ea2ca1b9 | cümle | Çözüm, sınıfı `std::enable_shared_from_this`'ten türetmektir. |  |  |
| 12a7301a | cümle | Taban sınıf şablonuna türemiş sınıfın kendisi argüman olarak verilir; bu, Kısım 6.13'teki CRTP kalıbıdır. |  |  |
| 35594555 | cümle | Taban, `std::shared_ptr` kurucusunun erişebileceği ve belirsiz olmayan bir taban olmalıdır; bu yüzden kalıtım `public` olmalıdır. |  |  |
| 2e6af18b | kod | 10 satır, ilki: `class Gorev : public std::enable_shared_from_this<Gorev> {` |  |  |
| e0859cfa | cümle | Mekanizma şudur: taban sınıf, nesneyi gözleyen bir `std::weak_ptr` tutar. |  |  |
| b3118c09 | cümle | Nesneye sahip olan ilk `std::shared_ptr` kurulurken bu `std::weak_ptr` doldurulur; `shared_from_this` ondan yeni bir `std::shared_ptr` üretir. |  |  |
| 05ea58b5 | cümle | Bu yüzden **`shared_from_this` yalnızca nesne zaten bir `std::shared_ptr` tarafından sahiplenilmişse çağrılabilir.** |  |  |
| 9d7cfd57 | cümle | Sahiplenilmemiş bir nesnede (örneğin yığında ya da `new` ile oluşturulup henüz bir `std::shared_ptr`'a verilmemiş) ya da kurucu işlevin içinde çağrılırsa `std::bad_weak_ptr` gönderilir. |  |  |
| a63ca267 | cümle | Hata göndermeden denetlemek için C++17 ile gelen `weak_from_this` kullanılır; nesnenin sahibi yoksa döndürdüğü `std::weak_ptr`'ın `expired()` sonucu `true` olur (hiç sahiplenilmemiş nesnede bu `std::weak_ptr` boştur), bu yüzden denetim `expired()` ya da `lock()` ile yapılır. |  |  |
| 4ca551ae | cümle | `class` bildiriminde `public` unutulursa kod yine derlenir, ama `std::shared_ptr` kurucusu tabanı göremediği için `std::weak_ptr` doldurulmaz ve `shared_from_this` C++17'den itibaren çalışma zamanında `std::bad_weak_ptr` gönderir. |  |  |
| dc58e42d | not | Standart Notu — C++17 |  |  |
| 38c49d5c | cümle | **C++17 öncesi:** Sahiplenilmemiş bir nesnede `shared_from_this` çağırmak tanımsız davranıştı. |  |  |
| 573338fd | cümle | **C++17 ile:** `std::bad_weak_ptr` gönderilir. |  |  |
| 54f39970 | cümle | **Neden değişti:** C++17, taban sınıfın tuttuğu `std::weak_ptr`'ın ne zaman doldurulacağını kesinleştirdi. |  |  |
| 6e299d9b | cümle | Sahiplenilmemiş nesnede bu `std::weak_ptr` boş kalır ve `shared_from_this`, süresi dolmuş bir `std::weak_ptr`'dan `std::shared_ptr` kurmakla aynı sonucu verir. |  |  |
| 88fdc611 | atıf | Cilt I, Kısım 25 |  |  |
| 2e2c4409 | atıf | Cilt II, Kısım 12.8 |  |  |
| 9cc198c3 | atıf | Cilt II, Kısım 6.8 |  |  |
| 5222414c | atıf | Cilt II, Kısım 14.3 |  |  |
| ece7f213 | atıf | Cilt I, Kısım 25.3 |  |  |
| 3e5d909b | atıf | Cilt I, Kısım 25.4 |  |  |
| bdf285aa | atıf | Cilt I, Kısım 17.7 |  |  |
| 45b7e725 | atıf | Cilt I, Kısım 25.5 |  |  |
| 5ff65e9e | atıf | Cilt II, Kısım 6.13 |  |  |
| fbcae5fb | başlık | 17.9 Özel silici, kontrol bloğu ve `enable_shared_from_this`; Özel silici; Kontrol bloğu; `enable_shared_from_this` |  |  |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

## İkinci göz

## Akıcılık notları
