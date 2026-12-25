# Tam denetim — Cilt II Kısım 19

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-18-19)

`gecisler/cilt-2-ileri/kisim-18-19.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 79b03e63 | cümle | Hesabı derleme zamanına taşımak her zaman mümkün değildir; çalışma zamanında verinin bellekte nasıl durduğu da önemlidir. | Geçiş cümlesi; denetlenecek normatif iddia yok | uygun |
| e199136b | cümle | Bu son bölüm, Cilt I, Kısım 23.13 ve 23.14'te anlatılan sıralı birleşik kapların, elemanları yan yana tutan C++23 karşılıklarını ele alıyor. | [flat.map.overview]/1, /7; [flat.set.overview]/1, /7 (sıralı birleşik kap arayüzü, varsayılan kap vector); N4861 [container.adaptors.general]/1'de yok, N4950'de var; Kısım 19 cildin son kısmı | doğru |
| 9d28881c | atıf | Cilt I, Kısım 23.13 | Cilt I 23.13 std::set ve std::multiset'i anlatıyor | uygun |
| d9b5b541 | atıf | Cilt I, Kısım 23.14 | Cilt I 23.14 std::map ve std::multimap'i anlatıyor; sonunda Cilt II Kısım 19'a gönderiyor | uygun |

## Kısım 19 — Flat Container'lar

`cilt-2-ileri/kisim-19-flat-containerlar/19-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 52b9b189 | atıf | Cilt II, Kısım 19 | Cilt I 23.14'ün 'elemanlarını yan yana tutan sıralı birleşik kaplar' diye gösterdiği kısım bu konuyu anlatıyor | uygun |
| c46d4de7 | başlık | Kısım 19 — Flat Container'lar | terim_sozlugu.md: flat container çevrilmedi, tanıtımı II 19.1 | uygun |

## 19.1 `std::flat_map` ve `std::flat_set`

