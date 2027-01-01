# Tam denetim — Cilt II Kısım 15

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-14-15)

`gecisler/cilt-2-ileri/kisim-14-15.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 403ec364 | cümle | Kısım 14.2'deki *Thread-Safe Interface* deyimi, bir sınıfın kendi kilidini nasıl yöneteceğini göstermişti. | 14.2, "Thread-Safe Interface" başlığı bunu anlatıyor | uygun |
| 36f2e672 | cümle | Bu bölüm *concurrency*'yi bütünüyle ele alıyor: iş parçacıklarının birbirinin yazdığını ne zaman gördüğünü belirleyen bellek modelinden kilitlere, iş parçacıkları arası iletişime ve atomik işlemlere kadar. | İçerik tanıtımı; 15.1, 15.3, 15.4–15.6, 15.8 ile uyuşuyor | uygun |
| df14ec67 | atıf | Cilt II, Kısım 14.2 | 14.2'de Thread-Safe Interface başlığı var | uygun |

## Kısım 15 — *Concurrency*

`cilt-2-ileri/kisim-15-concurrency/15-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 122badde | cümle | Cilt I Kısım 27'nin devamıdır. |  | uygun |
| 3d89ecd1 | cümle | Orada `std::thread`, `std::mutex` ve `std::lock_guard` tanıtılmış, *data race* kavramı verilmişti. | Cilt I 27.1 (std::thread), 27.2 (data race), 27.3 (std::mutex, std::lock_guard) | uygun |
| 13215b8b | atıf | Cilt II, Kısım 15 |  | uygun |
| 4b11e774 | atıf | Cilt I, Kısım 27 | Cilt I Kısım 27 var ve söylenen konuları anlatıyor | uygun |
| 79f48b01 | başlık | Kısım 15 — *Concurrency* | concurrency sözlükte (çevrilmedi) | uygun |

## 15.1 Bellek modeli

