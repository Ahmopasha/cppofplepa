---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.17 Kapların tür üyeleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.17 Kapların tür üyeleri

**Her standart kap, arayüzünde kullandığı türlere standart isimler veren tür üyeleri
tanımlar (Kısım 12.18).** Bir tür üyesi, kabın türüyle nitelenerek kullanılır:
`std::vector<int>::size_type`. Kaplar sınıf şablonu olduğu için bu türler şablon
argümanlarına ve gerçeklemeye göre değişebilir; bir tür üyesi ise bulunduğu her kapta
aynı isimle anılır. Kısım 23.4'teki sıralı kapların, birleşik kapların ve sırasız
birleşik kapların hepsinde bulunan tür üyeleri şunlardır:

| Tür üyesi | Anlamı |
|------------------------------|---------------------------------------------------------|
| `value_type` | Elemanların türü |
| `reference` | Elemana referans türü; `std::vector<int>`'te `int&`; `std::vector<bool>`'da bir vekil nesne türü (Kısım 23.3) |
| `const_reference` | Elemana `const` referans türü; `std::vector<int>`'te `const int&`; `std::vector<bool>`'da `bool` |
| `pointer`, `const_pointer` | Elemana gösterici türleri |
| `iterator`, `const_iterator` | Kabın iteratör türleri (Kısım 23.2) |
| `difference_type` | İki iteratörün farkının türü; işaretli bir tamsayı türü |
| `size_type` | Eleman sayısının türü; işaretsiz bir tamsayı türü |

`size_type`, `size` üye fonksiyonu olan kaplarda `size`'ın geri dönüş türüdür;
`std::vector`, `std::deque` ve `std::array`'de `operator[]` ile `at` üye fonksiyonlarının
indis parametresi de bu türdendir. Hangi tamsayı türü olduğu kaba ve gerçeklemeye
bağlıdır; standart, işaretsiz bir tamsayı türü olmasını ve `difference_type`'ın negatif
olmayan her değerini gösterebilmesini ister. `difference_type`, kabın iteratörlerinin fark
türüyle aynıdır.

```cpp
std::vector<int> v{10, 20, 30};

for (std::vector<int>::size_type i = 0; i < v.size(); ++i)
    std::cout << v[i] << ' ';                                // 10 20 30

std::vector<int>::difference_type n = v.end() - v.begin();   // 3
std::vector<int>::const_iterator it = v.begin();
```

`const` olmayan bir kapta `begin`'in döndürdüğü `iterator`, `const_iterator`'a dönüşür;
`cbegin` ve `cend` doğrudan `const_iterator` döndürür (Kısım 23.2).

> Bir kabın eleman sayısını ya da indisini tutan değişkenin türü açıkça yazılacaksa, `int`
> ya da `unsigned` gibi tahmin edilen bir tür yerine kabın tür üyesi (ör.
> `std::vector<int>::size_type`) kullanılır.

`auto` ile bildirilen değişkenin türü ilk değer veren ifadeden çıkarılır:
`auto m = v.size();` bildiriminde `m`'nin türü, `size`'ın geri dönüş türü olan
`std::vector<int>::size_type`'tır. Kabın türü bir tür eş ismiyle verilirse, kap,
eleman türü `double` kalan ve örnekteki bütün işlemleri (ilk değer listesi, `size`,
`operator[]`) destekleyen başka bir kapla (ör. `std::vector<double>`) değiştirildiğinde
yalnızca eş ismin bildirimi değişir:

```cpp
using Kap = std::deque<double>;

Kap k{1.5, 2.5};
Kap::value_type toplam{};
for (Kap::size_type i = 0; i < k.size(); ++i)
    toplam += k[i];
std::cout << toplam << '\n';                                 // 4
```

Aşağıdaki tür üyeleri, Kısım 23.4'teki sıralı kapların, birleşik kapların ve sırasız
birleşik kapların yalnızca bazılarında vardır:

- `reverse_iterator` ve `const_reverse_iterator` (ters iteratörler, Kısım 23.2),
  iteratörleri çift yönlü ya da rastgele erişimli olan kaplarda vardır;
  `std::forward_list` ve sırasız birleşik kaplarda yoktur.
- `allocator_type`, kabın kullandığı bellek ayırıcının türüdür (Kısım 23.8);
  `std::array`'de yoktur.
- Birleşik kaplarda ve sırasız birleşik kaplarda `key_type` (anahtar türü) ve
  `node_type` (düğüm tutamacının türü, Kısım 23.13) vardır. `std::set`, `std::multiset`,
  `std::unordered_set` ve `std::unordered_multiset`'te `value_type` anahtar türüdür;
  `std::map`, `std::multimap`, `std::unordered_map` ve `std::unordered_multimap`'te ise
  ayrıca `mapped_type` (değer türü, Kısım 23.14) vardır ve `value_type`
  `std::pair<const key_type, mapped_type>`'dir.
