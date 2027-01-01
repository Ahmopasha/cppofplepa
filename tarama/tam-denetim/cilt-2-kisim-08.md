# Tam denetim — Cilt II Kısım 8

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-07-08)

`gecisler/cilt-2-ileri/kisim-07-08.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c2feaa4c | cümle | Kavramların standart kütüphanedeki en büyük kullanıcısı, bu bölümün konusu olan ranges kütüphanesidir. | N4950'de bölüm bölüm sayım: kavram kullanımı ve `requires` en çok [ranges]'te (1429 / 951), ardından ranges'in kısıtlı algoritmaları ve iteratör kavramları; öteki bölümler çok geride. Kitaptaki 'bölüm' kullanımı öteki geçişlerle aynı | doğru |
| 0fc378e5 | cümle | Kütüphane STL'in kap, iteratör ve algoritma ayrımını korur, ama aralarındaki sözleşmeleri kavramlarla yazar. | [algorithms.requirements]/1, [range.req.general]/1 (arayüz, anlam ve karmaşıklık kavramlarla biçimselleştirilir), [iterator.concepts] | doğru |

## Kısım 8 — Ranges ve Views

`cilt-2-ileri/kisim-08-ranges-ve-views/08-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 80c3dd31 | atıf | Cilt II, Kısım 8 | Kısım başlığının kendisi | uygun |
| 02df7c17 | başlık | Kısım 8 — Ranges ve Views |  | uygun |

## 8.1 STL'in ikinci sürümü