`cilt-2-ileri/kisim-15-concurrency/15-01-bellek-modeli.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cfb7c888 | cümle | Standart, gerçeklemeden yalnızca **soyut makinenin** *(abstract machine)* **gözlemlenebilir davranışını** *(observable behavior)* taklit etmesini ister: `volatile` erişimler, dosyalara yazılan veri ve etkileşimli giriş-çıkış, soyut makinenin olası yürütmelerinden biriyle aynı olmalıdır. | [intro.abstract]/1, /5, /6 (6.1–6.3) | doğru |
| 5f3061d5 | cümle | Soyut makine, standardın programın anlamını tarif ederken kullandığı kuramsal makinedir; aynı program ve girdi için birden çok olası yürütmesi olabilir. | [intro.abstract]/1, /3 | doğru |
| d415fb6e | cümle | Olası yürütmelerden biri tanımsız davranış içeriyorsa standart, o programı o girdiyle çalıştıran gerçeklemeden hiçbir şey istemez. | [intro.abstract]/5: "if any such execution contains an undefined operation..." | doğru |
| 7ec743be | cümle | Gözlemlenebilir davranışı koruduğu sürece gerçekleme komutları yeniden sıralayabilir, değişkenleri yazmaca alabilir, işlemleri eleyebilir. | [intro.abstract]/1, /5, dipnot 5 (as-if) | doğru |
| 9b319f11 | cümle | Kural, programın kaç iş parçacığı kullandığından bağımsızdır. | [intro.abstract]/1, /5 iş parçacığı sayısına göre ayrım yapmaz; [intro.races]/21 Not 21 | doğru |
| bacaa752 | cümle | Çok iş parçacıklı programlarda bu özgürlük sorun çıkarabilir: bir iş parçacığının yaptığı yeniden sıralama, başka bir iş parçacığının okuduğu değerlerde görülebilir. | [intro.races]/13 Not 13, [intro.multithread.general]/1 Not 2 | doğru |
| 1a7620d8 | cümle | Bunun başlıca iki yolu *data race* (tanımsız davranış; bkz. Cilt I, Kısım 27.2) ve `std::memory_order::seq_cst` dışındaki atomik sıralamalardır (Kısım 15.8). | [intro.races]/13 Not 13, /21 ve Not 21; [atomics.order]/7 Not 5 | doğru |
| 7f9a3e80 | cümle | C++11, bu belirsizliği kurallaştıran bir **bellek modeli** *(memory model)* tanımladı. | N3337 [intro.multithread]; <thread>, <mutex>, <atomic> C++11'in yeni başlıkları (N3337 [diff.cpp03.library]) | doğru |
| e8ccb385 | cümle | Model iki soruya cevap verir: bir iş parçacığının yazdığı değeri diğeri ne zaman görür ve işlemlerin hangi sırayla gerçekleştiği konusunda ne varsayılabilir. | [intro.races]/1, /10, /13–18; [atomics.order]/4 | doğru |
| b99a1e5d | cümle | Aşağıdaki koşulu sağlayan programlarda standart, yeniden sıralamanın görülmeyeceğini garanti eder. | [intro.races]/13 Not 13, /21 Not 21; [atomics.order]/7 Not 5 | doğru |
| 65f06112 | cümle | Atomik işlemlerin varsayılan sıralaması `std::memory_order::seq_cst`'dir: bütün `std::memory_order::seq_cst` işlemleri için tek bir **toplam sıra** *(total order)* vardır: bir çalıştırmada bu işlemlerden herhangi ikisinden biri ötekinden önce gelir; sıra çalıştırmadan çalıştırmaya değişebilir. | [atomics.order]/4: bütün seq_cst işlemleri üzerinde tek bir toplam sıra S vardır; varsayılan değer [atomics.types.operations] bildirimlerinde seq_cst'dir. | doğru |
| 0a15e1ec | cümle | *Data race* içermeyen, senkronizasyon için yalnızca `std::mutex`'leri ve atomik işlemleri kullanan ve bütün atomik işlemlerinde bu varsayılan sıralamayı kullanan bir program **sıralı tutarlılık** *(sequential consistency)* gösterir: iş parçacıklarının işlemleri basitçe iç içe geçirilmiş gibi davranır; her iş parçacığının işlemleri bu iç içe geçişte kendi sırasıyla yer alır. | [intro.races]/21 Not 21; [atomics.order]/7 Not 5 | doğru |
| 9ab1295c | cümle | Bu en güçlü ve en anlaşılır garantidir. | Değerlendirme; [atomics.order]/7 Not 5 ile uyumlu | uygun |
| 41d16110 | cümle | Standart maliyet hakkında bir şey söylemez; ama gerçeklemelerde `std::memory_order::seq_cst` dışındaki sıralamalardan genellikle daha pahalıdır. | Standartta seq_cst'nin maliyeti hakkında hüküm yok; [atomics.order]/6 Not 4 yalnızca zayıf sıralamaların daha verimli gerçeklenebildiğini anar. Gerçekleme sözü öyle nitelenmiş | doğru |
| 08bf41d7 | cümle | Bu seçenekler Kısım 15.8'in konusu. |  | uygun |
| e17b8bfe | cümle | Modelin ilk sorusuna, yani bir iş parçacığının yazdığı değeri diğerinin ne zaman göreceğine, standart hesaplamalar arasındaki sıra ilişkileriyle cevap verir. | [intro.races]/1, /10, /13, /20 Not 20 | doğru |
| 11c01de9 | cümle | Başlıcaları üçtür: | Listeyi tanıtan cümle; "başlıcaları" dendiği için [intro.races]'taki öteki ilişkiler dışlanmıyor. | uygun |
| 57fa8cfe | cümle | ***Sequenced-before*.** |  | uygun |
| ff1bc076 | cümle | Tek bir iş parçacığının içindeki sıradır. | [intro.execution]/8 | doğru |
| 516791b8 | cümle | Bir tam ifadenin *(full-expression)* bütün **değer hesapları** *(value computations)*, yani içindeki ifadelerin değerlerinin ya da gösterdikleri nesnelerin belirlenmesi ve yan etkileri, ondan sonraki tam ifadeninkilerden önce sıralanır; arka arkaya yazılmış iki ifade deyimi böyledir. | [intro.execution]/9 (tam ifadenin değer hesapları ve yan etkileri sonrakinden önce sıralanır) ve /7 (değer hesabının içeriği). | doğru |
| f5fd31c4 | cümle | C++11 öncesinde bu sıra *sequence point* kavramıyla anlatılıyordu. | N2239 (sequence point'lerin yerine sequenced before); N3337 [intro.execution]/13 | doğru |
| 203d6718 | cümle | ***Synchronizes-with*.** |  | uygun |
| 21d6686a | cümle | İki iş parçacığını birbirine bağlayan ilişkidir ve yalnızca belirli işlemler arasında kurulur. | [intro.races]/6: "Certain library calls synchronize with other library calls performed by another thread" | doğru |
| e82bb9bc | cümle | Başlıcaları şunlardır: bir `std::mutex`'in bırakılması ile aynı `std::mutex`'in daha sonra alınması; `std::thread`'in kurulması ile başlattığı fonksiyonun başlangıcı; iş parçacığının bitmesi ile onu bekleyen `join()`'in dönüşü; `std::memory_order::release` ile yazan atomik işlem ile yazdığı değeri `std::memory_order::acquire` ile okuyan işlem (Kısım 15.8). | [thread.mutex.requirements.mutex.general]/8, /24; [thread.thread.constr]/6; [thread.thread.member]/4; [atomics.order]/2 | doğru |
| 785a1e69 | cümle | Varsayılan `std::memory_order::seq_cst` ile yapılan yazma ve okuma da sonuncusuna girer. | [atomics.order]/1 (1.2, 1.4), /2 | doğru |
| 0622fd65 | cümle | ***Happens-before*.** |  | uygun |
| 0500e2b9 | cümle | İlk iki ilişkinin zincirleme birleşimidir: `A`'dan `B`'ye bu ilişkilerin birinden ya da art arda birkaçından geçerek varılabiliyorsa `A`, `B`'ye göre *happens-before*'dur (`std::memory_order::consume` kullanılmadığında). | [intro.races]/9–11 ve Not 10 | doğru |
| 289b4ac3 | cümle | `A` bir değişkene yazıyor, `B` aynı değişkeni okuyorsa ve `A`, `B`'ye göre *happens-before* ise, programda data race yoksa `B`, `A`'nın yazdığı değeri ya da onun üzerine yazılmış bir değeri okur; daha eskisini okuyamaz. | [intro.races]/13 (atomik olmayan), /18 (atomik, write-read coherence) | doğru |
| f14519c3 | cümle | ***Data race*'in tanımındaki sıra da budur** (Cilt I, Kısım 27.2): farklı iş parçacıklarının aynı bellek konumuna yaptığı, en az biri yazma ve en az biri atomik olmayan iki erişimden hiçbiri ötekine göre *happens-before* değilse data race vardır. | [intro.races]/2, /21; Cilt I 27.2 aynı tanımı veriyor. Sinyal işleyicisi istisnası konu dışı | doğru |
| c6b76ef6 | kod | 19 satır, ilki: `int veri = 0;` | Derlendi ve çalıştırıldı (Clang, GCC; TSan temiz); çıktı 42 ya da hiç | uygun |
| 8211b406 | cümle | `uret` ve `tuket` ayrı iş parçacıklarında birer kez çalışsın. |  | uygun |
| a83e0169 | cümle | `h`'nin `true` olması, `tuket`'in kilidi `uret` bıraktıktan sonra aldığını gösterir. | [thread.mutex.requirements.mutex.general]/4, [intro.races]/6 Not 5 | doğru |
| 026676e0 | cümle | Bu durumda `A`, kilidin bırakılmasına göre *sequenced-before*'dur; bırakma ile alma arasında *synchronizes-with* ilişkisi vardır; alma da `B`'ye göre *sequenced-before*'dur. | [intro.execution]/9; [thread.mutex.requirements.mutex.general]/8, /24 | doğru |
| 7613aeea | cümle | Zincir tamamdır: `A`, `B`'ye göre *happens-before*'dur. | [intro.races]/9–10 | doğru |
| 9958c6b5 | cümle | Bu yüzden `veri` kilit altında yazılıp okunmadığı hâlde data race yoktur. | [intro.races]/21; TSan testi temiz | doğru |
| 53ca4a5d | cümle | `h` `false` ise `veri` hiç okunmaz. |  | uygun |
| ca0d40a0 | cümle | `veri` yeniden yazılacaksa bu zincir yetmez; yeni yazma ile `B` arasında *happens-before* kurulmayabilir. | [intro.races]/21: yeni yazma ile B arasında zincir yok | doğru |
| d10dc0d9 | cümle | **Zaman bakımından önce olmak yetmez.** Bir iş parçacığı `veri`'yi yazdıktan bir saniye sonra öteki onu okusa da arada böyle bir zincir yoksa *happens-before* yoktur; program *data race* içerir. | [intro.races]/10, /21: tanımda zaman yok, ilişki var | doğru |
| ec3b91c2 | cümle | Araya `std::this_thread::sleep_for` koymak bu yüzden senkronizasyon değildir. | [thread.thread.this]/8: "Synchronization: None" | doğru |
| 12ad48c1 | atıf | Cilt I, Kısım 27.2 | Data race tanımı orada | uygun |
| c1c280d5 | atıf | Cilt II, Kısım 15.8 | 15.8 bellek sıralamasını anlatıyor | uygun |
| 18cc3bdc | başlık | 15.1 Bellek modeli; *Happens-before* | Giderildi: toplam sıra (total order) ve değer hesapları (value computations) ilk geçtikleri yerde İngilizcesiyle tanıtılıyor, ikisi de sözlükte (Cilt II 15.1). | uygun |

## 15.2 İş parçacığı yönetimi

`cilt-2-ileri/kisim-15-concurrency/15-02-is-parcacigi-yonetimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6387b317 | cümle | Cilt I, Kısım 27.1'de `std::thread` tanıtılmıştı. |  | uygun |
| efdae5de | cümle | Bir iş parçacığını temsil eden (`joinable()`) bir `std::thread` nesnesinin hayatı `join` veya `detach` çağrılmadan biterse `std::terminate` çağrılır. | [thread.thread.destr]/1 | doğru |
| 750dfe83 | cümle | Bu kural pratikte sık ihlal edilir; araya bir hata girdiğinde `join` çağrısına hiç gelinmez. | [thread.thread.destr]/1 Not 1 aynı durumu anlatır | uygun |
| 96b00271 | cümle | C++20 bunu çözen bir tür ekledi: | N4861 [thread.jthread.class] var, N4659'da yok | doğru |
| 2c54ff5d | kod | 11 satır, ilki: `#include <stop_token>` | [thread.jthread.cons]/11: sonlandırıcı önce request_stop, sonra join çağırır. g++-16 ve clang++ ile C++23'te uyarısız derlendi, çalışıp 0 ile bitti. | uygun |
| 348e1e4a | cümle | `std::jthread`, sonlandırıcı işlevinde otomatik olarak `join` eder; RAII'yi iş parçacığı yönetimine uygular. | [thread.jthread.cons]/11 (joinable ise) | doğru |
| f85712b1 | cümle | Ayrıca **iptal desteği** getirir: `std::stop_token` üzerinden iş parçacığına **durma isteği** *(stop request)* iletilir. | [thread.stoptoken.intro]/1 durma isteğini tanımlar; jthread çağrılana get_stop_token() geçirir ([thread.jthread.cons]/5). | doğru |
| 3a734888 | cümle | İstek, sonlandırıcı işlevi beklemeden `t.request_stop()` ile de gönderilebilir. | [thread.jthread.stop]/3 | doğru |
| 81d7c648 | cümle | Yeni kodda `std::jthread` kullanın. |  | uygun |
| 3e1951ce | cümle | `std::thread`, ancak iptal ve otomatik `join` istemediğiniz özel durumlarda gerekir. | Tavsiye cümlesi; [thread.jthread.cons]/11'deki farkla (stop isteği ve otomatik join) tutarlı. | uygun |
| 895922d1 | cümle | Kurucu işlevde çağrılabilir nesneden sonra yazılan argümanlar, yeni iş parçacığında ona geçirilir: | [thread.thread.constr]/5, [thread.jthread.cons]/5 | doğru |
| ab501a88 | kod | 2 satır, ilki: `void tekrarla(const std::string& ad, int kez);` | Derlendi, çalıştırıldı | uygun |
| b3cdbff2 | cümle | Çağrılabilir nesne ilk argüman olarak `std::stop_token` alabiliyorsa `std::jthread` onu kendisi geçirir; yazılan argümanlar ondan sonra gelir. | [thread.jthread.cons]/5; test | doğru |
| 293da979 | cümle | Çağrılabilir nesne ve argümanlar, **kurucu işlevi çağıran iş parçacığında kopyalanır** (R-Value ise taşınır); çağrılan fonksiyon bu kopyaları alır. | [thread.thread.constr]/5, [thread.jthread.cons]/5: auto(...) kurucu iş parçacığında somutlaşır | doğru |
| 6e9c2984 | cümle | Dizi argümanında yalnızca gösterici kopyalanır; örnekteki `std::string` yeni iş parçacığında oluşturulur. | [thread.jthread.cons]/5: auto("Ulya") çürür, const std::string& dönüşümü invoke içinde yeni iş parçacığında olur | doğru |
| 6d3cbb05 | cümle | Nesnenin kendisi `std::ref` ile geçirilir (Cilt I, Kısım 32.1): | [refwrap]; [func.invoke]; Cilt I 32.1 | doğru |
| c920196e | kod | 3 satır, ilki: `void doldur(std::vector<int>& v) { v.push_back(31); }` | Derlendi, çalıştırıldı (v: 31) | uygun |
| 36b4b497 | cümle | Burada `std::ref` yazılmazsa sentaks hatası oluşur: kopya R-Value olarak geçirilir, `doldur`'un `const` olmayan L-Value referans parametresi ona bağlanamaz. | [thread.jthread.cons]/4.3 (Mandates); test iki derleyicide hata verdi | doğru |
| baa691c2 | cümle | **Referansla ya da göstericiyle geçirilen nesne, onu kullanan iş parçacığından uzun yaşamalıdır.** `detach` bu koşulu kolayca bozar: | [basic.life]/6–7; ömür bittikten sonra kullanım tanımsız | doğru |
| 084e4c7f | kod | 6 satır, ilki: `void baslat()` | Yorum doğru: [basic.life]/7 | uygun |
| 6f54cb6a | cümle | `yerel`'den sonra tanımlanan ve `detach` edilmeyen bir `std::jthread`, `yerel` yok edilmeden önce `join` eder; bu hata oluşmaz. | [thread.jthread.cons]/11 ve yerel nesnelerin ters sırada yok edilmesi ([stmt.jump.general]/2 Not 1) | doğru |
| bcaf6ccc | cümle | `std::this_thread` isim alanındaki fonksiyonlar, onları çağıran iş parçacığıyla ilgilidir (süreler ve zaman noktaları: Cilt I, Kısım 28): | [thread.thread.this] | doğru |
| a429151d | tablo | Fonksiyon: `get_id()`; Ne yapar: İş parçacığının kimliğini döndürür | [thread.thread.this]/1 | doğru |
| 31ecbd6d | tablo | Fonksiyon: `sleep_for(süre)`; Ne yapar: İş parçacığını en az bu süre kadar bekletir | [thread.thread.this]/7, [thread.req.timing]/2–3 | doğru |
| 12797361 | tablo | Fonksiyon: `sleep_until(an)`; Ne yapar: İş parçacığını bu zaman noktasına kadar bekletir | [thread.thread.this]/4, [thread.req.timing]/4 | doğru |
| 56e61e72 | tablo | Fonksiyon: `yield()`; Ne yapar: Başka bir iş parçacığının çalıştırılması için fırsat verir | [thread.thread.this]/2 | doğru |
| 7bcde545 | cümle | Kimliğin türü `std::thread::id`'dir. | [thread.syn], [thread.jthread.class.general] (id = thread::id) | doğru |
| 0317ede2 | cümle | Kimlikler karşılaştırılabilir ve akıma yazılabilir; çıktının biçimi belirtilmemiştir. | [thread.thread.id]/2, /6–9 | doğru |
| abc7c3a0 | cümle | `t.get_id()` ise `t`'nin temsil ettiği iş parçacığının kimliğini verir. | [thread.thread.member]/12 | doğru |
| d3cc47d7 | kod | 14 satır, ilki: `std::thread::id ana;` | Çalıştırıldı; ana, iş parçacığı başlamadan yazıldığı için data race yok ([thread.jthread.cons]/6) | uygun |
| a9e681b9 | cümle | Bekleme, istenenden uzun sürebilir. | [thread.req.timing]/2–3 | doğru |
| f8cb72a2 | cümle | Bir koşulun sağlanmasını uyuyarak beklemeyin; bunun için `std::condition_variable` (Kısım 15.4) ya da semafor (Kısım 15.12) vardır. |  | uygun |
| 3636cdbf | cümle | `std::thread::hardware_concurrency()`, donanımın aynı anda yürütebileceği iş parçacığı sayısını döndürür. | [thread.thread.static]/1 | doğru |
| bb764388 | cümle | Değer yalnızca bir ipucudur ve belirlenemiyorsa 0 olabilir. | [thread.thread.static]/1 ve Not 1 | doğru |
| e40c817d | cümle | Birden çok iş parçacığının aynı anda `std::cout`'a yazması varsayılan durumda *data race* oluşturmaz, ama yazılan karakterler birbirine karışabilir. | [iostream.objects.overview]/7 ve Not 2: eşlenmiş akıma eş zamanlı erişim data race değil; not: karakterler karışabilir | doğru |
| 87c6799c | cümle | *Data race* güvencesi, `std::ios_base::sync_with_stdio(false)` çağrıldıktan sonra geçerli değildir. | [iostream.objects.overview]/7 ("synchronized"), [ios.members.static]/1, [iostreams.threadsafety]/1 | doğru |
| ac90a5c5 | cümle | C++20'de gelen `std::osyncstream` (`<syncstream>`) kendisine yazılanları biriktirir ve yok edilirken hedef akıma tek parça hâlinde aktarır: | [syncstream.syncbuf.overview]/1, [syncstream.syncbuf.members]/1; N4861'de var, N4659'da yok | doğru |
| 9764b6a8 | kod | 5 satır, ilki: `#include <syncstream>` | Derlendi, çalıştırıldı; [syncstream.osyncstream.overview] Örnek 2 ile aynı biçim | uygun |
| 427c9cea | cümle | Satırların bölünmemesi için o akıma yazan bütün iş parçacıkları `std::osyncstream` kullanmalıdır. | [syncstream.syncbuf.overview]/1: atomiklik yalnızca öteki basic_syncbuf'lara göre | doğru |
| f31d8d99 | atıf | Cilt I, Kısım 27.1 | 27.1 std::thread'i anlatıyor | uygun |
| 6355cbf7 | atıf | Cilt I, Kısım 32.1 | 32.1'de std::ref başlığı var | uygun |
| 3168def8 | atıf | Cilt I, Kısım 28 | 28.2 süreler, 28.3 zaman noktaları | uygun |
| d75e3331 | atıf | Cilt II, Kısım 15.4 |  | uygun |
| e0c4ba5e | atıf | Cilt II, Kısım 15.12 | 15.12 semaforla haber vermeyi anlatıyor | uygun |
| d1181a09 | başlık | 15.2 İş parçacığı yönetimi; Argüman geçirmek; `std::this_thread`; tablo: Fonksiyon / Ne yapar; Karışmayan çıktı | Giderildi: durma isteği (stop request) 15.2'de ilk geçtiği yerde tanıtılıyor, sözlükte var; 15.14 aynı karşılığı kullanıyor. | uygun |

## 15.3 Kilit türleri

