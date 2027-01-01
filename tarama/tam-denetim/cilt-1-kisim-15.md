# Tam denetim — Cilt I Kısım 15

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-14-15)

`gecisler/cilt-1-temel/kisim-14-15.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4477362b | cümle | Buraya kadarki örneklerin çoğunda nesnelerin ömrü, tanımlandıkları yere bağlıydı: kapsam bitince ya da program sona erince hayatları da sona eriyordu. | n4861 ve n4950 [basic.stc.auto]/1: otomatik ömürlü değişkenin belleği blok bitene kadar, [basic.stc.static]/1: statik ömürlününki program boyunca sürer; yok edilme [basic.start.term]/1. 'Çoğunda' kaydı geçici nesneleri ve new kullanan örnekleri dışarıda bırakıyor. | doğru |
| 0afd0634 | cümle | Bu bölüm, ömrünü programcının elle yönettiği nesneleri ele alıyor; hem nasıl oluşturulup yok edildiklerini hem de modern C++'ta bunu neden doğrudan yapmamanız gerektiğini. | Kısım 15.2–15.5'in içeriğiyle uyuşuyor. | uygun |

## Kısım 15 — Dinamik Ömürlü Nesneler

`cilt-1-temel/kisim-15-dinamik-omurlu-nesneler/15-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8ed0969f | atıf | Cilt I, Kısım 15 | Kısım başlığı; dosya ve numara doğru. | uygun |
| db521d46 | başlık | Kısım 15 — Dinamik Ömürlü Nesneler | Başlıktaki "dinamik ömürlü" 15.1'de tanıtılan ömür kategorisiyle uyuşuyor. | uygun |

## 15.1 Dört ömür kategorisi