`cilt-2-ileri/kisim-19-flat-containerlar/19-01-flat-map-ve-flat-set.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3e7a466e | cümle | `std::map` bir eleman eklenip silinirken öteki elemanların yerini değiştirmez; gösterici, referans ve iteratörler geçerli kalır (Cilt I, Kısım 23.6). | [associative.reqmts.general]/175 (insert/emplace iteratör ve referansları etkilemez, erase yalnızca silinenleri geçersiz kılar); N4861'de aynı kural; Cilt I 23.6 tablosu uyumlu | doğru |
| ac765f3f | cümle | Bu güvence, her elemanın genellikle ayrı bir düğümde tutulması demektir. | [associative.reqmts.general]/175 ile [container.node]; 'genellikle' denerek standardın düğümü zorunlu tutmadığı belli ediliyor | doğru |
| 96f18002 | cümle | C++23'te gelen ***flat container***'lar bu güvenceden vazgeçer ve **elemanları ayrı düğümler yerine, anahtara göre sıralı olarak `std::vector` gibi kaplarda tutar.** | [flat.map.overview]/2.2 ve [flat.set.overview]/2.2 (geçersizleşme koşulları karşılanmaz), /5.2 (sıralı), /7 (vector, deque); [container.adaptors.general]/5; N4861'de yok | doğru |
| 35a0a0bc | kod | 8 satır, ilki: `#include <flat_map>` | Derlenip çalıştırıldı (g++ ve clang++, C++23): 40; civi, pul, somun, vida sırası; at yoksa std::out_of_range ([flat.map.access]/6) | uygun |
| dededca1 | cümle | Arayüz `std::map`'inkine çok benzer; `[]`, `at`, `find`, `insert`, `try_emplace` aynı işi yapar. | [flat.map.overview]/2-3 (a_uniq işlemleri), [flat.map.access]/1-7, [flat.map.modifiers]/2, /15-17 | doğru |
| c37a39e7 | cümle | Dört *flat container* vardır: `<flat_map>` başlığında `std::flat_map` ve `std::flat_multimap`, `<flat_set>` başlığında `std::flat_set` ve `std::flat_multiset`. | [container.adaptors.general]/1; [flat.map.syn], [flat.set.syn] | doğru |
| f8405686 | cümle | Bunlar **kap uyumlandırıcısıdır** (Cilt I, Kısım 23.16): elemanlarını başka kaplarda tutarlar, ama `std::stack`'ten farklı olarak birleşik kap arayüzü sunarlar. | [container.adaptors.general]/1; [flat.map.overview]/1, [flat.set.overview]/1 ('container adaptor that provides an associative container interface') | doğru |
| 4180bdbe | cümle | `std::flat_map` anahtarları bir kapta, değerleri başka bir kapta tutar; böylece arama yalnızca anahtar kabında dolaşır, değerler araya girip önbellekte yer tutmaz. | [flat.map.defn] (containers: keys, values), [flat.map.overview]/5.3; aramanın anahtar kabında yapılması [flat.map.modifiers]/2, /16. Önbellek kısmı bu yerleşimin sonucu, standarda atfedilmiyor (P0429R3 4.1 ile uyumlu) | doğru |
| af5f87dc | cümle | Kapların ikisi de varsayılan olarak `std::vector`'dür; şablon argümanıyla başka bir kap, ör. `std::deque`, seçilebilir. | [flat.map.syn] varsayılan KeyContainer = vector<Key>, MappedContainer = vector<T>; [flat.map.overview]/7 (vector ve deque kullanılabilir) | doğru |
| c70f6299 | cümle | Değer türü `bool` ise varsayılan kap kullanılamaz, `std::deque<bool>` gibi bir kap seçilir. | [flat.map.overview]/7 ve Not 3 (vector<bool> sıralı kap değildir); test: flat_map<int,bool> iki derleyicide de derlenmiyor, std::deque<bool> ile derleniyor | doğru |
| 0bce74b8 | cümle | `keys()` ve `values()` bu kaplara `const` referans döndürür: | [flat.map.defn]: keys() ve values() const key_container_type& / const mapped_container_type& döndürür | doğru |
| b6c957bf | kod | 2 satır, ilki: `const std::vector<std::string>& adlar = stok.keys();` | Derlendi; adres karşılaştırmasıyla referansın kabın kendisine bağlandığı görüldü; [flat.map.defn] | uygun |
| d486bfc5 | cümle | Anahtar ile değer bellekte bir `std::pair` nesnesi olarak durmadığı için iteratörün `*` operatörü bir `std::pair` nesnesine referans değil, iki referans taşıyan geçici bir `std::pair` döndürür; bu çift bir vekil nesne gibi davranır (Kısım 1.2.7). | [flat.map.defn]: reference = pair<const key_type&, mapped_type&>, value_type = pair<Key, T>; [flat.map.overview]/1; static_assert ile sınandı. Açık LWG 3966 yalnızca bu niyetin daha açık yazılmasını istiyor | doğru |
| ca652018 | cümle | Döngüde bunun bir sonucu vardır: | Koda geçiş cümlesi | uygun |
| e6b58558 | kod | 3 satır, ilki: `for (auto [ad, adet] : stok)` | Test: ilk döngü kaptaki değeri değiştiriyor (10 -> 15); ikinci döngü iki derleyicide de sentaks hatası | uygun |
| c313df6e | cümle | İlk döngüde döndürülen çift ayrı bir nesne olarak tutulur, ama elemanları kaptaki verilere bağlı referanslardır; `adet` kaptaki değeri gösterir. | [flat.map.defn] reference = pair<const key_type&, mapped_type&>; [dcl.struct.bind]/1, /4 çiftten başlatılan ayrı değişken; test 10 -> 15 | doğru |
| d9280456 | cümle | İkincisinde geçici çifte `const` olmayan bir L-Value referans bağlanamaz. | [dcl.init.ref]/5.2: const olmayan L-Value referans R-Value'ya bağlanmaz; test iki derleyicide hata | doğru |
| 584b0c00 | cümle | Çiftin elemanları referans olduğu için `const auto&` da değerleri korumaz; salt okunur dolaşım için kaba `const` erişim gerekir (ör. `std::as_const(stok)`). | [flat.map.defn] const_reference = pair<const key_type&, const mapped_type&>, begin() const const_iterator döndürür; test: const auto& ile değer değişiyor, std::as_const ile atama sentaks hatası | doğru |
| d359defb | cümle | `std::flat_set` elemanlarını tek bir kapta tutar; `keys()` ve `values()` üye fonksiyonları yoktur, iteratörü de geçici bir çift döndürmez. | [flat.set.defn]: tek container_type, keys()/values() yok, reference = value_type&, const_reference = const value_type&; test: *begin() türü const int& | doğru |
| 136c9fd0 | not | Standart Notu — C++23 | P0429R9 (flat_map) ve P1222R4 (flat_set), C++23; N4950 [version.syn] __cpp_lib_flat_map ve __cpp_lib_flat_set 202207L; N4861'de başlıklar yok. Notta 'Neden değişti' satırı yok | doğru |
| 2653e84b | cümle | **C++23 öncesi:** Standart kütüphanede böyle bir kap yoktur; aynı iş sıralı tutulan bir `std::vector` ve `std::lower_bound` ile elle yapılır. | N4861 [container.adaptors.general]/1 yalnızca queue ve stack başlıklarını sayar; N4861 [headers]'ta flat_map/flat_set yok | doğru |
| 18ad7186 | cümle | **C++23 ile:** `<flat_map>` ve `<flat_set>` başlık dosyaları eklendi. | N4950 [headers], [flat.map.syn], [flat.set.syn]; N4861 [headers]'ta yok; P0429R9, P1222R4 | doğru |
| 25c98a1a | atıf | Cilt I, Kısım 23.6 | Cilt I 23.6 geçersizleşme tablosunda std::map satırı var | uygun |
| d805304a | atıf | Cilt I, Kısım 23.16 | Cilt I 23.16 kap uyumlandırıcılarını ve std::stack'i anlatıyor | uygun |
| da8dfe67 | atıf | Cilt II, Kısım 1.2.7 | 1.2.7 vekil nesneyi ve auto&'nun geçici vekile bağlanamadığını anlatıyor | uygun |
| 3be1c674 | başlık | 19.1 `std::flat_map` ve `std::flat_set` | Başlıktaki adlar standarttaki adlar; flat container terimi bu bölümde tanıtılıyor ve sözlükte var | uygun |