`cilt-2-ileri/kisim-15-concurrency/15-03-kilit-turleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a23436fb | cümle | Standart kütüphane altı `mutex` türü sunar: | [thread.mutex.requirements.mutex.general]/1 | doğru |
| 68b6a877 | tablo | Tür: `std::mutex`; Ne zaman: Varsayılan |  | uygun |
| 0159f202 | tablo | Tür: `std::recursive_mutex`; Ne zaman: Aynı iş parçacığı aynı kilidi birden fazla alabilmeli | [thread.mutex.recursive]/3 | doğru |
| 574216f8 | tablo | Tür: `std::timed_mutex`; Ne zaman: Kilit için zaman aşımı gerekiyor | [thread.timedmutex.class] | doğru |
| ecf8465c | tablo | Tür: `std::recursive_timed_mutex`; Ne zaman: İkisi birden | [thread.timedmutex.recursive]/1, /3 | doğru |
| 521ceab4 | tablo | Tür: `std::shared_mutex`; Ne zaman: Çok okuyan, az yazan (C++17) | [thread.sharedmutex.requirements.general]/2; N4659'da var, N4140'ta yok | doğru |
| 1b27636e | tablo | Tür: `std::shared_timed_mutex`; Ne zaman: Çok okuyan, az yazan; zaman aşımıyla (C++14) | [thread.sharedtimedmutex.class]; N4140'ta var, N3337'de yok | doğru |
| de4cf735 | cümle | `std::shared_mutex`, okuyucuların **aynı anda** girmesine izin verir; yazıcı ise kilidi tek başına alır. | [thread.sharedmutex.requirements.general]/2 | doğru |
| 4d836ae1 | kod | 3 satır, ilki: `std::shared_mutex m;` | Derlendi, çalıştırıldı | uygun |
| cf4cd879 | cümle | Kilit sarmalayıcıları da dörde ayrılır: | [thread.lock.guard], [thread.lock.scoped], [thread.lock.unique], [thread.lock.shared] | doğru |
| d9f4e2bc | tablo | Sarmalayıcı: `std::lock_guard`; Özelliği: En basit; taşınamaz, ertelenemez | [thread.lock.guard] (kopya silinmiş, defer_lock kurucusu yok) | doğru |
| e79a9633 | tablo | Sarmalayıcı: `std::unique_lock`; Özelliği: Taşınabilir, ertelenebilir, `std::condition_variable` ile çalışır | [thread.lock.unique.general]/1, [thread.lock.unique.cons]/4, [thread.condition.general]/1 | doğru |
| a0a2e5f0 | tablo | Sarmalayıcı: `std::scoped_lock`; Özelliği: **Birden fazla** kilidi *deadlock*'a yol açmadan alır (C++17) | [thread.lock.scoped]/2, [thread.lock.algorithm]/5; N4659 | doğru |
| f358db23 | tablo | Sarmalayıcı: `std::shared_lock`; Özelliği: Paylaşımlı erişim (C++14); paylaşımlı kilitlenebilen türlerle çalışır, ör. `std::shared_timed_mutex` (C++14) ve `std::shared_mutex` (C++17) | [thread.lock.shared.general]/1: Mutex, Cpp17SharedLockable olmalı. shared_lock ve shared_timed_mutex N4140'ta, shared_mutex N4659'da var; iki türle derlendi. | doğru |
| 0d8f3500 | cümle | **Deadlock**, iş parçacıklarının birbirini, kimi zaman da tek bir iş parçacığının kendisini beklediği için ilerleyememesidir. | [defns.deadlock]: "one or more threads..." | doğru |
| a7f539b6 | cümle | En sık görülen biçimi, iki kilidin ters sırada alınmasıdır: |  | uygun |
| 499b1f5c | kod | 14 satır, ilki: `class Tampon {` | Hata bilerek gösteriliyor; yorumu doğru, scoped_lock'lu biçimi derlenip çalıştırıldı | uygun |
| 2247fb19 | cümle | Bir iş parçacığı `x.degistir(y)`, öteki aynı anda `y.degistir(x)` çağırırsa ilki `x`'in, ikincisi `y`'nin kilidini alabilir. |  | uygun |
| da75964d | cümle | Bundan sonra her biri ötekinin tuttuğu kilidi bekler; ikisi de sonsuza kadar bekler. | [thread.mutex.requirements.mutex.general]/7, [defns.deadlock] | doğru |
| 7aac389a | cümle | `std::scoped_lock` bütün kilitleri birlikte alarak bunu önler. | [thread.lock.scoped]/2, [thread.lock.algorithm]/5 | doğru |
| 3840929d | cümle | `degistir`'deki iki satırın yerine tek satır yazılır: |  | uygun |
| d82241f7 | kod | 1 satır, ilki: `std::scoped_lock kilit{m, diger.m};         // yazılma sırası fark etmez` | [thread.lock.algorithm]/5; test: x.degistir(y) ile y.degistir(x) eş zamanlı 1000'er kez | uygun |
| 1742de51 | cümle | `std::scoped_lock` birden çok kilidi `std::lock` fonksiyonuyla alır. | [thread.lock.scoped]/2 | doğru |
| b81e3c52 | cümle | Standart, `std::lock`'un kilitleri hangi sırayla deneyeceğini belirtmez, ama bu denemelerin *deadlock*'a yol açmayacağını garanti eder. | [thread.lock.algorithm]/5 | doğru |
| b560bd72 | cümle | Garanti, **aynı çağrıda alınan kilitler** içindir. | [thread.lock.algorithm]/5: güvence yalnızca argümanların kilitlenme dizisi için | doğru |
| 506f2bc6 | cümle | İş parçacığı başka bir kilidi zaten tutuyorken yenisini alıyorsa ters sıra sorunu geri gelebilir; bu durumda kilitler programın her yerinde aynı sırayla alınmalıdır. | [defns.deadlock], [thread.lock.algorithm]/5 | doğru |
| 4dcacd79 | cümle | Aynı `std::mutex`'i listeye iki kez yazmak ise tanımsız davranıştır; `this == &diger` denetimi bu yüzden gereklidir. | [thread.mutex.requirements.mutex.general]/6, /14: ön koşul ihlali; std::lock iki argümanı da kilitler | doğru |
| 84620186 | cümle | `std::lock` yalnızca kilitleri alır, bırakmayı üstlenmez. | [thread.lock.algorithm]/5 | doğru |
| 24220827 | cümle | Doğrudan kullanıldığında bırakma işi bir sarmalayıcıya verilir. |  | uygun |
| 02e7a526 | cümle | Bunun yaygın iki yolu vardır: |  | uygun |
| f480ff53 | kod | 12 satır, ilki: `void once_al()` | Derlendi, eş zamanlı çalıştırıldı; [thread.lock.guard]/3–4, [thread.lock.unique.cons]/4 | uygun |
| 66dca023 | not | Standart Notu — C++17 | P0156R2; std::scoped_lock N4659'da var, N4140'ta yok | doğru |
| bcb1692a | cümle | **C++17 öncesi:** Birden çok kilit `std::lock` ile alınır, her biri için `std::adopt_lock` ile ayrı bir `std::lock_guard` kurulurdu. | P0156R2 girişindeki örnek; N4140 [thread.lock.guard] | doğru |
| be01d814 | cümle | **C++17 ile:** `std::scoped_lock kilit{m1, m2};` ikisini birden yapar. | [thread.lock.scoped]/2, /6 | doğru |
| 90be6e3f | cümle | **Neden değişti:** İki adımlı yazım, tek kilitli duruma göre daha karmaşıktı; bu yüzden kodda sık sık *deadlock*'a açık biçimde ayrı ayrı alınan kilitlere ya da hata gönderildiğinde kilidi bırakmayan elle `unlock` çağrılarına rastlanıyordu (P0156R2). | P0156R2: "a lot more advanced and error-prone than the single lock case"; iki örnek (ayrı lock_guard'lar, elle unlock) orada | doğru |
| d159b8f3 | cümle | **C++17'den itibaren `std::lock_guard` yerine `std::scoped_lock` kullanın.** Tek kilitle de çalışır; ikinci bir kilit gerektiğinde sarmalayıcıyı değiştirmeden onu listeye eklersiniz. | [thread.lock.scoped]/1.1, /2; tavsiye kısmı yorum | doğru |
| 1dac825a | cümle | Argümansız `std::scoped_lock kilit;` satırı da derlenir, ama hiçbir şeyi kilitlemez. | [thread.lock.scoped]/2 ("sizeof...(MutexTypes) is 0, no effects"); iki derleyicide derlendi | doğru |
| 27bfe782 | cümle | **Livelock**'ta iş parçacıkları bloklanmaz, ama sürekli birbirlerine yer verdikleri için hiçbiri işini yapamaz. | Standart terimi tanımlamaz; yerleşik anlamı | uygun |
| 83a77526 | cümle | Dar bir koridorda karşılaşan iki kişinin hep aynı yana çekilmesi gibidir. |  | uygun |
| b5e006fd | cümle | Çoğu zaman *deadlock*'tan kaçınmak için elle yazılan "alamazsan bırak, yeniden dene" döngüsünden doğar: |  | uygun |
| d7a37e98 | kod | 12 satır, ilki: `std::mutex m1, m2;` | Derlendi, iki yönden eş zamanlı çalıştırıldı; [thread.mutex.requirements.mutex.general]/15 | uygun |
| f0f9f755 | cümle | Bir iş parçacığı `calis(m1, m2)`, öteki `calis(m2, m1)` çağırırsa her biri ilk kilidini alıp ötekinin elindekini deneyebilir; ikisi de başaramaz, kilidini bırakır ve aynı şeyi yineler. |  | uygun |
| 056f6e8e | cümle | Döngü zamanlama değişince kendiliğinden çözülebilir, ama bunun ne kadar süreceği bilinemez; bu arada iki iş parçacığı da işlemciyi boşuna çalıştırır. |  | uygun |
| fd8ea031 | cümle | Kesin çözüm, kilitleri her yerde aynı sırayla almaktır: iş parçacıklarından biri ötekini bekler, geri çekilmek ve yeniden denemek gerekmez. |  | uygun |
| c1ca50e7 | cümle | Sıra, `calis`'teki gibi çağıranlara bağlıysa ve iki kilit aynı yerde alınıyorsa, elle döngü yazmak yerine önceki başlıktaki `std::scoped_lock` kullanılır; standart onun *deadlock*'a yol açmayacağını güvence altına alır. | [thread.lock.scoped]/2, [thread.lock.algorithm]/5 | doğru |
| 6c07d651 | cümle | Bu güvence yalnızca *deadlock* içindir; kilitlerin hangi yöntemle alınacağı standartta belirtilmemiştir. | [thread.lock.algorithm]/5 ve Not 3 | doğru |
| c93efb4d | cümle | Bir kilit alınamadığında yeniden denemek zorunluysa denemelerin arasına rastgele uzunlukta bir bekleme koymak *livelock* olasılığını azaltır, ama sıfırlamaz; bekleme, ilk kilit bırakıldıktan sonra, yani `k1`'in kapsamı dışında yapılmalıdır. | k1 kapsamı içinde beklemek ilk kilidi tutar; koda uygun | uygun |
| a7d2df83 | cümle | Bir iş parçacığının zaten tuttuğu `std::mutex`'i yeniden almaya çalışması tanımsız davranıştır (Cilt I, Kısım 27.3); standardın bir notu, programın böyle *deadlock*'a girebileceğini belirtir. | [thread.mutex.requirements.mutex.general]/6; [thread.mutex.class]/4 Not 2 | doğru |
| 8b3899c3 | cümle | Bu genellikle, kilidi alan bir üye fonksiyon kilidi alan başka bir üye fonksiyonu çağırdığında olur. |  | uygun |
| 05a04df7 | cümle | `std::recursive_mutex`, kilidi tutan iş parçacığının onu yeniden almasına izin verir: | [thread.mutex.recursive]/3 | doğru |
| 57ec4498 | kod | 13 satır, ilki: `class Veritabani {` | Derlendi, çalıştırıldı | uygun |
| d957b085 | cümle | Kilit kaç kez alındıysa o kadar bırakılmalıdır; başka bir iş parçacığı onu ancak hepsi bırakıldıktan sonra alabilir. | [thread.mutex.recursive]/3 | doğru |
| ebc8637b | cümle | Bir iş parçacığının kilidi kaç kez alabileceği belirtilmemiştir; sınır aşılırsa `lock()` `std::system_error` türünden bir hata gönderir. | [thread.mutex.recursive]/3 | doğru |
| afdbcacf | cümle | Çoğu zaman `std::mutex` ile daha yalın bir çözüm vardır: kilidi yalnızca `public` fonksiyonlar alır; işi, kilidin zaten alındığını varsayan `private` fonksiyonlar yapar. |  | uygun |
| 9e54b8a1 | cümle | `public` fonksiyonlar birbirini değil, bu `private` fonksiyonları çağırır. |  | uygun |
| ed36e48b | cümle | Böylece hangi fonksiyonun kilit alınmışken çalıştığı koddan anlaşılır; kilit yeniden alınabildiğinde ise içteki fonksiyon, dıştakinin yarım bıraktığı bir durumu fark etmeden görebilir. |  | uygun |
| eca91fa8 | cümle | Kilidi sınırsız beklemek istemiyorsanız `std::timed_mutex` kullanılır. | [thread.timedmutex.requirements.general]/4, /11 | doğru |
| 100a820d | cümle | `try_lock_for` verilen süre dolana kadar, `try_lock_until` verilen zaman noktasına kadar dener; ikisi de kilidin alınıp alınmadığını `bool` olarak döndürür. | [thread.timedmutex.requirements.general]/4, /6–7, /11, /13–14 | doğru |
| 100b9571 | cümle | `std::unique_lock`'un süre alan kurucu işlevi `try_lock_for`'u çağırır; kilidin alınıp alınmadığı nesnenin `bool`'a dönüşümüyle sınanır: | [thread.lock.unique.cons]/15–16, [thread.lock.unique.obs]/2 | doğru |
| 595b8d85 | kod | 10 satır, ilki: `std::timed_mutex m;` | Çalıştırıldı: kilit başkasındayken en az 50 ms sonra false | uygun |
| 6673cbc0 | cümle | Olumsuz sonuç, kilidin o sırada başkasında olduğunu kanıtlamaz: standart, kilit boşken de alınacağını garanti etmez. | [thread.timedmutex.requirements.general]/4 Not 2 | doğru |
| 1f201811 | cümle | Verilen süre kesin bir üst sınır değildir; çağrı biraz daha geç dönebilir. | [thread.req.timing]/2–3 | doğru |
| 94e15dc3 | atıf | Cilt I, Kısım 27.3 | 27.3 yeniden almanın tanımsız olduğunu söylüyor | uygun |
| 32239dec | başlık | 15.3 Kilit türleri; tablo: Tür / Ne zaman; tablo: Sarmalayıcı / Özelliği; Deadlock; Livelock; `std::recursive_mutex`; `std::timed_mutex` | deadlock ve livelock sözlükte, metinde açıklanmış | uygun |

