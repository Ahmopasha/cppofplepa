---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.17 `std::index_sequence`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 4.17 `std::index_sequence`

Bir demetin öğelerine `std::get<I>(t)` ile erişilir ve `I` bir sabit ifade olmalıdır; bu
yüzden demet sıradan bir döngüyle dolaşılamaz. Elimizde `0, 1, 2, ...` değerlerinden
oluşan bir `Is` paketi olsaydı `std::get<Is>(t)...` yazıp bütün öğeleri açabilirdik
(Kısım 4.5). C++14'te gelen `std::index_sequence` (`<utility>`) bu paketi elde etmenin
yoludur.

```cpp
template<typename Demet, std::size_t... Is>
void yazdir_impl(const Demet& t, std::index_sequence<Is...>)
{
    ((std::cout << (Is == 0 ? "" : ", ") << std::get<Is>(t)), ...);
}

template<typename... Ts>
void yazdir(const std::tuple<Ts...>& t)
{
    yazdir_impl(t, std::index_sequence_for<Ts...>{});
}

int main()
{
    yazdir(std::tuple{2.5, "ali", 'A', 555});       // 2.5, ali, A, 555
}
```

`std::index_sequence_for<Ts...>`, `Ts` dört tür içerdiğinde
`std::index_sequence<0, 1, 2, 3>` türüdür. `yazdir` bu türden bir nesne geçirir;
`yazdir_impl`'in ikinci parametresinden `Is` paketi `0, 1, 2, 3` olarak çıkarılır.
Parametrenin adı yoktur, çünkü nesnenin kendisi kullanılmaz: sayılar nesnede değil,
türündedir. İki fonksiyon yazılmasının nedeni de budur; `Is` ancak çıkarımla elde edilir.

C++20'den itibaren şablon parametresi listesi olan bir lambda (Kısım 12.4) ikinci
fonksiyonun yerini tutabilir:

```cpp
template<typename... Ts>
void yazdir(const std::tuple<Ts...>& t)
{
    [&]<std::size_t... Is>(std::index_sequence<Is...>) {
        ((std::cout << (Is == 0 ? "" : ", ") << std::get<Is>(t)), ...);
    }(std::index_sequence_for<Ts...>{});
}
```

### Ailenin öteki adları

`std::index_sequence`, herhangi bir tamsayı türüyle çalışan `std::integer_sequence` sınıf
şablonunun `std::size_t` için kısaltmasıdır. Aşağıdakilerden yalnızca ilki sınıf
şablonudur, ötekiler eş isim şablonlarıdır (Kısım 4.10):

| Ad | Karşılığı |
|---|---|
| `std::integer_sequence<T, degerler...>` | Asıl şablon; `value_type` ve `size()` üyeleri var |
| `std::index_sequence<degerler...>` | `std::integer_sequence<std::size_t, degerler...>` |
| `std::make_integer_sequence<T, N>` | `std::integer_sequence<T, 0, 1, ..., N-1>` |
| `std::make_index_sequence<N>` | `std::make_integer_sequence<std::size_t, N>` |
| `std::index_sequence_for<Ts...>` | `std::make_index_sequence<sizeof...(Ts)>` |

```cpp
static_assert(std::is_same_v<std::make_index_sequence<3>, std::index_sequence<0, 1, 2>>);
static_assert(std::index_sequence<10, 2, 33>::size() == 3);
```

### Diziden demet yapmak

Desende `Is`'in `std::get` ile kullanılması gerekmez; bir indeks olarak da yazılabilir:

```cpp
template<typename T, std::size_t N, std::size_t... Is>
auto demete_impl(const std::array<T, N>& a, std::index_sequence<Is...>)
{
    return std::make_tuple(a[Is]...);               // a[0], a[1], ...
}

template<typename T, std::size_t N>
auto demete(const std::array<T, N>& a)
{
    return demete_impl(a, std::make_index_sequence<N>{});
}

auto d = demete(std::array{4, 5, 6});               // std::tuple<int, int, int>
```

`Is` desende hiçbir değer vermeden, yalnızca tekrar sayısını belirlemek için de
bulunabilir. Aşağıdaki fonksiyon, bütün elemanları aynı değerde olan bir dizi kurar:

```cpp
template<typename T, std::size_t... Is>
constexpr auto doldur_impl(const T& deger, std::index_sequence<Is...>)
{
    return std::array<T, sizeof...(Is)>{((void)Is, deger)...};
}

template<std::size_t N, typename T>
constexpr auto doldur(const T& deger)
{
    return doldur_impl(deger, std::make_index_sequence<N>{});
}

constexpr auto a = doldur<5>(31);                   // 31, 31, 31, 31, 31
```

`((void)Is, deger)` ifadesinde virgül operatörü `Is`'i atar ve `deger`'i verir. Elemanlar
doğrudan `deger`'den kopyalanarak kurulduğu için `T`'nin varsayılan kurucu işlevi olması
gerekmez; önce diziyi kurup sonra `fill` ile doldurmak bunu gerektirirdi.

### `std::apply` nasıl yazılır?

Kısım 4.13'teki `std::apply` bu teknikle yazılır:

```cpp
template<typename F, typename Demet, std::size_t... Is>
decltype(auto) uygula_impl(F&& f, Demet&& t, std::index_sequence<Is...>)
{
    return std::invoke(std::forward<F>(f), std::get<Is>(std::forward<Demet>(t))...);
}

template<typename F, typename Demet>
decltype(auto) uygula(F&& f, Demet&& t)
{
    constexpr std::size_t n = std::tuple_size_v<std::remove_reference_t<Demet>>;
    return uygula_impl(std::forward<F>(f), std::forward<Demet>(t),
                       std::make_index_sequence<n>{});
}

int s = uygula([](int a, int b) { return a - b; }, std::tuple{9, 4});    // 5
```

`std::forward<Demet>(t)` açılımda her öğe için bir kez geçer. Bu, aynı nesneyi birden çok
kez taşımak değildir: `std::forward` yalnızca değer kategorisini belirler, her
`std::get<Is>` de demetin yalnızca kendi öğesine erişir.

Öğelerin kendileri yetiyorsa Kısım 4.13'teki `std::apply` yeterlidir; yukarıdaki
`demete` de onunla yazılabilirdi. `std::index_sequence`, indeksin kendisi gerektiğinde
ya da öğelerin yalnızca bir bölümü seçileceğinde kullanılır. İndekslerin `0`'dan
başlaması ya da ardışık olması gerekmez:

```cpp
template<typename Demet, std::size_t... Is>
auto sec(const Demet& t, std::index_sequence<Is...>)
{
    return std::make_tuple(std::get<Is>(t)...);
}

std::tuple t{11, 1.5, "on bir", 'x'};
auto secilen = sec(t, std::index_sequence<0, 2>{});    // std::tuple<int, const char*>
```
