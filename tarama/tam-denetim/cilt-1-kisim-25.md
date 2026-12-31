# Tam denetim — Cilt I Kısım 25

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-24-25)

`gecisler/cilt-1-temel/kisim-24-25.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 585f99d2 | cümle | Bu bölümdeki üç sınıf, dinamik ömürlü bir nesne hakkında tek bir soruyu cevaplar: nesnenin sahibi kim? | Giriş cümlesi; yanıltmıyor | uygun |
| c352a40d | cümle | Cevap tek bir sahip, paylaşılan sahiplik ya da sahiplik taşımayan bir gözlemci olabilir; her birinin standart kütüphanede ayrı bir karşılığı vardır. | [unique.ptr.general]/4 (strict ownership), [util.smartptr.shared.general]/1 (shared ownership), [util.smartptr.weak.general]/1 (weak reference); n4861 aynı | doğru |

## Kısım 25 — Akıllı Göstericiler

`cilt-1-temel/kisim-25-akilli-gostericiler/25-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3ec46005 | atıf | Cilt I, Kısım 25 | Kısım başlığının kendisi | uygun |
| be287088 | başlık | Kısım 25 — Akıllı Göstericiler | Kısım başlığı; terimin tanıtımındaki eksik 9ac7c5d9'a yazıldı | uygun |

## 25.1 Çözdükleri problem

