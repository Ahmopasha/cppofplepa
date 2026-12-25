# Tam denetim — Cilt II Kısım 17

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-16-17)

`gecisler/cilt-2-ileri/kisim-16-17.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6d1cbfb3 | cümle | Bu bölüm nesnelerin bellekteki varlığını ele alıyor: belleğin nasıl ayrılıp geri verildiği, statik ömürlü nesnelerin hangi sırayla hayata geldiği, geçici nesnelerin ömrünün hangi durumlarda uzamadığı ve nesnelerin bellekte nasıl hizalandığı. | Kısmın içeriği karşılıyor: ayırma/geri verme 17.1–17.4, statik sıra 17.5, ömrün uzamadığı durumlar 17.6, hizalama 17.8. Not: kısmın son alt başlığı 17.9 (özel silici, kontrol bloğu, enable_shared_from_this) listede anılmıyor; cümle liste tamdır demediği için sorun sayılmadı. | uygun |
| b4cc606a | cümle | Kısım 15.10'da sözü edilen ayırıcı arayüzü de burada, 17.7'de. | 15.10'un son paragrafı ayırıcının sağlaması gereken arayüzü 17.7'ye bırakıyor; 17.7'nin ikinci paragrafı asgari arayüzü veriyor. | uygun |
| ab50c7de | atıf | Cilt II, Kısım 15.10 | Cilt II 15.10 'Ayırıcı darboğazı' açıldı; ayırıcı arayüzü orada anılıyor. | uygun |

## Kısım 17 — Nesne Ömrü ve Bellek Yönetimi

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b1f3d253 | atıf | Cilt II, Kısım 17 | Cilt II Kısım 17 vardır; başlık dosyadakiyle aynı. | uygun |
| 2108002b | başlık | Kısım 17 — Nesne Ömrü ve Bellek Yönetimi | Başlık kısmın içeriğine uyuyor; sözlüğe aykırı terim yok. | uygun |

## 17.1 `new` ifadesi ile `operator new` farkı

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-01-new-ifadesi-ile-operator-new-farki.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 94901da0 | cümle | Cilt I Kısım 15.2'de `new` ifadesinin iki iş yaptığı söylenmişti: bellek ayırmak ve nesneyi hayata getirmek. | Cilt I 15.2: '`new` iki iş yapar: bellek ayırır ve nesneyi hayata getirir.' Standartla da uyumlu: [expr.new]/11, /23. | uygun |
| 2b791d07 | cümle | Bu iki işin **ayrı ayrı** özelleştirilebilir olması, bölümün konusudur. | Ayırma adımı sınıf düzeyinde ([class.free]/1, [expr.new]/12) ya da global yerine koymayla ([replacement.functions]/2) değiştirilebilir; ilk değer verme ayrı adımdır ve kurucu işlevindir ([expr.new]/23). | doğru |
| ceb33bea | tablo | Yazım: `new T`; Ne yapar: *new ifadesi* — bellek ayırır **ve** kurucu işlevi çağırır | [expr.new]/11 (ayırma), /23 (ilk değer verme). Kurucu işlev yalnızca sınıf türünde çağrılır; `new int` için çağrılacak kurucu yoktur. Cilt I 15.2 bu ayrımı yaptığı için tablodaki kısaltma yanıltıcı sayılmadı. | doğru |
| 0c0a8df5 | tablo | Yazım: `operator new`; Ne yapar: Yalnızca ham bellek ayırır; kurucu işlev çağırmaz | [new.delete.single]/1, /3: yalnızca uygun hizalı bellek döndürür; ilk değer verme new ifadesinin işidir ([expr.new]/23). Örtülü nesne oluşturma ([intro.object]/13) kurucu işlev çağırmaz. | doğru |
| 7003766f | cümle | `operator new`, imzası `void* operator new(std::size_t)` olan sıradan bir fonksiyondur. | Hafif: tek imza varmış gibi yazılmış; kök neden bca32a73'te (hizalamalı biçim, [new.delete.single]/1, [expr.new]/19). | eksik |
| bca32a73 | cümle | `new` ifadesi arka planda onu çağırır. | 'Onu', yani `operator new(std::size_t)`'yi, her zaman çağırmaz: `new T[n]` `operator new[]`'i çağırır ([expr.new]/11), varsayılandan katı hizalı türde C++17'den beri `operator new(std::size_t, std::align_val_t)` seçilir ([expr.new]/19, [new.delete.single]/1; testte de böyle), sınıfın kendi sürümü varsa o seçilir (/12), değiştirilebilir global fonksiyona yapılan çağrı ise gerçeklemece atlanabilir (/13). Hizalamalı biçim kitabın hiçbir yerinde geçmiyor. 'Kural olarak' ve öteki biçimlere bir cümle yeter. | eksik |
| 90bb7416 | cümle | `std::malloc`'a benzer, ama ondan başlıca üç farkı vardır: ayırma başarısız olursa, kurulu bir *new handler* varsa onu çağırıp yeniden dener; new handler yoksa boş gösterici döndürmez, `std::bad_alloc` gönderir (bkz. Kısım 17.4); program da kendi tanımıyla onun yerini alabilir. | [new.delete.single]/3 (null döndürmez, bad_alloc), /4.1–4.4 (döngü, handler varsa çağrılır, yoksa bad_alloc), /2 ve [replacement.functions]/2 (yerine koyma). malloc'un yerine tanım koymaya izin yok: [extern.names]. Handler geri dönerse yeniden dener; ayrıntı 17.4'te. Test t7: handler yokken doğrudan bad_alloc. | doğru |
| 8a318d10 | cümle | Aynı şekilde `delete` ifadesi önce sonlandırıcı işlevi çağırır, sonra bir `operator delete` fonksiyonunu çağırır: `void operator delete(void*)` ya da boyutu da alan `void operator delete(void*, std::size_t)`. | Sıra doğru ([expr.delete]/6, /7.1) ama iki imzalık liste eksik: varsayılandan katı hizalı türde `std::align_val_t` alan biçimler yeğlenir ([expr.delete]/10.2, [new.delete.single] bildirimleri, C++17; test t2: `alignas(128)` türde bu biçim çağrıldı). Sonlandırıcı işlev yalnızca sınıf türünde çağrılır ('if any'); ayrıca C++20'nin destroying operator delete'i seçilirse delete ifadesi sonlandırıcı işlevi hiç çağırmaz (/6; test t3). İkinci ve üçüncü nokta tek başına sorun sayılmazdı. | eksik |
| 95afb0f3 | cümle | Global boyutlu biçim C++14'ten itibaren vardır. | N4140 (C++14) [new.delete.single] `operator delete(void*, std::size_t)` bildirimini içeriyor, N3337 (C++11) içermiyor. | doğru |
| b670f04e | cümle | Global fonksiyonlarda, tür tamsa tek nesne silinirken boyutlu biçim seçilir; dizi silmede (`operator delete[]` biçimleri arasında) bu, elemanlar trivial olmayan sonlandırıcı işlevli bir sınıf türündense geçerlidir. | İçerik doğru: [expr.delete]/10.5 (tür tamamlanmışsa; dizide ayrıca trivial olmayan sonlandırıcı işlevli sınıf türü ya da onun dizisi). Sorun terimde: 'tür tamsa' yerine sözlükteki karşılık 'tamamlanmış tür' (Cilt I 2.6) kullanılmalı. | biçim |
| 007daafe | cümle | Diğer durumlarda (ör. bir `int` dizisinin `delete[]` ile silinmesi) hangisinin seçileceği belirtilmemiştir. | [expr.delete]/10.6: geri kalan durumlarda size_t'li biçimin seçilip seçilmeyeceği belirtilmemiştir; int dizisi /10.5'e girmez. CWG 1788 ve 2248 ile aynı yönde. CWG 2805 hâlâ açık, metni değiştirmiyor. | doğru |
| 898a19c8 | cümle | Sınıf düzeyindeki biçimler için bkz. Kısım 17.2. | 17.2 sınıf düzeyindeki iki biçimi ve hangisinin seçileceğini anlatıyor. | uygun |
| 5923760f | atıf | Cilt I, Kısım 15.2 | Cilt I 15.2 açıldı; new'ün iki işi orada anlatılıyor. | uygun |
| 51635450 | atıf | Cilt II, Kısım 17.4 | 17.4 açıldı; new handler döngüsü ve std::bad_alloc orada anlatılıyor. | uygun |
| 5855cbcd | atıf | Cilt II, Kısım 17.2 | 17.2 açıldı; sınıf düzeyindeki operator new/delete biçimleri orada. | uygun |
| cd52812d | başlık | 17.1 `new` ifadesi ile `operator new` farkı; tablo: Yazım / Ne yapar | Başlık ve tablo başlıkları içeriğe uyuyor. 'tür tamsa' sorunu b670f04e'de yazıldı. | uygun |

## 17.2 Sınıf düzeyinde *overloading*

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-02-sinif-duzeyinde-overloading.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c38dc073 | cümle | Bir sınıf, kendi nesneleri için bellek ayırma biçimini değiştirebilir. | [class.free]/1, [expr.new]/11 (Not 7) ve /12: sınıf kendi ayırma/bırakma fonksiyonlarını bildirebilir; new ifadesi adı önce sınıfın kapsamında arar. | doğru |
| 88b506e3 | kod | 14 satır, ilki: `class Myclass {` | İki derleyicide derlendi, çalıştı: '1 bayt isteniyor' (t1). Başarısızlıkta null yerine bad_alloc göndermesi [basic.stc.dynamic.allocation]/4'e uygun. Not: bu sınıf new handler'ı çağırmaz (bkz. d65478b9). | uygun |
| 059b60f0 | cümle | Üç nokta önemlidir. | İddia yok; ardından üç madde geliyor. | uygun |
| 6f507c85 | cümle | **Bu fonksiyonlar örtülü olarak `static`'tir.** `static` yazmasanız da öyledirler; `operator new` nesne henüz yokken, `operator delete` ise nesne yok edildikten sonra çağrıldığı için `this` göstericileri olamaz. | Hafif: static oluşu doğru ([class.free]/1, /3). Verilen gerekçe C++20'den beri istisnalı: destroying operator delete nesne yaşarken çağrılır, sonlandırıcı işlevi kendisi çağırır ve yine static'tir ([basic.stc.dynamic.deallocation]/2-3, [expr.delete]/6). Gerekçe standartta yazmıyor. | eksik |
| 05ca5fc0 | cümle | **İkisi eşleştirilmelidir.** Yalnızca `operator new`'u *overload* edip `operator delete`'i etmezseniz, hem `delete` ifadesi hem de kurucu işlev hata gönderdiğinde yapılan temizlik global `operator delete`'i çağırır. | delete: [expr.delete]/9.2 (sınıfta bulunamazsa global kapsam). Kurucu hatası: [expr.new]/26–28 (yerleştirmesiz ayırmada olağan bırakma araması, sınıfta yoksa global). Test t2: iki durumda da global operator delete çağrıldı. | doğru |
| e3c8300d | cümle | Örnekteki gibi bellek `std::malloc` ile ayrılmışsa bu, eşleşmeyen ayırma ve bırakmadır; tanımsız davranıştır. | [new.delete.single]/10: operator delete'e verilen gösterici null değilse operator new'dan gelmiş olmalı (önkoşul); önkoşulun çiğnenmesi tanımsız davranıştır ([structure.specifications]/3.3). [expr.delete]/11 Not 8 aynısını söylüyor. | doğru |
| 28812590 | cümle | **Dizi biçimleri ayrıdır.** `operator new[]` ve `operator delete[]` ayrıca *overload* edilmelidir. | [expr.new]/11–12 ve [class.free]/2 örneği: `new D1[i]` global `operator new[]`'i çağırır; sınıftaki `operator new` dizide kullanılmaz. Test t1: `new Myclass[3]` sınıfın sürümünü çağırmadı. | doğru |
| 06818804 | cümle | Sınıf düzeyindeki `operator delete`, boyut bilgisini ikinci parametre olarak da alabilir: | [basic.stc.dynamic.deallocation]/3: olağan bırakma fonksiyonu isteğe bağlı std::size_t parametresi alabilir; [class.free]/3 örneği. | doğru |
| 058e3b78 | kod | 1 satır, ilki: `static void operator delete(void* p, std::size_t n) noexcept;` | Sınıf içinde derlendi (t1); bildirim [basic.stc.dynamic.deallocation]/3'e uygun. | uygun |
| a5ac30e9 | cümle | Sınıfta yalnızca bu biçim varsa `delete` ifadesi nesnenin boyutunu ona geçirir; ayırıcının boyutu ayrıca saklamasına gerek kalmaz. | [expr.delete]/10.3 (tek fonksiyon kalırsa o seçilir) ve /11 (silinen nesnenin boyutu argüman olarak geçer). Test t1: 28 baytlık sınıfta 28 geldi. Boyutu saklama gereği cümlesi bundan çıkan doğru bir sonuç. | doğru |
| 71766b87 | cümle | İki biçim birlikte bildirilirse boyutsuz olan seçilir. | [expr.delete]/10.4: sınıf kapsamındaysa std::size_t parametresi olmayan seçilir. Test t1: 'boyutsuz'. CWG 2805 (açık) bu kuralı değiştirmedi. | doğru |
| 946700e7 | cümle | Kullanım alanı, çok sayıda küçük nesne üreten sınıflarda havuz ayırıcı kurmaktır. | Kullanım önerisi; normatif iddia yok. Terim tanıtımı için bkz. 99d72d83. | uygun |
| 2e9c0c50 | cümle | Havuz ayırıcı bir kez büyük bir blok alıp onu aynı boyutlu parçalara böler. | Genel kavram açıklaması, standart hükmü değil. Not: 'bir kez' en basit havuzu anlatır; standardın havuz kaynakları tükenince yeni parça alır ([mem.res.pool.overview]/1.3). | uygun |
| 99d72d83 | başlık | 17.2 Sınıf düzeyinde *overloading* | 'Havuz ayırıcı' ilk kez burada geçiyor ama İngilizcesiyle (pool allocator) tanıtılmamış, terim_sozlugu.md'de de yok (BAKIM.md, 'Terimler' kuralı). Başlığın kendisi (*overloading*) sözlüğe uygun. | biçim |

## 17.3 `placement new`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-03-placement-new.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a3ebbbe5 | cümle | Bellek **ayırmadan**, verilen adreste nesne oluşturur. | Yalnızca `operator new(std::size_t, void*)` kullanan biçim için doğru ([new.delete.placement]/2–3). Standartta placement new, new-placement yazımını kullanan her new ifadesinin adıdır ([expr.new]/18); Cilt I 15.4'teki `new (std::nothrow) int[...]` da böyledir ve bellek ayırır ([new.delete.single]/5). Metin aynı yazımın iki farklı işi olduğunu söylemiyor. Önemi düşük. | eksik |
| a9380721 | kod | 3 satır, ilki: `#include <new>` | Satır tek başına derlenir (<new> gerekli). Ama 17.2'deki Myclass ile kullanılırsa sentaks hatasıdır: sınıftaki operator new(std::size_t) global placement biçimini gizler ([expr.new]/12, [class.free]/2 örneği); 17.2 de 17.3 de bunu söylemiyor. Test 1. | sorun |
| 1434c226 | cümle | `new` anahtar sözcüğünden sonra parantez içinde adres verilir. | [expr.new]/1 söz dizimi: `new new-placement ...`; bu biçimde parantezdeki ifade adres olarak operator new'a ek argüman geçer (/18–19). Adres dışındaki argümanlar için bkz. a3ebbbe5. Sınıfın kendi operator new'u varken satırın derlenmemesi a9380721'de. | doğru |
| 800e2426 | cümle | Bellek ayırma adımı atlanır; yalnızca kurucu işlev çağrılır. | Ayırma fonksiyonu çağrısı atlanmaz: new ifadesi `operator new(std::size_t, void*)`'yi çağırır, bu fonksiyon verilen adresi döndürür ve başka bir şey yapmaz ([expr.new]/18–19, [new.delete.placement]/2–3). 'Yalnızca kurucu işlev çağrılır' bu yüzden yanlış genelleme; 17.1'in new ifadesi / operator new ayrımıyla da çelişiyor ve `<new>`'in neden gerektiğini gizliyor. | eksik |
| bd474828 | cümle | **Sonlandırıcı işlevi elle çağırmanız gerekir.** `delete` yazamazsınız, çünkü ortada `operator new` ile ayrılmış bellek yoktur: | Yaptırım söylenmemiş: `delete p` derlenir, sonucu tanımsız davranıştır ([new.delete.single]/10 önkoşulu, [structure.specifications]/3.3); 'yazamazsınız' kitabın başka yerlerinde (Cilt II 1.2.2, 4.11) sentaks hatası için kullanılıyor. Gerekçe yalnızca bu tampon için geçerli: [new.delete.placement]/4'ün örneğinde bellek `operator new`'dan gelir ve orada `delete` geçerlidir. Sonlandırıcı işlevi çağırmak da dilin zorunluluğu değildir ([basic.life]/5); çağrılmazsa nesnenin kaynakları geri verilmez. | eksik |
| e1f433b8 | kod | 1 satır, ilki: `p->~Myclass();      // yıkımı elle yapın` | [class.dtor]/14 ve /16: sonlandırıcı işlev açıkça çağrılabilir; t6'da çalıştı. | uygun |
| 46a30ad2 | cümle | Kullanım alanları: kapların ayırdıkları ham bellekte eleman oluşturması, `std::optional` ve `std::variant` gibi türlerin içlerindeki nesneyi yönetmesi, gömülü sistemlerde sabit adreslere nesne yerleştirmek. | Hafif: kaplar için doğru ([allocator.traits.members]/6, [specialized.construct]/2). std::optional ve std::variant için standart yalnızca değerin nesnenin kendi belleğinde durmasını ister ([optional.optional.general]/1, [variant.variant.general]/1); nesnenin nasıl oluşturulduğunu söylemez. Gömülü sistem örneği uygulama bilgisi. | gerçekleme |
| 19ac3159 | cümle | `alignas` niteleyicisi, tamponun hizalamasının nesne için uygun olmasını sağlar; onsuz hizalama hatası oluşabilir. | İlk yarı doğru ([dcl.align]/3, /8). 'Hizalama hatası oluşabilir' yaptırımı söylemiyor: uygun hizalı olmayan bellekte nesne oluşturmak tanımsız davranıştır (CWG 2719, Haziran 2023'te DR olarak kabul, [basic.align]/1'e eklendi). 17.8 aynı örnek için 'tanımsız davranıştır' diyor; ikisi uyuşmuyor. Ayrıca 'hata' sözlükte exception karşılığı. `alignas` bir belirteçtir (alignment-specifier); 'niteleyici' sözlükte qualifier için kullanılıyor (17.8'de de aynı). | eksik |
| c9c0fbc7 | cümle | Uygulama kodunda doğrudan yazmanız nadiren gerekir. | Uygulama önerisi; normatif iddia yok. | uygun |
| 4332b464 | cümle | Kütüphane yazarken ve standart kütüphanenin kaynak kodunu okurken karşınıza çıkar. | Gözlem; normatif iddia yok. | uygun |
| 8dff41bd | başlık | 17.3 `placement new` | `placement new` (ilk geçişi Cilt I 12.9) terim_sozlugu.md'de yok; BAKIM.md 'Terimler' kuralı terimin sözlüğe eklenmesini istiyor, sözlük çevrilmeyenleri de 'çevrilmedi' diye listeliyor. | biçim |

## 17.4 `std::set_new_handler`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-04-std-set-new-handler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d65478b9 | cümle | `operator new` bellek ayıramadığında, hata göndermeden önce kurulu bir fonksiyonu çağırır. | Koşul eksik: başlangıçta kurulu handler yoktur, boş göstericidir ([set.new.handler]/3); o durumda handler çağrılmadan bad_alloc gönderilir ([new.delete.single]/4.2; test t7). Özne de geniş: döngü kütüphanenin varsayılan sürümünün davranışıdır (/4 'Default behavior'); kullanıcının yazdığı ayırma fonksiyonu handler'ı çağırabilir ama zorunda değildir ([basic.stc.dynamic.allocation]/4), 17.2'nin örneği de çağırmıyor. 17.1 koşulu söylüyor ama konunun asıl yeri burası. | eksik |
| 997e5d42 | cümle | Bu fonksiyona *new handler* denir. | [new.handler]/1: operator new isteği karşılayamayınca çağrılan handler fonksiyonunun türü new_handler'dır. | doğru |
| 507d803f | kod | 10 satır, ilki: `#include <new>` | Derlendi, 0 ile bitti (t8). Handler abort ile programı sonlandırıyor; [new.handler]/2.3'e uygun. Örnek ayırma yapmadığı için çıktı yok, metin de çıktı vaat etmiyor. | uygun |
| 139b9f76 | cümle | Mekanizma bir **döngüdür**: ayırma başarısız olursa handler çağrılır, sonra ayırma tekrar denenir. | [new.delete.single]/4.1, /4.3, /4.4: döngü; handler geri dönerse ayırma yeniden denenir. Test t7: handler üç kez çağrıldı. | doğru |
| 57285997 | cümle | Handler hiçbir şey yapmazsa döngü sonsuza gider. | Hiçbir şey yapmadan dönen handler [new.handler]/2'deki 'Required behavior'ı karşılamaz; bu durumda davranış tanımsızdır ([res.on.functions]/2.2). Metin tanımsız davranışa kesin bir sonuç (sonsuz döngü) veriyor. Döngünün yinelenmesi ([new.delete.single]/4.3) yalnızca beklenen görünümdür. | düzeltilmeli |
| a5e672fd | cümle | Bu yüzden bir handler şu üçünden birini yapmak zorundadır: kullanılabilir bellek sağlamak (önceden ayrılmış bir rezervi serbest bırakmak gibi), `std::bad_alloc` göndermek, ya da programı sonlandırmak. | Üç seçenek ve 'zorundadır' doğru ([new.handler]/2.1–2.3); ama ikincisi `std::bad_alloc` YA DA ondan türetilmiş bir sınıftır (/2.2; test t7'de türetilmiş tür gönderildi ve yakalandı). Yaptırım da yok: üçünden hiçbirini yapmayan handler tanımsız davranıştır ([res.on.functions]/2.2). | eksik |
| 414da1e7 | cümle | `std::set_new_handler`, önceki handler'ı döndürür; geçici olarak değiştirip geri koymak bu sayede mümkündür. | [set.new.handler]/2: önceki new_handler döner (ilk çağrıda boş gösterici, /3). Geri koyma bundan çıkar. | doğru |
| d029d6a9 | başlık | 17.4 `std::set_new_handler` | 'new handler' terimi metinde tanıtılıyor ama terim_sozlugu.md'de yok (BAKIM.md, 'Terimler' kuralı); 17.1'de de geçiyor. Başlığın kendisi sorunsuz. | biçim |

## 17.5 Statik ömürlü nesnelerin hayata gelme sırası

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-05-statik-omurlu-nesnelerin-hayata-gelme-sirasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 17208d9f | cümle | Cilt I Kısım 15.1'deki dört ömür kategorisinden statik olanı, iki aşamada hayata gelir. | [basic.start.static]/1-2 (N4950): statik ömürlü değişkenlerin ilk değer alması statik ve dinamik diye ikiye ayrılır; sabit ilk değer alan nesnenin tek aşamada kaldığı hemen sonraki cümlelerde söyleniyor. Dört kategori Cilt I 15.1'de var. | doğru |
| fccb1853 | cümle | **Statik ilk değer verme**, her dinamik ilk değer vermeden önce tamamlanır. | [basic.start.static]/2: 'All static initialization strongly happens before any dynamic initialization'. C++11/14 ([basic.start.init]/2), C++17 ve C++20 metinleri de aynı. Terimin İngilizcesinin verilmemesi başlık maddesinde (260561fd). | doğru |
| 4142074d | cümle | İlk değer verme işleminin tamamı (çağrılan kurucu işlev dâhil) sabit ifade olan nesneler bu yolla, **sabit ilk değer verme** *(constant initialization)* ile hayata gelir; geri kalan statik ömürlü nesneler de bu aşamada sıfırla ilk değer alır; buna **sıfırla ilk değer verme** *(zero-initialization)* denir. | [basic.start.static]/2 ve [expr.const]/2: ilk değer vermenin tam ifadesi sabit ifadeyse (constexpr kurucu işlev çağrısı dahil) sabit ilk değer verme; yapılmıyorsa sıfırla ilk değer verme; ikisi birlikte statik ilk değer verme. Literal olmayan sınıflara tanınan izin atlanmış, yanıltmıyor. CWG 2909 (DR, 2024-11) bu cümleyi değiştirmiyor. | doğru |
| f81080f8 | cümle | **Dinamik ilk değer verme**, statik ilk değer verme dışında kalan her ilk değer vermedir. | [basic.start.static]/2: 'all other initialization is dynamic initialization'. Terimin İngilizcesinin verilmemesi başlık maddesinde (260561fd). | doğru |
| 633ad7a0 | cümle | Sabit ifade olmayan bir ilk değer verme gerektiren nesneler bu aşamaya kalır. | [basic.start.static]/2 ve [expr.const]/2; gerçeklemenin erkene alma izni sonraki cümlede veriliyor. | doğru |
| 522a0abb | cümle | Ancak gerçekleme, belirli koşullar sağlanıyorsa böyle bir ilk değer vermeyi de statik olarak yapabilir. | [basic.start.static]/3: iki koşul (3.1, 3.2) sağlanıyorsa gerçeklemeye izin var; cümle koşulların varlığını söylüyor. | doğru |
| 0bd6db50 | cümle | Blok dışındaki, `inline` olmayan bir değişkende dinamik ilk değer vermenin `main`'in ilk deyiminden önce mi yapılacağı, yoksa ertelenip mi yapılacağı gerçeklemeye bağlıdır; ertelenirse, aynı çeviri biriminde tanımlı, `inline` olmayan bir fonksiyonun ya da değişkenin ilk değer verme dışındaki ilk **ODR kullanımı** *(odr-use)* gerçekleşmeden önce yapılır (ODR için bkz. Cilt I, Kısım 2.7). | [basic.start.dynamic]/5: blok dışı, inline olmayan, statik ömürlü değişken; main'in ilk deyiminden önce mi ertelenir mi 'implementation-defined'; ertelenirse aynı çeviri biriminde tanımlı inline olmayan herhangi bir fonksiyon ya da değişkenin 'non-initialization odr-use'undan önce. N4950 sonrası DR'ler (CWG 2684) yalnızca thread_local'i (/7) değiştiriyor. | doğru |
| 335996f1 | cümle | Blok dışındaki statik ya da iş parçacığı ömürlü bir değişkenin ilk değer verilmesinden (doğrudan ya da dolaylı) kaynaklanan kullanımlar bu garantiye girmez. | [basic.start.dynamic]/4: 'odr-use not caused directly or indirectly by the initialization of a non-block static or thread storage duration variable'. | doğru |
| 89bbac44 | kod | 3 satır, ilki: `int oku();` | a sabit ifadeyle, b sabit ifade olmayan çağrıyla ilk değer alıyor; yorumlar [basic.start.static]/2'ye uygun. clang++ ve g++-16 ile C++23'te derlendi (t5.cpp). | uygun |
| aac7c5bc | cümle | Sorun ikincisindedir. | Geçiş cümlesi; ayrı bir dil iddiası yok. | uygun |
| 7e58f31d | cümle | **Aynı çeviri birimindeki** nesnelerin sırası tanımlıdır: tanım sırasına göre hayata gelirler. | Kural yalnızca blok dışındaki değişkenler içindir ([basic.start.dynamic]/1 ve /3: 'non-block variable'). Aynı çeviri birimindeki yerel static nesneler tanım sırasına değil, denetimin bildirimden ilk geçişine göre ilk değer alır ([stmt.dcl]/3); ayrıntılı istisna listesinde (sırasız, kısmen sıralı, 'geri kalanlar sıralı') bunlar anılmadığı için sıralı sayılıyor. Test t6.cpp: önce tanımlanan yerel static, sonra tanımlanan blok dışı nesneden sonra kuruldu. Hafif: 'blok dışındaki' eklenmesi yeter; çözüm başlığı altında yerel static kuralı ayrıca anlatılıyor. | eksik |
| f1f7e58a | cümle | Şablonların örneklenmiş özelleştirmeleri (sınıf şablonlarının statik veri elemanları ve değişken şablonları) bu kuralın dışındadır; bunlar **sırasızdır** *(unordered)*; sıraları garanti edilmez. | [basic.start.dynamic]/1: 'unordered if the variable is an implicitly or explicitly instantiated specialization'; /3.3: aralarındaki sıra indeterminately sequenced (iş parçacığı varsa 3.2). | doğru |
| 928ea90f | cümle | Örneklenmiş özelleştirme olmayan `inline` değişkenler (açık özelleştirmeler dâhil) ise yalnızca **kısmen sıralıdır** *(partially-ordered)*; geri kalanlar **sıralıdır** *(ordered)*. | İddia doğru: [basic.start.dynamic]/1 ve Note 1 (inline olmayan açık özelleştirme sıralıdır, inline olan kısmen sıralı). Terim sorunu: 'açık özelleştirme' sözlükte yok; explicit specialization'ın karşılığı 'tam özelleştirme' (terim_sozlugu.md, Cilt II 4.3) ve kitapta başka her yerde o kullanılıyor. | biçim |
| 7f5b1448 | cümle | Örneğin bir başlıkta tanımlı `inline` değişken, o başlığı içeren çeviri biriminde ondan sonra tanımlanan sıralı değişkenlerden önce hayata gelir. | [basic.start.dynamic]/3.1: V kısmen sıralı, W sırasız değil, W'nin her tanımından önce V'nin bir tanımı var -> V önce ilk değer alır. Başlıktaki inline değişken ile aynı birimde sonra tanımlanan sıralı değişken bu koşulu sağlar. | doğru |
| 3648f1bf | cümle | Aralarında **arayüz bağımlılığı** *(interface dependency)* (modül içe aktarma) olmayan **farklı çeviri birimlerindeki** nesnelerin sırası ise belirtilmemiştir; bkz. Cilt I Kısım 2.5. | [basic.start.dynamic]/2.2 (arayüz bağımlılığı) ve /3.1-3.3: bağımlılık yoksa indeterminately sequenced; hangisinin önce olduğu belirtilmemiş ([intro.execution]/8). Arayüz bağımlılığının içe aktarmayla tanımı [module.import]/10. | doğru |
| ea23ba20 | cümle | Bir nesnenin kurucu işlevi, başka bir çeviri birimindeki, ilk değeri henüz verilmemiş bir nesneye erişirse sonuç o nesnenin türüne bağlıdır: kurucu işlevi henüz çalışmamış bir sınıf nesnesine erişim tanımsız davranıştır; skaler bir nesnede ise sıfır değeri okunabilir; gerçekleme o nesnenin ilk değerini statik olarak vermişse son değeri de okunabilir. | Skaler kısmı [basic.start.static]/3 Note 2'ye uygun. Sınıf kısmı standarttan geniş: [class.cdtor]/1 tanımsız davranışı yalnızca sıradan olmayan (non-trivial) kurucu işlevi olan nesne için söyler; aynı paragrafın örneğinde kurucu işlevi başlamadan sıradan bir sınıf nesnesinin veri elemanına erişmek geçerlidir ('int* p3 = &xobj.i; // OK, X is a trivial class'). Hafif: 'sıradan olmayan kurucu işlevi henüz çalışmamış' denmeli. | eksik |
| fa7ba0ea | cümle | Hangisinin okunacağı belirtilmemiştir. | [basic.start.static]/3 Note 2: 'it is unspecified whether the value of obj2 used will be the value of the fully initialized obj2 ... or merely zero-initialized'. | doğru |
| c1d30978 | cümle | Bu duruma İngilizcede *static initialization order fiasco* denir. | Yerleşik ad; standart terimi değil, cümle de öyle demiyor. isocpp.org C++ FAQ (ctors) aynı adı kullanıyor. | doğru |
| 4d29ff33 | cümle | Üç çözüm vardır. | Sunuş cümlesi. Not: kapalı liste gibi okunursa eksik; aynı bölümde anlatılan arayüz bağımlılığı (modül) ve başlıktaki inline değişken de sırayı belirler. 'Üç yaygın çözüm' daha güvenli olur. | uygun |
| 09805cff | cümle | **Sabit ifadeyle ilk değer verin.** `constexpr` veya `constinit` kullanarak nesneyi statik ilk değer verme aşamasına taşırsanız sorun ortadan kalkar (bkz. Kısım 18.4). | [dcl.constinit]/2 (dinamik ilk değer verme sentaks hatası) ve [dcl.constexpr]/6 (ilk değer verme sabit ifade olmalı); ikisi de statik aşamayı garanti eder, [basic.start.static]/2 gereği her dinamik ilk değer vermeden önce biter. Yalnızca hayata gelme sorununu çözer, yok edilme sırasını değil; o konu bölümün sonunda. | doğru |
| e4462c24 | cümle | **Nesneyi fonksiyon içine taşıyın.** Dinamik ilk değer alan yerel `static` nesneler, denetim bildirimden ilk kez geçtiğinde hayata gelir; sıra, erişim sırasına bağlanmış olur. | [stmt.dcl]/3: 'performed the first time control passes through its declaration'. | doğru |
| f5bfefdd | kod | 5 satır, ilki: `Ayarlar& ayarlar()` | [stmt.dcl]/3; bağlamdaki Ayarlar tanımıyla iki derleyicide derlendi (t5.cpp). Yorum doğru. | uygun |
| 15454c85 | cümle | Buna *Meyers singleton* denir (*Singleton* kalıbı: Kısım 14.9). | Yerleşik ad (standart terimi değil); Kısım 14.9 aynı adla aynı biçimi veriyor ve Singleton kalıbını anlatıyor. | doğru |
| c2284ac2 | cümle | C++11'den itibaren bu ilk değer verme **iş parçacığı güvenlidir**: ilk değer verme sürerken başka bir iş parçacığı bildirime ulaşırsa, ilk değer verme bitene kadar bekler. | C++11 [stmt.dcl]/4 (N3337) ve C++23 [stmt.dcl]/3: 'the concurrent execution shall wait for completion of the initialization'. C++98'de iş parçacığı kavramı yok, 'C++11'den itibaren' doğru. | doğru |
| 6f1ea1c7 | cümle | Her nesne için ayrı ayrı bir kez yapılacak işlerde `std::call_once` kullanılır (Kısım 15.11). | [thread.once.callonce]/2 (bayrak başına bir kez) ve /5 Example 1'deki 'object flag, member function' (veri elemanı once_flag). Kısım 15.11'de örneği var. | doğru |
| 8fe07494 | cümle | **Nifty Counter deyimini kullanın.** Nesnenin gerçekten global olması gerekiyorsa, Kısım 14.5'teki deyim uygulanır. | Öneri cümlesi; Kısım 14.5'te Nifty Counter başlığı deyimi anlatıyor. | uygun |
| 1b75316c | cümle | Standart, `std::cout` ve öteki akım nesneleri için de benzer bir davranış ister; ayrıntısı Kısım 14.5'tedir. | [iostream.objects.overview]/3 ve /5: ilk ios_base::Init nesnesi kurulurken ya da daha önce, her durumda main'in gövdesinden önce kurulur; <iostream> statik ömürlü bir Init nesnesi tanımlıyormuş gibi davranır. Ayrıntı 14.5'te var. ('Öteki standart akım nesneleri' demek daha açık olurdu.) | doğru |
| 39f70c09 | cümle | Hayatın sonlanma sırası, hayata gelme sırasının tersidir. | Genel kural doğru ([basic.start.term]/3) ama istisnasız yazılmış: 'If an object is initialized statically, the object is destroyed in the same order as if the object was dynamically initialized'. Statik ilk değer alan nesne önce hayata gelir ama yok edilme sırası tanım yerindeki dinamik ilk değer almış gibi belirlenir. Test t1.cpp (clang++, g++-16): 'D x{oku()}; constinit D y;' -> y x'ten önce ilk değer alır, yine de önce y yok edilir. Bölüm constinit'i çözüm diye önerdiği için önemli. Ayrıca CWG 2929 (2025-11'de DR kabul edildi): sabit yok edilmesi (constant destruction) olan nesneler bütün ötekilerden sonra yok edilir. | eksik |
| 24188284 | cümle | Aynı belirsizlik orada da geçerlidir; bir sonlandırıcı işlev, çoktan yok edilmiş bir global nesneye erişebilir. | Hafif: yok edilmiş nesneye erişmenin tanımsız davranış olduğu ([basic.life]/7) söylenmiyor; yukarıdaki skaler örneği 'belirtilmemiş değer' sonucunu çağrıştırıyor. CWG 2929 için bkz. 39f70c09. | eksik |
| 78c1c787 | atıf | Cilt I, Kısım 15.1 | 15.1 dört ömür kategorisini tabloyla anlatıyor ve 17.5'e gönderiyor. | uygun |
| 3068038e | atıf | Cilt I, Kısım 2.7 | 2.7 One Definition Rule'u anlatıyor; atıf yalnızca ODR için verilmiş. | uygun |
| 83ac50c3 | atıf | Cilt I, Kısım 2.5 | 2.5'te belirtilmemiş davranış tanımlı. | uygun |
| 8e25d2d7 | atıf | Cilt II, Kısım 18.4 | 18.4 constinit'i ve constexpr ile farkını anlatıyor. | uygun |
| 10f54778 | atıf | Cilt II, Kısım 14.9 | 14.9'da Singleton başlığı var, Meyers singleton da örnekleniyor. | uygun |
| 88187e11 | atıf | Cilt II, Kısım 15.11 | 15.11 std::call_once'ı ve her nesne için ayrı bayrağı (Rapor örneği) anlatıyor. | uygun |
| d13c9526 | atıf | Cilt II, Kısım 14.5 | 14.5'te hem Nifty Counter hem akım nesnelerinin ios_base::Init davranışı anlatılıyor. | uygun |
| 260561fd | başlık | 17.5 Statik ömürlü nesnelerin hayata gelme sırası | İki terim sorunu: (1) 'Statik ilk değer verme' (static initialization) ve 'dinamik ilk değer verme' (dynamic initialization) burada kalın yazılıp tanımlanıyor ama İngilizceleri verilmiyor; kitabın hiçbir yerinde tanıtılmamışlar ve terim_sozlugu.md'de de yoklar (18.4 tanım için buraya gönderiyor). (2) 'açık özelleştirme' yerine sözlükteki 'tam özelleştirme' yazılmalı (madde 928ea90f). Öteki yeni terimler sözlüğe uygun tanıtılmış. | sorun |

## 17.6 Ömrün uzatılmasının iki istisnası

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-06-omrun-uzatilmasinin-iki-istisnasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 795a0c37 | cümle | Cilt I Kısım 8.3'te, `const` bir referansa bağlanan geçici nesnenin ömrünün referans kadar uzadığı söylenmiş, iki istisnası kural olarak verilmişti. | 8.3 'en sık karşılaşılan iki istisnası' diyor ve uzatmayı const T& ile birlikte T&& için de söylüyor; buradaki özet ikisini de düşürüp istisnaları iki taneymiş gibi gösteriyor. N4950 [class.temporary]/6 dört istisna sayar: 6.9 fonksiyon çağrısında referans parametre, 6.10 parantezli bileşik tür ilk değer vermesi, 6.11 return, 6.12 new ilk değeri. | eksik |
| def3fe95 | cümle | Gerekçeleri şunlardır. | Geçiş cümlesi. (Verilen gerekçelerin standartta olmadığı 9b103563 ve cfe11aaf maddelerinde.) | uygun |
| b3839e71 | cümle | **Fonksiyondan döndürülen referans için geçerli değildir.** | [class.temporary]/6.11: return deyiminde dönen değere bağlanan geçici nesnenin ömrü uzamaz. C++11'den beri aynı. | doğru |
| 916dbab0 | kod | 4 satır, ilki: `const std::string& bozuk()` | [class.temporary]/6.11; yorum doğru. C++23'te sentaks hatası değil, iki derleyici de uyarıyla derledi (t5.cpp). C++26'daki P2748 ufkun dışında. | uygun |
| b49a49e3 | cümle | Uzatma, referansın **bağlandığı kapsamla** sınırlıdır. | Uzatma kapsamla değil referansın ömrüyle sınırlıdır: [class.temporary]/6 'persists for the lifetime of the reference'; /9 örneğinde geçici nesne cr'nin ömrünün, yani programın sonunda yok edilir. Karşı örnek (t2.cpp, iki derleyici): fonksiyon içindeki 'static const S& r = S{...};' geçici nesneyi kapsam kapandıktan sonra program sonuna kadar yaşatır. Bu cümle return istisnasının gerekçesi olarak da standartta yok. | düzeltilmeli |
| c30a6af1 | cümle | Referans fonksiyondan döndüğünde o kapsam kapanır ve geçici nesne yok edilir; çağırana bir *dangling reference* döner. | Sonuç (dangling reference) doğru, zamanlama ve neden yanlış: geçici nesne kapsam kapandığı için değil, return deyimindeki tam ifadenin sonunda yok edilir ([class.temporary]/6.11); bu, yerel değişkenlerin yok edilmesinden öncedir ([stmt.return]/5). Test t2.cpp (iki derleyici): çıktı 'gecici yok', sonra 'yerel yok'. ('Fonksiyon bitene kadar' kuralı C++98 metnindeydi, C++11'den beri böyle değil.) | düzeltilmeli |
| f5e06e15 | cümle | **Kurucu işlevle ilk değer alan referans veri elemanı için geçerli değildir.** Küme parantezli bileşik tür ilk değer vermesinde ise, `new` ifadesi dışında, ömür uzar (bkz. Kısım 16.6). | Söylenenler doğru: kurucu işlev parametresi [class.temporary]/6.9; küme parantezli bileşik tür Note 6 ve Example 5; new 6.12. Eksik olan, C++20'den beri geçerli parantezli bileşik tür ilk değer vermesi: 6.10 gereği onda ömür uzamaz. 'A a{G{1}};' ile 'A a(G{1});' farkı test edildi (t3.cpp): ikincisinde geçici nesne bildirimin sonunda yok edildi. Gönderilen 16.6 parantezli biçimi öğretiyor ama bu farkı söylemiyor. | eksik |
| 91ed5fa2 | kod | 6 satır, ilki: `class Sarmal {` | [class.temporary]/6.9 ve [intro.execution]/5.4 (init-declarator tam ifadedir). Yorum doğru; t3.cpp'de geçici nesne kurucu işlev bittikten sonra, sonraki deyimden önce yok edildi. | uygun |
| 872e1cd0 | cümle | Geçici nesne, kurucu işlevin `s` parametresine bağlanır. | [dcl.init.ref]/5 ve [class.temporary]/6.9: PR-Value argüman const std::string& parametreye bağlanırken geçici nesne oluşur. | doğru |
| 00a5caf1 | cümle | Bir fonksiyon çağrısında referans parametreye bağlanan geçici nesne, çağrıyı içeren tam ifadenin sonuna kadar yaşar; burada bu, `x`'in bildiriminin sonudur. | Hafif: genel kural doğru ([class.temporary]/6.9), x'in bildirimi de öyle; ama cümle koşulsuz. C++23'te aralık tabanlı for'un aralık ifadesinde oluşan geçici nesne, referans parametreye bağlansa da döngü boyunca yaşar ([class.temporary]/7, P2718R0; N4861'de yok). Kitapta hiç geçmiyor. İkinci göz buldu. | eksik |
| f7955f3e | cümle | `r{s}` ile `r` de aynı geçici nesneye bağlanır, ama geçici nesneyi oluşturan ifadeyle değil, `s` referansı üzerinden. | [dcl.init.list]/3.9: tek elemanlı listede referans doğrudan s'nin gösterdiği nesneye bağlanır; s bir isim ifadesi olduğundan [class.temporary]/6.1-6.8'deki biçimlerden değildir. | doğru |
| a6551b90 | cümle | **Var olan bir referans üzerinden yapılan bağlama ömrü uzatmaz.** Bildirim bittiğinde geçici nesne yok olur ve `x.r` bir *dangling reference* olur; onu (ör. bir üye fonksiyonda) kullanmak tanımsız davranıştır. | [class.temporary]/6: uzatma yalnızca 6.1-6.8'deki ifadelerle elde edilen glvalue için; isim ifadesi listede yok. Ömrü bitmiş nesneye erişim ya da üye fonksiyon çağrısı [basic.life]/7 ve [class.cdtor]/1 gereği tanımsız. | doğru |
| 418b00b8 | cümle | Geçici nesneyi doğrudan ilk değer verme listesinde bağlamak ise sentaks hatasıdır: | [class.base.init]/8: 'A temporary expression bound to a reference member in a mem-initializer is ill-formed'. | doğru |
| bc628572 | kod | 5 satır, ilki: `class Bozuk {` | [class.base.init]/8 gereği sentaks hatası; yorum doğru. clang++ C++11-C++23 kiplerinin hepsinde hata verdi; g++-16 hiçbirinde bildirmedi (t4.cpp), bu gerçeklemenin eksiği, kitabı etkilemez. | uygun |
| 8cdd5327 | cümle | C++14 dahil önceki standart metinleri bu bağlamaya izin veriyor ve geçici nesneyi kurucu işlevin sonuna kadar yaşatıyordu. | N3337 ve N4140 [class.temporary]/5.1: 'persists until the constructor exits'; C++98 metninde de aynı (open-std n2356, special.html). | doğru |
| d2bbd360 | cümle | CWG 1696 sorununun C++17 metnine giren çözümüyle bağlama sentaks hatası oldu; çözüm bir **kusur raporu** *(defect report)* olduğundan eski dil kiplerine de uygulanır. | CWG 1696: durumu CD4, Kasım 2014'te DR'ye alındı; N4659 [class.base.init]/8'de var. Geriye uygulanışı cppreference'ın kusur raporu tablosunda (C++98'e uygulanmış). Standart 'kip'ten söz etmez; bu kusur raporu uzlaşımıdır. | doğru |
| 9b103563 | cümle | İkisinin ortak nedeni şudur: ömür uzatma, derleyicinin **yerel olarak** görebildiği bir bağlamda çalışır. | Standart böyle bir gerekçe vermiyor; [class.temporary]/6 hangi ifade biçimlerinde uzadığını ve dört istisnayı sayar. 'Derleyicinin görebildiği' gerçekleme sezgisi, kesin neden gibi yazılmış. Açıklama tutarlı da değil: 'new A{G{1}}', 'A a(G{1})' ve kurucu işlevin ilk değer verme listesindeki bağlama da yerel olarak görülür ama ömür uzamaz (6.10, 6.12, [class.base.init]/8). | gerçekleme |
| cfe11aaf | cümle | Fonksiyon sınırını veya nesne sınırını aştığında, geçici nesnenin ne kadar yaşaması gerektiğini belirleyemez. | 'Nesne sınırını aştığında belirleyemez' standarda ve bölümün kendi cümlesine (f5e06e15) aykırı: küme parantezli bileşik tür ilk değer vermesinde geçici nesne sınıf nesnesinin referans elemanına bağlanır ve onun ömrü kadar yaşar ([class.temporary]/6 Note 6, Example 4-5; t3.cpp). Fonksiyon sınırında da 'belirleyememe' yok: standart ömrün nerede bittiğini açıkça söyler (6.9, 6.11). | düzeltilmeli |
| 89ac6fea | cümle | **Referans türünden veri elemanı tutmaktan kaçının.** Kaçınamıyorsanız, bağlanan nesnenin sınıf nesnesinden uzun yaşadığını belgeleyin. | Tasarım önerisi; dil iddiası yok. | uygun |
| cf2562e9 | cümle | Aynı uyarı `std::string_view` ve `std::span` için de geçerlidir (bkz. Kısım 11.2). | İkisi de sahip olmadığı diziyi gösterir ([string.view.general]/1, [span.overview]/1); 11.2 'veri elemanı olarak saklamayın' uyarısını verir, 11.3 aynı uyarıyı std::span'e taşır. Atıfın eksiği 85893791 maddesinde. | doğru |
| f934777d | atıf | Cilt I, Kısım 8.3 | 8.3 ömrün uzatılmasını ve iki istisnayı anlatıyor, 17.6'ya gönderiyor. Özetin 8.3'ten ayrıldığı yer 795a0c37 maddesinde. | uygun |
| 90113c25 | atıf | Cilt II, Kısım 16.6 | 16.6 bileşik türü ve küme parantezli/parantezli ilk değer vermeyi anlatıyor; geçici nesnenin ömründen söz etmiyor. Atıf bileşik tür tanımı için yeterli; eksik bilgi f5e06e15 maddesinde. | uygun |
| 85893791 | atıf | Cilt II, Kısım 11.2 | Atıf std::string_view ve std::span için tek yer olarak 11.2'yi gösteriyor; 11.2'de std::span hiç geçmiyor, onun ömür uyarısı 11.3'te. 'Kısım 11.2 ve 11.3' olmalı (Kısım 8.4 öyle yazıyor). Hafif. | sorun |
| 3b33b684 | başlık | 17.6 Ömrün uzatılmasının iki istisnası | Terimler sözlüğe uygun (ömrün uzatılması, bileşik tür, dangling reference, tam ifade); 'kusur raporu' ilk geçtiği yerde tanıtılmış. Başlıktaki 'iki istisna' sayısının sorunu 795a0c37 maddesinde. | uygun |

## 17.7 `std::allocator`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-07-std-allocator.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e39b408d | cümle | Kapların bellek ayırma biçimini değiştirmeye yarayan ilke sınıfıdır. | Özne yanlış: başlığa göre cümlenin öznesi `std::allocator`. Oysa `std::allocator` kapların varsayılan ayırıcısıdır ([default.allocator], [vector.overview] `class Allocator = allocator<T>`) ve belleği `::operator new` ile alır ([allocator.members]/5); ayırma biçimini değiştirmez. Değiştirmeye yarayan, kabın `Allocator` şablon parametresi ve oraya verilen, ayırıcı gereksinimlerini sağlayan başka bir türdür ([allocator.requirements.general]/1). `std::allocator`'ın varsayılan ayırıcı olduğu dosyada hiç söylenmiyor. | düzeltilmeli |
| 53b65d84 | cümle | 17.2'deki `operator new` *overload*'undan farkı, **kap düzeyinde** çalışmasıdır; sınıfı değil, kabı özelleştirir. | İçerik doğru: kap belleği `allocator_traits<Allocator>` üzerinden ayırır ([container.alloc.reqmts]/1-2); 17.2 sınıfa özgü `operator new`'u anlatıyor. Sorun atıf biçiminde: `17.2'deki` yazılmış, BAKIM.md atıfın `Kısım 17.2` biçiminde olmasını istiyor; bu yüzden atıf listesine de girmemiş. Kitapta alt başlığa verilen atıfların neredeyse hepsi `Kısım N.M` biçiminde. | biçim |
| c3406779 | kod | 1 satır, ilki: `std::vector<int, KendiAyiricim<int>> v;` | `std::vector`'ün ikinci şablon parametresi ayırıcı türüdür ([vector.overview]/3). Asgari arayüzlü benzer bir ayırıcıyla iki derleyicide derlendi ve çalıştı. | uygun |
| 26a1d5be | cümle | Bir ayırıcının sunması gereken asgari arayüz şunlardır: `value_type` tür üyesi, `allocate` ve `deallocate` üye fonksiyonları, `==` karşılaştırması, başka bir türe yeniden bağlanmış ayırıcıdan dönüştüren kurucu işlev ve kopyalama ile taşıma (çoğu zaman örtülü olanlar yeter); bu kurucu işlevler, `==` ve `deallocate` hata göndermemelidir. | [allocator.requirements.general]/11 (value_type), /35-37 (allocate), /47-49 (deallocate, Throws: Nothing), /53-55 (==, Throws: Nothing), /62-70 (kopyalama, taşıma ve `X u(b)`, Throws: Nothing), /92 (Cpp17CopyConstructible); /98'deki asgari örnekle aynı liste. `!=` C++20'den beri `==`'ten yeniden yazılır. | doğru |
| 4ee3ddc9 | cümle | Kalanını `std::allocator_traits` varsayılan değerlerle tamamlar. | [allocator.requirements.general]/3: verilmeyen isteğe bağlı gereksinimin yerine `allocator_traits` varsayılanı geçer; [allocator.traits.types]/1-11, [allocator.traits.members]/2-9. | doğru |
| 20b20784 | cümle | Yalnızca `rebind` için varsayılan, ayırıcının tür parametreleri alan ve ilk parametresi `value_type` olan bir şablon olmasına bağlıdır. | [allocator.requirements.general]/18: varsayılan yalnızca `SomeAllocator<T, Args>` (Args sıfır ya da daha çok tür argümanı) biçimi için var; [allocator.traits.types]/11 aynı. Öteki varsayılanlarda ayırıcının biçimine ilişkin koşul yok. | doğru |
| 9a2654d0 | cümle | Değilse (ör. tür olmayan bir şablon parametresi varsa) `rebind` üye şablonunu ayırıcı sağlamalıdır. | [allocator.requirements.general]/18 son cümle ve [allocator.traits.types]/11 (yoksa `rebind_alloc` örneklemesi hatalı). Test: `B<T, int N>` ayırıcısı `rebind` olmadan iki derleyicide de derlenmedi, `rebind` ile derlendi. | doğru |
| 47e62c21 | cümle | Ayırıcılar, Kısım 6.8'deki boş taban sınıf optimizasyonunun tipik kullanım alanıdır: kap, durumsuz bir ayırıcıyı bu yolla tutarak boyutunu artırmayabilir. | İçerik doğru (yaygın gerçekleme bilgisi, `artırmayabilir` diye yazılmış; test: durumsuz ayırıcıyla `sizeof(std::vector)` iki kütüphanede de büyümedi). Terim uymuyor: `empty base optimization` sözlükte `çevrilmedi` ve Kısım 6.8 bu adı kullanıyor; burada `boş taban sınıf optimizasyonu` denmiş. | biçim |
| fc4c863b | cümle | Standart bunu zorunlu kılmaz. | [container.alloc.reqmts] ve [allocator.requirements.general] kabın ayırıcıyı nasıl saklayacağına ya da kabın boyutuna ilişkin bir şart koymuyor; Kısım 6.8 de `standart bunu istemez` diyor. | doğru |
| b20b7e78 | cümle | Özel ayırıcı yazmanın üç tipik gerekçesi vardır: çok sayıda küçük nesne için havuz kurmak, gömülü sistemlerde sabit bir bellek bölgesiyle çalışmak, ve *concurrent* kodda genel amaçlı ayırıcının oluşturduğu darboğazı kaldırmak (bkz. Kısım 15.10). | Kullanım gerekçeleri `tipik` diye verilmiş; normatif iddia yok. Atıf (15.10) yerinde. | uygun |
| 8af14b2b | atıf | Cilt II, Kısım 6.8 | 6.8 empty base optimization'ı ve ayırıcı nesnelerinin bu yolla tutulmasını anlatıyor. | uygun |
| decaa7fc | atıf | Cilt II, Kısım 15.10 | 15.10 `Ayırıcı darboğazı`: genel amaçlı ayırıcının concurrent kodda darboğaz oluşturması anlatılıyor, 17.7'ye geri atıf var. | uygun |
| 2779edbd | başlık | 17.7 `std::allocator` | Sözlüğe uymayan terim: `boş taban sınıf optimizasyonu` (bkz. 47e62c21). Ayrıca başlık `std::allocator`, içerik ise özel ayırıcı yazmak ve ayırıcı gereksinimleri; `std::allocator`'ın kendisi anlatılmıyor (bkz. e39b408d). | sorun |

## 17.8 Hizalama

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-08-hizalama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3ca7bb02 | cümle | Her türün, nesnelerinin bellekte hangi adreslerde durabileceğini belirleyen bir **hizalama** *(alignment)* değeri vardır. | [basic.align]/1: nesne türlerinin hizalama gereksinimi vardır ve nesnenin ayrılabileceği adresleri kısıtlar. Terim tanıtımı biçime uygun. | doğru |
| 2e9061bf | cümle | Adres, bu değerin katı olmak zorundadır. | [basic.align]/1: hizalama, nesnenin ayrılabileceği ardışık adresler arasındaki bayt sayısıdır; CWG 2719 (DR, Haziran 2023): hizalamayı karşılamayan bellekte nesne oluşturmak tanımsız davranıştır. | doğru |
| 681f583c | cümle | `alignof` operatörü bir türün hizalamasını verir: | [expr.alignof]/1. | doğru |
| 57075ff6 | kod | 3 satır, ilki: `alignof(char);        // 1` | `alignof(char)` 1: [basic.align]/6 (dar karakter türleri en zayıf hizalamalı) ve [expr.sizeof]/1 (boyutu 1); `static_assert` iki derleyicide geçti. `int` ve `double` için gerçeklemeye bağlı: [basic.align]/1. | uygun |
| d94b5960 | cümle | Bir sınıfın hizalaması, en az, en katı hizalamalı statik olmayan veri elemanınınki kadardır. | Veri elemanları için alt sınır doğru, ama taban sınıflar anılmıyor: taban alt nesneleri de aynı alt sınırı getirir ([basic.align]/2, Örnek 1 tam olarak bunu gösterir). Test: tek elemanı `char` olan, tabanı 32 bayt hizalı sınıfta `alignof` 32. İstisnalar tek tek sayıldığı için okur listeyi tam sanabilir. | eksik |
| 0a703062 | cümle | Bit alanları ve referans türündeki elemanlar bu alt sınırın dışındadır: bit alanlarının hizalaması gerçeklemeye bağlıdır, bir referansın yer kaplayıp kaplamadığı ise belirtilmemiştir. | [class.bit]/1 (`Alignment of bit-fields is implementation-defined`), [dcl.ref]/4 (referansın saklama alanı gerektirip gerektirmediği belirtilmemiş). | doğru |
| de55afe2 | cümle | Derleyici, elemanlar arasına gerektiğinde **dolgu** *(padding)* ekler; bu yüzden `sizeof`, elemanların boyutları toplamından büyük olabilir. | Dolgu yalnızca elemanlar arasında gösterilmiş. Standartta `sizeof`, dizide art arda durabilmek için gereken dolguyu da içerir ([expr.sizeof]/2), yani nesnenin sonuna da dolgu eklenir. Test: `struct { int; char; }` için elemanlar arasında boşluk yok, `sizeof` yine 8. Elemanlar arası dolgu: [class.mem.general]/20 (Not 8); CWG 2609 (DR, Mart 2026) miktar ve yeri gerçeklemenin özelliği sayar. | eksik |
| 69cf1b39 | cümle | `alignas` niteleyicisi, hizalamayı artırmak için kullanılır: | İçerik doğru ([dcl.align]/1, /4-5; [basic.align]/1). `alignas` standartta alignment-specifier'dır; kitap specifier için `belirteç`/`belirleyici` (`noexcept`, `inline`, `constexpr` belirteci), `niteleyici`yi qualifier için kullanıyor. `alignas niteleyicisi` bu ayrımı bozuyor (17.3'te de aynı). | biçim |
| 4e3f19af | kod | 2 satır, ilki: `alignas(16) int dizi[4];              // 16 baytlık sınıra hizalı` | [dcl.align]/2-3; `std::max_align_t`: [support.types.layout]/5 (hizalaması her skaler türünki kadar en az). İki derleyicide derlendi. | uygun |
| 10bf4f81 | cümle | 16, `alignof(std::max_align_t)`'den büyükse bir **genişletilmiş hizalama** *(extended alignment)* olur; desteklenip desteklenmediği gerçeklemeye bağlıdır. | [basic.align]/3 (genişletilmiş hizalama `alignof(std::max_align_t)`'den büyük olandır; desteği ve bağlamları gerçeklemeye bağlı), /9 ve [dcl.align]/2.2 (desteklenmiyorsa program hatalı). | doğru |
| 39a6cecd | cümle | Yalnızca **artırabilirsiniz**; türün doğal hizalamasından küçük bir değer vermek sentaks hatasıdır. | Hafif: kural tek değere değil, bildirimdeki bütün alignas'ların birleşik etkisine bakar ([dcl.align]/5, /7 örneği); alignas(0) etkisizdir, hata değildir (/4). | eksik |
| 043e0e8e | cümle | İki kullanım alanı vardır. | Hizalamanın iki kullanım alanı varmış gibi kesin sayı veriliyor. Standardın kendi örneği üçüncüsünü gösterir: birlikte erişilen verileri bitişik ve hizalı tutmak ([hardware.interference]/2, Örnek 2). Bu dosyadaki `alignas(16) int dizi[4]` örneği de sayılan iki alana girmiyor. `Başlıca` ya da `tipik` denmeli (17.7'deki gibi). | eksik |
| 75952d16 | cümle | **Ham tampon üzerinde nesne oluşturmak.** 17.3'teki `placement new` örneğinde tampon `alignas(Myclass)` ile nitelenmişti; onsuz, nesne için uygun olmayan bir adrese yerleştirme yapılabilir ve sonuç tanımsız davranıştır. | İçerik doğru: 17.3'te tampon `alignas(Myclass)` ile bildirilmiş; tanımsız davranış CWG 2719 ile [basic.align]/1'e açıkça yazıldı (DR, Haziran 2023), N4950'de [basic.life]/1.1 ve [expr.new]/22. Sorun atıf biçiminde: `17.3'teki` yazılmış, BAKIM.md `Kısım 17.3` ister; bu yüzden atıf listesine de girmemiş. | biçim |
| 4816d523 | kod | 2 satır, ilki: `alignas(Myclass) unsigned char tampon[sizeof(Myclass)];` | [dcl.align]/8 Örnek 4 ile aynı kalıp; iki derleyicide derlendi, çalıştı. | uygun |
| af39b46f | cümle | **Yanlış paylaşımdan kaçınmak.** *Concurrent* kodda, farklı iş parçacıklarının sık yazdığı iki değişken aynı önbellek satırına düşerse, mantıksal olarak bağımsız oldukları hâlde birbirlerini yavaşlatırlar. | Donanım bilgisi; P0154R1 (gerekçe bölümü) ve [hardware.interference]/1 (aynı anda erişilen iki nesne arasında çekişmeden doğan başarım kaybı). Standart hükmü gibi sunulmuyor. | doğru |
| 37e63006 | cümle | Buna *false sharing* denir. | Terim BAKIM.md'deki `**Türkçe karşılık** *(İngilizce terim)*` biçiminde tanıtılmamış: sözlükteki `yanlış paylaşım` yalnızca paragraf başlığında geçiyor, `Buna false sharing denir` cümlesi ikisinin aynı şey olduğunu söylemiyor. Sözlüğe göre ilk geçtiği yer burası. | biçim |
| 5e399ec2 | kod | 4 satır, ilki: `struct Sayaclar {` | [hardware.interference]/1 Örnek 1 (`keep_apart`) ile aynı kalıp; iki derleyicide derlendi. | uygun |
| 4f030c44 | cümle | `std::hardware_destructive_interference_size`, C++17 ile eklenen ve önbellek satırı boyutunu bildiren sabittir. | C++17 doğru (P0154R1; N4659 [hardware.interference]). `Önbellek satırı boyutunu bildiren` standardın tanımı değil: [hardware.interference]/1, concurrent erişilen iki nesne arasında başarım kaybını önlemek için önerilen en küçük uzaklık der; değer gerçeklemeye bağlı ve en az `alignof(std::max_align_t)`. P0154R1 bunu bilerek önbellek satırı boyutundan soyutlar. Test: bu makinede sabit 256, donanımın önbellek satırı 128 bayt. | düzeltilmeli |
| afaa833c | başlık | 17.8 Hizalama | İki terim sorunu: `alignas niteleyicisi` (kitapta specifier `belirteç`tir, bkz. 69cf1b39) ve `yanlış paylaşım`ın tanıtım biçimi (bkz. 37e63006). `Hizalama`, `dolgu`, `genişletilmiş hizalama` sözlüğe ve biçime uygun. | sorun |

## 17.9 Özel silici, kontrol bloğu ve `enable_shared_from_this`

`cilt-2-ileri/kisim-17-nesne-omru-ve-bellek-yonetimi/17-09-ozel-silici-kontrol-blogu-ve-enable-shared-from-this.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dab0514f | cümle | Cilt I Kısım 25'te akıllı göstericilerin kullanımı anlatılmış, üç ayrıntı buraya bırakılmıştı. | Cilt I 25.5'in son cümlesi üç konuyu (özel silici, kontrol bloğunun ayrıntıları, `std::enable_shared_from_this`) bu başlığa bırakıyor. | uygun |
| 7c7b4a11 | cümle | Üçü de akıllı göstericinin nesnenin ömrünü nasıl bitirdiğiyle ilgilidir. | Bağlayıcı cümle; dil iddiası yok. | uygun |
| 8a03c9ff | cümle | Akıllı gösterici, sahip olduğu nesnenin ömrünü varsayılan olarak `delete` ile bitirir. | Yalnızca `new T` ile oluşturulup göstericiden kurulan durumda doğru ([unique.ptr.dltr.dflt]/4, [util.smartptr.shared.dest]/1.3). Dizi biçimlerinde (`std::unique_ptr<T[]>`, `std::shared_ptr<T[]>`) varsayılan `delete[]`'dir ([unique.ptr.dltr.dflt1]/5, [util.smartptr.shared.const]/6); `std::make_shared` nesneyi `delete` ile değil sonlandırıcı işlevi çağırarak yok eder ([util.smartptr.shared.create]/7.11). İkincisi ileride söyleniyor, dizi durumu bölümde hiç geçmiyor. | eksik |
| 5c0c36f9 | cümle | Kaynak `delete` ile geri verilmiyorsa, örneğin bir C kütüphanesinin açma–kapama fonksiyon çiftiyle yönetiliyorsa, bu iş bir **özel silici** *(custom deleter)* ile yapılır: göstericiyi alıp kaynağı geri veren bir çağrılabilir. | [unique.ptr.single.general]/1 (`d(ptr)` geçerli olmalı ve göstericiyi o siliciye uygun biçimde elden çıkarmalı), [unique.ptr.general]/2, [util.smartptr.shared.const]/9-11. Terim biçime uygun tanıtılmış. | doğru |
| d0126514 | cümle | `std::unique_ptr`'da silici **türün parçasıdır**; silicinin türü ikinci şablon parametresidir. | [unique.ptr.single.general]: `template<class T, class D = default_delete<T>> class unique_ptr`. | doğru |
| e30fbcb1 | cümle | Varsayılanı `std::default_delete<T>`'dir. | [unique.ptr.single.general]/1 ve sınıf özeti. | doğru |
| c99bd6ef | kod | 4 satır, ilki: `struct DosyaKapat {` | İki derleyicide derlendi; `DosyaKapat` varsayılan kurulabildiği için tek argümanlı kurucu geçerli ([unique.ptr.single.ctor]/5). | uygun |
| 4cd8023d | cümle | Fonksiyon ya da lambda da silici olabilir; türü `decltype` ile yazılır ve silicinin kendisi kurucu işleve verilir: | [unique.ptr.single.general]/1: D fonksiyon nesnesi türü (fonksiyon göstericisi ve kapanış türü dahil) ya da fonksiyona ya da fonksiyon nesnesine L-Value referansı olabilir; [unique.ptr.single.ctor]/9-12. Lambda için silicinin verilmesinin zorunlu olmadığı aşağıda söyleniyor. | doğru |
| 8a9c84cf | kod | 4 satır, ilki: `void kapat(std::FILE* f) { if (f) std::fclose(f); }` | İki derleyicide derlendi ([unique.ptr.single.ctor]/9-11). | uygun |
| 9be151c8 | cümle | Fonksiyon göstericisinde silici kurucuya verilmek zorundadır, çünkü tür yalnızca imzayı belirtir, hangi fonksiyonun çağrılacağını belirtmez. | [unique.ptr.single.ctor]/1 ve /5: `is_pointer_v<deleter_type>` doğruysa silicisiz kurucular aday olmaz. Test: `is_constructible` ve `is_default_constructible` iki derleyicide de `false`. | doğru |
| 46051c3b | cümle | C++20'den itibaren *stateless lambda* (Kısım 12.8) varsayılan olarak kurulabildiğinden `d2` silici verilmeden de kurulabilir. | [expr.prim.lambda.closure]/14 (N4861'de de; N4659'da varsayılan kurucu yok) ve [unique.ptr.single.ctor]/5. Test: `d2` türü yalnızca göstericiyle kurulabiliyor. Atıf 12.8 yerinde. | doğru |
| 91823ff1 | cümle | Silicinin türün parçası olmasının iki sonucu vardır. | Bağlayıcı cümle. | uygun |
| 88aca918 | cümle | Silici türleri farklı iki `std::unique_ptr` farklı türlerdir; silici türü, tutulduğu kabın ve geçirildiği arayüzün türüne de girer. | D sınıf şablonunun parametresi olduğundan farklı D farklı özelleştirme demektir ([unique.ptr.single.general], [temp.type]). | doğru |
| 220046ac | cümle | Taşıyarak atama silici türlerinin birbirine atanabilmesine bağlıdır: *stateless lambda* fonksiyon göstericisine dönüştüğü için `d1 = std::move(d2);` derlenir, `DosyaKapat` ile fonksiyon göstericisi arasında böyle bir dönüşüm olmadığı için `d1 = std::move(dosya);` derlenmez. | [unique.ptr.single.asgn]/6.3 (`is_assignable_v<D&, E&&>`; 6.1 gösterici dönüşümü burada sağlanıyor), [expr.prim.lambda.closure] (fonksiyon göstericisine dönüşüm). Test: `d1 = std::move(d2)` iki derleyicide derlendi, `d1 = std::move(dosya)` derlenmedi. | doğru |
| d4c1d78d | cümle | İkincisi, silici `std::unique_ptr` nesnesinin içinde saklanır. | [unique.ptr.single.ctor]/3, /7, /11 (`stored deleter`), [unique.ptr.general]/3. | doğru |
| 44670e79 | cümle | Yaygın gerçeklemelerde durumsuz bir fonksiyon nesnesi ya da *stateless lambda* `std::unique_ptr`'ın boyutunu büyütmez (bkz. Kısım 6.8), fonksiyon göstericisi ise bir gösterici kadar büyütür. | Gerçekleme bilgisi olarak sunulmuş. Test (iki kütüphane): gösterici 8; `DosyaKapat` ve lambda ile 8, fonksiyon göstericisiyle 16 bayt. | doğru |
| 8ac6d451 | cümle | `std::shared_ptr`'da silici **türün parçası değildir**; şablon argümanı olarak değil, kurucu işleve argüman olarak verilir: | [util.smartptr.shared.general]/1: şablonun tek parametresi T; silici kurucu şablonunun D parametresi ([util.smartptr.shared.const]/9). | doğru |
| ca4012ec | kod | 1 satır, ilki: `std::shared_ptr<std::FILE> dosya{std::fopen("veri.txt", "r"), DosyaKapat{}};` | İki derleyicide derlendi; dosya açılamazsa silici boş göstericiyle çağrılır, `if (f)` bunu karşılıyor. | uygun |
| 5ad3234d | cümle | Silici, aşağıda anlatılan kontrol bloğunda saklanır. | Standart yalnızca `std::shared_ptr`'ın göstericiyi ve siliciyi sahiplendiğini söyler ([util.smartptr.shared.const]/11), silicinin nerede ve ne kadar süre saklandığını belirtmez ([util.smartptr.getdeleter]/1, Not 1). Kontrol bloğu bir gerçekleme kavramı; cümle `yaygın gerçeklemelerde` demeden kesin hüküm gibi yazılmış. Ardından gelen `Bu yüzden` de tür eşitliğini buna bağlıyor; asıl neden silicinin sınıf şablonunun parametresi olmaması. | gerçekleme |
| 5c01f577 | cümle | Bu yüzden silicileri farklı iki `std::shared_ptr<std::FILE>` aynı türdendir ve aynı kapta tutulabilir; silicinin türü type erasure ile gizlenir (bkz. Kısım 14.3). | Silici türü sınıf şablonunun parametresi değil ([util.smartptr.shared.general]/1), dolayısıyla tür aynı; silici ancak türü bilinerek `std::get_deleter` ile geri alınabilir ([util.smartptr.getdeleter]/1). Gerekçenin bağlanışı için bkz. 5ad3234d. | doğru |
| fbdad502 | cümle | `std::make_shared` özel silici kabul etmez; silici gerekiyorsa `std::shared_ptr` doğrudan kurulur. | [util.smartptr.shared.create]/3, /9: argümanların tamamı nesnenin ilk değeri için kullanılır, silici parametresi yok. | doğru |
| 08c7a746 | cümle | Örneklerdeki `if (f)` denetimi `std::shared_ptr` için gereklidir. | [util.smartptr.shared.dest]/1.2 ve [util.smartptr.shared.const]/12; ayrıntı bir sonraki cümlede. Test: boş göstericiyle kurulan `std::shared_ptr`'ın silicisi çağrıldı. | doğru |
| 2fd4c322 | cümle | `std::unique_ptr` boş bir göstericiyi siliciye vermez; `std::shared_ptr` ise silicisini boş gösterici için de çağırır ve `std::fclose`'a boş gösterici vermek tanımsız davranıştır. | `std::unique_ptr`: [unique.ptr.single.dtor]/1 ve [unique.ptr.single.modifiers]/3. `std::shared_ptr`: [util.smartptr.shared.const]/12 (boş göstericiyle de `use_count() == 1`), [util.smartptr.shared.dest]/1.2; test iki derleyicide doğruladı. `std::fclose`: [library.c]/2, [res.on.arguments]/1.1, C 7.1.4/1 (boş gösterici geçersiz değer). | doğru |
| 3d95aeb9 | cümle | Silici çağrısı hata göndermemelidir. | [unique.ptr.single.dtor]/2, [unique.ptr.single.modifiers]/5 (hata gönderirse tanımsız davranış), [util.smartptr.shared.const]/10 (önkoşul: `d(p)` hata göndermez). | doğru |
| 26f0abd8 | cümle | Bu yüzden `std::fclose`'un bildirdiği kapatma hatası silicide kaybolur; hatanın kullanıcıya iletilmesi gerekiyorsa ayrıca açık bir kapatma fonksiyonu sunulur. | C 7.21.5.1/3: `fclose` hatayı geri dönüş değeriyle (`EOF`) bildirir; silicinin geri dönüş değeri kullanılmaz ([unique.ptr.single.dtor]/1) ve silici hata gönderemez. | doğru |
| 4214de8d | cümle | Cilt I Kısım 25.3'te, `std::shared_ptr`'ın sayacı ve öteki yönetim bilgilerini tuttuğu yapıya kontrol bloğu dendiği ve standardın bu bilgilerin nerede tutulacağını belirtmediği söylenmişti. | Cilt I 25.3 bunların ikisini de söylüyor. | uygun |
| 438be0b6 | cümle | Standart davranışı belirler: sahipliği kaç `std::shared_ptr`'ın paylaştığı `use_count` ile sorulabilir, son sahip yok olunca silici çağrılır (göstericiden silici verilmeden kurulmuşsa `delete`; `std::make_shared`'de nesne yok edilir), bir `std::weak_ptr` ise sahipliğin sona erip ermediğini `expired()` ile sorabilir (Cilt I Kısım 25.4). | Hafif: std::shared_ptr<T[]> için varsayılan delete[]'dir ([util.smartptr.shared.const]/6, C++17); kök neden 8a03c9ff'te. Cümlenin öteki parçaları doğru. | eksik |
| e208103f | cümle | Bu yüzden yaygın gerçeklemelerde blokta iki sayaç bulunur: bu sahipliği paylaşan `std::shared_ptr`'ların ve onu gözleyen `std::weak_ptr`'ların sayısı. | Gerçekleme bilgisi olarak sunulmuş. libstdc++ kaynağında iki sayaç var (`_M_use_count`, `_M_weak_count`); ikincisi tam olarak `#weak + (#shared != 0)` tutar, cümledeki sadeleştirme yanıltıcı değil. | doğru |
| fdbdb898 | cümle | Göstericiden kurulan bir `std::shared_ptr`'da silinecek gösterici ve (verilmişse) silici de bu blokta tutulur; `std::make_shared` ise nesneyi genellikle kontrol bloğuyla aynı bellek ayırmasında kurar (aşağıya bakın). | `Yaygın gerçeklemelerde` diye başlayan anlatımın devamı; standartta sahiplenme [util.smartptr.shared.const]/6, /11, tek ayırma önerisi [util.smartptr.shared.create]/7.1. | doğru |
| c531d0d6 | cümle | Son sahip yok olduktan sonra kontrol bloğu, son `std::weak_ptr` da yok olana kadar yaşar. | Aynı paragraftaki yaygın gerçekleme anlatımının devamı; `std::weak_ptr` son sahipten sonra da `use_count`/`expired` sorularını yanıtlamalıdır ([util.smartptr.weak.obs]/1-2). Standart silicinin o ana kadar tutulup tutulmayacağını açık bırakır ([util.smartptr.getdeleter] Not 1). Test: `std::make_shared` belleği ancak `std::weak_ptr` yok olunca geri verildi. | doğru |
| a170bca0 | cümle | Yalnızca gösterici alan kurucu, verilen göstericiyi statik türüyle sahiplenir ve son sahip yok olurken `delete` bu gösterici üzerinden yapılır. | [util.smartptr.shared.const]/6 (`Y* p` sahiplenilir), [util.smartptr.shared.dest]/1.3 (`delete p`). | doğru |
| 11d99052 | cümle | Bu yüzden `std::shared_ptr<Base> p{new Derived}`, `Base`'in sonlandırıcı işlevi sanal olmasa da nesneyi `Derived` olarak yok eder. | [util.smartptr.shared.const]/6 ile Y = Derived; test iki derleyicide önce `~D` sonra `~B` yazdırdı, `B`'nin sonlandırıcı işlevi sanal değildi. | doğru |
| 290af608 | cümle | Kurucuya önceden `Base*`'a dönüştürülmüş bir adres verilirse silme `Base*` üzerinden yapılır. | Y = Base olur; [util.smartptr.shared.const]/6, [util.smartptr.shared.dest]/1.3. | doğru |
| 76f58b66 | cümle | `std::unique_ptr<Derived>`'dan `std::unique_ptr<Base>`'e dönüşümde de silici `std::default_delete<Base>` olur; dönüşüm derlenir, ama `Base`'in sonlandırıcı işlevi sanal değilse nesnenin `Base*` üzerinden silinmesi tanımsız davranıştır (bkz. Cilt I Kısım 17.7). | [unique.ptr.single.ctor]/19-21, [unique.ptr.dltr.dflt]/1-2, /4 (dönüşüm ve silici), [expr.delete]/3 (sanal sonlandırıcı yoksa tanımsız davranış). `static_assert` ile dönüşüm ve silici türü doğrulandı; Cilt I 17.7 yerinde. | doğru |
| 621bb697 | cümle | Göstericiden kurulan bir `std::shared_ptr` yeni bir kontrol bloğu oluşturur ve sahipliği o anda var olan hiçbir `std::shared_ptr` ile paylaşmaz; `use_count` değeri 1'dir. | [util.smartptr.shared.const]/7 ve /12 (`use_count() == 1`), [util.smartptr.shared.obs]/13; `kontrol bloğu` yönetim bilgilerinin tutulduğu yapı anlamında. | doğru |
| b9ed0738 | cümle | Aynı çıplak adresten iki ayrı `std::shared_ptr` kurmak bu yüzden Cilt I Kısım 25.5'teki çifte yıkıma yol açar: ikisi de kendini tek sahip sayar ve ikisi de nesneyi siler; ikinci silme tanımsız davranıştır. | İki `std::shared_ptr` ayrı ayrı `use_count() == 1` olur ([util.smartptr.shared.const]/7), ikisi de `delete p` çalıştırır ([util.smartptr.shared.dest]/1.3); ikinci silme: [expr.delete]/2, [basic.life]. Cilt I 25.5 aynı örneği veriyor. | doğru |
| 2c297386 | cümle | Standart, `std::make_shared`'in en fazla bir bellek ayırması yapmasını önerir (Cilt I Kısım 25.3); yaygın gerçeklemeler nesneyi ve kontrol bloğunu tek bir bellek bloğunda ayırır. | [util.smartptr.shared.create]/7.1 (`should perform no more than one memory allocation`); gerçekleme kısmı öyle sunulmuş, test iki kütüphanede tek `operator new` çağrısı saydı (`new` ile kurulanda iki). | doğru |
| 9b273e0f | cümle | Bunun bir bedeli vardır: nesne son `std::shared_ptr` ile yok edilir, ama ortak bellek bloğu son `std::weak_ptr` da yok olana kadar geri verilemez. | Tek bellek bloğu kullanan gerçekleme için söylenmiş; nesnenin yok edilmesi [util.smartptr.shared.create]/7.11. Test: `~Buyuk` son sahiple, belleğin bırakılması son `std::weak_ptr` ile gerçekleşti (iki kütüphane). | doğru |
| ded3b760 | cümle | `sizeof`'u büyük bir nesne uzun yaşayan `std::weak_ptr`'larla gözleniyorsa, `std::shared_ptr`'ı `new` ile oluşturulan nesneden kurmak nesnenin belleğinin daha erken geri verilmesini sağlar; geç geri verilen yalnızca nesnenin kendi belleğidir, nesnenin sonlandırıcı işlevinde geri verdiği kaynaklar (ör. bir `std::vector` üyesinin elemanları) son `std::shared_ptr` ile birlikte geri verilir. | [util.smartptr.shared.dest]/1.3 (`delete p` son sahiple belleği de bırakır) ve [util.smartptr.shared.create]/7.11 (yalnızca sonlandırıcı işlev). Test: `new` ile kurulanda 5000 bayt `std::weak_ptr` yaşarken geri verildi, `std::make_shared` ile verilmedi. | doğru |
| e0cdca96 | cümle | Bir üye fonksiyonun içinde, fonksiyonun çağrıldığı nesneyi gösteren bir `std::shared_ptr` gerekebilir; örneğin nesne kendisini, sonra çalışacak bir işe vermek istediğinde. | Gereksinimi anlatan cümle; normatif iddia yok. | uygun |
| a4b0efb1 | cümle | `std::shared_ptr<Gorev>(this)` yazmak aynı adres için ikinci bir kontrol bloğu oluşturur ve çifte yıkıma yol açar. | [util.smartptr.shared.const]/6-7: yeni sahiplik, `use_count() == 1`; nesne zaten sahipliyse iki `delete` ([util.smartptr.shared.dest]/1.3). | doğru |
| ea2ca1b9 | cümle | Çözüm, sınıfı `std::enable_shared_from_this`'ten türetmektir. | [util.smartptr.enab]/1. | doğru |
| 12a7301a | cümle | Taban sınıf şablonuna türemiş sınıfın kendisi argüman olarak verilir; bu, Kısım 6.13'teki CRTP kalıbıdır. | [util.smartptr.enab]/1 (`T`, `enable_shared_from_this<T>`'den türer); 6.13 CRTP'yi aynı biçimde tanımlıyor. | doğru |
| 35594555 | cümle | Taban, `std::shared_ptr` kurucusunun erişebileceği ve belirsiz olmayan bir taban olmalıdır; bu yüzden kalıtım `public` olmalıdır. | İçerik doğru: [util.smartptr.shared.const]/1 (`unambiguous and accessible base class`). `Belirsiz olmayan taban` kitabın terimine uymuyor: ambiguity sözlükte `çift anlamlılık`, Kısım 6.4 aynı koşulu `çift anlamlı olmayan ve erişilebilir taban` diye yazıyor; `belirsiz` kitapta çoğunlukla ilk değer almamış değişkenin değeri için kullanılıyor. | biçim |
| 2e6af18b | kod | 10 satır, ilki: `class Gorev : public std::enable_shared_from_this<Gorev> {` | İki derleyicide `use_count()` 2; `std::make_shared` da `shared_from_this`'i etkinleştirir ([util.smartptr.shared.create]/10). | uygun |
| e0859cfa | cümle | Mekanizma şudur: taban sınıf, nesneyi gözleyen bir `std::weak_ptr` tutar. | [util.smartptr.enab] sınıf özeti: `mutable weak_ptr<T> weak_this` (exposition only), /4. | doğru |
| b3118c09 | cümle | Nesneye sahip olan ilk `std::shared_ptr` kurulurken bu `std::weak_ptr` doldurulur; `shared_from_this` ondan yeni bir `std::shared_ptr` üretir. | [util.smartptr.shared.const]/1 (`weak_this.expired()` ise atanır), /6, /11; [util.smartptr.enab]/7. | doğru |
| 05ea58b5 | cümle | Bu yüzden **`shared_from_this` yalnızca nesne zaten bir `std::shared_ptr` tarafından sahiplenilmişse çağrılabilir.** | Kullanım kuralı olarak doğru: [util.smartptr.enab]/7 ve [util.smartptr.shared.const]/27. C++17'den beri önkoşul değildir, sonuç hata gönderilmesidir; bunu bir sonraki cümle söylüyor. | doğru |
| 9d7cfd57 | cümle | Sahiplenilmemiş bir nesnede (örneğin yığında ya da `new` ile oluşturulup henüz bir `std::shared_ptr`'a verilmemiş) ya da kurucu işlevin içinde çağrılırsa `std::bad_weak_ptr` gönderilir. | İçerik doğru: [util.smartptr.enab]/4, /7 ve [util.smartptr.shared.const]/27; yerel nesnede ve kurucu işlevde test iki derleyicide `std::bad_weak_ptr` verdi. `Yığında` standardın ve kitabın terimi değil: Cilt I 25.1 ve 25.5 `otomatik ömürlü nesne` diyor, sözlükte `yığın` `std::stack`'in karşılığı; kitapta bu kullanım yalnızca burada. | biçim |
| a63ca267 | cümle | Hata göndermeden denetlemek için C++17 ile gelen `weak_from_this` kullanılır; nesnenin sahibi yoksa döndürdüğü `std::weak_ptr`'ın `expired()` sonucu `true` olur (hiç sahiplenilmemiş nesnede bu `std::weak_ptr` boştur), bu yüzden denetim `expired()` ya da `lock()` ile yapılır. | [util.smartptr.enab]/4, /8 (`weak_from_this` noexcept), [util.smartptr.weak.obs]/2-3, [util.smartptr.weak.const]/2; N4140'ta yok, N4659'da var (P0033R1). Test: `expired()` `true`, `lock()` boş. | doğru |
| 4ca551ae | cümle | `class` bildiriminde `public` unutulursa kod yine derlenir, ama `std::shared_ptr` kurucusu tabanı göremediği için `std::weak_ptr` doldurulmaz ve `shared_from_this` C++17'den itibaren çalışma zamanında `std::bad_weak_ptr` gönderir. | [util.smartptr.shared.const]/1 (erişilebilir taban yoksa `weak_this` atanmaz), [util.smartptr.enab]/7; C++17 öncesi N4140 [util.smartptr.enab]/7 önkoşulu. Test: üye fonksiyon içinden çağrı iki derleyicide derlendi ve `std::bad_weak_ptr` gönderdi (sınıf dışından `g->shared_from_this()` ise derlenmez). | doğru |
| dc58e42d | not | Standart Notu — C++17 | Sürüm doğru: N4140 [util.smartptr.enab]/7 (Requires) ile N4659 [util.smartptr.enab]/7 karşılaştırıldı; değişiklik P0033R1 (LWG 2529'u da çözer). `Neden değişti` önergedeki `more precise specification` ve `removes the preconditions` ile uyuşuyor; önergenin güdüsü (eksik belirtim yüzünden gerçeklemelerin ayrışması) ve numarası yazılmamış, kitapta numarasız başka kutular da var. | doğru |
| 38c49d5c | cümle | **C++17 öncesi:** Sahiplenilmemiş bir nesnede `shared_from_this` çağırmak tanımsız davranıştı. | N4140 [util.smartptr.enab]/7 (Requires: nesneye sahip en az bir `shared_ptr` olmalı) ve N4140 [res.on.required]/1. | doğru |
| 573338fd | cümle | **C++17 ile:** `std::bad_weak_ptr` gönderilir. | N4659 [util.smartptr.enab]/7 (`Returns: shared_ptr<T>(weak_this)`) ve [util.smartptr.shared.const] (`bad_weak_ptr` when `r.expired()`). | doğru |
| 54f39970 | cümle | **Neden değişti:** C++17, taban sınıfın tuttuğu `std::weak_ptr`'ın ne zaman doldurulacağını kesinleştirdi. | P0033R1, III ve VI: `more precise specification`; `enables shared_from_this with p` tanımı `weak_this`'in ne zaman atanacağını belirler ([util.smartptr.shared.const]/1). | doğru |
| 6e299d9b | cümle | Sahiplenilmemiş nesnede bu `std::weak_ptr` boş kalır ve `shared_from_this`, süresi dolmuş bir `std::weak_ptr`'dan `std::shared_ptr` kurmakla aynı sonucu verir. | [util.smartptr.enab]/4 (`Value-initializes weak_this`), /7; boş `std::weak_ptr`'da `use_count() == 0`, dolayısıyla `expired()` `true` ([util.smartptr.weak.const]/2, [util.smartptr.weak.obs]/2). | doğru |
| 88fdc611 | atıf | Cilt I, Kısım 25 | Cilt I Kısım 25 akıllı göstericileri anlatıyor, 25.5 bu başlığa gönderiyor. | uygun |
| 2e2c4409 | atıf | Cilt II, Kısım 12.8 | 12.8 stateless lambda'yı tanımlıyor ve C++20'den itibaren varsayılan kurulabildiğini, silici örneğiyle anlatıyor. | uygun |
| 9cc198c3 | atıf | Cilt II, Kısım 6.8 | 6.8 empty base optimization'ı ve `[[no_unique_address]]`'i anlatıyor. | uygun |
| 5222414c | atıf | Cilt II, Kısım 14.3 | 14.3 type erasure'ı anlatıyor. | uygun |
| ece7f213 | atıf | Cilt I, Kısım 25.3 | 25.3 kontrol bloğunu, yerinin belirtilmediğini ve `std::make_shared`'in tek ayırma önerisini anlatıyor. | uygun |
| 3e5d909b | atıf | Cilt I, Kısım 25.4 | Atıf `expired()` sorgusuna bağlanmış, ama 25.4'te `expired()` hiç geçmiyor; orada yalnızca `lock()` ile denetim anlatılıyor. `expired()` kitapta ilk kez 17.9'da geçiyor. | sorun |
| bdf285aa | atıf | Cilt I, Kısım 17.7 | 17.7 `Sanal sonlandırıcı işlev`: sanal olmayan sonlandırıcı işlevle taban göstericisi üzerinden silmenin tanımsız davranış olduğunu söylüyor. | uygun |
| 45b7e725 | atıf | Cilt I, Kısım 25.5 | 25.5 aynı çıplak adresin iki akıllı göstericiye verilmesini ve ikinci silmenin tanımsız davranış olduğunu gösteriyor. | uygun |
| 5ff65e9e | atıf | Cilt II, Kısım 6.13 | 6.13 CRTP'yi tanımlıyor. | uygun |
| fbcae5fb | başlık | 17.9 Özel silici, kontrol bloğu ve `enable_shared_from_this`; Özel silici; Kontrol bloğu; `enable_shared_from_this` | `Belirsiz olmayan taban` sözlükteki `çift anlamlılık` ile uyuşmuyor (bkz. 35594555), `yığında` da kitabın `otomatik ömürlü` terimiyle (bkz. 9d7cfd57). `Özel silici` biçime uygun tanıtılmış; `kontrol bloğu`, `silici`, `CRTP` sözlüğe uygun. | sorun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

Eski tabloyla ortak bulguların testleri `tarama/2026-12/cilt-2-kisim-17.md`'de. Aşağıdakiler
bu denetimde eklenen bulgular içindir.

### Test 1 — a9380721: sınıfın kendi `operator new`'u placement biçimini gizler

```cpp
#include <cstdlib>
#include <new>

struct Havuzlu {
    static void* operator new(std::size_t n) { return std::malloc(n); }
    static void operator delete(void* p) noexcept { std::free(p); }
};

int main()
{
    alignas(Havuzlu) unsigned char tampon[sizeof(Havuzlu)];
    ::new (tampon) Havuzlu;
    new (tampon) Havuzlu;      // sentaks hatası
}
```

### Test 2 — 39f70c09: sabit ilk değer alan nesne, sonradan hayata gelenden önce yok edilir

```cpp
#include <cstdlib>

int oku() { return 1; }
bool y_yok_edildi = false;

struct X { int n; ~X() { if (!y_yok_edildi) std::abort(); } };
struct Y { int n; ~Y() { y_yok_edildi = true; } };

X x{oku()};           // dinamik ilk değer verme: y'den sonra hayata gelir
constinit Y y{2};     // sabit ilk değer verme: x'ten önce hayata gelir, yine de önce yok edilir

int main() { }
```

### Test 3 — b49a49e3: ömür kapsamla değil referansla sınırlıdır

```cpp
#include <cstdlib>

bool yok_edildi = false;
struct S { int n; ~S() { yok_edildi = true; } };

const S& kalici()
{
    static const S& r = S{7};      // kapsam kapanır, r ve geçici nesne yaşamayı sürdürür
    return r;
}

int main()
{
    const S& s = kalici();
    if (yok_edildi || s.n != 7)
        std::abort();
}
```

### Test 4 — 7e58f31d: yerel `static` nesne tanım sırasına uymaz

```cpp
#include <cstdlib>

int sira = 0;
struct D { int no; D() : no{++sira} { } };

D& yerel() { static D d; return d; }      // önce tanımlanır
D genel;                                  // sonra tanımlanır, önce hayata gelir

int main()
{
    if (genel.no != 1 || yerel().no != 2)
        std::abort();
}
```

### Test 5 — d94b5960 ve de55afe2: taban sınıfın hizalaması, sondaki dolgu

```cpp
#include <cstddef>

struct alignas(32) Taban { };
struct Turemis : Taban { char c; };
static_assert(alignof(Turemis) >= 32);

struct Kayit { int n; char c; };
static_assert(offsetof(Kayit, c) == sizeof(int));      // elemanların arasında dolgu yok
static_assert(sizeof(Kayit) % alignof(int) == 0);      // dolgu sonda
static_assert(alignof(int) == 1 || sizeof(Kayit) > sizeof(int) + sizeof(char));
```

### Test 6 — ea23ba20: sıradan kurucu işlevli sınıf nesnesine erken erişim tanımsız değildir

[class.cdtor]/1'in örneğindeki `xobj` satırı.

```cpp
struct X { int i; };
extern X xobj;
int* p3 = &xobj.i;
X xobj;
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| a6551b90 | **Var olan bir referans üzerinden yapılan bağlama ömrü uzatmaz.** Bildirim bittiğinde geçici nesne yok olur ve `x.r` bir *dangling reference* olur; onu (ör. bir üye fonksiyonda) kullanmak tanımsız davranıştır. |  doğru |
| 3648f1bf | Aralarında **arayüz bağımlılığı** *(interface dependency)* (modül içe aktarma) olmayan **farklı çeviri birimlerindeki** nesnelerin sırası ise belirtilmemiştir; bkz. Cilt I Kısım 2.5. |  doğru |
| 00a5caf1 | Bir fonksiyon çağrısında referans parametreye bağlanan geçici nesne, çağrıyı içeren tam ifadenin sonuna kadar yaşar; burada bu, `x`'in bildiriminin sonudur. |  eksik (hafif): C++23 istisnası, [class.temporary]/7 |
| 3d95aeb9 | Silici çağrısı hata göndermemelidir. |  doğru |
| 418b00b8 | Geçici nesneyi doğrudan ilk değer verme listesinde bağlamak ise sentaks hatasıdır: |  doğru |
| 139b9f76 | Mekanizma bir **döngüdür**: ayırma başarısız olursa handler çağrılır, sonra ayırma tekrar denenir. |  doğru |
| 90bb7416 | `std::malloc`'a benzer, ama ondan başlıca üç farkı vardır: ayırma başarısız olursa, kurulu bir *new handler* varsa onu çağırıp yeniden dener; new handler yoksa boş gösterici döndürmez, `std::bad_alloc` gönderir (bkz. Kısım 17.4); program da kendi tanımıyla onun yerini alabilir. |  doğru |
| c1d30978 | Bu duruma İngilizcede *static initialization order fiasco* denir. |  doğru |
| 8ac6d451 | `std::shared_ptr`'da silici **türün parçası değildir**; şablon argümanı olarak değil, kurucu işleve argüman olarak verilir: |  doğru |
| 681f583c | `alignof` operatörü bir türün hizalamasını verir: |  doğru |
| 2c297386 | Standart, `std::make_shared`'in en fazla bir bellek ayırması yapmasını önerir (Cilt I Kısım 25.3); yaygın gerçeklemeler nesneyi ve kontrol bloğunu tek bir bellek bloğunda ayırır. |  doğru |

Seçilen 11 iddiadan birinde (00a5caf1) hafif bir eksik çıktığı için kalan 92 "doğru" iki ayrı
denetçiye yeniden denetletildi. Yanlış bilgi çıkmadı; beş maddeye daha "hafif eksik" yazıldı.
Üçü yeni (6f507c85, 24188284, 39a6cecd), ikisi listede zaten yazılı bir sorunun başka cümledeki
izi (7003766f → bca32a73, 438be0b6 → 8a03c9ff).

## Akıcılık notları