`cilt-2-ileri/kisim-08-ranges-ve-views/08-01-stl-in-ikinci-surumu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7daf3f98 | cümle | Cilt I Kısım 23.7'de algoritmaların iteratör çiftiyle çağrıldığını görmüştük: | Cilt I 23.7 açıldı: algoritmaların iteratör çiftiyle belirtilen aralıkta çalıştığı ve aynı std::sort örneği orada. | uygun |
| cdafc11c | kod | 1 satır, ilki: `std::sort(v.begin(), v.end());` | [sort]; derlendi | uygun |
| c54f67d1 | cümle | Bu yazımın üç sorunu vardır. |  | uygun |
| 27da25f2 | cümle | **Tekrar.** Neredeyse her çağrıda `v.begin(), v.end()` yazılır. |  | uygun |
| c0af3451 | cümle | Kabın tamamı üzerinde çalışmak istisna değil, kuraldır. |  | uygun |
| 5150890d | cümle | **Güvenlik.** İki ayrı kaptan iteratör geçirmek sentaks hatası değildir; tanımsız davranıştır. | [iterator.requirements.general]/12 (geçersiz aralıkta kütüphane çağrısı tanımsız); [sort] iki parametre aynı şablon türü, aynı türden kaplarda derlenir (örnekteki v1, v2 gibi) | doğru |
| 09e39101 | kod | 1 satır, ilki: `std::sort(v1.begin(), v2.end());     // derlenir; tanımsız davranış` | Aynı türden iki kapla iki derleyicide derlendi; tanımsızlık [iterator.requirements.general]/12 | uygun |
| c057cb28 | cümle | **Birleştirilememe.** Eski algoritmaların çoğu sonucu bir aralık olarak döndürmez; bu yüzden bir çağrının sonucu çoğunlukla tek başına ötekinin girdisi olamaz. | [algorithm.syn]: std algoritmaları iteratör, değer ya da pair (ör. equal_range) döndürür; 'çoğu' ve 'çoğunlukla' kayıtları yeterli. | doğru |
| 4f02699a | cümle | Kaynak değiştirilmeden, bir algoritmanın ürettiği elemanlar ötekine girdi olacaksa çoğu zaman ara kap gerekir; bu da genellikle kopyalama ve bellek ayırma demektir. | [algorithm.syn]: sonuç üreten std algoritmaları çıktıyı iteratörle bir hedefe yazar; 'çoğu zaman' ve 'genellikle' kayıtları var. 8.7 ve 8.11'deki eş cümlelerle tutarlı. | doğru |
| 7b06dd98 | cümle | C++20'nin **ranges** kütüphanesi üçünü de ele alır. | N4128 §2: yalın çağrı, eşleşmeyen iteratörlerin önlenmesi, tembel uyumlandırıcıların zincirlenmesi | doğru |
| acc3d02b | cümle | Standart kütüphanenin eski algoritmaları yerinde durur; çoğunun ranges sürümü `std::ranges` isim alanında bulunur. | [algorithm.syn] sayımı: `std` algoritma adlarından yalnızca `lexicographical_compare_three_way` ve `iter_swap`'ın orada `std::ranges` karşılığı yok | doğru |
| a6726704 | cümle | `<numeric>` başlığındaki sayısal algoritmaların ise çoğunun ranges sürümü yoktur; `std::accumulate` (Cilt I Kısım 23.23) ve `std::reduce` bunlardandır. | [numeric.ops.overview]: `ranges` ad alanında yalnızca `iota` var; `accumulate` ve `reduce`'un ranges sürümü yok | doğru |
| b7aac38b | kod | 3 satır, ilki: `#include <ranges>` | [sort]; derlendi | uygun |
| 18faab97 | cümle | Güvenlik kazancı, aralığın kendisi geçirildiğinde vardır: `std::ranges::sort(v1.begin(), v2.end())` yine derlenir ve tanımsız davranıştır. | [sort] `ranges::sort(I, S)` biçimi; aynı tür sentinel_for'u sağlar, derlendi; [iterator.requirements.general]/12 | doğru |
| 5f799f4b | not | Standart Notu — C++23 | N4861/N4950 [numeric.ops.overview] ve [algorithm.syn] karşılaştırması; P2440R1 (iota), P2322R6 (fold) | doğru |
| 3f45e437 | cümle | **C++23 öncesi:** `<numeric>` başlığındaki algoritmaların ranges sürümü yoktur; `std::ranges::fold_left` de yoktur. | N4861 [numeric.ops.overview]'da `ranges` bildirimi, N4861 [algorithm.syn]'de `fold_left` yok | doğru |
| 3194421b | cümle | **C++23 ile:** `<numeric>` başlığına, `std::iota`'nın (Cilt I Kısım 23.23) ranges sürümü olan `std::ranges::iota` eklendi; bu başlıkta ranges sürümü olan tek algoritma budur. | [numeric.ops.overview], [numeric.iota]; `<numeric>`'teki tek ranges algoritması `iota`; P2440R1 | doğru |
| e9bb942a | cümle | Bir aralığı `std::accumulate`'e benzer biçimde, ilk değerden başlayıp verilen çağrılabilirle soldan sağa tek bir değere indirgeyen `std::ranges::fold_left` ise `<algorithm>` başlığına eklendi. | [alg.fold]/1, [algorithm.syn]; fold_left(r, init, f), P2322R6 | doğru |
| 923361d6 | atıf | Cilt I, Kısım 23.7 | 23.7 iteratör çiftiyle çağrıyı anlatıyor (kapsam fazlası 609eea25'te) | uygun |
| 39f7c9e3 | atıf | Cilt I, Kısım 23.23 | 23.23 `std::accumulate` ve `std::iota`'yı anlatıyor | uygun |
| fd8c2271 | başlık | 8.1 STL'in ikinci sürümü |  | uygun |

## 8.2 `range` bir tür değil, bir kavramdır

`cilt-2-ileri/kisim-08-ranges-ve-views/08-02-range-bir-tur-degil-bir-kavramdir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a28b69d0 | cümle | Bunu vurgulamak gerekiyor çünkü isim yanıltıcıdır. |  | uygun |
| 89f91bee | cümle | `std::ranges::range` bir sınıf değil, Kısım 7 anlamında bir **kavramdır**. | [range.range]/1 | doğru |
| c3484e66 | cümle | Kabaca şunu söyler: bir tür, üzerinde `begin()` ve `end()` çağrılabiliyorsa bir **aralıktır** *(range)*. | [range.range]/1: kavram ranges::begin(t) ve ranges::end(t) ister; anlamsal koşullar 'kabaca' kaydıyla dışarıda bırakılmış, asıl tanım hemen altındaki kodda. | doğru |
| 125a7e0b | kod | 5 satır, ilki: `template<typename T>` | [range.range]/1'deki tanımla aynı; derlendi | uygun |
| 9b6d475c | cümle | Bunun sonucu, **STL kaplarının zaten birer aralık olmasıdır.** | [range.refinements]/4 Örnek 1: standart kaplar common_range'i modeller | doğru |
| 8c754965 | cümle | Yeni bir tür öğrenmiyor, mevcut türlere yeni bir arayüzden bakıyorsunuz. |  | uygun |
| a41c481f | cümle | Ham diziler de aralıktır. | [range.access.begin]/(2.3), [range.access.end]/(2.4); static_assert ile sınandı | doğru |
| bc626f53 | cümle | Kap uyumlandırıcılarından `std::stack`, `std::queue` ve `std::priority_queue`, `begin()` ve `end()` sunmadığı için aralık değildir. | [stack.defn], [queue.defn], [priqueue.overview]'da begin/end yok; static_assert ile sınandı | doğru |
| e9a7f7d2 | cümle | Kavram hiyerarşisi vardır. |  | uygun |
| bdf3a637 | cümle | Başlıcaları `std::ranges::input_range`, `std::ranges::forward_range`, `std::ranges::bidirectional_range`, `std::ranges::random_access_range` ve `std::ranges::contiguous_range`'dir; bunlar Cilt I, Kısım 23.2'deki iteratör kategorilerinin aralık düzeyindeki karşılığıdır. | [range.refinements]/1-2; `output_range` 'başlıcaları' ile dışarıda. Kavram ile Cpp17 kategorisi farkı 7.6'da söylenmiş | doğru |
| 23740fa1 | cümle | `std::ranges::sized_range` ise bu zincirin dışında, ayrı bir özelliktir: eleman sayısı `std::ranges::size` ile **amortize sabit zamanda** *(amortized constant time)* alınabilen aralık demektir. | [range.sized]/1-2, [range.req.general]/2 (amortize O(1)); `sized_range` yalnızca `range`'i inceltir | doğru |
| c98db868 | cümle | Örneğin `std::forward_list` ileri yönlü bir aralıktır, ama `std::ranges::sized_range` değildir. | [forward.list.overview]/1-2 (`size()` yok, ileri iteratör); static_assert ile sınandı | doğru |
| 68b69dd3 | cümle | Aralıklarla çalışan şablon kodunda kabın üye fonksiyonları yerine `std::ranges` isim alanındaki karşılıkları kullanılır; bunlar üye fonksiyonu olmayan ham dizilerde de çalışır. | [range.access.begin], [range.access.end], [range.prim.empty], [range.prim.data]: dizilerde de tanımlı; ham dizide empty, size ve data iki derleyicide çalıştırıldı. | doğru |
| b80113bb | cümle | `std::ranges::begin`, `std::ranges::end` ve `std::ranges::size`'ın yanında `std::ranges::empty` aralığın boş olup olmadığını, `std::ranges::data` ise boş olmayan bitişik bir aralığın ilk elemanının adresini verir. | [range.prim.empty]/2 ve [range.refinements]/3 (to_address(begin(t)) == data(t)); 'boş olmayan' ve 'bitişik' kayıtları doğru. Ham dizide sınandı. | doğru |
| a226c6f3 | cümle | Türler de eş isim şablonlarıyla sorulur: `std::ranges::range_value_t<R>` eleman türü, `std::ranges::iterator_t<R>` iteratör türüdür: | [ranges.syn]: range_value_t iter_value_t<iterator_t<R>>, iterator_t decltype(ranges::begin(declval<T&>())) için eş isim şablonudur; terim 4.10'da tanıtılmış. | doğru |
| c59c88ab | kod | 11 satır, ilki: `template<std::ranges::forward_range R>` | clang++ ve g++-16 ile C++23 ve C++20'de -pedantic-errors -Wall altında uyarısız derlendi; a 4, b 0 çıktı, yorumlar doğru. Geçici kapta değer döndürdüğü için dangling yok. | uygun |
| e4a49ef1 | atıf | Cilt II, Kısım 7 |  | uygun |
| 3ee45e9a | atıf | Cilt I, Kısım 23.2 | 23.2'de kategori tablosu var | uygun |
| 999818d6 | başlık | 8.2 `range` bir tür değil, bir kavramdır | Giderildi: 8.2'de '**aralıktır** *(range)*' yazıyor; terim ilk kez Cilt I 23.7'de tanıtılıyor ve sözlük 'Cilt I 23.7 (ayrıntısı Cilt II 8.2)' diyor. | uygun |

## 8.3 Sentinel

`cilt-2-ileri/kisim-08-ranges-ve-views/08-03-sentinel.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e6d2f3f2 | cümle | Eski STL'de `begin()` ve `end()` **aynı türden** olmak zorundaydı. | N4659 [container.requirements.general] tablosu (`begin()`/`end()` ikisi de iterator), N4659 [sort] (tek şablon parametresi); N4128 §3.3.5 | doğru |
| 3196c66c | cümle | Ranges bu kısıtı kaldırdı: bitişi belirten nesne farklı türden olabilir ve ona **sentinel** denir. | [iterator.concept.sentinel]/1-2, [iterator.requirements.general] dipnot 212 (tür aynı ya da farklı olabilir) | doğru |
| 4a03046b | kod | 3 satır, ilki: `template<typename Iter, typename Son>` | `sentinel_for<S, I>` sırası doğru; iki derleyicide derlendi, `unreachable_sentinel` ile de çağrıldı | uygun |
| ca206436 | cümle | Kazancı şudur. |  | uygun |
| f17f5f41 | cümle | Sonlandırıcı karakterle biten bir C yazısında, bitiş konumu önceden bilinmez; eski STL'e iki gösterici vermek için önce bu konumu bulmak gerekirdi. | std algoritmaları aynı türden iki iteratör alır ([algorithm.syn]); iki göstericiyle sonu vermek için sondaki boş karakterin yeri gerekir. C yazısı Cilt I 20.2'de tanımlı. | doğru |
| bf14200a | cümle | *Sentinel* ile bitiş koşulu bir **karşılaştırma** hâline gelir: "iteratörün gösterdiği karakter boş karakter mi?" | [iterator.concept.sentinel]: sentinel iteratörle eşitlik karşılaştırması yapılan nesnedir; bitiş i == s ile sınanır. | doğru |
| 13744560 | cümle | `std::unreachable_sentinel`, hiçbir iteratöre eşit olmayan özel bir *sentinel*'dir. | [unreachable.sentinel]/2 sonrası: operator== her weakly_incrementable için false döndürür. | doğru |
| 858e868a | cümle | Sonsuz aralıklar bununla kurulabilir. | [unreachable.sentinel]/1; [range.iota.view] ve [range.repeat.view]'da varsayılan Bound | doğru |
| 1b0e616a | cümle | Varlığı bilinen bir eleman aranırken bu *sentinel*'i bitiş olarak vermek, bitiş sınamasını gereksiz kıldığı için aramayı daha verimli kılabilir; eleman yoksa sonlu bir kaynakta arama sınırı aşar ve davranış tanımsızdır. | [unreachable.sentinel]/2 Örnek 1: eleman gerçekten varsa arama daha verimli olabilir, koşullu dallanma gerekmez. Eleman yoksa aralık geçersizdir: [iterator.requirements.general]/10 ve /12 tanımsız davranış. | doğru |
| 2411af86 | başlık | 8.3 Sentinel |  | uygun |

## 8.4 `view` kavramı

`cilt-2-ileri/kisim-08-ranges-ve-views/08-04-view-kavrami.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 873e5590 | cümle | **Görünüm** *(view)*, `std::ranges::enable_view` ile görünüm olarak işaretlenmiş, `std::movable` kavramını sağlayan, taşıyarak kurulması (kopyalanabiliyorsa kopyalayarak kurulması da) sabit zamanlı olan bir aralıktır. | [range.view]/1, (2.1), (2.4), /5; N4950'de default_initializable koşulu yok (P2325R3), yıkım O(1) istenmez (P2415R2). Atama ve yıkım karmaşıklığı koşulları ((2.2), (2.3), (2.5)) anılmamış, yanıltmıyor | doğru |
| f6f0962a | cümle | Görünümlerin çoğu veriyi sahiplenmez, üzerinde durduğu aralığa bakar. | [range.ref.view]/1, [range.all.general]/(2.2) | doğru |
| 933cdd55 | cümle | `std::ranges::single_view` (Kısım 8.6) ve `std::ranges::owning_view` (Kısım 8.5) gibi veriyi sahiplenen görünümler de vardır. | [range.single.view] (`movable-box<T> value_`), [range.owning.view] (`R r_`); static_assert ile sınandı | doğru |
| 80a9be3c | cümle | Kısım 11.2 ve 11.3'teki `std::string_view` ve `std::span` da birer görünümdür. | [string.view.synop] ve [span.syn] (N4950): enable_view ikisi için de true, sabit uzunluklu span dahil; static_assert ile sınandı. 11.2 ve 11.3 başlıkları doğru. | doğru |
| 5b1c870d | cümle | Aralık uyumlandırıcılarının (Kısım 8.6) ürettiği görünümler ise bir **dönüşüm** de uygulayabilir. | [range.adaptors.general]/1: uyumlandırıcılar aralığı özel davranışlı görünüme çevirir; 'uygulayabilir' kaydı yerinde, 8.6 atfı doğru. | doğru |
| 78fb8c7d | kod | 2 satır, ilki: `std::vector<int> v{1, 2, 3, 4, 5};` | Derlendi | uygun |
| a2ce1ea0 | cümle | `ciftler` yeni bir kap değildir. | [range.filter.view]: `V base_` + yüklem; `v` L-Value olduğundan V = ref_view | doğru |
| f3c6345b | cümle | Hiçbir bellek ayrılmaz, hiçbir eleman kopyalanmaz. | [range.filter.view]/1, [range.ref.view]/2; testte ayırma sayısı 0 | doğru |
| 6676737b | cümle | Üzerinde dolaşıldığında, `v`'nin elemanları teker teker süzgeçten geçirilir. | [range.filter.overview]/1, [range.adaptors.general]/1 | doğru |
| 0b9029a1 | atıf | Cilt II, Kısım 8.6 | 8.6'da `std::views::single` satırı var | uygun |
| 92e8fdd7 | atıf | Cilt II, Kısım 8.5 | 8.5 `owning_view`'u açıklıyor | uygun |
| 508e877b | atıf | Cilt II, Kısım 11.2 |  | uygun |
| 1be8b89b | atıf | Cilt II, Kısım 11.3 |  | uygun |
| 55b9a6c8 | başlık | 8.4 `view` kavramı |  | uygun |

## 8.5 Tembel değerlendirme

`cilt-2-ileri/kisim-08-ranges-ve-views/08-05-tembel-degerlendirme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 18a9f4da | cümle | Görünümlerin çalışma biçimi **tembeldir** *(lazy)*: işlem, görünüm oluşturulduğunda değil, üzerinde dolaşıldığında yapılır. | [range.adaptors.general]/1 (evaluate lazily as the resulting view is iterated) | doğru |
| 22de398a | kod | 6 satır, ilki: `auto g = v \| std::views::transform([](int x) {` | Test: dolaşmadan önce 0, dolaşınca 5 çağrı | uygun |
| 649bf899 | cümle | İki sonucu vardır. |  | uygun |
| 0dbbce75 | cümle | **Kullanılmayan eleman hesaplanmaz.** Bir milyon elemanlık bir aralıktan ilk üçünü alırsanız, geri kalan elemanlar işlenmez. | [range.adaptors.general]/1, [range.take.overview]/1; sonraki cümledeki ek ilerleme istisnasıyla birlikte | doğru |
| 6c0f25df | cümle | `std::views::filter` gibi ilerlerken sonraki eşleşmeyi arayan bir görünümün üzerinde fazladan bir ilerleme gerekebilir; bunun maliyeti tek elemanla sınırlı değildir (Kısım 8.7). | [range.take.view] begin() counted_iterator döndürür, [counted.iter.nav]/2 `++current`; [range.filter.iterator] ++ sonraki eşleşmeyi arar; testte yüklem fazladan 2 kez çalıştı | doğru |
| af99a9db | cümle | **Sahiplenmeyen görünüm, kaynağa bağlıdır.** Aralık uyumlandırıcısıyla (Kısım 8.6) L-Value bir kap üzerine kurulan görünüm o kaba bakar: kapta yapılan değişiklikler görünümden görülür, kap yok olursa görünüm *dangling* hâle gelir. | [range.all.general]/(2.2), [range.ref.view]; testte kaptaki değişiklik görünümden görüldü | doğru |
| f1a4c855 | cümle | Kısım 11.2'deki ömür uyarısı burada da aynen geçerlidir. | 11.2'deki uyarıyla aynı: gösterilen veri yok olursa görünüm dangling | doğru |
| 125f91dc | cümle | Aralık uyumlandırıcısına verilen R-Value bir kap ise görünümün içindeki `std::ranges::owning_view`'a taşınır, bu yüzden görünüm *dangling* hâle gelmez. | [range.all.general]/(2.3), [range.owning.view]/2, [range.refinements]/6; static_assert ile sınandı (P2415R2) | doğru |
| 950594ef | cümle | `std::ranges::filter_view` gibi bazı görünümler, üzerinde durduğu aralık `std::ranges::forward_range` olduğunda ilk `begin()` sonucunu önbelleğe alır; sonradan yapılan değişiklik bu ilk konumu güncellemez. | [range.filter.view]/5, [range.drop.while.view]/5; testte `w[0]` değişince ilk konum güncellenmedi | doğru |
| 2e93e34d | cümle | Değişiklik önbellekteki iteratörü geçersiz kılmışsa (ör. `std::vector` yeniden bellek ayırdıysa) görünümü yeniden dolaşmak tanımsız davranıştır; kap değiştirildikten sonra görünüm yeniden kurulmalıdır. | [range.filter.view]/5 + [iterator.requirements.general]/15, dipnot 213; AddressSanitizer (Clang) heap-use-after-free verdi | doğru |
| 9d8041c8 | atıf | Cilt II, Kısım 8.7 | 8.7'nin son paragrafı maliyeti anlatıyor | uygun |
| 273ba7f2 | atıf | Cilt II, Kısım 8.6 |  | uygun |
| add8fbb5 | atıf | Cilt II, Kısım 11.2 |  | uygun |
| a26a0f26 | başlık | 8.5 Tembel değerlendirme |  | uygun |

## 8.6 Aralık uyumlandırıcıları ve fabrikaları

`cilt-2-ileri/kisim-08-ranges-ve-views/08-06-aralik-uyumlandiricilari-ve-fabrikalari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4e9ef0d8 | cümle | **Aralık uyumlandırıcısı** *(range adaptor)*, bir aralık alıp yeni bir görünüm üreten fonksiyon nesnesidir. | [range.adaptor.object]/6, [customization.point.object]/1 (fonksiyon nesnesi) | doğru |
| 4fc32d9e | cümle | **Aralık fabrikası** *(range factory)* ise girdi olarak aralık almadan görünüm üretir. | [range.factories.general]/1 | doğru |
| 9d586b33 | cümle | Sık kullanılan uyumlandırıcılar: |  | uygun |
| dfbaa22a | tablo | Uyumlandırıcı: `std::views::filter`; Ne yapar: Yüklemi sağlayan elemanları geçirir | [range.filter.overview]/1 | doğru |
| 693b0db7 | tablo | Uyumlandırıcı: `std::views::transform`; Ne yapar: Her elemana fonksiyon uygular | [range.transform.overview]/1 | doğru |
| f558379a | tablo | Uyumlandırıcı: `std::views::take`; Ne yapar: İlk `n` elemanı alır | [range.take.overview]/1 (aralık kısaysa hepsi) | doğru |
| fc7bba2f | tablo | Uyumlandırıcı: `std::views::take_while`; Ne yapar: Yüklem bozulana kadar alır | [range.take.while.overview]/1 | doğru |
| 482e8b18 | tablo | Uyumlandırıcı: `std::views::drop`; Ne yapar: İlk `n` elemanı atlar | [range.drop.overview]/1 | doğru |
| 189f3ed7 | tablo | Uyumlandırıcı: `std::views::drop_while`; Ne yapar: Yüklem bozulana kadar atlar | [range.drop.while.overview]/1 | doğru |
| c64904de | tablo | Uyumlandırıcı: `std::views::reverse`; Ne yapar: Ters sırayla dolaşır | [range.reverse.overview]/1 | doğru |
| 5d15ca18 | tablo | Uyumlandırıcı: `std::views::join`; Ne yapar: İç içe aralıkları düzleştirir | [range.join.overview]/1 | doğru |
| 9880d6ae | tablo | Uyumlandırıcı: `std::views::split`; Ne yapar: Ayırıcıya göre böler | [range.split.overview]/1 | doğru |
| 8178477f | tablo | Uyumlandırıcı: `std::views::keys` / `std::views::values`; Ne yapar: Çiftlerin ilk veya ikinci öğesi | [range.elements.overview]/3-4; [ranges.syn] keys = elements<0>, values = elements<1> | doğru |
| 4c7b19a7 | tablo | Uyumlandırıcı: `std::views::elements<N>`; Ne yapar: Demetlerin `N` numaralı öğesi; numara 0'dan başlar | [range.elements.overview]/1-3: N'inci öğe, keys_view elements_view<R, 0>'dır; elements<0> ve elements<1> çalıştırılarak sınandı. | doğru |
| 58dd6e7b | cümle | Fabrikalar: |  | uygun |
| fb7e75ba | tablo | Fabrika: `std::views::iota`; Ne üretir: Artan sayı dizisi; ikinci argüman verilmezse sonsuz | [range.iota.overview]/1-2, [range.iota.view] (Bound = unreachable_sentinel_t) | doğru |
| 0eef6c49 | tablo | Fabrika: `std::views::empty`; Ne üretir: Boş aralık | [range.empty.overview]/1 | doğru |
| 5162e5b7 | tablo | Fabrika: `std::views::single`; Ne üretir: Tek elemanlı aralık | [range.single.overview]/1 | doğru |
| c45ddaf6 | tablo | Fabrika: `std::views::istream`; Ne üretir: Akımdan okunan aralık | [range.istream.overview]/1-2; `views::istream` P2432R1 ile, C++20'ye kusur raporu olarak önerildi; C++23 tablosunda olmaması bu yüzden doğru | doğru |
| 88e0f92b | cümle | C++23 yeni uyumlandırıcılar ve bir fabrika daha ekledi; başlıcaları: | N4861 ile N4950 [ranges.syn] karşılaştırması; C++23'ün eklediği tek fabrika `repeat` | doğru |
| 654031f7 | tablo | Uyumlandırıcı / fabrika: `std::views::stride`; Ne yapar: İlk elemandan başlar, `n`'er eleman ilerleyerek dolaşır | [range.stride.overview]/1, Örnek 1 | doğru |
| 51b040e0 | tablo | Uyumlandırıcı / fabrika: `std::views::chunk`; Ne yapar: `n` elemanlı parçalara böler; son parça kısa kalabilir | [range.chunk.overview]/1 | doğru |
| 246d24c2 | tablo | Uyumlandırıcı / fabrika: `std::views::slide`; Ne yapar: Birer eleman kayan, `n` elemanlı pencereler verir | [range.slide.overview]/1 | doğru |
| f12f10aa | tablo | Uyumlandırıcı / fabrika: `std::views::adjacent<N>`; Ne yapar: Aynı pencereleri `N` öğeli demetler olarak verir | [range.adjacent.overview]/1 | doğru |
| b17c38d1 | tablo | Uyumlandırıcı / fabrika: `std::views::pairwise`; Ne yapar: `std::views::adjacent<2>` ile aynıdır | [ranges.syn] `pairwise = adjacent<2>` | doğru |
| 827d035b | tablo | Uyumlandırıcı / fabrika: `std::views::chunk_by`; Ne yapar: Komşu iki eleman yüklemi sağlamadığında yeni parça başlatır | [range.chunk.by.overview]/1 | doğru |
| 4194d24c | tablo | Uyumlandırıcı / fabrika: `std::views::join_with`; Ne yapar: İç içe aralıkları araya ayırıcı koyarak düzleştirir | [range.join.with.overview]/1 | doğru |
| 9f370df6 | tablo | Uyumlandırıcı / fabrika: `std::views::zip`; Ne yapar: Argüman olarak verilen aralıkların (`std::views::zip(a, b)`) karşılıklı elemanlarını demet olarak verir; en kısa aralıkta durur | [range.zip.overview]/1-2, [range.zip.view]/3 (en küçük boyut); testte kısa aralıkta durdu | doğru |
| 65dccc7c | tablo | Uyumlandırıcı / fabrika: `std::views::enumerate`; Ne yapar: Her elemanı (sıra numarası, eleman) demeti olarak verir; numara 0'dan başlar | [range.enumerate.overview]/1, Örnek 1 | doğru |
| eab8c1d8 | tablo | Uyumlandırıcı / fabrika: `std::views::repeat`; Ne yapar: Fabrika: bir değeri yineler; ikinci argüman verilmezse sonsuz | [range.repeat.overview]/1-2, [range.repeat.view] (Bound = unreachable_sentinel_t) | doğru |
| 48abc046 | cümle | `std::views::chunk` ile `std::views::slide`'ın farkı parçaların örtüşmesidir: beş elemanlı bir aralığı `chunk(3)` iki parçaya böler, `slide(3)` ise üç pencere verir. | [range.chunk.overview]/1, [range.slide.overview]/1; test: 2 ve 3 | doğru |
| 6cf99930 | cümle | Aralık pencereden kısaysa `slide` ve `std::views::adjacent` boş bir görünüm üretir: | [range.slide.overview]/1, [range.adjacent.overview]/1; test edildi | doğru |
| 1d83a0af | kod | 8 satır, ilki: `std::vector<int> v{1, 2, 4, 3, 5};` | GCC'de çalıştırıldı, çıktılar yorumlarla aynı (Clang'ın kütüphanesinde `slide`/`pairwise` yok) | uygun |
| c49b7fa6 | cümle | `std::views::adjacent`, `std::views::pairwise` ve `std::views::zip` demetlerinin öğeleri, `v` gibi bir kapta elemanların kopyası değil, onlara referanstır; `auto [a, b]` yazılsa da `a`'ya atama `v`'nin elemanını değiştirir. | [range.zip.overview]/1, [range.adjacent.overview]/1 (referans demeti); testte `a = b` kaynak kabı değiştirdi | doğru |
| 719bc253 | cümle | `std::views::chunk_by` parça sınırını elemanların kendisinden, komşu ikişer eleman üzerinde çalıştırdığı yüklemle bulur: | [range.chunk.by.overview]/1, [range.chunk.by.view]/8 | doğru |
| 1ad7302e | kod | 11 satır, ilki: `std::vector<int> v{1, 2, 4, 3, 5};` | İki derleyicide çalıştırıldı, çıktılar yorumlarla aynı | uygun |
| 8eae7ffa | not | Standart Notu — C++23 | N4861 [ranges.syn]'de bu adlar yok; gerekçe P2214R2 §2'de yazıyor | doğru |
| 26599186 | cümle | **C++23 öncesi:** Son tablodaki uyumlandırıcılar ve fabrika yoktur. | N4861 [ranges.syn]'de `stride`, `chunk`, `slide`, `adjacent`, `pairwise`, `chunk_by`, `join_with`, `zip`, `enumerate`, `repeat` yok | doğru |
| 4b77ab86 | cümle | **C++23 ile:** Bunlar standart kütüphaneye eklendi. | N4950 [ranges.syn] | doğru |
| b0c9e308 | cümle | **Neden değişti:** Ranges kütüphanesi C++20'ye bilerek eksik alınmıştı; ayrılabilen parçaları sonraki standarda bırakıldı (P2214R2). | P2214R2 §2: 'knowingly incomplete'; ayrılabilen parçalar sonraya bırakıldı | doğru |
| 49b39cf8 | başlık | 8.6 Aralık uyumlandırıcıları ve fabrikaları; tablo: Uyumlandırıcı / Ne yapar; tablo: Fabrika / Ne üretir; tablo: Uyumlandırıcı / fabrika / Ne yapar |  | uygun |

## 8.7 Boru hattı

`cilt-2-ileri/kisim-08-ranges-ve-views/08-07-boru-hatti.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| aee525b2 | cümle | Uyumlandırıcılar `\|` operatörüyle zincirlenir; bu zincire **boru hattı** *(pipeline)* denir. | [range.adaptors.general]/1 ve /3: bitwise or operatörü uyumlandırıcıları zincirleyip pipeline kurar. Terim tanıtılmış, sözlükte var. | doğru |
| 6c8e6bf7 | cümle | Bir uyumlandırıcının ürettiği görünüm, bir sonrakinin girdisi olur. | [range.adaptor.object]/1 | doğru |
| f0c430a3 | kod | 6 satır, ilki: `auto sonuc = v` | Derlendi; 1-11 ile 4 16 36 | uygun |
| 5f14dc4e | cümle | Okuma sırası soldan sağadır ve işlem sırasıyla aynıdır. | [range.adaptor.object]/1: `R \| C` ile `C(R)` eşdeğer | doğru |
| 87ed68bd | cümle | Aynı işi, `v`'yi değiştirmeden eski algoritmaları art arda çağırarak yazmak ara kap gerektirirdi. | [algorithm.syn]: süzüp dönüştüren tek std algoritması yok; copy_if sonucu transform'a girdi olmak için bir hedefte durmalı, v değiştirilmediğinden bu ara kaptır. 8.1 ve 8.11 ile tutarlı. | doğru |
| 7266dc80 | cümle | **Zincirin tamamı tek geçişte çalışır.** Ara kap oluşmaz; elemanlar zincirden teker teker geçer, `std::views::filter`'ın elediği eleman sonraki adımlara ulaşmaz. | [range.adaptors.general]/1, [range.filter.overview]/1; testte dönüşüm yalnızca 3 kez çalıştı | doğru |
| 02a20d4f | cümle | `std::views::take(3)` yüzünden de üç eleman üretilecek kadar iş yapılır. | [range.take.overview]/1; sonraki cümledeki istisnayla birlikte | doğru |
| 30f5146b | cümle | Ancak `std::views::filter` gibi ilerlerken sonraki eşleşmeyi arayan bir görünümün üzerinde, üçüncü elemandan sonraki ilerleme o görünümü bir sonraki eşleşmeye ya da sona kadar götürür; yüklem o kadar elemanda da çalışır. | [range.take.view] + [counted.iter.nav]/2 (`++current`), [range.filter.iterator]; testte 1-11 üzerinde yüklem 6 yerine 8 kez çalıştı | doğru |
| 726c4918 | başlık | 8.7 Boru hattı | Giderildi: 8.7'nin ilk cümlesi terimi '**boru hattı** *(pipeline)*' olarak tanımlıyor; sözlükte pipeline (range adaptors) satırı 8.7'yi gösteriyor. | uygun |

## 8.8 Yardımcı görünümler

`cilt-2-ileri/kisim-08-ranges-ve-views/08-08-yardimci-gorunumler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1d8f3ddd | cümle | **`std::views::all`**, bir aralığı görünüme çevirir. | [range.all.general]/1-2 | doğru |
| 083fab62 | cümle | Boru hattının başında örtülü olarak uygulanır. | [range.filter.view], [range.take.view] vb. çıkarım kılavuzlarında `views::all_t<R>` | doğru |
| d4628e03 | cümle | **`std::views::counted`**, bir iteratör ve sayı alıp aralık üretir; C'den gelen `(gösterici, uzunluk)` ikilisini ranges dünyasına taşır. | [range.counted]/1-2 (bitişik iteratörde span) | doğru |
| cfdd4e1e | cümle | **`std::ranges::subrange`**, bir aralığın içindeki başka bir aralıktır. | [range.subrange.general]/1; sonraki cümle iteratör + sentinel tanımını veriyor | doğru |
| cd875a14 | cümle | Bir iteratörü ve bir *sentinel*'i tek nesnede paketler; eski STL arayüzlerinden ranges'e köprü kurar. | [range.subrange.general]/1: bir iteratör ile sentinel'i view sağlayan tek nesnede birleştirir; bir iteratör çiftinden aralık kurar. | doğru |
| add42a09 | cümle | **`std::views::common`**, `begin()` ve `end()` türleri farklı olan bir aralığı, ikisi aynı olan bir aralığa çevirir. | [range.common.overview]/1, /3 | doğru |
| 3d90cba5 | cümle | *Sentinel* kullanan bir görünümü eski STL algoritmalarına geçirmek için gerekir: | [range.common.overview]/1-2: türleri farklı görünümü aynı türlü yapar, eski algoritmalar için yararlıdır. Örnek iki derleyicide sınandı: common'sız accumulate reddedildi, common ile 3 verdi. | doğru |
| 05a78d5c | kod | 4 satır, ilki: `auto g = std::views::iota(0) \| std::views::take(3);` | t1 iki derleyicide de hata verdi (counted_iterator ile sentinel farklı tür), t2 = 3 | uygun |
| 68da6ad3 | başlık | 8.8 Yardımcı görünümler |  | uygun |

## 8.9 İzdüşüm

`cilt-2-ileri/kisim-08-ranges-ve-views/08-09-izdusum.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3959282f | cümle | Ranges algoritmalarının çoğunun, eski STL'de bulunmayan bir parametresi vardır: **izdüşüm** *(projection)*. | N4950 [algorithm.syn] sayıldı: std::ranges algoritma adlarından 76'sı Proj alıyor, 24'ü almıyor; std sürümlerinde izdüşüm parametresi yok. Terim sözlükte 8.9 yeriyle var. | doğru |
| de21cf27 | cümle | Elemanın hangi parçasına bakılacağını belirler. | [defns.projection]: elemanların değerine bakılmadan önce uygulanan dönüşüm | doğru |
| e41470e5 | kod | 3 satır, ilki: `struct Kisi { std::string ad; int yas; };` | [sort]; derlendi, sıralama doğru | uygun |
| 858506ba | cümle | İkinci parametre karşılaştırıcı (boş bırakıldı, varsayılan `std::ranges::less`), üçüncüsü izdüşümdür. | [sort] aralık biçimi: `Comp comp = {}` (ranges::less), `Proj proj = {}` | doğru |
| 9621c299 | cümle | Veri elemanı göstericisi, üye fonksiyon göstericisi veya herhangi bir çağrılabilir olabilir. | [projected]/1, [indirectcallable]; üç tür de test edildi | doğru |
| db9934b3 | cümle | Eski STL'de aynı iş için lambda yazmak gerekirdi: | [sort] `Compare comp`: karşılaştırıcı çağrılabilir verilir; lambda en sık biçimi, sadeleştirme | doğru |
| 0054fa3e | kod | 2 satır, ilki: `std::sort(kisiler.begin(), kisiler.end(),` | Derlendi | uygun |
| 416bd7de | cümle | İzdüşüm, karşılaştırma mantığını veri seçiminden ayırır; ikisini tek lambdaya sıkıştırmak zorunda kalmazsınız. |  | uygun |
| eade9087 | başlık | 8.9 İzdüşüm |  | uygun |

## 8.10 Dangling koruması

`cilt-2-ileri/kisim-08-ranges-ve-views/08-10-dangling-korumasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e5c978ad | cümle | Geçici bir kaptan iteratör döndürmek tehlikelidir; kap yok olduğunda geriye bir **dangling iterator**, yani elemanı artık var olmayan bir iteratör kalır. | [range.dangling]/1 | doğru |
| 8f93b42b | cümle | Ranges bunu tür sisteminde yakalar. | [range.dangling]/1 | doğru |
| 5ebbb96f | kod | 3 satır, ilki: `auto it = std::ranges::find(std::vector{1, 2, 3}, 2);` | static_assert ile tür dangling; `*it` iki derleyicide de hata | uygun |
| 989ad53d | cümle | Geçici bir aralık geçirdiğinizde algoritma, iteratör yerine `std::ranges::dangling` türünden bir nesne döndürür. | [range.dangling]/1, /3; istisna 14994f05'te | doğru |
| e63af422 | cümle | Onu kullanmaya çalışmak **derleme zamanında** yakalanır. | [range.dangling]/1: `dangling`'in kurucu işlevlerinden başka üyesi yok; `*it` hata | doğru |
| 14994f05 | cümle | İstisnası **ödünç aralıklardır** *(borrowed range)*: `std::string_view`, `std::span` ve `std::ranges::subrange` gibi türlerde nesnenin yok olması iteratörleri geçersiz kılmaz; iteratörlerin gösterilen veriye ya da başka nesnelere bağlılığı ise sürer (Kısım 11.2). | [range.range]/5-6, /8; [string.view.synop], [span.syn], [ranges.syn] | doğru |
| 01828c6b | cümle | Bu türler `std::ranges::enable_borrowed_range` ile işaretlenmiştir. | [string.view.synop], [span.syn], [ranges.syn] özelleştirmeleri true | doğru |
| 689cbd34 | cümle | Belirleyici olan bu işarettir; sahiplenmemek tek başına yetmez. | [range.range]: `borrowed_range` tanımı (R-Value için `enable_borrowed_range`) | doğru |
| 04650d9f | cümle | `std::ranges::filter_view`, veriyi sahiplenmediğinde bile (ör. L-Value bir kap üzerine kurulduğunda), iteratörleri görünümün kendisine bağlı olduğu için ödünç aralık değildir. | [range.filter.iterator] `filter_view* parent_`; [ranges.syn]'de `filter_view` için `enable_borrowed_range` yok; static_assert ile sınandı | doğru |
| 428f0e3c | atıf | Cilt II, Kısım 11.2 | 11.2'nin ömür uyarısı | uygun |
| a5fb1ad7 | başlık | 8.10 Dangling koruması |  | uygun |

## 8.11 Kaptan görünüme, görünümden kaba

`cilt-2-ileri/kisim-08-ranges-ve-views/08-11-kaptan-gorunume-gorunumden-kaba.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fae41704 | cümle | Zincirin sonunda gerçek bir kap istiyorsanız C++20'de bunun için genel amaçlı, hazır bir dönüştürme aracı yoktur; görünümün iteratör ve *sentinel* türleri farklı olsa da çalışan bir yol, elemanları kopyalamaktır: | ranges::to C++23'le geldi ([range.utility.conv.to]), C++20'de yok; ranges::copy ayrı sentinel türü kabul eder ([alg.copy]). Türleri farklı görünümle C++20 ve C++23'te çalıştırıldı; kutuyla tutarlı. | doğru |
| 78857c7f | kod | 2 satır, ilki: `std::vector<int> sonuc;` | Derlendi | uygun |
| f961d634 | cümle | C++23 bunu tek çağrıya indirdi: | N4950 [range.utility.conv.to], [range.utility.conv.adaptors] | doğru |
| 97d49563 | kod | 1 satır, ilki: `auto sonuc = g \| std::ranges::to<std::vector>();` | [range.utility.conv.adaptors]/2; sonuç türü vector<int> (static_assert) | uygun |
| 91a89f4e | not | Standart Notu — C++23 | N4861 / N4950 [ranges.syn] karşılaştırması | doğru |
| a361120e | cümle | **C++23 öncesi:** `std::ranges::to` yoktur; C++20'de kap, yukarıdaki `std::ranges::copy` çözümündeki gibi elle doldurulabilir. | N4861 [ranges.syn]'de `to` yok; `ranges::copy` var | doğru |
| a3bd4977 | cümle | **C++23 ile:** Zincirin sonuç kabı tek çağrıyla oluşturulur. | [range.utility.conv.to]/2 | doğru |
| 16eee490 | not | Standart Notu — C++20 | N4659'da ranges yok, N4861'de var; gerekçe N4128 §2 | doğru |
| 8fa8e09e | cümle | **C++20 öncesi:** Algoritmalar iteratör çiftiyle çağrılırdı; kabın tamamı üzerinde çalışmak için her seferinde `begin()` ve `end()` yazılırdı. | N4659 [algorithm.syn], [alg.sort]: ranges biçimi yok, parametreler iteratör çifti | doğru |
| 0ad1df6e | cümle | Kaynağı değiştirmeden uygulanan ve birbirinin ürettiği elemanları kullanan işlemler çoğu zaman ara kap gerektirirdi. | [algorithm.syn]: std algoritmaları sonucu iteratörle bir hedefe yazar; 'çoğu zaman' kaydı var. 8.1'deki 'Birleştirilememe' paragrafı ve 8.7 ile aynı şeyi söylüyor. | doğru |
| a0c75595 | cümle | Farklı kaplardan iteratör geçirmek derleme zamanında yakalanamazdı. | Aynı türden kaplarda iki iteratör aynı şablon türüne çıkar, hata verilmez; [iterator.requirements.general]/12 | doğru |
| ce546152 | cümle | **C++20 ile:** `std::ranges` altındaki algoritmaların çoğu aralığın kendisini de alır. | [algorithm.syn]: `copy_n`, `fill_n`, `generate_n`, `for_each_n` gibi birkaçı dışında aralık alan biçim var | doğru |
| d278db00 | cümle | Görünümler tembel çalışır ve zincirlenebilir; ara kap oluşmaz. | [range.adaptors.general]/1 | doğru |
| 17d3000f | cümle | Aralığın kendisi geçirildiğinde farklı kaplardan iteratör geçirme hatası yapılamaz. | [range.access.begin], [range.access.end]: ikisi aynı nesneden alınır | doğru |
| 9f979d31 | cümle | **Neden değişti:** İteratör çifti soyutlaması, iki iteratörün aynı kaba ait olduğunu tür sisteminde ifade edemiyordu. | N4128 §2: aralık almak 'eşleşmeyen iteratörler' olasılığını ortadan kaldırır | doğru |
| fed76614 | cümle | Aralık, o bilgiyi tek nesnede taşır. | N4128 §2, [range.range]/1 | doğru |
| 537089a3 | başlık | 8.11 Kaptan görünüme, görünümden kaba |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 9c1984ca: her ranges algoritması izdüşüm almaz

```cpp
#include <algorithm>
#include <functional>
#include <vector>

struct Kisi { int yas; };

void f(std::vector<Kisi> v)
{
    std::ranges::sort(v, {}, &Kisi::yas);
    std::ranges::fold_left(v, 0, std::plus{}, &Kisi::yas);      // sentaks hatası
}
```

### Test 2 — 65e9ec4f: `std::string_view` ve `std::span` da `view` kavramını sağlar

```cpp
#include <ranges>
#include <span>
#include <string_view>

static_assert(std::ranges::view<std::string_view>);
static_assert(std::ranges::view<std::span<int>>);
```

### Test 3 — e22a2f96: `std::views::elements<N>` 0'dan sayar

```cpp
#include <iostream>
#include <ranges>
#include <tuple>
#include <vector>

int main()
{
    std::vector<std::tuple<int, char>> v{{1, 'a'}};
    for (char c : v | std::views::elements<1>) std::cout << c;      // a
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| bc626f53 | Kap uyumlandırıcılarından `std::stack`, `std::queue` ve `std::priority_queue`, `begin()` ve `end()` sunmadığı için aralık değildir. |  doğru |
| 1d8f3ddd | **`std::views::all`**, bir aralığı görünüme çevirir. |  doğru |
| dfbaa22a | Uyumlandırıcı: `std::views::filter`; Ne yapar: Yüklemi sağlayan elemanları geçirir |  doğru |
| 8fa8e09e | **C++20 öncesi:** Algoritmalar iteratör çiftiyle çağrılırdı; kabın tamamı üzerinde çalışmak için her seferinde `begin()` ve `end()` yazılırdı. |  doğru |
| 23740fa1 | `std::ranges::sized_range` ise bu zincirin dışında, ayrı bir özelliktir: eleman sayısı `std::ranges::size` ile **amortize sabit zamanda** *(amortized constant time)* alınabilen aralık demektir. |  doğru |
| a361120e | **C++23 öncesi:** `std::ranges::to` yoktur; C++20'de kap, yukarıdaki `std::ranges::copy` çözümündeki gibi elle doldurulabilir. |  doğru |
| 2e93e34d | Değişiklik önbellekteki iteratörü geçersiz kılmışsa (ör. `std::vector` yeniden bellek ayırdıysa) görünümü yeniden dolaşmak tanımsız davranıştır; kap değiştirildikten sonra görünüm yeniden kurulmalıdır. |  doğru |
| 6c0f25df | `std::views::filter` gibi ilerlerken sonraki eşleşmeyi arayan bir görünümün üzerinde fazladan bir ilerleme gerekebilir; bunun maliyeti tek elemanla sınırlı değildir (Kısım 8.7). |  doğru |
| 276c3b8c | Zincirin sonunda gerçek bir kap istiyorsanız C++20'de elle kopyalamanız gerekir: |  eksik |
| 9880d6ae | Uyumlandırıcı: `std::views::split`; Ne yapar: Ayırıcıya göre böler |  doğru |
| f3c6345b | Hiçbir bellek ayrılmaz, hiçbir eleman kopyalanmaz. |  doğru |
| 4194d24c | Uyumlandırıcı / fabrika: `std::views::join_with`; Ne yapar: İç içe aralıkları araya ayırıcı koyarak düzleştirir |  doğru |

İkinci göz 276c3b8c'de hafif bir eksik bulduğu için kalan 101 "doğru" iddia yeniden denetlendi:
100'ü doğru, biri (1daf48b9) hafif eksik çıktı. İkisi de ana tabloya işlendi.

Yeniden denetimden bir gözlem, 0dbbce75 ve 02a20d4f: fazladan ilerleme yalnızca `filter` gibi
görünümler için anılıyor. `std::views::istream<int>(is) | std::views::take(3)` üçüncü elemandan
sonra akımdan bir eleman daha okuyor ve o eleman kayboluyor ([counted.iter.nav]/2; iki
derleyicide de "1 2 3 4 5" akımında sonraki okuma 5 verdi). Cümleler doğru; uyarı istenirse
düzeltme geçişinde eklenir.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-2-kisim-08.md`'deki 39 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
