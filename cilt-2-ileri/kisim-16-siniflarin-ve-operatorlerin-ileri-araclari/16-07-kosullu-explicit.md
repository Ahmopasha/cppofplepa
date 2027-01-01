---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.7 Koşullu `explicit`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 16.7 Koşullu `explicit`

C++20'den itibaren `explicit` bir koşula bağlanabilir: **`explicit(koşul)`**. Koşul,
`noexcept(koşul)`'da olduğu gibi, daraltıcı dönüşüm (Cilt I, Kısım 3.7) olmadan `bool`'a
dönüştürülebilen bir sabit ifadedir. Sonuç `true` ise fonksiyon `explicit`'tir, `false`
ise değildir. Koşulsuz yazılan `explicit`, `explicit(true)` ile aynıdır.

```cpp
template<typename T>
class Kutu {
public:
    explicit(std::is_integral_v<T>) Kutu(T) { }
};

Kutu<double> a = 5.0;      // geçerli: koşul false, örtülü dönüşüm var
Kutu<int> b = 5;           // sentaks hatası: koşul true, kurucu işlev explicit
Kutu<int> c{5};            // geçerli: açık çağrı
```

Asıl kullanım yeri, başka bir türden nesneyi sarmalayan sınıf şablonlarıdır. Sarmalanan
tür örtülü dönüşüme izin vermiyorsa sarmalayan sınıf da vermemelidir:

```cpp
class Metre {
public:
    explicit Metre(double d) : deger_{d} { }

private:
    double deger_;
};

template<typename T>
class Sarmalayici {
public:
    template<typename U>
        requires std::is_constructible_v<T, U>
    explicit(!std::is_convertible_v<U, T>) Sarmalayici(U u) : nesne_(std::move(u)) { }

private:
    T nesne_;
};

Sarmalayici<std::string> s = "merhaba";   // geçerli: std::string'e örtülü dönüşüm var
Sarmalayici<Metre> m{2.5};                // geçerli: açık çağrı
Sarmalayici<Metre> n = 2.5;               // sentaks hatası: Metre'ye örtülü dönüşüm yok
```

`std::is_convertible_v<U, T>`, `U` türünden bir değerin `T`'ye örtülü olarak dönüşüp
dönüşmediğini söyler; `std::is_constructible_v<T, U>` ise `explicit` kurucu işlevleri de
hesaba katar. `requires` cümlesi (Kısım 7.2), `T`'nin `U`'dan hiç kurulamadığı durumda
kurucu işlevi aday olmaktan çıkarır.

`std::pair` ve `std::tuple` gibi kütüphane türlerinin kurucu işlevleri de böyle davranır:

```cpp
std::pair<int, Metre> p1{1, 2.5};         // geçerli
std::pair<int, Metre> p2 = {1, 2.5};      // sentaks hatası
```

C++20'den önce aynı sonuç için biri `explicit` olan, öteki olmayan iki kurucu işlev
yazılır, hangisinin aday olacağını SFINAE (Kısım 4.8) belirlerdi.

Koşul, `explicit`'in yazılabildiği öteki yerlerde, yani tür dönüştürme operatör
fonksiyonlarında (Kısım 16.1) ve *deduction guide*'larda (Kısım 4.7) da kullanılabilir.
