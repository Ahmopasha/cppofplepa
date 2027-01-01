---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.14 `std::map` ve `std::multimap`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 23.14 `std::map` ve `std::multimap`

**`std::map`, anahtar–değer çiftlerini anahtara göre sıralı tutan ve her anahtardan en
fazla bir tane barındıran birleşik kaptır; `std::multimap`'te anahtarlar
tekrarlanabilir.** İkisi de `<map>` başlık dosyasındadır. `std::map<K, T>`'nin anahtar
türü (`key_type`) `K`, değer türü (`mapped_type`) `T`'dir; elemanların türü (`value_type`)
ise `std::pair<const K, T>`'dir. Çiftin `first` veri elemanı anahtar, `second` veri
elemanı değerdir. Anahtar `const` olduğu için iteratör üzerinden yalnızca değer
değiştirilebilir: `it->second = "hilal";` geçerlidir, `it->first = 2;` sentaks hatasıdır.

Üçüncü şablon argümanı anahtarları karşılaştıran ölçütün türüdür:
`std::map<int, std::string>`, `std::map<int, std::string, std::less<int>>` demektir. Kısım
23.13'te `std::set` ve `std::multiset` için anlatılanlar bu kaplarda da geçerlidir (ölçüt
ve eşdeğerlik anahtara uygulanır; kurucu işlevlere ve `insert`'e verilen elemanlar
çifttir): ölçüt ve katı zayıf sıralama koşulu, eşdeğerlik, kurucu işlevler, atama ve kap
karşılaştırması (`assign` yoktur), `insert`'ün liste, aralık ve ipucu alan biçimleri,
`emplace`, `emplace_hint`, `find`, `count`, `contains`, `lower_bound`, `upper_bound`,
`equal_range`, `erase`, `extract` (tutamacın üye fonksiyonları farklıdır; aşağıya
bakınız), `merge` ve `key_comp`. Bu fonksiyonların `k` parametresi bir anahtardır.
İteratörlerin ve referansların geçersiz kılınması da aynıdır (Kısım 23.6).

Kap, çiftlerden oluşan bir `std::initializer_list` ile kurulabilir. Elemanlar dolaşılırken
yapısal bağlama (Kısım 4.7) anahtarı ve değeri ayrı adlara bağlar:

```cpp
std::map<int, std::string> isim{{12, "ayse"}, {9, "hakan"},
                                {6, "sinem"}, {15, "korhan"}};

for (const auto& [no, ad] : isim)
    std::cout << no << ' ' << ad << '\n';   // 6 sinem, 9 hakan, 12 ayse, 15 korhan
```

**`std::map`'te `insert`'ün tek çift alan biçimi, anahtar zaten varsa var olan değeri
değiştirmez.** Çift küme parantezleriyle (`isim.insert({3, "nergis"})`) ya da `<utility>`
başlık dosyasındaki `std::make_pair` ile oluşturulabilir; `std::make_pair(21, "zeki")`
türleri argümanlardan çıkarır ve bir `std::pair<int, const char*>` döndürür; eleman
eklenirse kabın eleman türü (`std::pair<const int, std::string>`) bu çiftten oluşturulur;
`std::string` değer bu sırada `const char*`'tan kurulur. Bu `insert`'ün dönüş değerleri
Kısım 23.13'teki gibidir: `std::map`'te `std::pair<iterator, bool>`, `std::multimap`'te
eklenen elemanı gösteren bir iteratör. `std::map`'te anahtar zaten varsa kap hiç değişmez.

**`std::map`'in `[]` operatörü, anahtar yoksa önce o anahtarla bir eleman ekler.** `m[k]`,
`k`'ye eşdeğer anahtarlı elemanın değerine bir referans döndürür. Böyle bir eleman yoksa
anahtarı `k` olan ve değeri *value-initialization* ile (Kısım 3.3) oluşturulan bir eleman
eklenir; referans bu elemanın değerine bağlanır. Bu yüzden `[]` hem değer atamak hem de
değeri artırmak için kullanılabilir:

```cpp
std::vector<std::string> adlar{"ali", "can", "ali", "ece", "ali"};
std::map<std::string, int> sayi;

for (const auto& ad : adlar)
    ++sayi[ad];   // ilk görülen ad 0 değeriyle eklenir, sonra artırılır

// sayi: ali 3, can 1, ece 1
```