## 15.4 `std::condition_variable`

`cilt-2-ileri/kisim-15-concurrency/15-04-std-condition-variable.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cf84e975 | cümle | Bir iş parçacığının, belirli bir koşul sağlanana kadar beklemesini sağlar. | [thread.condition.general]/1 | doğru |
| 3ba0a8d3 | cümle | Meşgul bekleme *(busy wait)* yerine iş parçacığı uyutulur. | [thread.condition.general]/1, [thread.condition.condvar]/8 (bloklar) | doğru |
| 26ea3c52 | kod | 15 satır, ilki: `#include <condition_variable>` | Derlendi, her iki sırada çalıştırıldı; [thread.condition.condvar]/13–14 | uygun |
| 743bddc9 | cümle | Bir işi, kilit altında denetlenen bir koşul sağlanana kadar iş parçacığını bloklayarak bekletip ondan sonra yapmaya **guarded suspension** denir; `bekleyen` bunun en yalın örneğidir. | Kalıbın tanımı yaygın tanımla uyuşuyor (kilit ve ön koşul sağlanana kadar çağrıyı askıya almak); standart terimi değil. Sözlükte var, örnek kalıbı gösteriyor. | uygun |
| f364d12a | cümle | Üç nokta önemlidir. |  | uygun |
| 2e4a7107 | cümle | **`std::unique_lock` gerekir**, `std::lock_guard` yetmez; `wait` çağrısı kilidi geçici olarak bırakır ve uyandığında yeniden alır. | [thread.condition.condvar]: wait(unique_lock<mutex>&), /8; lock_guard ile çağrı iki derleyicide hata | doğru |
| b7d40b30 | cümle | **Koşul yüklemi yazılmalıdır.** Yüklemsiz `wait`, bir bildirim gelmeden de uyanıp dönebilir: buna **yalancı uyanma** *(spurious wakeup)* denir. | [thread.condition.condvar]/8.3 | doğru |
| 9af75115 | cümle | Ayrıca bildirim, bekleme başlamadan önce gelmiş olabilir. | [thread.condition.condvar]/5–6: yalnızca o anda bekleyenler uyanır | doğru |
| ec084720 | cümle | Yüklemli biçim `while (!pred()) wait(lock);` ile eşdeğerdir: koşulu beklemeden önce ve her uyanışta yeniden denetler. | [thread.condition.condvar]/13 | doğru |
| 5dd49ca1 | cümle | Yüklemsiz biçim ancak böyle bir döngünün içinde doğru kullanılır. | [thread.condition.condvar]/8.3'ün sonucu | uygun |
| 90038b48 | cümle | **Koşulu değiştiren kod kilit altında olmalıdır**, aksi hâlde bildirim kaçırılabilir. | [thread.condition.general]/3-4: kilitsiz değişiklik, yüklem denetimi ile beklemeye giriş arasına düşebilir. Eksik giderildi: hemen sonraki cümle data race'i söylüyor ([intro.races]/21). | doğru |
| 26a1841b | cümle | Koşul atomik değilse, bekleyenin okumasıyla arasında *happens-before* ilişkisi (Kısım 15.1) kurulmayan kilitsiz bir yazma ayrıca *data race*'tir, yani tanımsız davranıştır. | [intro.races]/21: en az biri atomik olmayan, biri ötekine göre happens-before olmayan çakışan iki erişim data race'tir ve tanımsız davranıştır. | doğru |
| 0e4cf160 | cümle | `notify_one` bir bekleyeni, `notify_all` hepsini uyandırır. | [thread.condition.condvar]/5–6 | doğru |
| 45fb4170 | atıf | Cilt II, Kısım 15.1 | 15.1'de happens-before ayrı başlıkta anlatılıyor, data race tanımına da bağlanıyor. | uygun |
| 7da72540 | başlık | 15.4 `std::condition_variable` | busy wait, spurious wakeup, guarded suspension tanıtılmış ve sözlükte | uygun |

## 15.5 `std::future` ve `std::promise`

`cilt-2-ileri/kisim-15-concurrency/15-05-std-future-ve-std-promise.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c9524abc | cümle | İki iş parçacığı arasında **tek seferlik bir değer kanalı** kurar. | [futures.overview]/1, [futures.state]/1; get sonrası valid() false ([futures.unique.future]/17), ikinci set_value hata ([futures.promise]/18–19) | doğru |
| 6eb8639d | cümle | `std::promise` yazan taraftır, `std::future` okuyan. | [futures.state]/3–4 | doğru |
| b8594023 | kod | 14 satır, ilki: `#include <future>` | Derlendi, çalıştırıldı (42) | uygun |
| 522bddb4 | cümle | **Hata da bu kanaldan taşınır.** Üretici tarafta oluşan bir hata `set_exception` ile saklanır ve `get()` çağrısında yeniden gönderilir. | [futures.promise]/21, [futures.unique.future]/19; test | doğru |
| d86fb7e1 | cümle | Bu, Kısım 13.4'teki `std::exception_ptr` mekanizmasının hazır bir uygulamasıdır. | [futures.promise]/21 (exception_ptr saklar); 13.4 aynı bağı kuruyor | doğru |
| 3ec1e015 | cümle | Tek yol değildir: `std::exception_ptr`, senkronizasyonla korunan sıradan bir değişkenle de başka bir iş parçacığına aktarılabilir. | [propagation]/1 ve devamı: exception_ptr kopyalanabilen sıradan değer | doğru |
| 5bc7ae05 | cümle | `std::thread` ya da `std::jthread`'e verilen fonksiyondan yakalanmadan kaçan hatada ise `std::terminate` çağrılır. | [thread.thread.constr]/5, [thread.jthread.cons]/5 | doğru |
| 01b4650e | cümle | **`get()` yalnızca bir kez çağrılabilir.** Sonucu alır ve `std::future`'ın kanalla bağını keser; ardından `valid()` `false` döndürür ve `get()`'i yeniden çağırmak tanımsız davranıştır. | [futures.unique.future]/16-17: get paylaşılan durumu bırakır, valid() false olur; /3: bu durumda get çağırmak tanımsızdır. | doğru |
| 57ff87dd | cümle | Aynı sonucu birden çok iş parçacığı bekleyecekse `share()` ile bir `std::shared_future` elde edilir. | [futures.unique.future]/14: share(), shared_future<R>(std::move(*this)) döndürür; [futures.shared.future]/1 paylaşılan durumu birden çok nesnenin paylaşabildiğini söyler. | doğru |
| b713ceed | cümle | `std::shared_future` kopyalanabilir, `get()` de birden çok kez çağrılabilir; her iş parçacığına kendi `std::shared_future` kopyası verilir: | [futures.shared.future]: kopyalayan kurucu var, get() const ve paylaşılan durumu bırakmaz; /2'deki not aynı nesnenin üyelerinin birbiriyle senkronize olmadığını söyler, kopya önerisi bununla uyumlu. | doğru |
| 46e12689 | kod | 8 satır, ilki: `void dagit()` | g++-16 ve clang++ ile C++23'te derlendi; iki iş parçacığı da 42'yi alıyor (43 ve 44 yazıldı). | uygun |
| d4b276a3 | atıf | Cilt II, Kısım 13.4 | 13.4 std::exception_ptr'yi anlatıyor | uygun |
| 26636554 | başlık | 15.5 `std::future` ve `std::promise` |  | uygun |

## 15.6 `std::async`

`cilt-2-ileri/kisim-15-concurrency/15-06-std-async.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b1ccf370 | cümle | Verilen fonksiyonu, **başlatma ilkesine** *(launch policy)* göre ayrı bir iş parçacığında ya da sonuç istendiğinde çalıştırır ve sonucuna erişmek için bir `std::future` döndürür; `std::promise` ve iş parçacığı nesnesi yazmak gerekmez. | [futures.async]/1 ve /3.1-3.2: async ilkesinde yeni iş parçacığındaymış gibi, deferred ilkesinde ilk süresiz beklemede çalışır; sonuç future ile alınır. | doğru |
| b84684b9 | kod | 2 satır, ilki: `std::future<int> f = std::async(std::launch::async, [] { return 42; });` | Derlendi, çalıştırıldı (42) | uygun |
| 6f6a93be | cümle | Başlatma ilkesi için standart iki değer tanımlar. | [future.syn]: enum class launch içinde async ve deferred; ek değerler gerçeklemeye bırakılmış. | doğru |
| 68ababd4 | cümle | Değerler bir bit maskesidir, birleştirilebilir ve gerçekleme ek değerler tanımlayabilir. | [future.syn]: launch bitmask türü, "implementation-defined" ek değerler, Not 1 | doğru |
| 24a7966a | cümle | İlke **açıkça yazılmalıdır**: |  | uygun |
| 1e6b07dc | tablo | İlke: `std::launch::async`; Davranış: Sanki yeni bir iş parçacığında çalışır | [futures.async]/3.1 | doğru |
| 1865ded9 | tablo | İlke: `std::launch::deferred`; Davranış: İlk `get()` ya da `wait()` çağrısına kadar çalışmaz, sonra o çağrıyı yapan iş parçacığında çalışır; `wait_for` ve `wait_until` onu çalıştırmaz | [futures.async]/3.2, [futures.unique.future]/22–23, /25–26; test | doğru |
| 156c3816 | cümle | İlke yazılmazsa çağrı `std::launch::async \| std::launch::deferred` ile aynıdır ve seçim **gerçeklemeye bırakılır**. | [futures.async]/3 | doğru |
| 4bec66dc | cümle | Seçim çalışma anında da yapılabilir; kodunuz *concurrent* çalışmayabilir. | [futures.async]/3.2 (Recommended practice), /8 Not 3 | doğru |
| 7a0981fc | cümle | Bir tuzağı daha vardır: `std::launch::async` ile (ya da birden çok ilke verildiğinde veya ilke yazılmadığında gerçeklemenin `std::launch::async`'i seçmesiyle) başlatılmış ve henüz bitmemiş bir işin sonucuna bağlı son `std::future` ya da `std::shared_future` nesnesi yok edilirken **sonlandırıcı işlev işin bitmesini bekler.** | [futures.state]/5.3 (async ile oluşmuş, hazır olmayan durumun son başvurusu bırakılırken bloklayabilir) ve [futures.async]/4.2. shared_future ile de sınandı. | doğru |
| afe90fef | cümle | (`std::launch::deferred` ile başlatılan işi sonlandırıcı işlev çalıştırmaz; daha önce `get()` ya da `wait()` çağrılmadıysa iş hiç çalışmaz.) | [futures.async]/3.2, /4 Not 1, [futures.state]/5; test | doğru |
| efd9ee95 | cümle | `std::launch::async` ile yapılan bir `std::async` çağrısının döndürdüğü `std::future`'ı kullanmadan atarsanız geçici `std::future` hemen yok olur ve satır, iş bitene kadar bekler: | [futures.state]/5.3 ve [futures.async]/4.2; 200 ms süren işle sınandı, satır iş bitene kadar bekledi. | doğru |
| ecc13eb0 | kod | 2 satır, ilki: `std::async(std::launch::async, is);     // concurrent DEĞİL — bu satır bekler` | Derlendi; ilk satır yalnızca [[nodiscard]] uyarısı verir | uygun |
| 53fa2871 | başlık | 15.6 `std::async`; tablo: İlke / Davranış | launch policy tanıtılmış ve sözlükte | uygun |

## 15.7 `std::packaged_task`

