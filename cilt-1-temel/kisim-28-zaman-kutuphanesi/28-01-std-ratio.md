---
cilt: "I — Temel"
kisim: "28 — Zaman Kütüphanesi"
baslik: "28.1 `std::ratio`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 28.1 `std::ratio`

**`std::ratio`, bir kesri derleme zamanında temsil eden sınıf şablonudur.** `<ratio>`
başlık dosyasındadır. `std::ratio<N, D>` türü N/D kesrini gösterir. Pay `N` ve payda `D`
tür olmayan şablon parametreleridir (Kısım 22.3); türleri `<cstdint>`'te tanımlı bir
işaretli tamsayı türü olan `std::intmax_t`'dir ve `D`'nin varsayılan şablon argümanı
1'dir. Kesrin değeri türün kendisindedir; bu yüzden kesrin sadeleştirilmesi de derleme
zamanında yapılır.

**Kesir sadeleştirilmiş olarak saklanır.** Sınıfın `num` ve `den` adlı `static`
`constexpr` veri elemanları (Kısım 12.14, Kısım 6.5) sadeleştirilmiş kesrin payı ve
paydasıdır: `N` ile `D` mutlak değerlerinin en büyük ortak bölenine bölünür, payda her
zaman pozitif olur ve işaret paya geçer. `type` üye türü sadeleştirilmiş kesrin
`std::ratio` türüdür. Payda 0 ise ya da `N` veya `D`'nin mutlak değeri `std::intmax_t` ile
gösterilemiyorsa (bu yalnızca `std::intmax_t`'nin en küçük değerinde olur) sentaks
hatasıdır.

```cpp
constexpr auto f = std::ratio<1, 5>::num;      // 1
constexpr auto g = std::ratio<1, 5>::den;      // 5
constexpr auto a = std::ratio<8, 24>::num;     // 1
constexpr auto b = std::ratio<8, 24>::den;     // 3
constexpr auto c = std::ratio<3, -6>::num;     // -1
constexpr auto d = std::ratio<3, -6>::den;     // 2
constexpr auto e = std::ratio<5>::den;         // 1
```

`std::ratio<8, 24>` ile `std::ratio<1, 3>` farklı türlerdir; ikisinin de `type`'ı ise
`std::ratio<1, 3>`'tür.

**Standart kütüphane SI ön eklerine karşılık gelen tür eş isimleri (Kısım 16.1)
tanımlar.**

| Eş isim | Tür | Eş isim | Tür |
|-------------|----------------------------|-------------|-------------------------------|
| `std::nano` | `std::ratio<1, 1'000'000'000>` | `std::deca` | `std::ratio<10, 1>` |
| `std::micro` | `std::ratio<1, 1'000'000>` | `std::hecto` | `std::ratio<100, 1>` |
| `std::milli` | `std::ratio<1, 1'000>` | `std::kilo` | `std::ratio<1'000, 1>` |
| `std::centi` | `std::ratio<1, 100>` | `std::mega` | `std::ratio<1'000'000, 1>` |
| `std::deci` | `std::ratio<1, 10>` | `std::giga` | `std::ratio<1'000'000'000, 1>` |

Bunların dışında `std::atto`, `std::femto`, `std::pico` (10⁻¹⁸, 10⁻¹⁵, 10⁻¹²) ve
`std::tera`, `std::peta`, `std::exa` (10¹², 10¹⁵, 10¹⁸) de vardır. `std::yocto`,
`std::zepto`, `std::zetta` ve `std::yotta` (10⁻²⁴, 10⁻²¹, 10²¹, 10²⁴) yalnızca
tanımlarındaki pay ve payda `std::intmax_t` ile gösterilebiliyorsa tanımlıdır;
`std::intmax_t`'nin genişliği gerçeklemeye bağlı olduğundan bu dört eş isim her ortamda
bulunmayabilir.

**Kesirlerle aritmetik ve karşılaştırma da derleme zamanında yapılır.** `std::ratio_add`,
`std::ratio_subtract`, `std::ratio_multiply` ve `std::ratio_divide`, iki `std::ratio`
türünden işlemin sonucunu yine sadeleştirilmiş bir `std::ratio` türü olarak verir. Sonucun
payı ya da paydası `std::intmax_t` ile gösterilemiyorsa sentaks hatasıdır. Sonuç
gösterilebiliyor, ama hesaptaki sadeleştirilmemiş pay ya da payda gösterilemiyorsa
gerçekleme doğru sonucu üretebilir; üretmezse yine sentaks hatasıdır.
`std::ratio_divide`'da ikinci kesir 0 ise de sentaks hatasıdır. `std::ratio_equal`,
`std::ratio_not_equal`, `std::ratio_less`, `std::ratio_less_equal`, `std::ratio_greater`
ve `std::ratio_greater_equal` iki kesri karşılaştırır; sonuç, örneğin
`std::ratio_less<A, B>` türünün `bool` türünden `static` `constexpr` `value` veri
elemanıdır. Karşılaştırma sadeleştirilmiş değerlere göre yapılır:
`std::ratio_equal<std::ratio<8, 24>, std::ratio<1, 3>>::value` `true`'dur.
`std::ratio_less_v<A, B>` gibi `_v` ile biten adlar aynı değerin kısa yazımıdır.

```cpp
using A = std::ratio<17, 23>;
using B = std::ratio<23, 17>;

constexpr auto pay   = std::ratio_add<A, B>::num;     // 818
constexpr auto payda = std::ratio_add<A, B>::den;     // 391
constexpr bool k1    = std::ratio_less<A, B>::value;  // true
constexpr bool k2    = std::ratio_less_v<A, B>;       // true

using C = std::ratio_multiply<std::ratio<1, 3>, std::ratio<3, 2>>;  // std::ratio<1, 2>
```

`std::ratio`'nun asıl kullanıldığı yer `std::chrono`'dur: bir sürenin birimi, saniyenin
katı ya da kesri olarak bir `std::ratio` türüyle belirtilir. Bölümün geri kalanı
`std::chrono`'yu anlatıyor.
