---
cilt: "I — Temel"
kisim: "22 — Şablonlara Giriş"
baslik: "22.3 Şablon parametresi türleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 22.3 Şablon parametresi türleri

Şablon parametreleri üç biçimde bildirilir: **tür parametreleri** *(type parameters)*,
**tür olmayan parametreler** *(non-type template parameters)* ve
**şablon şablon parametreleri** *(template template parameters)*. Her biri `...` ile
bildirilirse bir **parametre paketi** *(parameter pack)* olur ve sıfır ya da daha fazla
argüman alır (Cilt II, Kısım 4.5). Cilt I'de ilk ikisiyle karşılaşırsınız.

**Tür parametreleri** — şimdiye kadarki örneklerin çoğu.

<!-- kod-baglam
@kod@
void ornek(T);
-->
```cpp
template<typename T>
```

**Tür olmayan parametreler** — derleme zamanında bilinen bir değer.

```cpp
template<typename T, std::size_t N>
class Dizi {
    T veri[N];
};

Dizi<int, 10> d;
```

`std::array` (Kısım 23) da bu parametre biçimiyle bildirilir; boyut tür bilgisinin
parçasıdır.

**Şablon parametrelerinin de varsayılanı olabilir.** Fonksiyon parametrelerindeki gibi
(Kısım 7), parametrenin ardına `=` ile yazılan **varsayılan şablon argümanı**
*(default template argument)*, o parametre için argüman açıkça verilmediğinde ve
çıkarım ona hiçbir şablon argümanı bulmadığında kullanılır. Parametre paketleri dışında
her biçimdeki parametreye verilebilir:

```cpp
template<typename T = int, std::size_t N = 10>
class Tampon {
    T veri[N];
};

Tampon<double, 4> t1;   // T = double, N = 4
Tampon<double> t2;      // T = double, N = 10
Tampon<> t3;            // T = int, N = 10
Tampon t4;              // T = int, N = 10 — C++17'den beri
Tampon<, 4> t5;         // sentaks hatası: yalnızca sondaki argümanlar atlanabilir
```

Sınıf şablonunu argüman listesiyle yazarken bütün argümanlar varsayılandan gelse de `<>`
yazılır; `t4`'teki gibi `<>` yazılmayan kullanım, C++17'deki sınıf şablonu argüman
çıkarımıdır (Kısım 22.4) ve argümanlar burada varsayılanlardan gelir.

**Sınıf şablonunda varsayılan şablon argümanı olan bir parametreden sonraki her
parametrenin de varsayılanı olmalıdır** (parametre paketi değilse; Cilt II, Kısım 4.5).
Varsayılan şablon argümanı önceki şablon parametrelerini kullanabilir:

```cpp
template<typename T = int, typename U> class Hatali;  // sentaks hatası: U varsayılansız

template<typename T> class Kutu {};
template<typename T, typename U = T, typename V = Kutu<U>> class Uclu {};

Uclu<long> u;  // U = long, V = Kutu<long>
```

**Fonksiyon şablonlarına da varsayılan şablon argümanı verilebilir.** Fonksiyon şablonunda
varsayılan şablon argümanı olan bir şablon parametresinden sonra varsayılansız bir şablon
parametresi gelebilir:

```cpp
template<typename T = int>
T sifir() { return T{}; }

template<typename T = int>
T kopya(T x) { return x; }

template<typename R = int, typename T>
R donustur(T x) { return static_cast<R>(x); }

auto a = sifir<double>();   // T = double: açıkça verildi, varsayılan kullanılmaz
auto b = sifir();           // T = int: argüman yok, varsayılan kullanılır
auto c = kopya(2.5);        // T = double: çıkarım varsayılandan önce gelir
auto d = donustur(2.5);     // R = int varsayılandan, T = double çıkarımla
```

Şablon şablon parametreleri ve parametre paketleri: **Cilt II, Kısım 4.**