`cilt-2-ileri/kisim-15-concurrency/15-07-std-packaged-task.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f63f32f7 | cümle | Bir çağrılabilir nesneyi sarmalar ve sonucunu bir `std::future` üzerinden sunar. | [futures.task.general]/1-2; [futures.task.members]/16-17 (get_future) | doğru |
| 2faf79a2 | cümle | `std::async`'ten farkı, **ne zaman çalışacağına siz karar verirsiniz.** | [futures.task.members]/20: görev operator() çağrılınca çalışır; [futures.async]/3: async'te çalıştırmayı ilke ve gerçekleme belirler | doğru |
| 9e18988d | kod | 4 satır, ilki: `std::packaged_task<int()> gorev{[] { return 42; }};` | [futures.task.members]/2-5, [thread.jthread.cons]/4-5; test: iki derleyicide 42 | uygun |
| a2a61933 | cümle | İş parçacığı havuzu kurarken temel yapı taşıdır: görevler `std::packaged_task` olarak kuyruğa konur, havuzdaki iş parçacıkları sırayla alıp çalıştırır (Kısım 15.14). | Kısım 15.14'teki havuzla uyuşuyor: std::queue<std::packaged_task<void()>>, işçiler önden alır | uygun |
| 0ad659de | atıf | Cilt II, Kısım 15.14 | 15.14 görevleri std::packaged_task kuyruğunda tutan havuzu anlatıyor | uygun |
| 5fdab2f8 | başlık | 15.7 `std::packaged_task` |  | uygun |

## 15.8 Atomik işlemler

`cilt-2-ileri/kisim-15-concurrency/15-08-atomik-islemler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fd371348 | cümle | Cilt I Kısım 27.2'de anlatılan *data race*'ten `std::mutex` kullanmadan kaçınmanın yollarından biridir. | [intro.races]/21: data race için erişimlerden en az biri atomik olmamalıdır. Cilt I 27.2 data race'i ve öteki kaçınma yollarını anlatıyor. | doğru |
| ddcae89f | cümle | Atomik bir işlem bölünemez; yarım görülemez. | [atomics.order]/1 Not 2: bir atomik nesneye erişim, o nesneye öteki atomik erişimlere göre bölünmezdir | doğru |
| 11a5356d | kod | 3 satır, ilki: `#include <atomic>` | [atomics.types.memop]/6; test: 4x10000 artırma 40000 verdi | uygun |
| d67e5079 | cümle | `std::atomic<T>` bir sınıf şablonudur. | [atomics.types.generic.general], [atomics.syn] | doğru |
| ecf27ba3 | cümle | Temel işlemleri: `load`, `store`, `exchange`, `compare_exchange_weak` ve `compare_exchange_strong`. | [atomics.types.generic.general] özeti; [atomics.types.operations]/6-28 | doğru |
| fb3f2a66 | cümle | `is_lock_free()` üye fonksiyonu, nesnenin atomik işlemlerinin **kilitsiz** *(lock-free)* olup olmadığını bildirir. | [atomics.types.operations]/5, [atomics.lockfree]/3 | doğru |
| 5c6d3fbe | cümle | `is_always_lock_free` (C++17) ise türün işlemlerinin her zaman kilitsiz olup olmadığını derleme zamanında bildirir; değeri `true` ise `is_lock_free()` de `true` döner. | [atomics.types.operations]/4-5 ve Not 3 (tutarlılık); N4659 [atomics.types.generic]'te var, N4140'ta yok | doğru |
| 6b0019be | cümle | Kilitsiz olmayan işlemler bloklayabilir. | [atomics.lockfree]/4: potansiyel olarak bloklayan sayılır | doğru |
| 11f1996b | cümle | İşlemleri kilitsiz olmayan bir atomik tür de *data race*'i önler; standart performans hakkında bir şey söylemez. | [intro.races]/21 (atomik eylemler data race oluşturmaz, kilitsizlik koşulu yok); [atomics.lockfree]/1-4 başarım koşulu koymaz, başarım yalnızca bağlayıcı olmayan notlarda geçer | doğru |
| 0017e41a | cümle | C++20'ye kadar **her zaman kilitsiz olma garantisi veren** tek tür `std::atomic_flag`'ti. | N4659 [atomics.flag]/2, [atomics.lockfree] (başka tür için şart yok); N3337 [atomics.flag] notu başka hiçbir türün kilitsiz işlem gerektirmediğini açıkça söylüyor | doğru |
| c7ad7637 | cümle | C++20'den beri **barındırılan** *(hosted)*, yani standart kütüphanenin tamamını sunan gerçeklemelerde `std::atomic_signed_lock_free` ve `std::atomic_unsigned_lock_free` tür eş isimleri de her zaman kilitsizdir. | [atomics.alias]/2: is_always_lock_free true'dur, yalnızca freestanding gerçeklemede isteğe bağlıdır; n4861'de de aynı. Hosted tanımı [intro.compliance.general]/7. | doğru |
| 93389155 | cümle | `std::atomic_flag`'in işlemleri `test_and_set` ve `clear`'dı; C++20 `test`, `wait`, `notify_one` ve `notify_all`'ı ekledi. | [atomics.flag] özeti; N4659 [atomics.flag] özetinde yalnızca test_and_set ve clear var; N4861'de ötekiler eklenmiş | doğru |
| 41227cdc | cümle | İlkel bir kilit kurmaya yeter. | [atomics.flag]/1, /9-12: test-and-set, okuma-değiştirme-yazma işlemidir ve acquire/release sıralaması alır | doğru |
| 8a01e39b | cümle | Atomik işlemlerin üye fonksiyon biçimleri bir `std::memory_order` değeri alabilir; operatör biçimleri (`=`, `++`, `T`'ye dönüşüm) her zaman varsayılanı kullanır. | [atomics.types.generic.general] özeti; [atomics.types.operations]/10, /17; [atomics.types.memop]/2-8 (fetch_add(1) ile eşdeğer) | doğru |
| 68406c75 | cümle | Varsayılan `std::memory_order::seq_cst`'dir (Kısım 15.1). | [atomics.types.generic.general] özetindeki varsayılan argümanlar | doğru |
| d3f5c427 | tablo | Sıralama: `std::memory_order::seq_cst`; Ne garantiler: Bütün `std::memory_order::seq_cst` işlemleri için tek bir toplam sıra; en güçlü | [atomics.order]/4 (tek toplam sıra S), /1.2 ve /1.4 (ayrıca acquire/release etkisi) | doğru |
| 5e35ef78 | tablo | Sıralama: `std::memory_order::acquire` / `std::memory_order::release` / `std::memory_order::acq_rel`; Ne garantiler: `std::memory_order::release` işlemiyle, onun yazdığı değeri okuyan `std::memory_order::acquire` işlemi arasında sıralama (*synchronizes-with*, Kısım 15.1); `std::memory_order::acq_rel` okuyup yazan işlemlerde ikisini birden yapar. Eşleşen yazma ve okuma için yeterlidir; farklı atomik nesnelerdeki işlemler arasında tek bir toplam sıra kurmaz | [atomics.order]/1-2: release ile yazan işlem, değerini okuyan acquire işlemiyle synchronizes-with olur; tek toplam sıra yalnızca seq_cst için vardır (/4). | doğru |
| 9111ca43 | tablo | Sıralama: `std::memory_order::relaxed`; Ne garantiler: Yalnızca atomiklik; başka verilere sıralama getirmez, ama aynı atomik nesne üzerindeki değişikliklerin tek bir sırası yine vardır | [atomics.order]/1.1 ve Not 2; [intro.races]/4 (modification order) | doğru |
| 72906123 | cümle | Altıncı değer `std::memory_order::consume`'dur; standart bir notta onun yerine `std::memory_order::acquire` kullanılmasını önerir. | [atomics.order] enum'u altı değer; /1.3 Not 1. P3475R2 C++26 değişikliğidir, kusur raporu değil | doğru |
| afea055b | cümle | **Varsayılanı değiştirmeyin.** Gevşetilmiş sıralamalar yalnızca ölçümle kanıtlanmış bir darboğaz varsa ve modelin tamamı anlaşılmışsa kullanılır. | Öneri; [atomics.order] Not 5 zayıf sıralamanın sıralı tutarlılığı bozduğunu söyler | uygun |
| 882eeac5 | cümle | Yanlış kullanımı, test ortamında hiç ortaya çıkmayan hatalar üretir. | Öneri kutusunun gerekçesi; dil iddiası yok | uygun |
| 5ea38ae4 | cümle | Sayaç artırma gibi bağımsız işlemlerde `std::memory_order::relaxed` güvenlidir; bayrak ve kilit kurulumunda `std::memory_order::acquire`/`std::memory_order::release` gerekir. | [atomics.order]/10 (okuma-değiştirme-yazma son değeri okur), Not 2; /1.1 relaxed bellek sıralamaz, /2 veri yayımlamak için release/acquire ilişkisi gerekir. seq_cst bunu da içerir (/1.2, /1.4), "gerekir" en az anlamındadır | doğru |
| 381a25e0 | cümle | Aynı kaynağı paylaşan ayrı `std::shared_ptr` nesneleri, farklı iş parçacıklarında senkronizasyonsuz kopyalanabilir, atanabilir ve yok edilebilir. | [util.smartptr.shared.general]/5; [res.on.data.races]/2-3 | doğru |
| 5afc3c70 | cümle | **Aynı `std::shared_ptr` nesnesine** bir iş parçacığı yazarken bir başkası erişiyorsa *data race* oluşur. | [intro.races]/21; [util.smartptr.shared.general]/5 (üye fonksiyonlar shared_ptr nesnesinin kendisini değiştirir) | doğru |
| 2e283b24 | cümle | C++20'de `std::shared_ptr` ve `std::weak_ptr` için gelen `std::atomic` özelleştirmeleri (`<memory>`) bunu önler: | [util.smartptr.atomic.general]/1 Not 1 ve /2; N4861'de var, N4659'da yalnızca serbest fonksiyonlar ([util.smartptr.shared.atomic]) | doğru |
| 4d309744 | kod | 14 satır, ilki: `struct Ayar {` | [util.smartptr.atomic.shared]/2-8; test: g++-16 -std=c++23 ile derlendi, 200'er store/load'da karışık değer yok. Eldeki Clang kütüphanesi bu özelleştirmeyi sunmuyor (kütüphane eksiği) | uygun |
| 0781d7d4 | cümle | `kullan`, `load`'u bir kez çağırıp dönen kopyayla çalıştığı için ya eski ayarı ya da yeni ayarı görür, ikisinin karışımını görmez. | [util.smartptr.atomic.shared]/4, /8 (atomik değiştirme ve okuma); test | doğru |
| 1d386042 | cümle | **Atomik olan yalnızca göstericidir**; gösterdiği nesne korunmaz. | [util.smartptr.atomic.general]/2; [util.smartptr.shared.general]/5 | doğru |
| 1fb6cc07 | cümle | Burada nesne `const` olduğu ve hiç değiştirilmediği için ayrıca kilit gerekmez. | [intro.races]/2, /21: çakışan eylem için en az bir değiştirme gerekir; [res.on.data.races]/3 | doğru |
| 13df377d | cümle | İşlemlerin kilitsiz olup olmadığı gerçeklemeye bağlıdır ve `is_lock_free()` ile sorgulanabilir. | [util.smartptr.atomic.shared] özeti: is_always_lock_free gerçeklemeye bağlı, is_lock_free var | doğru |
| bc6cb776 | atıf | Cilt II, Kısım 15.1 | 15.1 varsayılan seq_cst'yi ve synchronizes-with'i anlatıyor | uygun |
| 7a67263e | atıf | Cilt I, Kısım 27.2 | Cilt I 27.2 data race'i tanımlıyor, 15.8'e atıf veriyor | uygun |
| 668c2809 | başlık | 15.8 Atomik işlemler; Bellek sıralaması; tablo: Sıralama / Ne garantiler; `std::atomic<std::shared_ptr>` |  | uygun |

## 15.9 Paralel algoritmalar

`cilt-2-ileri/kisim-15-concurrency/15-09-paralel-algoritmalar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 988e1b1d | cümle | C++17, STL algoritmalarının çoğuna **çalıştırma ilkesi** *(execution policy)* parametresi ekledi. | N4659 [algorithm.syn], [numeric.ops.overview], [memory.syn]: sayımda 111 addan 84'ünün ExecutionPolicy alan biçimi var; [algorithms.parallel.overloads]/1 | doğru |
| ab9a0226 | cümle | İş parçacığı ve bölme işini kütüphane üstlenir. | [algorithms.parallel.exec]/6-7: iş parçacıklarını kütüphane örtülü olarak oluşturur | doğru |
| 8cdcad66 | kod | 3 satır, ilki: `#include <algorithm>` | [algorithms.parallel.overloads]/1; test: g++-16 ile 1 2 3. Clang'da <execution> desteği yok | uygun |
| 8fd44c97 | cümle | Standart dört ilke tanımlar: `std::execution::seq` (sıralı), `std::execution::par` (paralel), `std::execution::par_unseq` (paralel ve vektörleşmiş), `std::execution::unseq` (yalnızca vektörleşmiş, C++20). | [execution.syn]: dört ilke; unseq N4659'da yok, N4861'de var. Eksik giderildi: sonraki cümle vektörleşmeyi (vectorization) tanıtıyor, sözlükte de var. | doğru |
| ed176d37 | cümle | **Vektörleşme** *(vectorization)*, tek iş parçacığının birden çok veri öğesi üzerinde birlikte çalışan komutlar kullanmasıdır. | [execpol.unseq]/1: "executed on a single thread using instructions that operate on multiple data items". | doğru |
| 30063266 | cümle | `std::execution::seq` dışındaki ilkeler birer izindir, zorunluluk değildir: `std::execution::par` paralel yürütmeye izin verir, ama gerçekleme işi çağıran iş parçacığında da yapabilir. | [algorithms.parallel.exec]/5-8 ve Not 9; /4: seq çağıran iş parçacığında | doğru |
| 29ecbf80 | cümle | Kullanım koşulları katıdır. |  | uygun |
| 825a6d9e | cümle | Geçirdiğiniz çağrılabilir nesneler **data race üretmemeli**. | [algorithms.parallel.exec]/6 Not 6 ve Örnek 1 | doğru |
| 5f780c3b | cümle | `std::execution::par_unseq` ve `std::execution::unseq` durumunda kilit almak gibi **vektörleşmeye uygun olmayan** *(vectorization-unsafe)* kütüphane fonksiyonları da çağrılmamalıdır; çağrılırsa davranış tanımsızdır, çünkü vektörleşme işlemlerin birbirine geçmesine yol açar. | [algorithms.parallel.defns]/4 ve Örnek 2; [algorithms.parallel.exec]/5, /7, Not 4-5, 7-8 | doğru |
| f32b89b8 | cümle | Standart ilkelerin dördünde de algoritmanın çağırdığı bir **öğe erişim fonksiyonundan** *(element access function)*, örneğin geçirdiğiniz karşılaştırıcıdan, hata kaçarsa `std::terminate` çağrılır; bu hata, ilkesiz çağrıdaki gibi çağırana ulaşmaz. | [execpol.seq]/2, [execpol.par]/2, [execpol.parunseq]/2, [execpol.unseq]/2; [algorithms.parallel.defns]/3; test: seq ile hata gönderen karşılaştırıcı terminate çağırdı | doğru |
| 55f38ac9 | cümle | Kazanç her zaman oluşmaz. |  | uygun |
| 52ed547b | cümle | Standart bir iş parçacığı kurulmasını bile garanti etmez; küçük kaplarda paralel yürütmenin ek maliyeti kazancı aşabilir. | [algorithms.parallel.exec]/6-8 ve Not 9: hepsi çağıran iş parçacığında yürütülebilir; maliyet cümlesi "aşabilir" diye koşullu | doğru |
| d58ae01d | cümle | Ölçmeden kullanmayın. |  | uygun |
| 50ed5b12 | başlık | 15.9 Paralel algoritmalar |  | uygun |

## 15.10 Bellek ayırıcı darboğazı

`cilt-2-ileri/kisim-15-concurrency/15-10-ayirici-darbogazi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ebf7af52 | cümle | Standart, kütüphanenin global bellek ayırma ve bırakma fonksiyonlarının (`operator new`, `operator delete`, `std::malloc`, `std::free` gibi) ve bunların yerine kullanıcının koyduğu `operator new`/`operator delete` sürümlerinin *data race* üretmemesini şart koşar; bunu nasıl sağlayacaklarını belirlemez. | [new.delete.dataraces]/1; yöntem belirtilmiyor | doğru |
| fc6536f7 | cümle | Birçok gerçeklemede genel amaçlı bellek ayırıcı bütün iş parçacıklarınca paylaşılır ve kendi içinde senkronizasyon yapar. | "Birçok gerçeklemede" diye sınırlanmış gözlem; standarda mal edilmiyor, terim 17.7 ile aynı. | uygun |
| 3312ca2b | cümle | Çok sayıda küçük nesne ayıran *concurrent* programlarda bu, ölçeklemeyi sınırlayan bir darboğaza dönüşebilir; iş parçacığı sayısını artırmak hızı artırmayabilir. | Koşullu başarım gözlemi; standarda yüklenmemiş | uygun |
| 7e2623ee | cümle | Çözümlerden biri, iş parçacığına özel havuzlar kullanan bir bellek ayırıcı yazmaktır. | Öneri cümlesi; "çözümlerden biri" ile sınırlı, 17.7'deki gerekçeyle tutarlı. | uygun |
| 6280659f | cümle | Kapların ayırma biçimini değiştiren bir bellek ayırıcının sağlaması gereken arayüz Kısım 17.7'de anlatılır. | 17.7 bellek ayırıcının asgari arayüzünü (value_type, allocate, deallocate, ==, dönüştüren kurucu) anlatıyor. | uygun |
| 5745fc81 | atıf | Cilt II, Kısım 17.7 | 17.7 arayüzü anlatıyor ve 15.10'a geri atıf veriyor | uygun |
| f14fc09e | başlık | 15.10 Bellek ayırıcı darboğazı | Terim sözlükle uyumlu (allocator: bellek ayırıcı); 17.7'den gelen atıf doğru, eski başlıkla kalan kullanım yok. | uygun |

## 15.11 `std::call_once`

`cilt-2-ileri/kisim-15-concurrency/15-11-std-call-once.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d65e7d68 | cümle | Bazı işler, kaç iş parçacığı isterse istesin **yalnızca bir kez** yapılmalıdır: ilk kullanımda kurulan bir nesne, bir kez okunan bir ayar dosyası. |  | uygun |
| b550b99b | cümle | `<mutex>` başlığındaki `std::call_once` bunu sağlar. | [mutex.syn]; [thread.once.callonce]/2 | doğru |
| 28ee96df | cümle | İşin yapılıp yapılmadığını `std::once_flag` türünden bir bayrak tutar. | [thread.once.onceflag]/1, /3 | doğru |
| 0090b738 | kod | 9 satır, ilki: `#include <mutex>` | [thread.once.callonce]/2-3; test: 8 iş parçacığı, iki derleyici | uygun |
| f332d6e7 | cümle | İlk argüman bayrak, ikincisi çağrılacak fonksiyon ya da başka bir çağrılabilir nesnedir; varsa sonraki argümanlar ona geçirilir. | [thread.once.callonce]/1-2 (INVOKE) | doğru |
| 514097b2 | cümle | `oku`'yu birçok iş parçacığı aynı anda çağırabilir. | [thread.once.callonce]/2-3 | doğru |
| 97e05b0b | cümle | Biri `kur`'u çalıştırırken ötekiler `std::call_once` içinde onun bitmesini bekler; iş yapıldıktan sonraki çağrılar `kur`'u çalıştırmadan döner. | [thread.once.callonce]/2-3: pasif yürütme ancak dönen yürütme varsa olur, dönen yürütme pasif çağrıların dönüşüyle synchronizes-with | doğru |
| 3096fa79 | cümle | Hepsi `kur`'un yazdığını görür; bu yazma ile `*deger`'i okumak arasında *data race* yoktur. | [thread.once.callonce]/3; [intro.races]/21; test | doğru |
| ed482dda | cümle | **"Bir kez" bayrağa bağlıdır, fonksiyona değil.** Aynı bayrakla farklı fonksiyonlar verilirse, hata gönderilmedikçe yalnızca biri çalışır: | [thread.once.callonce]/2: garanti once_flag'e göre verilir, en çok bir dönen yürütme | doğru |
| 6294998f | kod | 8 satır, ilki: `std::once_flag kayit;` | [thread.once.callonce]/2; test: tek satır yazıldı | uygun |
| 8bb31b36 | cümle | **Fonksiyon hata gönderirse iş yapılmış sayılmaz.** Hata, fonksiyonu çalıştıran `std::call_once` çağrısından dışarı çıkar; aynı bayrağı bekleyen ya da sonradan gelen bir çağrı işi kendi verdiği fonksiyonla yeniden dener. | [thread.once.callonce]/2-4; test: ilk çağrı hata gönderdi, ikincisi çalıştı, üçüncüsü çalışmadı | doğru |
| 9599cb4a | cümle | Kısım 17.5'te anlatılan yerel `static` nesne de iş parçacığı güvenli biçimde, bir kez ilk değer alır; ilk değer verme sırasında hata gönderilirse bir sonraki geçişte yeniden denenir. | [stmt.dcl]/3 | doğru |
| a9b7b8ef | cümle | Program boyunca tek olan bir nesne için, örneğin *Singleton*'da (Kısım 14.9), bu yeter; `std::call_once` gerekmez. | [stmt.dcl]/3 | doğru |
| 7c6eb3a3 | cümle | Aynı garanti bir fonksiyonu bir kez çağırmak için de kullanılabilir (hemen çağrılan lambda: Kısım 12.5): | [stmt.dcl]/3 | doğru |
| 88145c47 | kod | 5 satır, ilki: `void ayarlari_oku() { std::cout << "ayarlar okundu\n"; }` | [stmt.dcl]/3; test: iki çağrıda bir kez yazdı | uygun |
| ef24f051 | cümle | Bir üye fonksiyondaki yerel `static` nesne, sınıfın bütün nesneleri için ortaktır. | [basic.stc.static]/1, [dcl.stc]/4: değişken fonksiyona aittir, tek nesnedir | doğru |
| 3c13664a | cümle | İş **her nesne için ayrı ayrı** bir kez yapılacaksa bayrak veri elemanı olur: | [thread.once.callonce]/2 ve /5'teki örnek (nesnedeki bayrak) | doğru |
| 9e4bebee | kod | 12 satır, ilki: `class Rapor {` | [thread.once.callonce]/5 örneğiyle aynı düzen; test: iki nesne, iki derleyici | uygun |
| 41675a3e | cümle | `std::once_flag` kopyalanamaz ve taşınamaz; bu yüzden `Rapor` da kopyalanamaz ve taşınamaz. | [thread.once.onceflag] özeti; [class.copy.ctor]/10; static_assert ile sınandı | doğru |
| 5a035e2e | cümle | Bayrağı "yapılmadı" durumuna geri döndüren bir üye fonksiyon da yoktur. | [thread.once.onceflag] özeti: üye yok | doğru |
| a6bb3441 | atıf | Cilt II, Kısım 17.5 | 17.5 yerel static nesneyi ve iş parçacığı güvenliğini anlatıyor | uygun |
| 86b51c39 | atıf | Cilt II, Kısım 14.9 | 14.9'da Singleton başlığı var | uygun |
| 493f6276 | atıf | Cilt II, Kısım 12.5 | 12.5 hemen çağrılan lambdayı anlatıyor | uygun |
| 352bcc06 | başlık | 15.11 `std::call_once`; Yerel `static` nesneyle karşılaştırma |  | uygun |

## 15.12 Semaforlar

`cilt-2-ileri/kisim-15-concurrency/15-12-semaforlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 70f90cf4 | cümle | **Semafor** *(semaphore)*, içinde bir sayaç tutan senkronizasyon nesnesidir; sayaç, kalan izinlerin sayısıdır. | [thread.sema.general]/1-2, [thread.sema.cnt]/1 | doğru |
| 370e926a | cümle | `acquire()` bir izin alır: sayaç sıfırdan büyükse onu bir azaltır, sıfırsa bir izin verilene kadar bekler. | [thread.sema.cnt]/1, /15 | doğru |
| ec3278c0 | cümle | `release()` sayacı bir artırır; izin bekleyen iş parçacıkları varsa uyandırır. | [thread.sema.cnt]/9 (varsayılan update = 1) | doğru |
| d4519f81 | cümle | C++20'de gelen `<semaphore>` başlığında bir sınıf şablonu ile onun bir tür eş ismi vardır. | [semaphore.syn]; N4861'de var, N4659 [thread.general] tablosunda yok | doğru |
| 563c92a9 | cümle | `std::counting_semaphore` şablonun kendisidir: **sayaçlı semafor** *(counting semaphore)*. | [semaphore.syn], [thread.sema.general]/2 | doğru |
| a8552706 | cümle | `std::binary_semaphore` ise `std::counting_semaphore<1>` demektir: **ikili semafor** *(binary semaphore)*. | [semaphore.syn]; static_assert(is_same) | doğru |
| 57290a9c | cümle | `std::mutex`, **kritik bölgeye** *(critical section)*, yani paylaşılan bir kaynağı kullandığı için aynı anda sınırlı sayıda iş parçacığının çalıştırması gereken koda, tek bir iş parçacığı alır. | [thread.mutex.requirements.mutex.general]/6-9: sahiplik tek iş parçacığındadır; kritik bölge tanımı anlatım | doğru |
| e6991ea5 | cümle | Semaforla bu sayıyı siz belirlersiniz: |  | uygun |
| aea9c938 | kod | 14 satır, ilki: `#include <semaphore>` | [thread.sema.cnt]/5-15; test: 24 iş parçacığında içeride en çok 3 | uygun |
| ed63eaa3 | cümle | Birden çok izinli semafor yalnızca içeridekilerin sayısını sınırlar, onları birbirine karşı korumaz; ortak veriyi değiştiriyorlarsa ayrıca `std::mutex` ya da atomik işlem gerekir. | [thread.sema.cnt]/3, /10: yalnızca sayacı korur; [intro.races]/21 | doğru |
| f73fe36f | cümle | İki `3`'ün anlamı farklıdır. |  | uygun |
| 9134c1ea | cümle | Kurucu işlevin argümanı sayacın **başlangıç değeridir**; sıfır da olabilir. | [thread.sema.cnt]/5-6 | doğru |
| 656199c1 | cümle | Şablon argümanı ise sayacın en az hangi değere kadar çıkabilmesi gerektiğini bildirir. | [thread.sema.cnt]/4: max() >= least_max_value | doğru |
| d83d3820 | cümle | Gerçekleme daha büyük bir üst sınır seçebilir; onu `max()` döndürür. | [thread.sema.cnt]/4 | doğru |
| 613524b7 | cümle | Başlangıç değeri en az 0, en çok `max()` olmalıdır; aksi tanımsız davranıştır. | [thread.sema.cnt]/5; önkoşul ihlali tanımsız davranış: [structure.specifications]/3.3 | doğru |
| eeb4a711 | cümle | Şablon argümanı yazılmazsa (`std::counting_semaphore<>`) varsayılan değer gerçeklemeye bağlıdır. | [semaphore.syn]: least_max_value = implementation-defined | doğru |
| 0ba77569 | cümle | `release(n)` sayacı `n` artırır; `n` negatif olamaz. | [thread.sema.cnt]/8-9 | doğru |
| 695aa07f | cümle | Başlangıç değeri üst sınır değildir: fazladan bir `release()` çağrısı, sayacı `max()`'ın üstüne çıkarmıyorsa geçerlidir ve kritik bölgeye bir iş parçacığı daha alır; bu sınırı aşan her çağrı ise tanımsız davranıştır. | [thread.sema.cnt]/8 (update <= max() - counter); [structure.specifications]/3.3 | doğru |
| a6faf215 | cümle | Standart yalnızca şablon argümanı kadarını güvence altına alır; taşınabilir kod sayacı bunun üstüne çıkarmamalıdır. | [thread.sema.cnt]/4: max() yalnızca alt sınırla güvencede | doğru |
| 934c1aac | cümle | `acquire()` ile `release()` arasında hata gönderilirse izin geri verilmez. | [thread.sema.cnt] özeti: izin bir nesneye bağlı değil, yalnızca release artırır | doğru |
| bccfffb1 | cümle | Bunu `std::mutex`'teki gibi RAII önler (Cilt I, Kısım 18.6), ama `std::lock_guard` semaforla kullanılamaz: semaforun `lock()` ve `unlock()` üyeleri yoktur. | [thread.req.lockable.basic], [thread.sema.cnt] özeti; requires ile sınandı | doğru |
| 8d06d02c | cümle | İzni sonlandırıcı işlevinde geri veren küçük bir sınıfı kendiniz yazarsınız. |  | uygun |
| 5a408776 | cümle | `std::mutex`'i kim kilitlediyse o bırakmalıdır; başka bir iş parçacığının `unlock()` çağırması tanımsız davranıştır. | [thread.mutex.requirements.mutex.general]/21 (önkoşul); [structure.specifications]/3.3 | doğru |
| 14d4eb43 | cümle | Semaforun ise sahibi yoktur: `release()`'i, hiç `acquire()` çağırmamış bir iş parçacığı da çağırabilir. | [thread.sema.cnt]/8: önkoşullarda sahiplik yok | doğru |
| 6f003880 | cümle | Bu yüzden sıfırdan başlayan bir semafor, "veri hazır" haberini taşıyabilir: | [thread.sema.cnt]/5 (0 geçerli), /10 | doğru |
| 3890e3ac | kod | 17 satır, ilki: `std::string veri;` | [thread.sema.cnt]/10; test: iki derleyici ve ThreadSanitizer temiz | uygun |
| 27f4114a | cümle | `release()`'ten önce yazılanları, onun verdiği izni alan iş parçacığı görür; `veri` üzerinde *data race* yoktur. | [thread.sema.cnt]/10: sonucu gören try_acquire çağrılarından önce strongly happens-before | doğru |
| 64b69f38 | cümle | `hazirla` önce davranırsa haber kaybolmaz: sayaç bir olur ve `acquire()` beklemeden döner. | [thread.sema.cnt]/9, /15 | doğru |
| 70badde3 | cümle | `std::condition_variable` ise bildirimi saklamaz; bu yüzden yanında bir koşul ve bir `std::mutex` gerekir (Kısım 15.4). | [thread.condition.condvar]/5-6: yalnızca o anda bekleyenleri uyandırır | doğru |
| e691b323 | cümle | Her `release()` tek bir `acquire()`'ı geçirir. | [thread.sema.cnt]/9 (update = 1), /13 | doğru |
| 7bdf256a | cümle | İkili semaforda önceki haber alınmadan yeniden `release()` çağrılmamalıdır; sayaç `max()`'ı aşarsa davranış tanımsızdır. | [thread.sema.cnt]/4, /8; max() 1'den büyük olabildiği için koşul doğru kurulmuş | doğru |
| 90c5ba66 | cümle | İki semaforla iki iş parçacığı sırayla çalıştırılabilir: |  | uygun |
| e9a70e6b | kod | 18 satır, ilki: `std::binary_semaphore ping_sirasi{1};    // ping başlar` | [thread.sema.cnt]/8-10; test: 200 satır tam sırada, iki derleyici, ThreadSanitizer temiz | uygun |
| 2cb4002d | cümle | İki fonksiyon ayrı iş parçacıklarında çalıştırıldığında çıktı her zaman `ping`, `pong`, `ping`, `pong` … sırasındadır. | [thread.sema.cnt]/10, /15: her yazma ötekinin release'inden sonra; test | doğru |
| fa20599a | cümle | Üç üye fonksiyon izni almayı dener ve sonucu `bool` olarak bildirir: | [thread.sema.cnt] özeti | doğru |
| c04ea79b | tablo | Fonksiyon: `try_acquire()`; Ne kadar bekler: Hiç beklemez | [thread.sema.cnt]/13 | doğru |
| 0c340345 | tablo | Fonksiyon: `try_acquire_for(süre)`; Ne kadar bekler: İzin çıkmazsa, en az o süre geçene kadar | [thread.sema.cnt]/18.2: en az rel_time | doğru |
| ae2efa07 | tablo | Fonksiyon: `try_acquire_until(zaman)`; Ne kadar bekler: İzin çıkmazsa, o zaman noktası geçene kadar | [thread.sema.cnt]/18.2: şimdiki zaman abs_time'dan sonra | doğru |
| 5a77c325 | cümle | İzin alındıysa `true` döner; `false` döndüyse izin alınmamıştır ve `release()` çağrılmaz. | [thread.sema.cnt]/14, /18 | doğru |
| 481d8b81 | cümle | `try_acquire()`, sayaç sıfırdan büyükken de `false` döndürebilir; standart gerçeklemeye bu izni verir. | [thread.sema.cnt]/13 ve Not 1 | doğru |
| 9fa6c44b | kod | 8 satır, ilki: `using namespace std::chrono_literals;` | [thread.sema.cnt]/18; test: izin yokken else dalı, geçen süre >= 100 ms | uygun |
| 15b1d2f4 | atıf | Cilt I, Kısım 18.6 | 18.6 RAII'yi anlatıyor; mutex uygulaması 27.3'te ve oradan 18.6'ya atıf var | uygun |
| cd5e865c | atıf | Cilt II, Kısım 15.4 | 15.4 koşul yüklemini, mutex'i ve kaçan bildirimi anlatıyor | uygun |
| 0a43f15d | başlık | 15.12 Semaforlar; Aynı anda girenleri sınırlamak; Bir iş parçacığından ötekine haber vermek; Beklemeden ya da süreyle denemek; tablo: Fonksiyon / Ne kadar bekler |  | uygun |

## 15.13 `thread_local`

`cilt-2-ileri/kisim-15-concurrency/15-13-thread-local.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e5b1238a | cümle | Cilt I, Kısım 15.1'deki dört ömür kategorisinden biri iş parçacığına özel olandır. | [basic.stc.general]/2; Cilt I 15.1 tablosu | doğru |
| c306ccc5 | cümle | `thread_local` ile bildirilen bir değişkenin **her iş parçacığında ayrı bir nesnesi** vardır; ismi yazıldığında, o kodu çalıştıran iş parçacığının nesnesi kullanılır. | [basic.stc.thread]/1 | doğru |
| 4b723d77 | cümle | Üç ömür kategorisi yan yana: |  | uygun |
| fba2a23d | kod | 17 satır, ilki: `std::mutex m;` | [basic.stc.thread]/1; test: iki derleyici ve ThreadSanitizer temiz | uygun |
| 4daf91e1 | cümle | `x` her satırda 1'dir. | [basic.stc.auto]/1; test | doğru |
| 65cfc189 | cümle | `y` satırdan satıra 1'den 4'e çıkar. | [basic.stc.static]/1; artırma ve yazma aynı kilit altında; test | doğru |
| 83ac23bb | cümle | `z` ise her iş parçacığında önce 1, sonra 2 olur. | [basic.stc.thread]/1; test | doğru |
| f8d96e3b | cümle | `thread_local`, isim alanı kapsamındaki değişkenlere, yerel değişkenlere ve sınıfların `static` veri elemanlarına uygulanabilir. | [dcl.stc]/3 | doğru |
| 106a4e02 | cümle | Yerel değişkende `static` örtülüdür: `thread_local int z` ile `static thread_local int z` aynı anlama gelir. | [dcl.stc]/3-4 | doğru |
| 1c8b6fa2 | cümle | Dinamik ilk değer alan (Kısım 17.5) yerel bir `thread_local` değişken, her iş parçacığında akış bildirime ilk geldiğinde hayata gelir; yalnızca statik ilk değer alan (ör. `thread_local int z = 0;`) ise ilk değerini o iş parçacığı başlarken alır. | [stmt.dcl]/3: dinamik ilk değer, akış bildirimden ilk geçtiğinde verilir; [basic.start.static]/1-2: statik ilk değer iş parçacığının yürütülmesiyle, her dinamik ilk değerden önce verilir. Dinamik bölüm iki derleyicide sınandı. | doğru |
| 60ede7fa | cümle | Blok dışındakiler iş parçacığı başlarken hayata gelir; gerçekleme bunu, o iş parçacığındaki ilk kullanıma kadar erteleyebilir. | [basic.start.dynamic]/7 (gerçeklemeye bağlı); üst sınır kendi ilk kullanımıdır, aynı çeviri birimindeki başka bir thread_local'ın kullanımı daha erken tetikleyebilir. CWG 2684 (DR, 2026-06) bunu değiştirmiyor | doğru |
| ab84227c | cümle | Hayata gelen nesne, iş parçacığı biterken yok edilir: | [basic.start.term]/2, [basic.stc.thread]/2 Not 1; CWG 2929 (DR) yalnızca sırayı belirliyor | doğru |
| 66a615f7 | kod | 15 satır, ilki: `struct Izci {` | [stmt.dcl]/3, [basic.start.term]/2, [thread.jthread.mem]/3-4; test: söylenen çıktı, iki derleyici | uygun |
| fae7d345 | cümle | Her iş parçacığı kendi nesnesini kullandığı için kilit gerekmez. | [basic.stc.thread]/1; [intro.races]/21. İstisnası (adres paylaşımı) aynı başlıkta söyleniyor | doğru |
| 111d2629 | cümle | Tipik örnek, her çağrıda durumu değişen rastgele sayı motorudur (Cilt I, Kısım 29.1). | [rand.req.eng]/3-4: her çağrı durumu ilerletir | doğru |
| fd2e8200 | cümle | Tek bir motoru birden çok iş parçacığı senkronizasyonsuz kullanırsa *data race* oluşur; `thread_local` motorda oluşmaz: | [res.on.data.races]/3, [intro.races]/21; [basic.stc.thread]/1 | doğru |
| bdd0f491 | kod | 6 satır, ilki: `int zar()` | [rand.device]/6, [rand.req.eng]; test: 1000 zar 1-6 aralığında, iki derleyici | uygun |
| 65e73dd1 | cümle | Tohum sabit olsaydı bütün iş parçacıkları aynı sayı dizisini üretirdi. | [rand.req.eng] tablo (aynı tohum aynı durum), [rand.req.dist]/3; dağılım nesnesi her çağrıda yeniden kuruluyor | doğru |
| d1ec1048 | cümle | **Adresi paylaşılan `thread_local` nesne artık korumalı değildir.** İsim her iş parçacığında o iş parçacığının nesnesini gösterir, ama bir gösterici ya da referans başkasının nesnesine erişebilir: | [basic.stc.thread]/1: ayrılan yalnızca isimdir; [intro.races]/21 | doğru |
| f5e4e421 | kod | 13 satır, ilki: `thread_local int deger = 0;` | [basic.stc.thread]/1; test: 777 0 / 777, ThreadSanitizer temiz | uygun |
| 90f74ea4 | cümle | Burada iş parçacığının başlatılması ile `join` erişimleri birlikte sıraladığı için *data race* yoktur. | [thread.jthread.cons]/6, [thread.jthread.mem]/4 | doğru |
| c7230421 | cümle | Böyle bir sıralama yoksa `thread_local` nesne de paylaşılan her veri gibi korunmalıdır. | [intro.races]/21 | doğru |
| db36dc39 | cümle | Ayrıca sahibi olan iş parçacığı bittiğinde nesne yok edilir ve gösterici *dangling pointer* olur. | [basic.stc.thread]/1, [basic.start.term]/2 | doğru |
| 099938c8 | atıf | Cilt I, Kısım 15.1 | Cilt I 15.1 dört ömür kategorisini tabloyla veriyor | uygun |
| acec0362 | atıf | Cilt II, Kısım 17.5 | 17.5 statik ve dinamik ilk değer vermeyi tanımlıyor. | uygun |
| b78b8866 | atıf | Cilt I, Kısım 29.1 | Cilt I 29.1 motoru ve her çağrıda ilerleyen durumu anlatıyor | uygun |
| 082add35 | başlık | 15.13 `thread_local`; Hayatın başlangıcı ve sonu; Ne işe yarar |  | uygun |

## 15.14 İş parçacığı havuzu

`cilt-2-ileri/kisim-15-concurrency/15-14-is-parcacigi-havuzu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8b92274a | cümle | Her görev için yeni bir iş parçacığı başlatmak maliyetlidir. | Başarım gerekçesi; standarda yüklenmemiş (standart maliyet söylemez) | uygun |
| 06fb9612 | cümle | **İş parçacığı havuzu** *(thread pool)* belirli sayıda iş parçacığını baştan oluşturur. |  | uygun |
| 425db98e | cümle | Görevler bir kuyruğa konur; boşta olan bir iş parçacığı sıradaki görevi alıp çalıştırır. |  | uygun |
| 9528f41e | cümle | C++23 standart kütüphanesinde hazır bir havuz yoktur, ama önceki alt bölümlerdeki araçlarla (Kısım 15.2, 15.4 ve 15.7) kurulabilir: | [thread.general] tablo 144 ve [headers]: havuz bileşeni yok; ötekiler [thread.jthread.class], [thread.condition], [futures.task] | doğru |
| 4e184709 | kod | 37 satır, ilki: `class Havuz {` | [thread.condvarany.intwait]/2, [futures.task.members], [thread.jthread.cons]/5, /11; test: 50 görev, hata gönderen ve yalnızca taşınabilen görev; ThreadSanitizer temiz | uygun |
| b88838c0 | cümle | Havuz kullanılırken yalnızca görevler verilir: |  | uygun |
| 12652cd9 | kod | 12 satır, ilki: `int main()` | Test: 0 1 4 9 16 25 36 49, iki derleyici | uygun |
| a43e37d5 | cümle | Her görev `kare`'nin ayrı bir öğesine yazdığı ve `main`'in `kare`'yi okuması `get` çağrıları sayesinde görevlerden sonraya sıralandığı için *data race* yoktur. | [container.requirements.dataraces]/2 (vector<bool> dışında), [futures.state]/9 | doğru |
| d6af56ea | cümle | Görevlerin referansla kullandığı nesneler havuzdan önce tanımlanmalıdır (Kısım 15.2). | [thread.jthread.cons]/11, [class.dtor]/13, [stmt.dcl]/2; havuz yok edilirken görevler sürebilir | doğru |
| 3da139e0 | cümle | `hardware_concurrency()` 0 döndürebildiğinden (Kısım 15.2) ve iş parçacığı olmayan havuzda görevler hiç çalışmayacağından en az bir iş parçacığı istenir. | [thread.thread.static]/1: hesaplanamıyorsa 0 döndürmeli | doğru |
| 37960fba | cümle | Tasarımın dört noktası önemlidir. |  | uygun |
| 9658f4a5 | cümle | **Bekleme, durma isteğiyle de biter.** `std::condition_variable` (Kısım 15.4) yalnızca `std::unique_lock<std::mutex>` ile, `std::condition_variable_any` ise başka kilit türleriyle de çalışır. | [thread.condition.general]/1; [thread.condition.condvarany.general]/1 | doğru |
| 6a9c4f8c | cümle | `std::condition_variable_any`'nin `wait` fonksiyonu, C++20'den itibaren, `std::condition_variable`'ınkinden farklı olarak bir `std::stop_token` da alabilir. | [thread.condvarany.intwait]/1-2; N4659 [thread.condition]'da stop_token yok; [thread.condition.condvar] özetinde yok | doğru |
| ae36946c | cümle | Durma istendiğinde bekleme sona erer ve `wait` yüklemin değerini döndürür. | [thread.condvarany.intwait]/1-3 | doğru |
| b63fb0b2 | cümle | Kuyrukta görev varsa bu değer `true`'dur; havuz bu yüzden kuyruktaki görevleri bitirmeden kapanmaz. | [thread.condvarany.intwait]/2 (son satır pred() döndürür); test: havuz yok edilirken 50 görevin hepsi çalıştı | doğru |
| 848181c3 | cümle | **Görev, kilit bırakıldıktan sonra çalıştırılır.** Kilit görev boyunca tutulsaydı aynı anda yalnızca bir görev çalışabilirdi. | [thread.mutex.requirements.mutex.general]/6-9; kodda unlock görevden önce | doğru |
| db37b6a6 | cümle | **`isciler` en son bildirilir.** Veri elemanları bildirim sırasının tersine yok edilir; böylece kuyruk ve mutex, onları kullanan iş parçacıkları bittikten sonra yok edilir. | [class.dtor]/13; [thread.jthread.cons]/11 | doğru |
| cd42b52e | cümle | **Görevin gönderdiği hata havuzu etkilemez.** `std::packaged_task` hatayı saklar; `std::future` nesnesinin `get` fonksiyonu onu yeniden gönderir. | [futures.task.members]/20; [futures.unique.future]/19; test | doğru |
| 49086bc8 | cümle | `get` çağrılmazsa görevin hatası fark edilmeden kaybolur. | [futures.task.members]/20, [futures.state]/5: durum bırakılınca hata da yok edilir | doğru |
| e2aabaf2 | cümle | Bir görev, aynı havuza eklediği başka bir görevin bitmesini beklememelidir. | [futures.unique.future]/16, /21: bekleme bloklar, havuz iş parçacığı serbest kalmaz | doğru |
| 731fe7b6 | cümle | Bütün iş parçacıkları böyle beklerse kuyruktaki görevleri çalıştıracak iş parçacığı kalmaz: *deadlock* (Kısım 15.3) oluşur. | Aynı dayanak; 15.3'teki deadlock tanımına uyuyor | doğru |
| 924d20da | atıf | Cilt II, Kısım 15.2 | 15.2 jthread, stop_token, hardware_concurrency ve referansla geçirilen nesnenin ömrünü anlatıyor | uygun |
| 7b84766f | atıf | Cilt II, Kısım 15.4 | 15.4 std::condition_variable'ı ve std::unique_lock gereğini anlatıyor | uygun |
| b9149ad8 | atıf | Cilt II, Kısım 15.7 | 15.7 std::packaged_task'i anlatıyor | uygun |
| 4c5d410e | atıf | Cilt II, Kısım 15.3 | 15.3'te Deadlock başlığı var | uygun |
| 399e29dc | başlık | 15.14 İş parçacığı havuzu |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — af49ded1: sabit ilk değer alan yerel `thread_local`, bildirimi çalışmadan da değerini taşır

```cpp
#include <iostream>
#include <thread>

int oku()
{
    switch (0) {
        thread_local int z = 5;
    case 0:
        return z;
    }
    return -1;
}

int main()
{
    std::jthread t{[] { std::cout << oku(); }};      // 5
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| ebc8637b | Bir iş parçacığının kilidi kaç kez alabileceği belirtilmemiştir; sınır aşılırsa `lock()` `std::system_error` türünden bir hata gönderir. |  doğru |
| 2cb4002d | İki fonksiyon ayrı iş parçacıklarında çalıştırıldığında çıktı her zaman `ping`, `pong`, `ping`, `pong` … sırasındadır. |  doğru |
| f32b89b8 | Standart ilkelerin dördünde de algoritmanın çağırdığı bir **öğe erişim fonksiyonundan** *(element access function)*, örneğin geçirdiğiniz karşılaştırıcıdan, hata kaçarsa `std::terminate` çağrılır; bu hata, ilkesiz çağrıdaki gibi çağırana ulaşmaz. |  doğru |
| e8ccb385 | Model iki soruya cevap verir: bir iş parçacığının yazdığı değeri diğeri ne zaman görür, ve işlemlerin hangi sırayla gerçekleştiği konusunda ne varsayılabilir. |  doğru |
| 41675a3e | `std::once_flag` kopyalanamaz ve taşınamaz; bu yüzden `Rapor` da kopyalanamaz ve taşınamaz. |  doğru |
| 9958c6b5 | Bu yüzden `veri` kilit altında yazılıp okunmadığı hâlde data race yoktur. |  doğru |
| 9b319f11 | Kural, programın kaç iş parçacığı kullandığından bağımsızdır. |  doğru |
| e79a9633 | Sarmalayıcı: `std::unique_lock`; Özelliği: Taşınabilir, ertelenebilir, `std::condition_variable` ile çalışır |  doğru |
| a7d2df83 | Bir iş parçacığının zaten tuttuğu `std::mutex`'i yeniden almaya çalışması tanımsız davranıştır (Cilt I, Kısım 27.3); standardın bir notu, programın böyle deadlock'a girebileceğini belirtir. |  doğru |
| 1742de51 | `std::scoped_lock` birden çok kilidi `std::lock` fonksiyonuyla alır. |  doğru |
| fb3f2a66 | `is_lock_free()` üye fonksiyonu, nesnenin atomik işlemlerinin **kilitsiz** *(lock-free)* olup olmadığını bildirir. |  doğru |
| b63fb0b2 | Kuyrukta görev varsa bu değer `true`'dur; havuz bu yüzden kuyruktaki görevleri bitirmeden kapanmaz. |  doğru |
| b7d40b30 | **Koşul yüklemi yazılmalıdır.** Yüklemsiz `wait`, bir bildirim gelmeden de uyanıp dönebilir: buna **yalancı uyanma** *(spurious wakeup)* denir. |  doğru |
| 56e61e72 | Fonksiyon: `yield()`; Ne yapar: Başka bir iş parçacığının çalıştırılması için fırsat verir |  doğru |
| e17b8bfe | Modelin ilk sorusuna, yani bir iş parçacığının yazdığı değeri diğerinin ne zaman göreceğine, standart hesaplamalar arasındaki sıra ilişkileriyle cevap verir. |  doğru |
| 563c92a9 | `std::counting_semaphore` şablonun kendisidir: **sayaçlı semafor** *(counting semaphore)*. |  doğru |
| 934c1aac | `acquire()` ile `release()` arasında hata gönderilirse izin geri verilmez. |  doğru |
| ecf8465c | Tür: `std::recursive_timed_mutex`; Ne zaman: İkisi birden |  doğru |
| 0e4cf160 | `notify_one` bir bekleyeni, `notify_all` hepsini uyandırır. |  doğru |
| 9111ca43 | Sıralama: `std::memory_order::relaxed`; Ne garantiler: Yalnızca atomiklik; başka verilere sıralama getirmez, ama aynı atomik nesne üzerindeki değişikliklerin tek bir sırası yine vardır |  doğru |
| 6f54cb6a | `yerel`'den sonra tanımlanan ve `detach` edilmeyen bir `std::jthread`, `yerel` yok edilmeden önce `join` eder; bu hata oluşmaz. |  doğru |
| ca0d40a0 | `veri` yeniden yazılacaksa bu zincir yetmez; yeni yazma ile `B` arasında *happens-before* kurulmayabilir. |  doğru |
| a9e681b9 | Bekleme, istenenden uzun sürebilir. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-2-kisim-15.md`'deki 51 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 3 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

Gözlem (15.5): eski satır 22'nin "doğru" dediği `std::shared_future` ve `get()`'in yalnızca bir
kez çağrılabildiği bilgisi `b9444f6` ile gerekçesiz çıkmış; `tarama/duzeltme-sorulari.md`'de.

## Akıcılık notları