- Birleşik kaplarda `key_compare` (ölçütün türü) ve `value_compare` (elemanları
  karşılaştıran tür; `std::set` ve `std::multiset`'te `key_compare` ile aynıdır,
  `std::map` ve `std::multimap`'te elemanları anahtarlarına göre karşılaştırır) vardır.
- Sırasız birleşik kaplarda `hasher` (karma fonksiyonunun türü), `key_equal` (eşitlik
  karşılaştırıcısının türü), `local_iterator` ve `const_local_iterator` (`begin(n)` ile
  `end(n)`'in döndürdüğü, tek bir kovayı dolaşan iteratör türleri) vardır
  (Kısım 23.15).

Kap uyumlandırıcılarından `std::stack`, `std::queue` ve `std::priority_queue`'da
(Kısım 23.16) `value_type`, `reference`, `const_reference`, `size_type` ve altta
kullanılan kabın türü olan `container_type` vardır; iteratör türleri yoktur.
`std::priority_queue`'da ölçütün türü `value_compare`'dir.

`std::string` de bir kaptır ve tablodaki tür üyelerine sahiptir; `std::string::size_type`,
yazının uzunluğunun ve karakter indislerinin türüdür.

**Aşağıdaki örnekteki gibi, fonksiyon bloğunda türü bir şablon parametresinin tür üyesi
olan bir değişken bildirilirken tür üyesinin isminin (ör. `C::value_type`) başına
`typename` yazılır.** Aşağıdaki fonksiyon şablonu, dolaşılabilen ve elemanları `+=` ile
toplanabilen bir kabın (ör. `std::vector<int>`, `std::list<double>`) elemanlarını toplar;
toplamın türü kabın `value_type`'ıdır; fonksiyonun geri dönüş türü de `return` deyiminden
bu tür olarak çıkarılır (Kısım 4.6):

```cpp
template<typename C>
auto topla(const C& c)
{
    typename C::value_type toplam{};   // typename zorunlu
    for (const auto& x : c)
        toplam += x;
    return toplam;
}
```

Şablon parametresine bağımlı olan `C::value_type` gibi isimlere **bağımlı isim**
*(dependent name)* denir; derleyici, şablonun tanımında bu ismin bir tür olduğunu bilemez.
Fonksiyon bloğundaki bu bildirimde başına `typename` yazılmazsa sentaks hatası olur. Hangi
bağlamlarda `typename` gerektiği Cilt II Kısım 4.9'da anlatılır.
`topla(std::vector<int>{1, 2, 3})` çağrısı `int` türünden 6, `topla(std::list<double>{0.5,
1.5})` çağrısı `double` türünden 2 değerini döndürür.

### `std::ssize`, `std::cmp_less` ve `std::in_range`

**Aritmetik işlemlerde ve `<`, `==` gibi karşılaştırmalarda `int` ile `unsigned` ya da
ondan küçük olmayan bir işaretsiz tür bir araya gelirse `int` operand önce o işaretsiz
türe dönüştürülür;** negatif bir değer bu dönüşümde büyük bir pozitif değer olur.
`size_type` işaretsiz olduğu için kapların boyutuyla yapılan hesaplarda bu tuzağa sık
düşülür. İşaretsiz bir türde yapılan işlemin sonucu da negatif olamaz: boş bir vektörde
`v.size() - 1` negatif değil, çok büyük bir sayıdır; `size_type` türünden bir `i` için de
`i >= 0` her zaman doğrudur.

C++20'de eklenen **`std::ssize(c)`, `c.size()` değerini işaretli bir tamsayı olarak
döndürür.** `<iterator>` başlık dosyasındadır; `<vector>`, `<string>` gibi kap başlıkları
da onu sağlar. C dizilerine de uygulanabilir. Döndürdüğü tür `std::ptrdiff_t`'nin bütün
değerlerini tutabilir. Geriye doğru sayan bir döngü böylece boş kapta da doğru çalışır:

```cpp
std::vector<int> v{10, 20, 30};

for (auto i = std::ssize(v) - 1; i >= 0; --i)
    std::cout << v[i] << ' ';                      // 30 20 10
```

İşaretli ve işaretsiz iki tamsayıyı matematiksel değerlerine göre karşılaştırmak için
`<utility>`'deki fonksiyon şablonları kullanılır (C++20): `std::cmp_equal`,
`std::cmp_not_equal`, `std::cmp_less`, `std::cmp_greater`, `std::cmp_less_equal` ve
`std::cmp_greater_equal`. `std::in_range<T>(x)` ise `x`'in değerinin `T` türüne sığıp
sığmadığını söyler:

```cpp
std::cout << (-1 < 2u) << '\n';                    // 0: -1, unsigned'a dönüştürülür
std::cout << std::cmp_less(-1, 2u) << '\n';        // 1

std::vector<int> v(300);
std::cout << std::in_range<std::int8_t>(v.size()); // 0: en çok 127
```

Bu fonksiyonlar yalnızca işaretli ve işaretsiz tamsayı türleriyle çağrılabilir; `bool`,
`char` ya da `char8_t` gibi türlerden bir argüman sentaks hatasıdır;
`std::in_range<T>`'deki `T` için de aynı koşul geçerlidir.
