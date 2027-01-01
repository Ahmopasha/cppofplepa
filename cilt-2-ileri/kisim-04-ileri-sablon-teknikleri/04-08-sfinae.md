---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.8 SFINAE"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.8 SFINAE

Şablon argümanları yerleştirilirken geçersiz bir tür ya da ifade oluşursa sentaks hatası
olmaz; aday yalnızca **listeden düşer.** İlkenin adı buradan gelir: *substitution failure
is not an error*.

```cpp
template<typename T>
typename T::deger_turu func(T t);      // T'nin deger_turu yoksa aday düşer

void func(int);                        // bu aday kalır

func(42);                              // ikincisi seçilir, hata verilmez
```

Kural yalnızca **doğrudan bağlamda** *(immediate context)* geçerlidir. Yerleştirmenin
yapıldığı başlıca yerler fonksiyonun `noexcept` belirteci dışındaki türü (geri dönüş ve
parametre türleri) ve şablon parametresi bildirimleridir; aşağıdaki `std::enable_if_t` bir
şablon parametresi bildirimindedir. Yerleştirmenin tetiklediği bir sınıf şablonu
örneklemesinin içi ve fonksiyonun gövdesi doğrudan bağlamda değildir; buralarda oluşan
hata sentaks hatasıdır.

SFINAE'yi bilinçli olarak kullanmanın standart aracı `std::enable_if`'tir:

```cpp
template<typename T,
         typename = std::enable_if_t<std::is_integral_v<T>>>
void func(T t);        // yalnızca tamsayı türleri için
```

Bir başka araç `std::void_t`'dir (C++17). Tür argümanları ne olursa olsun `void` veren bir
eş isim şablonudur (Kısım 4.10); ama argümanlardan biri geçersizse yerleştirme başarısız
olur. Kısmi özelleştirmeyle birlikte, bir türün belirli bir üyesi olup olmadığını sorar:

```cpp
template<typename T, typename = void>
struct DegerTuruVar : std::false_type { };          // asıl şablon

template<typename T>
struct DegerTuruVar<T, std::void_t<typename T::value_type>> : std::true_type { };

static_assert(DegerTuruVar<std::vector<int>>::value);
static_assert(!DegerTuruVar<int>::value);
```

`int::value_type` diye bir tür olmadığı için kısmi özelleştirmenin argüman listesine
yapılan yerleştirme `int`'te başarısız olur; özelleştirme düşer ve asıl şablon kullanılır.
`std::true_type` ile `std::false_type` Kısım 5.2'de.

Bu yazımlar C++20 öncesinin çözümüdür ve okunmaları zordur. C++20'nin kavramları aynı işi
çok daha açık biçimde yapar: **Kısım 7.**
