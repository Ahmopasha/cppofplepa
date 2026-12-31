---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.15 Sırasız birleşik kaplar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.15 Sırasız birleşik kaplar

**`std::unordered_set`, `std::unordered_multiset`, `std::unordered_map` ve
`std::unordered_multimap`, elemanlarını anahtarın karma değerine göre gruplayan ve sıralı
tutmayan birleşik kaplardır.** İlk ikisi `<unordered_set>`, son ikisi `<unordered_map>`
başlık dosyasındadır. Başka dillerdeki hash-set ve hash-map yapılarının C++'taki karşılığı
olan ve karma tablosuna dayanan (Kısım 23.4) bu kaplar, sırasıyla `std::set`,
`std::multiset`, `std::map` ve `std::multimap`'e denk gelir (Kısım 23.13, 23.14):
`std::unordered_set` ve `std::unordered_map`'te bir anahtardan en fazla bir tane bulunur,
adında `multi` geçenlerde anahtarlar tekrarlanabilir; `std::unordered_map` ve
`std::unordered_multimap`'in elemanları `std::pair<const K, T>`'dir. Elemanların dolaşılma
sırası belirtilmemiştir ve eleman eklendikçe değişebilir.

```cpp
std::unordered_map<std::string, int> yas{{"ali", 30}, {"ece", 25}};
yas["can"] = 41;

if (auto it = yas.find("ece"); it != yas.end())
    std::cout << it->second << '\n';      // 25

for (const auto& [ad, y] : yas)
    std::cout << ad << ' ' << y << '\n';  // sıra belirtilmemiştir
```