Aynı kural `[]`'yi salt okuma için uygun olmaktan çıkarır: `sayi["veli"]` ifadesi `veli`
yoksa onu ekler ve kabın boyutu bir artar. `const` bir kap için `[]` çağırmak sentaks
hatasıdır; `[]` ayrıca, anahtar kapta olsa bile, değer türünde *value-initialization*
yapılabilmesini ister; varsayılan kurucu işlevi olmayan bir sınıf türünde `[]`
kullanılmaz. **Okumak için `find` ya da `at` kullanın.** `at(k)` de değere bir referans
döndürür, ama `k`'ye eşdeğer anahtar yoksa eleman eklemez, `std::out_of_range` gönderir
(Kısım 18.4); `const` kap için de çağrılabilir. `const` olmayan kapta
`sayi.at("can") = 7;` var olan değeri değiştirir ve eleman eklemez; `const` kapta `at`
`const` bir referans döndürür.

**`try_emplace(k, args...)` (C++17) anahtar zaten varsa hiçbir şey yapmaz.** Anahtar yoksa
değeri `args...` argümanlarından kabın içinde oluşturur. Her iki durumda da `insert` gibi
bir `std::pair<iterator, bool>` döndürür; anahtar varsa iteratör var olan elemanı
gösterir, `bool` `false`'tur. Anahtar varken argümanlara dokunulmaz:
`try_emplace(1, std::move(s))` çağrısında `1` anahtarı zaten varsa `s` taşınmamış olur.
`emplace`'in argümanları çifti oluşturur (`isim.emplace(7, "elif")`); `emplace`'te
standart böyle bir güvence vermez; eleman anahtar varken de oluşturulup atılabilir. Değer
türü varsayılan kurucu işlevi olmayan bir sınıf türüyse eleman `try_emplace`, `emplace` ya
da `insert` ile eklenebilir.

`std::multimap`'te `[]`, `at` ve `try_emplace` yoktur. `std::multimap`'te tek çift alan
`insert` her zaman ekler; eşdeğer anahtarlı elemanlar varsa yeni eleman onların sonuna
konur. Bir anahtarın bütün değerleri `equal_range` ile dolaşılır:

```cpp
std::multimap<std::string, int> tel{{"ali", 111}, {"can", 222}};
tel.insert({"ali", 333});

auto [ilk, son] = tel.equal_range("ali");
for (auto it = ilk; it != son; ++it)
    std::cout << it->second << '\n';   // 111, 333
```

Kap her zaman anahtara göre sıralıdır. Benzer bir arayüz sunan, ama anahtarları ve
değerleri iki ayrı kapta (varsayılan olarak `std::vector`'de) tutan uyumlandırıcılar
(C++23) Cilt II, Kısım 19'dadır. Elemanlar değere göre sıralı istenirse
örneğin `sayi`'nin elemanları, `sayi.begin()`–`sayi.end()` aralığından kurulan bir
`std::vector<std::pair<std::string, int>>`'e kopyalanır ve `std::sort` çiftlerin `second`
veri elemanlarını karşılaştıran bir ölçütle (örneğin büyükten küçüğe) çağrılır
(Kısım 23.7; lambda ifadeleri Kısım 24). Vektörün eleman türü
`std::pair<const std::string, int>` olursa `std::sort` kullanılamaz: `std::sort`
elemanların taşınarak atanabilmesini ister, bu çift ise taşınarak atanamaz.

Düğüm tutamacının (Kısım 23.13) bu kaplarda `value()` üye fonksiyonu yoktur; yerine
`key()` anahtara, `mapped()` değere değiştirilebilir bir referans verir; tutamaç boşken
bunları çağırmak da, `value()`'da olduğu gibi, tanımsız davranıştır; anahtarın kapta
olduğu bilinmiyorsa önce `empty()` denetlenir (Kısım 23.13). Bir elemanın anahtarı bu
yolla değiştirilir:

```cpp
auto t = isim.extract(15);    // korhan kaptan çıkar
t.key() = 1;
isim.insert(std::move(t));    // korhan artık 1 anahtarıyla en baştadır
```
