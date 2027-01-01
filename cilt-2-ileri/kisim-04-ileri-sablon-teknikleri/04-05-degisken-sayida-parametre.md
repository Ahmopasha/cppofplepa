---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.5 Değişken sayıda parametre"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.5 Değişken sayıda parametre

Parametre sayısı önceden belli olmayan şablonlar yazılabilir; bunlara **variadic
template** denir.

```cpp
template<typename... Ts>
void yazdir(const Ts&... args);
```

`Ts` bir **parametre paketidir**; sıfır veya daha fazla türü temsil eder. `args` ise bir
**fonksiyon parametre paketidir** *(function parameter pack)*.

Paketin eleman sayısı `sizeof...` ile alınır:

```cpp
template<typename... Ts>
constexpr std::size_t adet() { return sizeof...(Ts); }
```

Paketi kullanmaya **açma** *(pack expansion)* denir ve `...` ile yapılır. Açma, paketin
her elemanı için deseni tekrarlar:

```cpp
template<typename... Ts>
void ilet(Ts&&... args)
{
    hedef(std::forward<Ts>(args)...);     // her argüman ayrı ayrı iletilir
}
```

Bu, Cilt II Kısım 1.2.5'teki mükemmel gönderimin değişken sayıda parametreye
genellenmiş hâlidir; `emplace_back` tam olarak böyle yazılır.

### Açma desenleri

**Desen** *(pattern)*, **`...`'dan önceki parçanın (argümanın, ilk değerin, taban
sınıfın) tamamıdır; yalnızca paketin adı olmak zorunda değildir.** Açma, deseni her
eleman için bir kez yazar; bir liste içinde sonuçları virgülle ayırır (katlama
ifadesinde sonuçları operatör birleştirir; Kısım 4.6). `args` paketinin elemanları
`p1`, `p2`, `p3` ise:

| Yazım | Desen | Açılımı |
|---|---|---|
| `f(args...)` | `args` | `f(p1, p2, p3)` |
| `f(&args...)` | `&args` | `f(&p1, &p2, &p3)` |
| `f(++args...)` | `++args` | `f(++p1, ++p2, ++p3)` |
| `f(10 * args...)` | `10 * args` | `f(10 * p1, 10 * p2, 10 * p3)` |
| `f(args * args...)` | `args * args` | `f(p1 * p1, p2 * p2, p3 * p3)` |
| `f(g(args)...)` | `g(args)` | `f(g(p1), g(p2), g(p3))` |
| `f(g(args...))` | `args` | `f(g(p1, p2, p3))` |
| `f(0, args..., 0)` | `args` | `f(0, p1, p2, p3, 0)` |
| `f(sizeof(args)...)` | `sizeof(args)` | `f(sizeof(p1), sizeof(p2), sizeof(p3))` |

`g(args)...` ile `g(args...)` farklıdır: ilkinde `g` her eleman için bir kez, ikincisinde
bütün elemanlarla tek kez çağrılır. `sizeof(args)...` her elemanın boyutunu,
`sizeof...(args)` ise eleman sayısını verir. Paket boşsa açılım da boştur: `f(args...)`,
`f()` olur.

Desende henüz açılmamış en az bir paket bulunmalıdır. Böyle birden çok paket varsa hepsi
birlikte açılır; yukarıdaki `std::forward<Ts>(args)...` böyledir. Birlikte açılan
paketlerin eleman sayıları eşit olmalıdır, yoksa sentaks hatası olur.

Açılmış bir paket, başka bir açmanın deseninde yer alabilir. Her `...` kendi desenindeki,
henüz açılmamış paketleri açar:

```cpp
template<typename... Ts>
auto en_buyuge_uzaklik(Ts... args)
{
    return std::array{std::max({args...}) - args...};
}

auto u = en_buyuge_uzaklik(3, 9, 5);        // 6, 0, 4
```

İçteki `args...` `std::max`'ın listesini doldurur; dıştaki `...`'nın deseni
`std::max({args...}) - args`'tır. Sonuç `std::max({3, 9, 5}) - 3`,
`std::max({3, 9, 5}) - 9`, `std::max({3, 9, 5}) - 5` olur. `std::array`'in şablon
argümanları ilk değerlerden çıkarılır (Kısım 4.7).

**Paket her yerde açılamaz.** `args...;` diye bir deyim yazılamaz; standart, açmaya izin
verilen yerleri tek tek sayar. Argüman listesi dışında en sık kullanılanlar şablon
argümanı listesi, küme parantezli ilk değer listesi ve taban sınıf listesidir:

```cpp
template<typename T>
struct Parca { T deger; };

template<typename... Ts>
struct Kayit : Parca<Ts>... {               // Parca<int>, Parca<double>
    std::tuple<Ts...> degerler;             // std::tuple<int, double>
    std::tuple<Ts*...> adresler;            // std::tuple<int*, double*>
};

Kayit<int, double> k{};
```

Burada da `...`'nın yeri anlamı değiştirir: `Parca<Ts>...` her tür için ayrı bir taban
sınıf üretir. `Taban<Ts...>` ise bütün türleri, `Taban<Ts*...>` bu türlere göstericileri
argüman olarak alan tek bir taban sınıftır. Lambdanın yakalama listesinde açma Kısım
12.9'da, `using` bildiriminde açma Kısım 14.4'tedir.

**Fonksiyon argümanlarının hesaplanma sırası belirtilmemiştir.** `f(g(args)...)`
çağrısında `g`'nin önce hangi elemanla çağrılacağına güvenilemez. Küme parantezli ilk
değer listesinde ise elemanlar soldan sağa hesaplanır.

### Paketin elemanlarını tek tek işlemek

C++17 öncesinde paketi işlemenin bir yolu özyinelemeydi:

```cpp
void yazdir() { }                          // özyinelemenin tabanı

template<typename T, typename... Ts>
void yazdir(const T& ilk, const Ts&... kalan)
{
    std::cout << ilk;
    yazdir(kalan...);
}
```

Bir başka yol, paketi küme parantezli bir ilk değer listesinde açmaktı:

```cpp
template<typename... Ts>
void yazdir(const Ts&... args)
{
    int d[] = {0, ((std::cout << args), 0)...};
}
```

Desen `((std::cout << args), 0)`'dır: virgül operatörü önce elemanı yazdırır, sonra `0`
üretir. Dizinin değerleri kullanılmaz; dizi yalnızca açmaya yer sağlamak ve soldan sağa
sırayı güvenceye almak içindir. Baştaki `0`, paket boşken dizinin elemansız kalmasını
önler. Kısım 4.6'daki katlama ifadeleri bu örneklerde iki yolun da yerini alır.