## 19.2 Kurmak ve seçmek

`cilt-2-ileri/kisim-19-flat-containerlar/19-02-kurmak-ve-secmek.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c6b2500b | cümle | *Flat container*'da bir anahtarı aramak `std::map`'teki gibi logaritmik zaman alır. | [flat.map.overview]/2 ve [flat.set.overview]/2 (birleşik kap koşulları; aramada istisna yok), [associative.reqmts.general]/143 find logaritmik | doğru |
| 78f560b3 | cümle | Tek bir eleman eklemek ya da silmek ise **lineer** zaman alır: eklenen ya da silinen elemanın arkasındakiler kaydırılır. | [flat.map.overview]/2.3, [flat.set.overview]/2.3 (tek eleman ekleme ve silme lineer, ipuçlu biçimler dahil); kaydırma [vector.modifiers]/1, /5 ve [flat.map.modifiers]/2 | doğru |
| 2bd77aeb | cümle | Bu yüzden *flat container*'ı eleman eleman doldurmak yerine verileri toplu verin: | Öneri; dayandığı karmaşıklıklar [flat.map.overview]/2.3 ve [flat.map.modifiers]/7 | uygun |
| 7e007e7a | kod | 7 satır, ilki: `std::vector<int> nolar{42, 7, 19};` | Derlenip çalıştırıldı: 7 can, 19 ali, 42 ece; toplu eklemeden sonra 3 efe, 7 can, 19 ali, 30 naz, 42 ece | uygun |
| 70c2e631 | cümle | İki kap alan kurucu işlev kapları devralır, sıralamayı bir kez yapar ve yinelenen anahtarları siler; aynı anahtarla verilen değerlerden hangisinin kalacağı belirtilmemiştir. | Hafif: iki kap alan kurucu işlev std::flat_multimap'te de var, ama orada yinelenen anahtarlar silinmez ([flat.multimap.cons]/1, [flat.multimap.overview]/4 Örnek 1; test: 1,1,1 anahtarlarıyla eleman sayısı 3). Cümle 'flat container' geneline yazılmış görünüyor. std::flat_map için devralma, tek sıralama, silme ve hangisinin kalacağının belirsizliği doğru ([flat.map.cons]/1-2; sıralama kararlı denmemiş, testte kalan değer ilk verilen değil) | eksik |
| 8da200c4 | cümle | Kapların eleman sayısı aynı olmalıdır; değilse davranış tanımsızdır. | [flat.map.overview]/9, [flat.multimap.overview]/9 | doğru |
| 71b29c33 | cümle | N elemanlı bir *flat container*'a M elemanı toplu eklemek N + M log M ile orantılı zaman alır; tek tek eklemek ise her eleman için ayrı bir lineer kaydırma demektir. | [flat.map.modifiers]/7, /13; [flat.set.modifiers]/6, /11 (N + M log M); tek tek eklemede [flat.map.overview]/2.3 | doğru |
| f60a5d5f | cümle | Veri zaten sıralı ve yinelenmesizse `std::sorted_unique` etiketi sıralamayı atlatır: | [flat.map.cons]/6-7, [flat.map.modifiers]/9-10, [flat.set.defn] ve [flat.set.modifiers]/9; [flat.map.overview]/10 | doğru |
| 74d2c3b5 | kod | 1 satır, ilki: `std::flat_set<int> asal{std::sorted_unique, {2, 3, 5, 7, 11}};` | Derlenip çalıştırıldı; initializer_list alan sorted_unique_t kurucu işlevi seçiliyor, belirsizlik yok ([flat.set.defn]) | uygun |
| bf7e2678 | cümle | Etiket bir istek değil, bir sözdür. | Sonraki cümledeki kuralın benzetmesi; yanıltmıyor | uygun |
| 6bac9cca | cümle | *Flat container* bunu denetlemek zorunda değildir; veri sıralı değilse ya da yinelenen eleman içeriyorsa davranış tanımsızdır. | [flat.map.overview]/10, [flat.set.overview]/9 (sıralı değilse ya da eşdeğer eleman içeriyorsa tanımsız) | doğru |
| e6156e67 | cümle | Birçok değişiklik yapılacaksa kaplar dışarı alınıp elle düzenlenebilir: | [flat.map.modifiers]/34-37 extract ve replace; kullanım amacı P0429R3 4.2.4 | doğru |
| 413b5743 | kod | 3 satır, ilki: `auto k = std::move(ogrenci).extract();          // k.keys ve k.values; ogrenci boş` | Derlenip çalıştırıldı: extract sonrası kap boş ([flat.map.modifiers]/34), 1003 ... 1042 sıralı biçimde geri konuyor; keys ve values adları [flat.map.defn] | uygun |
| dff317df | cümle | Buradaki `extract`, `std::map`'in tek bir düğümü çıkaran `extract`'inden farklıdır; *flat container*'larda düğüm olmadığı için düğüm taşıyan işlemler de yoktur. | [flat.map.overview]/2.1, [flat.set.overview]/2.1 (düğüm tutamacı koşulları karşılanmaz); std::map'in extract'i [associative.reqmts.general]/100-103 | doğru |
| 2a4193ec | cümle | `replace`'e verilen anahtarlar sıralı ve yinelenmesiz, iki kabın eleman sayısı da aynı olmalıdır; bunu sağlamak programcının işidir, sağlanmazsa davranış tanımsızdır. | [flat.map.modifiers]/36 (Preconditions: eşit boyut, sıralı, eşit eleman yok); koşulun çiğnenmesi [structure.specifications]/3.3 uyarınca tanımsız. Örnekteki std::flat_map için denetlendi | doğru |
| 6827e0f7 | cümle | `std::flat_set`'te `extract` elemanların tutulduğu tek kabı döndürür, `replace` de tek kap alır. | [flat.set.modifiers]/14-17 | doğru |
| b35e7b22 | tablo | Elemanların sırası; `std::map`: anahtara göre; `std::flat_map`: anahtara göre; `std::unordered_map`: belirtilmemiş | [associative.reqmts.general] (std::map anahtara göre artan sırada dolaşılır), [flat.map.overview]/5.2, [unord.req.general] (sıra belirtilmiyor) | doğru |
| dd715339 | tablo | Arama; `std::map`: logaritmik; `std::flat_map`: logaritmik; `std::unordered_map`: ortalama sabit | [associative.reqmts.general]/143; flat_map [flat.map.overview]/2; [unord.req.general]/176 (ortalama O(1), en kötü O(size)) | doğru |
| 87a65382 | tablo | Tek eleman ekleme; `std::map`: logaritmik; `std::flat_map`: lineer; `std::unordered_map`: ortalama sabit | [associative.reqmts.general]/65; [flat.map.overview]/2.3; [unord.req.general]/82 (ortalama O(1)) | doğru |
| e24750d0 | tablo | Ekleme sonrası iteratörler; `std::map`: geçerli; `std::flat_map`: geçersiz olabilir; `std::unordered_map`: geçersiz olabilir | [associative.reqmts.general]/175; [container.adaptors.general]/5 ve Örnek 1; [unord.req.general]/239-240 | doğru |
| c8141143 | tablo | Ekleme sonrası referanslar; `std::map`: geçerli; `std::flat_map`: geçersiz olabilir; `std::unordered_map`: geçerli | [associative.reqmts.general]/175; [container.adaptors.general]/5 ile [vector.modifiers]/2; [unord.req.general]/239 (referanslar etkilenmez) | doğru |
| 67d74040 | cümle | *Flat container*, bir kez kurulup sonra çoğunlukla aranan ve dolaşılan veriler için uygundur: elemanlar yan yana durduğu için düğüm başına ek bellek gerekmez, arama ve dolaşma da önbelleği daha iyi kullanır. | Standardın değil tasarımın gerekçesi: P0429R3 4.1 (eleman başına daha az bellek, daha iyi önbellek kullanımı, daha hızlı arama ve dolaşma), ölçümleri P0429R1 3.2-3.4; metin de bunu standarda atfetmiyor | doğru |
| 770d2607 | cümle | Bu, karmaşıklık sınıfını değiştirmez; kazanç ölçülerek görülür. | [flat.map.overview]/2 ve /2.3: arama logaritmik, tek eleman ekleme ve silme lineer; bellek yerleşimi bunu değiştirmez | doğru |
| fb29380c | cümle | *Flat container* sürekli büyüyüp küçülüyorsa ya da elemanlarına gösterici saklanıyorsa onun yerine, anahtar sırası gerekiyorsa `std::map`, gerekmiyorsa `std::unordered_map` kullanın. | Öneri; dayanakları [flat.map.overview]/2.2-2.3, [container.adaptors.general]/5, [associative.reqmts.general]/175, [unord.req.general]/239 | doğru |
| 1fd7a96d | cümle | Bir üye fonksiyon, örneğin bir ekleme ya da silme, hata gönderirse elemanların sıralı olduğu, `std::flat_map`'te iki kabın birbirine uyduğu da yine güvence altındadır, ama *flat container* bunun için boşaltılabilir. | [flat.map.overview]/5-6 ve Not 2, [flat.set.overview]/5-6 ve Not 2 (değişmezler yeniden sağlanır, kap boşaltılmış olabilir); multi sürümlerde aynı | doğru |
| 0f72e038 | cümle | `std::map`'te tek eleman eklerken geçerli olan güçlü garanti (Kısım 13.1) burada yoktur. | Hafif: std::map kısmı doğru ([associative.reqmts.except]/2). 'Burada yoktur' hükmünü ise N4950 yazmıyor: [flat.map.overview]/2 bu garantiyi istisnaları arasında saymaz, yalnızca /6 Not 2 kabın boşaltılabileceğini söyler. LWG 4046 (açık, New, öncelik 2) garantinin flat container'lara örtük olarak hâlâ uygulandığını, ama sağlanamadığını söyleyerek gevşetilmesini istiyor. Tasarım niyeti kitabın dediği gibi (P0429R3 4.2.5) ve iki gerçeklemede de testte garanti yok; öğüt doğru, kesin hüküm standartta yok | gerçekleme |
| 96874bbd | atıf | Cilt II, Kısım 13.1 | 13.1 güçlü garantiyi tanımlıyor | uygun |
| ca3f4fbb | başlık | 19.2 Kurmak ve seçmek; tablo:  / `std::map` / `std::flat_map` / `std::unordered_map` | Başlık ve tablo başlığı içerikle uyumlu | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 70c2e631: iki kap alan kurucu işlev `std::flat_multimap`'te yinelenenleri silmez