`std::unordered_set<K>`, `std::unordered_set<K, std::hash<K>, std::equal_to<K>>` demektir;
`std::unordered_map<K, T>`'de bu iki şablon argümanı `T`'den sonra gelir. Bu iki
argümandan ilki **karma fonksiyonunun** türüdür: karma fonksiyonu bir anahtardan
`std::size_t` türünden bir değer üretir. İkincisi **eşitlik karşılaştırıcısının** *(key
equality predicate)* türüdür; varsayılan `std::equal_to<K>` anahtarları `==` ile
karşılaştırır. Bu kaplarda sıralama ölçütü yoktur: iki anahtar, eşitlik karşılaştırıcısı
`true` döndürüyorsa eşdeğerdir (Kısım 23.13'teki eşdeğerlik ise ölçüte dayanır). **Eşdeğer
anahtarlar için karma fonksiyonu aynı değeri döndürmelidir.** Eşitlik karşılaştırıcısı
(varsayılanla kullanılan `==` de) bir eşdeğerlik ilişkisi kurmalıdır: her anahtar
kendisine eşdeğerdir, `x` `y`'ye eşdeğerse `y` de `x`'e eşdeğerdir, `x` `y`'ye ve `y`
`z`'ye eşdeğerse `x` de `z`'ye eşdeğerdir. Ayrıca kaptaki bir anahtar için karma
fonksiyonu, kaptaki iki anahtar için de eşitlik karşılaştırıcısı her çağrıda aynı sonucu
vermelidir.

`std::hash`'in tamsayı, gerçek sayı, numaralandırma ve gösterici türleri ile `std::string`
gibi bazı standart kütüphane türleri için özelleştirmeleri standart kütüphanede hazırdır,
ama her kütüphane türü için değil; örneğin `std::pair` için yoktur.
`std::hash<std::string>{}("ali")` geçici bir karma nesnesi oluşturup çağırır ve bir
`std::size_t` döndürür; hangi değeri döndürdüğü standartta belirtilmemiştir. Kendi sınıf
türleriniz için hazır bir özelleştirme yoktur; böyle bir türü anahtar yapmanın yolları
(`std::hash`'i özelleştirmek ya da kaba kendi karma türünüzü vermek) Cilt II Kısım 14.7'de
anlatılıyor. Varsayılan eşitlik karşılaştırıcısıyla kullanılacak bir sınıf türü için `==`
de tanımlı olmalıdır (Kısım 14.5). Bir tür için `<` anlamlı bir sıralama vermiyor ama `==`
anlamlıysa sırasız birleşik kaplar uygun seçimdir.

**Elemanlar kovalara *(bucket)* dağıtılır; aynı karma değerini veren anahtarlar aynı
kovaya düşer.** Eşdeğer olmayan anahtarlar da aynı kovaya düşebilir; buna **çakışma**
*(collision)* denir. Çakışma tamamen önlenemez. `bucket_count()` kova sayısını,
`bucket(k)` `k` anahtarının bulunacağı kovanın indisini, `bucket_size(n)` `n`. kovadaki
eleman sayısını verir. `begin(n)` ve `end(n)` yalnızca `n`. kovanın elemanlarını dolaşan
iteratörler döndürür. `bucket_size(n)`, `begin(n)` ve `end(n)` için `n`,
`bucket_count()`'tan küçük olmalıdır; kova sayısı sıfırken bu üç fonksiyon da `bucket(k)`
de çağrılmamalıdır; bu koşullara uyulmazsa davranış tanımsızdır. `load_factor()` **yük
faktörünü** *(load factor)*, yani kova başına ortalama eleman sayısını verir (`float`
türünden; kova sayısı sıfır değilken `static_cast<float>(size()) / bucket_count()` ile
hesaplanabilir). Kap, bu oranın `max_load_factor()`'ın değerini aşmaması için kova
sayısını kendiliğinden artırır; bu değer, kopyalanarak ya da taşınarak kurulmayan bir
kapta başta `1.0`'dır ve `max_load_factor(z)`'ye pozitif bir `z` verilerek
değiştirilebilir (`z` kap için bir ipucudur). Kova sayısı, dolayısıyla yük faktörü,
aramanın hızını etkileyen başlıca etkenlerden biridir.

```cpp
std::unordered_set<std::string> s(100);  // en az 100 kova
s.insert({"ali", "ece", "can"});

auto oran = s.load_factor();             // kova başına ortalama eleman sayısı
auto n = s.bucket("ece");                // ece'nin bulunduğu kova
for (auto it = s.begin(n); it != s.end(n); ++it)
    std::cout << *it << ' ';             // bu kovadaki elemanlar
```

Kurucu işlevlere bir kova sayısı da verilebilir; kap en az o kadar kovayla kurulur. Kova
sayısı verilmezse başlangıçtaki kova sayısı gerçeklemeye bağlıdır. `rehash(n)` kova
sayısını en az `n` ve en az `size() / max_load_factor()` yapar; `reserve(n)` kova
sayısını, `n` eleman yük faktörünü `max_load_factor()`'ın üstüne çıkarmadan sığacak
biçimde ayarlar. Çok sayıda eleman ekleneceği önceden biliniyorsa `reserve`, eklemeler
sırasında **kovaların yeniden düzenlenmesinin** *(rehashing)* tekrar tekrar yapılmasını
önler.

**Kovaların yeniden düzenlenmesi bütün iteratörleri geçersiz kılar, elemanların sırasını
ve bulundukları kovaları değiştirir, ama elemanlara referans ve göstericileri geçersiz
kılmaz.** Kova sayısı ekleme sırasında kendiliğinden artabildiği için eleman ekleyen üye
fonksiyonlar (`insert`, `emplace`, `[]`, `try_emplace`) bütün iteratörleri geçersiz
kılabilir; referanslar ve göstericiler geçerli kalır. Ekleme sonrasındaki eleman sayısı
`max_load_factor()` ile ekleme öncesindeki `bucket_count()`'un çarpımını geçmiyorsa
iteratörler de geçerli kalır. `erase` yalnızca silinen elemanların iteratörlerini,
referanslarını ve göstericilerini geçersiz kılar. `rehash` ve `reserve` çağrısı kovaları
yeniden düzenleyerek o ana kadar alınmış iteratörleri geçersiz kılabilir; `reserve(n)`'den
sonra alınan iteratörler ise araya bir `rehash`, `reserve`, `max_load_factor(z)` ya da bu
kaba yapılan bir `merge` çağrısı, kaba yapılan bir atama, `swap` ya da kabın başka
bir kaba taşınması girmedikçe ve eleman sayısı `n`'yi aşmadıkça eklemelerde geçerli kalır:

```cpp
std::unordered_set<int> u;
u.reserve(1000);                 // 1000 elemana kadar yeniden düzenleme yok

auto it = u.insert(1).first;
for (int i = 2; i <= 1000; ++i)
    u.insert(i);                 // it geçerli kalır
```

`insert`, `emplace`, `find`, `count`, `contains`, `erase`, `extract`, `merge` ve
`equal_range` Kısım 23.13'teki gibi, `std::unordered_map`'in `[]`, `at` ve `try_emplace`
üye fonksiyonları Kısım 23.14'teki gibi çalışır; eşdeğerlik ve geçersizleşme kuralları
yukarıdaki gibidir, ama Kısım 23.14'teki `std::multimap`'ten farklı olarak adında `multi`
geçenlerde eklenen elemanın eşdeğer elemanlar arasındaki yeri ve `extract(k)`'nin eşdeğer
elemanlardan hangisini çıkardığı belirtilmemiştir. `merge`, hedef kaba ait bütün
iteratörleri ve aktarılan elemanların iteratörlerini geçersiz kılar. `extract` yalnızca
çıkarılan elemanın iteratörlerini geçersiz kılar; o elemana referans ve göstericiler
geçerli kalır, ama eleman düğüm tutamacındayken bunlar üzerinden erişmek tanımsız
davranıştır. Eleman düğüm tutamacındayken alınan referans ve göstericiler ise eleman bir
kaba eklenince geçersizleşir. Eşdeğer eleman yoksa `equal_range`'in döndürdüğü iki
iteratör de `end()`'dir. `lower_bound` ve `upper_bound` yoktur; `key_comp` yerine
`hash_function()` karma fonksiyonunu, `key_eq()` eşitlik karşılaştırıcısını döndürür.
İteratörler en az ileri iteratör kategorisindedir; `rbegin` ve `rend` yoktur. Adında
`multi` geçenlerde eşdeğer anahtarlı elemanlar dolaşmada yan yana gelir. İki kap yalnızca
`==` ve `!=` ile karşılaştırılır; `==` elemanların sırasına bakmaz, aynı elemanları aynı
sayıda içeren iki kap eşittir.