`cilt-1-temel/kisim-25-akilli-gostericiler/25-01-cozdukleri-problem.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d31985f4 | cümle | Kısım 15.5'te çıplak `new` ve `delete` kullanmamanız gerektiğini söylemiştik. | 15.5 bunu söylüyor | uygun |
| 561dcac4 | cümle | Kısım 18.5'te bunun gerekçesini görmüştük: yığın geri sarılırken yalnızca otomatik ömürlü nesneler yok edilir; çıplak `new` ile ayrılan bellek geri verilmez ve sızar. | [except.ctor]/1-2: yalnızca otomatik ömürlü nesneler yok edilir (n4861, n4950); 18.5 aynı gerekçeyi örnekle veriyor | doğru |
| 7442f807 | cümle | Akıllı gösterici, bir göstericiyi sonlandırıcı işlevi olan bir nesnenin içine koyar. | [unique.ptr.general]/1: göstericiyi saklayan ve kendisi yok edilirken nesneyi elden çıkaran nesne | doğru |
| f5ce985a | cümle | Bu sayede RAII, dinamik belleğe de uygulanmış olur. | RAII 18.6'da tanıtılmış; sonuç doğru | uygun |
| af07ae32 | kod | 8 satır, ilki: `class BasitAkilli {` | Derlenip çalıştırıldı (Clang, GCC; C++20 ve C++23); nesne kapsam sonunda siliniyor | uygun |
| 871cfe27 | cümle | `operator->` ve `operator*` *overload* edildiği için nesne, gösterici gibi kullanılır. | Örnekteki `->` ve `*` kullanımı derlendi; yanıltmayan sadeleştirme | uygun |
| 0bfd060a | cümle | Bu sınıf yalnızca fikri gösterir: derleyicinin yazdığı kopyalama fonksiyonları (Kısım 13.5) göstericiyi kopyalar, bu yüzden bir `BasitAkilli` kopyalanırsa iki nesne aynı göstericiyi siler ve ikinci silme tanımsız davranıştır. | [class.copy.ctor] üye üye kopyalama; ikinci silme [expr.delete]/2 gereği tanımsız; iki `std::shared_ptr`'lı eş örnekte ASan double-free verdi | doğru |
| 6117df48 | cümle | Standart kütüphanenin akıllı göstericileri bu fikrin tam hâlidir ve bu sorunu da çözer. | `std::unique_ptr` kopyalamayı siler ([unique.ptr.single.general]), `std::shared_ptr` kopyası sahipliği paylaşır ([util.smartptr.shared.const]/19) | doğru |
| 2ebff056 | atıf | Cilt I, Kısım 15.5 | 15.5 çıplak `new`/`delete` kullanmamayı anlatıyor | uygun |
| b5694e6b | atıf | Cilt I, Kısım 18.5 | 18.5 yığının geri sarılmasını ve sızıntıyı anlatıyor | uygun |
| d52a2625 | atıf | Cilt I, Kısım 13.5 | 13.5 derleyicinin yazdığı kopyalamanın göstericiyi kopyalamasını anlatıyor | uygun |
| 9ac7c5d9 | başlık | 25.1 Çözdükleri problem | Giderildi: 0.2'deki tabloda İngilizcesi (smart pointers) verildi, sözlüğe Cilt I 0.2 (ayrıntısı 25.1) satırı eklendi. | uygun |

## 25.2 `std::unique_ptr`

`cilt-1-temel/kisim-25-akilli-gostericiler/25-02-std-unique-ptr.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| deed8621 | cümle | Gösterdiği nesnenin **tek sahibidir.** | [unique.ptr.general]/1, /4 "strict ownership semantics"; n4861 [unique.ptr] aynı | doğru |
| 8edb6ca2 | cümle | Kopyalanamaz, taşınabilir. | [unique.ptr.general]/4: MoveConstructible ve MoveAssignable, Copy değil; `static_assert` ile sınandı | doğru |
| 9b7acc79 | kod | 5 satır, ilki: `#include <memory>` | Derlenip çalıştırıldı; [unique.ptr.single.ctor]/18: taşımadan sonra u.get() == nullptr | uygun |
| a11aebfc | cümle | Kopyalanamaz oluşu tasarımın gereğidir: standart, kopyalayan kurucu işlevi ve kopyalayan atama fonksiyonunu silinmiş (`= delete`, Kısım 13.10) olarak bildirir. | [unique.ptr.single.general] özeti "disable copy from lvalue": iki üye de `= delete`; [unique.ptr.general]/4 | doğru |
| b9f4b348 | cümle | Böylece kopyalamayla ikinci bir sahip oluşturulamaz; sahiplik taşımayla devredilir. | [unique.ptr.general]/4, [unique.ptr.single.ctor]/15-18, [unique.ptr.single.asgn]/3-4 | doğru |
| d70d372e | cümle | Dizi için ayrı bir sürümü vardır: | [unique.ptr.runtime.general]/1: dizi türleri için özelleştirme (C++20 ve C++23) | doğru |
| 048b4a32 | kod | 2 satır, ilki: `auto a = std::make_unique<int[]>(100);` | Derlenip çalıştırıldı; [unique.ptr.create]/3-4, [unique.ptr.runtime.observers] | uygun |
| a87ea286 | cümle | `std::make_unique` kullanın, `std::unique_ptr<Myclass>(new Myclass)` yazmayın: tür adı bir kez yazılır ve kodda çıplak `new` kalmaz (Kısım 15.5). | Tavsiye; gerekçesi doğru ([unique.ptr.create]/2) | uygun |
| 4b361616 | not | Standart Notu — C++17 | C++17: P0145R3, P0400R0; n4659 [expr.call]/5. Not gerekçe vermiyor | doğru |
| 6f3be215 | cümle | **C++17 öncesi:** Bir fonksiyon çağrısının argümanları birbirine karışarak değerlendirilebilirdi. | n4140 [intro.execution]/15 ve notu: farklı argüman ifadelerinin değerlendirmeleri sırasızdır (n3337 aynı) | doğru |
| 7c2bada7 | cümle | `f(std::unique_ptr<Myclass>(new Myclass), g())` çağrısında `new Myclass` ile `std::unique_ptr`'ın kurulması arasında `g()` çalışıp hata gönderirse bellek sızardı; C++14'te gelen `std::make_unique` bunu önlerdi. | n4140 [intro.execution]/15; `std::make_unique` n4140 [unique.ptr.create]'te var, n3337'de yok; nesnenin oluşturulması ve sahiplenilmesi tek fonksiyon çağrısında kalır | doğru |
| 9f928478 | cümle | **C++17 ile:** Her parametreye ilk değer verilmesi, ötekilerinkine karışmadan yapılır; bu sızıntı artık oluşmaz. | n4659 [expr.call]/5, n4861 /8, n4950 /7: "indeterminately sequenced with respect to that of any other parameter" | doğru |
| 99987228 | atıf | Cilt I, Kısım 13.10 | 13.10 `= delete`i anlatıyor | uygun |
| 832aa96a | atıf | Cilt I, Kısım 15.5 | 15.5 çıplak `new`i anlatıyor | uygun |
| b3060fe9 | başlık | 25.2 `std::unique_ptr` | Terimler sözlüğe uyuyor | uygun |

## 25.3 `std::shared_ptr`

`cilt-1-temel/kisim-25-akilli-gostericiler/25-03-std-shared-ptr.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c1926d82 | cümle | Gösterdiği nesnenin **birden fazla sahibi olabilir.** | [util.smartptr.shared.general]/1 "semantics of shared ownership" | doğru |
| ba9dcfd4 | cümle | Kaç sahip olduğunu bir sayaçta tutar; sayaç sıfıra düştüğünde nesne yok edilir. | [util.smartptr.shared.dest]/1, [util.smartptr.shared.obs] use_count, [util.smartptr.shared.assign]/3 "use count updates"; sayacın yeri ayrıca belirtilmemiş diye söyleniyor | doğru |
| 3b6bea66 | kod | 3 satır, ilki: `auto p = std::make_shared<Myclass>(10);` | Derlenip çalıştırıldı: use_count() == 2 ([util.smartptr.shared.const]/20) | uygun |
| 7e65a464 | cümle | Standart, sayacın ve benzeri yönetim bilgilerinin nerede tutulacağını belirtmez; bu bilgilerin tutulduğu yapıya **kontrol bloğu** *(control block)* denir. | [util.smartptr.shared.create]/7 Not 2 yalnızca "internal bookkeeping structures such as reference counts" der, yer belirtmez; "control block" adı standardın bir notunda da geçiyor ([smartptr] altında out_ptr_t) | doğru |
| 2109fec0 | cümle | Sayaç tutmak, `std::unique_ptr`'da olmayan bir ek iştir. | [unique.ptr.general]/1, /3: yalnızca gösterici ve silici saklanır; use_count yok | doğru |
| 31b2f0ba | cümle | Standart, `std::make_shared`'in nesneyi ve yönetim bilgilerini tek bir bellek ayırmayla kurmasını önerir; `new` ile oluşturulmuş bir nesnenin adresinden kurulan `std::shared_ptr` ise ikinci bir ayırma gerektirebilir. | [util.smartptr.shared.create]/7.1 "Implementations should perform no more than one memory allocation" (n4861, n4950); [util.smartptr.shared.const]/8 bad_alloc | doğru |
| a866f6b5 | cümle | Aşağıdaki şekil, yukarıdaki `p` ve `q`'nun yaygın bir gerçeklemedeki durumudur. | Şeklin yaygın bir gerçekleme olduğu söyleniyor | uygun |
| 55dc797d | cümle | İki sahip de aynı sayıyı görür; yaygın gerçekleme bunu sayacı `std::shared_ptr` nesnelerinin içinde değil, ortak kontrol bloğunda tutarak sağlar: | [util.smartptr.shared.const]/20 use_count() == r.use_count(); kontrol bloğu kısmı "yaygın gerçekleme" diye nitelenmiş | doğru |
| 8a4a2417 | şekil | shared-ptr-kontrol-blogu.svg: p ve q, aynı Myclass nesnesinin ve aynı kontrol bloğunun adresini tutar. Kontrol bloğundaki sahip sayısı 2'dir. std::make_shared nesneyi ve bloğu genellikle tek bir bellek ayırmasıyla kurar. | SVG açıldı: iki gösterici, ortak nesne ve blok, sahip sayısı 2; alternatif metinle uyuşuyor | uygun |
| 83378f59 | başlık | 25.3 `std::shared_ptr` | kontrol bloğu İngilizcesiyle tanıtılmış, sözlükte 25.3 olarak var | uygun |

## 25.4 `std::weak_ptr`

`cilt-1-temel/kisim-25-akilli-gostericiler/25-04-std-weak-ptr.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65eddd1d | cümle | İki nesne birbirini `std::shared_ptr` veri elemanlarıyla gösterirse, her birinin sayacı ötekinin elemanı yüzünden sıfıra düşmez; nesneler kendiliğinden yok edilmez ve bellek sızar. | [util.smartptr.shared.dest]/1.1; test: iki nesne kapsam sonunda yok edilmedi, bir taraf `std::weak_ptr` olunca edildi | doğru |
| 1c3bd202 | cümle | Buna **döngüsel başvuru** *(reference cycle)* denir. | Terim tanıtımı; sözlükte reference cycle — döngüsel başvuru, 25.4 | uygun |
| 32473e28 | cümle | `std::weak_ptr`, bir nesneyi sahiplenmeden gözlemler; sayacı artırmaz. | [util.smartptr.weak.general]/1, [util.smartptr.weak.dest]/1, [util.smartptr.shared.obs]: use_count yalnızca `std::shared_ptr`'ları sayar; test: sayı 2 kaldı | doğru |
| 4dc6006d | kod | 4 satır, ilki: `std::weak_ptr<Myclass> w = p;` | [util.smartptr.weak.const]/4 ve [util.smartptr.weak.obs]/3: lock nesne yaşıyorsa sahip, yoksa boş std::shared_ptr verir. Test iki derleyicide beklendiği gibi. | uygun |
| 4c3e5e84 | cümle | Kullanılacağı yerde `lock()` ile geçici bir `std::shared_ptr`'a çevrilir; nesne yok olmuşsa boş döner. | [util.smartptr.weak.obs]/3: expired() ? shared_ptr<T>() : shared_ptr<T>(*this) | doğru |
| ea7888e7 | başlık | 25.4 `std::weak_ptr` | döngüsel başvuru İngilizcesiyle tanıtılmış, sözlükte 25.4 olarak var | uygun |

## 25.5 Hangisini seçmeli

`cilt-1-temel/kisim-25-akilli-gostericiler/25-05-hangisini-secmeli.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fbc9ada4 | cümle | **Varsayılan tercihiniz `std::unique_ptr` olsun.** Sayaç tutmaz, yalnızca göstericiyi ve | [unique.ptr]/1-3 (n4950 [unique.ptr.general]): nesne göstericiyi ve siliciyi saklar, tek sahiptir; sayaç tanımlanmaz. | doğru |
| 58276c89 | cümle | **silici** *(deleter)* denen, nesneyi yok etmek için kullanılan işlemi (varsayılanı `delete`, dizi sürümünde `delete[]`; Cilt II, Kısım 17.9) saklar; sahipliği de açıkça yazar. | [unique.ptr]/2-3, [unique.ptr.dltr.dflt]/4 (delete) ve [unique.ptr.dltr.dflt1]/5 (delete[]). Silici burada tanıtılıyor, 17.9 özel siliciyi anlatıyor. | doğru |
| b9c5c1cb | cümle | Gerçekten paylaşılan sahiplik gerekiyorsa `std::shared_ptr`'a geçin; döngüsel başvuru riski varsa bir tarafı `std::weak_ptr` yapın. | Tavsiye; [util.smartptr.shared.general]/1 ve 25.4 ile tutarlı | uygun |
| ce18a2d8 | cümle | Üç kural daha: | Geçiş cümlesi | uygun |
| 8598864d | cümle | **Aynı çıplak adresi iki akıllı göstericiye vermeyin.** İkisi de sahiplendiğini sanır ve nesne iki kez yok edilir. | [util.smartptr.shared.const]/6-7: göstericiden kurulan her `std::shared_ptr` kendi sahipliğini kurar (use_count() == 1); [util.smartptr.shared.cast] notları "delete the same object twice" | doğru |
| 75893612 | kod | 3 satır, ilki: `Myclass* raw = new Myclass;` | ASan double-free verdi; [expr.delete]/2 | uygun |
| db71218d | cümle | **`new` ile oluşturulmamış bir nesnenin adresini akıllı göstericiye vermeyin.** Akıllı gösterici nesneyi varsayılan olarak `delete` ile siler; örneğin otomatik ömürlü (Kısım 15.1) bir nesneyi `delete` etmek tanımsız davranıştır. | Giderildi: aynı paragrafa new[] ile oluşturulan dizinin tek nesne sürümüne verilmemesi eklendi. Dayanak [expr.delete]/2, [unique.ptr.dltr.dflt]/4, [util.smartptr.shared.const]/5. | doğru |
| e8b2338d | cümle | `new[]` ile oluşturulmuş bir diziyi de `std::unique_ptr<int>` ya da `std::shared_ptr<int>` gibi tek nesne sürümüne vermeyin: `delete[]` yerine `delete` çalışır, bu da tanımsız davranıştır (Kısım 15.2). | [expr.delete]/2 ve [util.smartptr.shared.const]/5; tek nesne sürümünün silicisi delete çağırır ([unique.ptr.dltr.dflt]/4). Test: ASan alloc-dealloc-mismatch verdi. | doğru |
| cf054012 | cümle | `delete[]`'i dizi sürümü (`std::unique_ptr<int[]>`, Kısım 25.2) kullanır. | [unique.ptr.runtime]/1.5 (n4950 [unique.ptr.runtime.general]/1.5) ve [unique.ptr.dltr.dflt1]/5: dizi sürümünün varsayılan silicisi delete[] çağırır. | doğru |
| 3dbd9ca2 | cümle | **Akıllı göstericileri kaplarda tutabilirsiniz.** `std::vector<std::unique_ptr<Sekil>>`, çok biçimli nesneleri bir arada tutmanın standart yoludur (bkz. Kısım 17.9 — dilimlenme olmaması için gösterici gerekir). | [unique.ptr.general]/4 taşınabilirlik; `std::vector<std::unique_ptr<Sekil>>` testi doğru sonlandırıcıyı çalıştırdı; `virtual` sonlandırıcı koşulu 17.7'de anlatılmış, Sekil onu taşıyor. "Standart yol" burada yaygın yol anlamında | doğru |
| 67bad8ee | cümle | Özel silici tanımlama, kontrol bloğunun ayrıntıları ve `std::enable_shared_from_this`: **Cilt II, Kısım 17.9.** | Yönlendirme; üç konu da Cilt II 17.9'da | uygun |
| a568637f | atıf | Cilt II, Kısım 17.9 | Cilt II 17.9 özel siliciyi, kontrol bloğunu ve `enable_shared_from_this`i anlatıyor | uygun |
| 6f3bf1a0 | atıf | Cilt I, Kısım 15.1 | 15.1 otomatik ömrü anlatıyor | uygun |
| 2314a857 | atıf | Cilt I, Kısım 15.2 | 15.2 new ile delete, new[] ile delete[] eşleştirme kuralını ve karıştırmanın tanımsız davranış olduğunu anlatıyor. | uygun |
| 886a5e6d | atıf | Cilt I, Kısım 25.2 | 25.2 std::unique_ptr'ın dizi sürümünü örnekle gösteriyor. | uygun |
| 008ba8ab | atıf | Cilt I, Kısım 17.9 | Cilt I 17.9 dilimlenmeyi ve gösterici/referans gereğini anlatıyor | uygun |
| 7d5f6428 | başlık | 25.5 Hangisini seçmeli | silici İngilizcesiyle tanıtılmış, sözlükte 25.5 olarak var | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — db71218d: `delete[]`'i yalnızca dizi biçimi çağırır

```cpp
#include <memory>
#include <type_traits>

static_assert(std::is_same_v<std::unique_ptr<int>::deleter_type, std::default_delete<int>>);
static_assert(std::is_same_v<std::unique_ptr<int[]>::deleter_type, std::default_delete<int[]>>);

void dene() { std::unique_ptr<int[]> p{new int[10]}; }
```

`std::unique_ptr<int>{new int[10]}` derlenir ama tanımsız davranıştır: bellek denetleyicisi
`new[]` ile alınan yerin `delete` ile bırakıldığını bildirdi.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| a11aebfc | Kopyalanamaz oluşu tasarımın gereğidir: standart, kopyalayan kurucu işlevi ve kopyalayan atama fonksiyonunu silinmiş (`= delete`, Kısım 13.10) olarak bildirir. |  doğru |
| c352a40d | Cevap tek bir sahip, paylaşılan sahiplik ya da sahiplik taşımayan bir gözlemci olabilir; her birinin standart kütüphanede ayrı bir karşılığı vardır. |  doğru |
| 561dcac4 | Kısım 18.5'te bunun gerekçesini görmüştük: yığın geri sarılırken yalnızca otomatik ömürlü nesneler yok edilir; çıplak `new` ile ayrılan bellek geri verilmez ve sızar. |  doğru |
| 65eddd1d | İki nesne birbirini `std::shared_ptr` veri elemanlarıyla gösterirse, her birinin sayacı ötekinin elemanı yüzünden sıfıra düşmez; nesneler kendiliğinden yok edilmez ve bellek sızar. |  doğru |
| 7c2bada7 | `f(std::unique_ptr<Myclass>(new Myclass), g())` çağrısında `new Myclass` ile `std::unique_ptr`'ın kurulması arasında `g()` çalışıp hata gönderirse bellek sızardı; C++14'te gelen `std::make_unique` bunu önlerdi. |  doğru |
| 55dc797d | İki sahip de aynı sayıyı görür; yaygın gerçekleme bunu sayacı `std::shared_ptr` nesnelerinin içinde değil, ortak kontrol bloğunda tutarak sağlar: |  doğru |
| 32473e28 | `std::weak_ptr`, bir nesneyi sahiplenmeden gözlemler; sayacı artırmaz. |  doğru |
| 8edb6ca2 | Kopyalanamaz, taşınabilir. |  doğru |
| 4b361616 | Standart Notu — C++17 |  doğru |
| 0bfd060a | Bu sınıf yalnızca fikri gösterir: derleyicinin yazdığı kopyalama fonksiyonları (Kısım 13.5) göstericiyi kopyalar, bu yüzden bir `BasitAkilli` kopyalanırsa iki nesne aynı göstericiyi siler ve ikinci silme tanımsız davranıştır. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-25.md`'deki 14 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
