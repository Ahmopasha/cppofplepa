---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.9 Lambdada paket açma"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2026-12 (C++23)"
---

## 12.9 Lambdada paket açma

Bir parametre paketi (Kısım 4.5) lambdada da kullanılabilir: paket yakalanır, gövdede
açılır. `[args...]` bütün elemanları kopyalayarak, `[&args...]` referansla yakalar; `[=]`
ve `[&]` da gövdede kullanılan paketi yakalar:

```cpp
template<typename... Ts>
void yazdir(const Ts&... args)
{
    auto yaz = [&args...] { ((std::cout << args << ' '), ...); };
    yaz();
}
```

**Paket taşınarak da yakalanabilir.** Taşımak için ilk değerli yakalama (Kısım 12.3)
gerekir. C++20'den itibaren ilk değerli yakalama da bir paket olabilir; `...`, yakalamanın
adından önce yazılır:

```cpp
template<typename F, typename... Ts>
auto ertele(F f, Ts... args)
{
    return [f = std::move(f), ...args = std::move(args)] {
        return std::invoke(f, args...);
    };
}

auto is = ertele([](const std::unique_ptr<int>& p, int n) { return *p * n; },
                 std::make_unique<int>(6), 7);
int a = is();                      // 42
```

`...args = std::move(args)`, paketin her elemanı için bir ilk değerli yakalama üretir.
Soldaki `args` bu yakalamaların oluşturduğu yeni paketin adıdır; gövdedeki `args...` onu
açar. Referansla yakalamada `&` en başa gelir: `[&...xs = args]`.

Çağrı operatörü `const` olduğu için (Kısım 12.1) kopyalanarak ya da taşınarak yakalanan
paketin elemanları gövdede `const`'tur. Elemanlar adlarıyla anıldığı için de çağrıya
L-Value olarak geçer. Lambda yalnızca bir kez çağrılacaksa ve argümanlar çağrılana
taşınacaksa `mutable` yazılır, paket `std::move(args)...` ile açılır.

> **Standart Notu — C++20**
> **C++20 öncesi:** İlk değerli yakalama paket olamazdı. Paketi taşıyarak yakalamak için
> argümanlar bir demete konur, gövdede `std::apply` ile (Kısım 4.13) açılırdı:
> `[f, t = std::make_tuple(std::move(args)...)] { return std::apply(f, t); }`.
> **C++20 ile:** `[f, ...args = std::move(args)] { return std::invoke(f, args...); }`
> yazılır.
> **Neden değişti:** Paketi kopyalayarak ya da referansla yakalamak kolayken taşıyarak
> yakalamanın demet gerektirmesi, basit bir sarmalayıcıyı bile okunmaz hâle getiriyordu
> (P0780R2).

**Lambdanın kendi parametresi de paket olabilir.** `auto...` ile bildirilen parametre her
argümanın türünü ayrı çıkarır; açma ve katlama (Kısım 4.6) fonksiyon şablonlarındaki
gibidir:

```cpp
auto topla = [](auto... xs) { return (xs + ...); };
double b = topla(1, 2, 3.5);       // 6.5
```

**Lambda, açılan desenin içinde de yer alabilir.** Katlama ifadesinin deseni tek bir
ifadedir; her eleman için birden çok deyim yürütülecekse desen olarak hemen çağrılan bir
lambda (Kısım 12.5) yazılır:

```cpp
template<typename... Ts>
void numarala(const Ts&... args)
{
    int sira = 0;
    ([&] {
        ++sira;
        std::cout << sira << ": " << args << '\n';
    }(), ...);
}
```

`numarala("elma", 3.5)` iki satır yazar: `1: elma` ve `2: 3.5`. Lambdanın gövdesindeki
`args`, her açılımda paketin bir elemanıdır.