```cpp
#include <flat_map>
#include <iostream>
#include <vector>

int main()
{
    std::vector<int> a{1, 1, 1}, d{10, 20, 30};
    std::flat_map<int, int> tek(a, d);
    std::flat_multimap<int, int> coklu(a, d);
    std::cout << tek.size() << ' ' << coklu.size();      // 1 3
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| f60a5d5f | Veri zaten sıralı ve yinelenmesizse `std::sorted_unique` etiketi sıralamayı atlatır: |  doğru |
| e24750d0 | Ekleme sonrası iteratörler; `std::map`: geçerli; `std::flat_map`: geçersiz olabilir; `std::unordered_map`: geçersiz olabilir |  doğru |
| e6156e67 | Birçok değişiklik yapılacaksa kaplar dışarı alınıp elle düzenlenebilir: |  doğru |
| 0bce74b8 | `keys()` ve `values()` bu kaplara `const` referans döndürür: |  doğru |
| c70f6299 | Değer türü `bool` ise varsayılan kap kullanılamaz, `std::deque<bool>` gibi bir kap seçilir. |  doğru |
| d486bfc5 | Anahtar ile değer bellekte bir `std::pair` nesnesi olarak durmadığı için iteratörün `*` operatörü bir `std::pair` nesnesine referans değil, iki referans taşıyan geçici bir `std::pair` döndürür; bu çift bir vekil nesne gibi davranır (Kısım 1.2.7). |  doğru |
| 2a4193ec | `replace`'e verilen anahtarlar sıralı ve yinelenmesiz, iki kabın eleman sayısı da aynı olmalıdır; bunu sağlamak programcının işidir, sağlanmazsa davranış tanımsızdır. |  doğru |
| dff317df | Buradaki `extract`, `std::map`'in tek bir düğümü çıkaran `extract`'inden farklıdır; *flat container*'larda düğüm olmadığı için düğüm taşıyan işlemler de yoktur. |  doğru |
| e199136b | Bu son bölüm, Cilt I, Kısım 23.13 ve 23.14'te anlatılan sıralı birleşik kapların, elemanları yan yana tutan C++23 karşılıklarını ele alıyor. |  doğru |
| 78f560b3 | Tek bir eleman eklemek ya da silmek ise **lineer** zaman alır: eklenen ya da silinen elemanın arkasındakiler kaydırılır. |  doğru |

## Akıcılık notları