`cilt-1-temel/kisim-15-dinamik-omurlu-nesneler/15-01-dort-omur-kategorisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ccf0ec5e | cümle | Her nesnenin bir **ömür kategorisi** *(storage duration)* vardır: nesnenin bulunduğu belleğin ne zaman ayrılıp ne zaman geri verileceğini bu belirler. | [basic.stc]/1 (N4861, N4950 [basic.stc.general]/1): nesnenin, bulunduğu belleğin en az ömrünü belirleyen özelliği; alt nesneler [basic.stc.inherit]/1. Uzatılmamış geçici nesnelerin kategorisi CWG 1634'te açık, cümleyi yanıltıcı kılmıyor. | doğru |
| 741b80ab | cümle | Otomatik ve statik ömürlü değişkenleri Kısım 3.2'de görmüştük. | Kısım 3.2 iki kategoriyi de adıyla ve örnekle veriyor. | uygun |
| 2643be72 | cümle | Dört kategori vardır. | [basic.stc]/1 (1.1)–(1.4): static, thread, automatic, dynamic; C++23'te aynı. | doğru |
| edc6ae73 | tablo | Kategori: Otomatik; Ne zaman hayata gelir: Akış bildirime her geldiğinde; Ne zaman biter: Kapsam bittiğinde | [stmt.dcl]/2: bildirim deyimi her yürütüldüğünde ilk değer verilir, bloktan çıkarken yok edilir; [basic.stc.auto]/1. N4950 [stmt.dcl]/2 aynı sonucu verir. | doğru |
| 59eb21f4 | tablo | Kategori: Statik; Ne zaman hayata gelir: `main`'in ilk deyiminden önce (ertelenmesi gerçeklemeye bağlı); blok içindeyse akış bildirime ilk geldiğinde; Ne zaman biter: Program sonunda | [basic.start.dynamic]/5-6 (main'in ilk deyiminden önce ya da ertelenmesi gerçeklemeye bağlı), [stmt.dcl]/4 (blokta akış bildirime ilk geldiğinde; N4950 /3), [basic.start.term]/1 (std::exit içinde yok edilir). Sabit ilk değer verme de main'den önce: [basic.start.static]/2. | doğru |
| a3f56640 | tablo | Kategori: Dinamik; Ne zaman hayata gelir: Programcı istediğinde; Ne zaman biter: Programcı istediğinde | [basic.stc.dynamic]/1, [expr.new]/5 (N4950 /9) notu: ömür oluşturulduğu kapsamla sınırlı değil; [expr.delete]/1. | doğru |
| 3816a50e | tablo | Kategori: İş parçacığına özel (`thread_local`); Ne zaman hayata gelir: İş parçacığı başlarken (ertelenmesi gerçeklemeye bağlı); blok içindeyse her iş parçacığında akış bildirime ilk geldiğinde; Ne zaman biter: İş parçacığı biterken | [basic.start.dynamic]/7 (iş parçacığının ilk deyiminden önce ya da ertelenmesi gerçeklemeye bağlı), [stmt.dcl]/4, [basic.start.term]/2. CWG 2684 (DR, 2026) yalnızca ertelemenin son sınırını değiştirir, tabloyu etkilemez. | doğru |
| a6e79cea | cümle | Statik ömürlü nesnelerin iki aşamada ilk değer alması ve blok dışındakilerde ilk değer vermenin ertelenebilmesi Cilt II, Kısım 17.5'tedir. | [basic.start.static]/2 (statik ve dinamik aşama), [basic.start.dynamic]/5; Cilt II 17.5 ikisini de anlatıyor. | doğru |
| 52a67186 | cümle | İş parçacıklarını Kısım 27'de, `thread_local` değişkenleri Cilt II, Kısım 15.13'te göreceğiz. | Kısım 27.1 iş parçacığını, Cilt II 15.13 `thread_local`'ı anlatıyor. | uygun |
| 6f3d4de1 | cümle | Dinamik ömür, hayatın başlangıcı ve sonu **tamamen programcıya bırakılan** kategoridir. | [basic.stc.dynamic]/1: new ifadesiyle oluşturulur, delete ifadesiyle yok edilir. | doğru |
| 0386455c | cümle | Nesnenin ömrü bir kapsama bağlı kalamıyorsa ya da kaç nesneye ihtiyaç duyacağınız ancak çalışma zamanında belli oluyorsa bu kategoriye ihtiyaç duyarsınız. | [expr.new]/5 notu (kapsamdan bağımsız ömür) ve /7-9 (ilk dizi boyutu sabit ifade olmak zorunda değil); bildirimdeki dizide sabit ifade gerekir, [dcl.array]/1. | doğru |
| 14eb9e0e | atıf | Cilt I, Kısım 3.2 | 3.2 otomatik ve statik ömürlü değişkenleri anlatıyor. | uygun |
| 77845707 | atıf | Cilt II, Kısım 17.5 | 17.5 iki aşamayı ve ertelemeyi anlatıyor. | uygun |
| 931a424b | atıf | Cilt I, Kısım 27 | Kısım 27, 27.1'de iş parçacığını tanıtıyor. | uygun |
| 2adf0b66 | atıf | Cilt II, Kısım 15.13 | 15.13 `thread_local` başlığı; konu orada. | uygun |
| 424d8107 | başlık | 15.1 Dört ömür kategorisi; tablo: Kategori / Ne zaman hayata gelir / Ne zaman biter | "ömür kategorisi" *(storage duration)* burada tanıtılıyor, sözlükte Cilt I 15.1. (Terim 3.2 ve 3.3'te tanıtılmadan önce de geçiyor; o dosyaların maddesi.) | uygun |

## 15.2 `new` ve `delete`

`cilt-1-temel/kisim-15-dinamik-omurlu-nesneler/15-02-new-ve-delete.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b72fe9fc | cümle | C dilinde dinamik bellek işlemleri kütüphane fonksiyonlarıyla yapılır. | [c.malloc]/2: aligned_alloc, calloc, malloc, realloc, free; C standardı 7.22.3. | doğru |
| d5e7cb90 | cümle | C++'ta bunlar **operatör düzeyinde** işlemlerdir. | [expr.new]/1, [expr.delete]/1: ikisi de ifade; `new`, `delete`, `new[]`, `delete[]` [over.oper]/1'de operatörler arasında sayılıyor. | doğru |
| cb432c28 | kod | 4 satır, ilki: `Myclass* p = new Myclass{10};` | test/t1.cpp iki derleyicide, C++20 ve C++23'te derlendi; kurucu ve sonlandırıcı birer kez çalıştı. | uygun |
| bdc3ab9b | cümle | `new` iki iş yapar: bellek ayırır ve nesneyi hayata getirir. | [expr.new]/1 ve /10 (bellek ayırma fonksiyonu), /22 (ilk değer verme), [basic.life]/1. Bellek ayırmayan placement new Cilt II 17.3'e atıfla ayrılıyor. | doğru |
| 8bf23bd6 | cümle | `new Myclass{10}` örneğinde bu, kurucu işlevin çağrılmasıdır; `new int[100]` gibi yerleşik türde ilk değer belirtilmezse elemanlara değer verilmez ve bu değerleri okumak tanımsız davranıştır (*default-initialization*, Kısım 3.2); `new int[100]{}` yazılırsa elemanlar sıfırla ilk değer alır. | [expr.new]/22 (N4950 /23): ilk değer yoksa default-initialization, nesne belirsiz değerli; [basic.indet]/2: okumak tanımsız davranış; `{}` ile [dcl.init.aggr]/5 ve [dcl.init.list]/3: sıfır (test: toplam 0). unsigned char ve std::byte'ın kopyalanabilmesi (/2.1-2.4) `int` örneğini etkilemeyen bir ayrıntı. | doğru |
| 8228b593 | cümle | `delete` de iki iş yapar: sınıf türünde sonlandırıcı işlevi çağırır ve belleği geri verir. | [expr.delete]/6 (sonlandırıcı işlev) ve /7 (serbest bırakma fonksiyonu). Destroying operator delete ayrıntı; yanıltmıyor. | doğru |
| 1fd9a349 | cümle | `std::malloc` ve `std::free` ise kurucu ve sonlandırıcı işlev çağırmaz, nesneye ilk değer vermez; sınıf nesnesi oluşturup yok etmek için `new` ve `delete` yerine kullanılmamalıdır. | [c.malloc]/2-3 (iki sürüm): malloc ve free C standardındaki işi yapar, operator new ve delete çağırmaz; ayrılan bellekteki değer belirsizdir. Kurucu işlev çağrısı new ifadesinin ilk değer vermesinden gelir ([expr.new]); ikinci yarı öğüttür. | doğru |
| ee65382b | cümle | Küme parantezi içinde ilk değerler verilirse eleman sayısı yazılmayabilir; dizi bildiriminde olduğu gibi verilen değerlerden bulunur: | [expr.new]/8 (N4950 /7): boyutu belirtilmemiş dizide eleman sayısı verilen ilk değerlerden bulunur; ilk değer yazılmazsa sentaks hatası (test/t2.cpp). C++20 ufkunda geçerli (N4659'da köşeli parantez içi boş bırakılamıyor). | doğru |
| 41162140 | kod | 4 satır, ilki: `int* b = new int[]{1, 2, 3};          // 3 eleman` | test/t1.cpp: ayrılan boyutlar 3 `int` ve 8 `char`; iki derleyici, C++20 ve C++23. [expr.new]/8, [dcl.init.string]/1. | uygun |
| 589fd2a0 | cümle | **Eşleştirme kuralı kesindir.** Tek nesne `delete` ile, dizi `delete[]` ile bırakılır. | [expr.delete]/2 (n4861 ve n4950): tek nesne biçimi dizi olmayan new ile oluşturulan nesneyi, dizi biçimi dizi new sonucunu ister; aksi tanımsız davranıştır. | doğru |
| 2bea4c9a | cümle | Karıştırmak tanımsız davranıştır. | [expr.delete]/2 (N4861, N4950): iki yönde de "If not, the behavior is undefined". | doğru |
| acec0fc5 | cümle | Hangisinin yazılacağını `new` ifadesindeki köşeli parantez değil, ayrılan nesnenin türü belirler: bir dizi türüne `Satir` diye eş isim verilmişse (Kısım 16.1) `new Satir` de dizi ayırır ve `delete[]` ister. | [expr.delete]/2 notu (iki sürüm): delete yazımı new ifadesinin yazımına değil ayrılan nesnenin türüne uymalıdır. using Satir = int[4] ile new Satir iki derleyicide operator new[] çağırdı, delete[] ile bırakıldı. | doğru |
| b7cc1779 | cümle | Değeri `nullptr` olan bir göstericiye `delete` ya da `delete[]` uygulamak güvenlidir ve hiçbir şey yapmaz; denetim yazmanıza gerek yoktur. | [expr.delete]/2, /6, /7: boş göstericide sonlandırıcı çağrılmaz; serbest bırakma fonksiyonunun çağrılıp çağrılmadığı belirtilmemiş, ama kütüphaneninki çağrılsa da etkisizdir ([basic.stc.dynamic.deallocation]/4, [new.delete.single]/17, N4950 /16). | doğru |
| 25ac546a | atıf | Cilt I, Kısım 3.2 | 3.2 Default-initialization başlığı; çöp değer orada. | uygun |
| d271a3f9 | atıf | Cilt I, Kısım 16.1 | Kısım 16.1 tür eş isimlerini, dizi türüne eş isim örneğiyle (using Dizi = int[10]) anlatıyor. | uygun |
| 3da754ff | başlık | 15.2 `new` ve `delete` | Terimler sözlükle uyumlu; default-initialization Kısım 3.2'de tanıtılmış. | uygun |

## 15.3 Üç klasik hata

`cilt-1-temel/kisim-15-dinamik-omurlu-nesneler/15-03-uc-klasik-hata.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ecad410f | cümle | **Bellek sızıntısı** *(memory leak)*. | Terim Türkçesi ve İngilizcesiyle tanıtılmış; sözlükte memory leak, bellek sızıntısı, Cilt I 15.3 olarak kayıtlı. | uygun |
| f5f2529a | cümle | `delete` çağrılmadan gösterici kaybedilir. | Sızıntının tanımı; dinamik ömürlü nesnenin ömrü oluşturulduğu kapsamla sınırlı değildir ([expr.new]), delete çağrılmazsa bellek geri verilmez. | uygun |
| 6e882db5 | cümle | Bellek, program bitene kadar geri gelmez. | [basic.stc.dynamic.deallocation]/5: bellek ancak serbest bırakma fonksiyonuyla geri verilir; [expr.new]/5 notu: ömür kapsamla sınırlı değil. | doğru |
| 0a2c3926 | cümle | **Çift serbest bırakma.** Aynı adres iki kez `delete` edilir. | Aynı adresi ikinci kez delete etmek tanımsız davranıştır ([basic.stc.dynamic]). İngilizcesi 13.11'de verildi. | doğru |
| 731ea248 | cümle | Tanımsız davranıştır. | [expr.delete]/2, [basic.stc]/4 (geçersiz göstericiyi serbest bırakma fonksiyonuna vermek tanımsız; CWG 2822'den sonra [basic.compound]), [new.delete.single]/10. | doğru |
| cad63a08 | cümle | **Dangling pointer** (gösterdiği nesne yok edilmiş gösterici). | Sözlükteki anlamla aynı (Cilt I 15.3). | uygun |
| f7df76cd | cümle | `delete` edilmiş bir adresin üzerinden erişim yapılır. | Terimin tanımı; yaptırımı kod yorumunda. | uygun |
| b637c1dc | kod | 3 satır, ilki: `delete p;` | `p->func()`: bellek bırakıldıktan sonra gösterici geçersiz, dolaylı erişim tanımsız ([basic.stc]/4, [basic.life]/6). Geçersiz göstericiye `nullptr` atamak geçerli. | uygun |
| 10364857 | cümle | Üçü de derleyicinin bildirmek zorunda olmadığı, çalışma zamanında ortaya çıkan ve bazen hiç belirti vermeyen kusurlardır. | [intro.compliance]/1-2 ve [defns.undefined]: tanımsız davranışta bildirim zorunlu değil; sızıntı bir kural ihlali bile değil. | doğru |
| 867d4911 | başlık | 15.3 Üç klasik hata | Giderildi: 15.3te memory leak ve double free İngilizceleriyle tanıtılıyor, ikisi de sözlükte; yazım Kısım 13.11 ile aynı (çift serbest bırakma). | uygun |

## 15.4 Bellek yetmezse

`cilt-1-temel/kisim-15-dinamik-omurlu-nesneler/15-04-bellek-yetmezse.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| db31a623 | cümle | Sıradan `new` ifadesi, bellek ayıramazsa `std::bad_alloc` ile yakalanabilen bir hata gönderir (hata gönderme ve yakalama: Kısım 18). | [expr.new]/20 (N4950 /21) notu, [basic.stc.dynamic.allocation]/4, [new.delete.single]/3; aşırı büyük dizi için `std::bad_array_new_length`, o da `std::bad_alloc`'tan türer ([expr.new]/9, [new.badlength]). | doğru |
| 55d178dd | cümle | Bu biçim geriye `nullptr` döndürmez; C alışkanlığıyla dönüş değerini denetlemek anlamsızdır. | [basic.stc.dynamic.allocation]/4: hata göndermez diye bildirilmemiş ayırma fonksiyonu hiçbir zaman boş gösterici döndürmez. | doğru |
| a149f322 | cümle | Bellek ayıramadığında hata göndermek yerine `nullptr` döndüren biçimi (`new (std::nothrow)`) aşağıda göreceğiz. | [new.delete.single]/5-9, [expr.new]/20 (N4950 /21). | doğru |
| 1328b320 | kod | 8 satır, ilki: `try {` | İki derleyicide C++20 ve C++23 ile derlendi, çalıştı. Ayırma başarısızsa bad_alloc yakalanır ([new.delete.single]/4, [expr.new]). | uygun |
| 062b339d | cümle | Hata göndermeyen bir biçimi de vardır: | [new.delete.single]/5-8 ve [new.delete.array]: bellek yetmezliği `nullptr` ile bildirilir (önceki cümle kapsamı "bellek ayıramadığında" diye sınırlıyor). | doğru |
| 1ae4167a | kod | 2 satır, ilki: `int* p = new (std::nothrow) int[1'000'000'000];` | [expr.new]/9, /20: başarısızlıkta değer `nullptr`; iki derleyicide derlendi. | uygun |
| 0026ef7c | cümle | Pratikte bellek yetmezliğinden kurtulmak çoğu uygulamada mümkün değildir; bu hatayı yakalamak yerine programın düzgün sonlanmasını sağlamak daha gerçekçidir. | Uygulama önerisi; dil iddiası yok. | uygun |
| 99374f1d | atıf | Cilt I, Kısım 18 | 18.1 ve 18.2 hata gönderme ve yakalamayı anlatıyor. | uygun |
| 38a972d8 | başlık | 15.4 Bellek yetmezse | Terimler (hata göndermek, yakalamak) sözlükle uyumlu, Kısım 18'e atıf var. | uygun |

## 15.5 Bunları neden yazmamalısınız

`cilt-1-temel/kisim-15-dinamik-omurlu-nesneler/15-05-bunlari-neden-yazmamalisiniz.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bada95d5 | cümle | Bu bölümdeki her şeyi bilmeniz gerekir, çünkü mevcut kodu okuyacaksınız. | Yönlendirme cümlesi. | uygun |
| 0ea0ec44 | cümle | Ama **yeni kod yazarken çıplak `new` ve `delete` kullanmamalısınız.** | Öneri; dil iddiası yok. | uygun |
| feab052f | cümle | Sebebini Kısım 18.5'te ayrıntısıyla göreceğiz: gönderilen bir hata yakalandığında, terk edilen bloklardaki otomatik ömürlü nesnelerin sonlandırıcı işlevleri çalışır, ama çıplak `new` ile ayrılan bellek geri verilmez. | [except.ctor]/1-2: işleyiciye geçilirken try bloğundan sonra kurulmuş otomatik ömürlü nesneler yok edilir; dinamik ömürlüler kapsam dışı. "yakalandığında" koşulu [except.terminate]/2 ile uyumlu; 18.5 aynı şeyi anlatıyor. | doğru |
| eb938676 | cümle | Buna programın her `return` ve `break` yolunu düşünmek zorunda kalmayı ekleyin. | Gerekçenin devamı; yanıltmıyor. | uygun |
| 025639e4 | cümle | Doğru araçlar akıllı göstericiler (Kısım 25) ve `std::vector` gibi kaplardır (Kısım 23.4): | Kısım 25 ve 23.4 gösterilen konuları içeriyor. | uygun |
| 019083bb | kod | 2 satır, ilki: `auto p = std::make_unique<Myclass>(10);     // delete yazmanıza gerek yok` | İki derleyicide C++20 ve C++23'te derlendi; `make_unique` ile sonlandırıcı kendiliğinden çalıştı. | uygun |
| 4951284a | cümle | **Çıplak `new` yazdığınız her yerde, ona karşılık gelen `delete`'in her yoldan çalışacağını kanıtlamanız gerekir. | Öğüt; [except.ctor] ve [expr.delete] ile çelişmiyor. | uygun |
| b3d5aef1 | cümle | Akıllı gösterici kullandığınızda bu yükümlülük ortadan kalkar.** | [unique.ptr.single.dtor] (N4861 /2, N4950 /1) ve [util.smartptr.shared.dest]/1: silmeyi sonlandırıcı işlev yapar. `std::shared_ptr` döngüsü ayrı bir konu, Kısım 25.4'te anlatılıyor. | doğru |
| c018e6dd | cümle | `operator new` ve `operator delete` fonksiyonlarının *overload* edilmesi, `placement new` ve `std::set_new_handler`: **Cilt II, Kısım 17.** | Cilt II 17.2, 17.3 ve 17.4 sırayla bu üç konuyu anlatıyor. | uygun |
| f5d91101 | atıf | Cilt I, Kısım 18.5 | 18.5 yığının geri sarılmasını ve çıplak `new` sızıntısını anlatıyor. | uygun |
| 98b7daf2 | atıf | Cilt I, Kısım 25 | Kısım 25 Akıllı Göstericiler. | uygun |
| 199d93ba | atıf | Cilt I, Kısım 23.4 | 23.4 Kaplar, `std::vector`'ü varsayılan tercih olarak veriyor. | uygun |
| 9c1270cf | atıf | Cilt II, Kısım 17 | Cilt II, Kısım 17'nin 17.1–17.4 başlıkları. | uygun |
| 3b2d275a | başlık | 15.5 Bunları neden yazmamalısınız | Başlık içerikle uyumlu; terimler sözlüğe uygun. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 2ac69af7: köşeli parantezsiz `new` da dizi ayırabilir

`new Satir` bir dizi ayırır; `delete[]` gerektiği dönüş türünden görülür.

```cpp
#include <type_traits>

using Satir = int[4];
static_assert(std::is_same_v<decltype(new Satir), int*>);

void dene()
{
    int* p = new Satir;
    delete[] p;
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| bdc3ab9b | `new` iki iş yapar: bellek ayırır ve nesneyi hayata getirir. |  doğru |
| a3f56640 | Kategori: Dinamik; Ne zaman hayata gelir: Programcı istediğinde; Ne zaman biter: Programcı istediğinde |  doğru |
| ccf0ec5e | Her nesnenin bir **ömür kategorisi** *(storage duration)* vardır: nesnenin bulunduğu belleğin ne zaman ayrılıp ne zaman geri verileceğini bu belirler. |  doğru |
| 6f3d4de1 | Dinamik ömür, hayatın başlangıcı ve sonu **tamamen programcıya bırakılan** kategoridir. |  doğru |
| 0386455c | Nesnenin ömrü bir kapsama bağlı kalamıyorsa ya da kaç nesneye ihtiyaç duyacağınız ancak çalışma zamanında belli oluyorsa bu kategoriye ihtiyaç duyarsınız. |  uygun |
| 6e882db5 | Bellek, program bitene kadar geri gelmez. |  doğru |
| 59eb21f4 | Kategori: Statik; Ne zaman hayata gelir: `main`'in ilk deyiminden önce (ertelenmesi gerçeklemeye bağlı); blok içindeyse akış bildirime ilk geldiğinde; Ne zaman biter: Program sonunda |  doğru |
| b72fe9fc | C dilinde dinamik bellek işlemleri kütüphane fonksiyonlarıyla yapılır. |  doğru |
| 10364857 | Üçü de derleyicinin bildirmek zorunda olmadığı, çalışma zamanında ortaya çıkan ve bazen hiç belirti vermeyen kusurlardır. |  doğru |
| ee65382b | Küme parantezi içinde ilk değerler verilirse eleman sayısı yazılmayabilir; dizi bildiriminde olduğu gibi verilen değerlerden bulunur: |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-15.md`'deki 23 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
