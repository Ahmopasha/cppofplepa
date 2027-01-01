---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.3 `type_traits`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 5.3 `type_traits`

Standart kütüphanenin hazır meta fonksiyon koleksiyonudur. Üç gruba ayrılır.

**Tür sorgulayanlar** — sonucu `value` üzerinden verir. Çoğunda sonuç `bool`'dur;
`std::rank` ve `std::extent` gibi birkaçında `std::size_t`'dir.

<!-- kod: satir-satir -->
<!-- kod-baglam
struct Taban { };
struct Turemis : Taban { };
using T = Turemis;
using U = Taban;
bool ornek =
@kod@
;
-->
```cpp
std::is_integral<T>::value
std::is_pointer<T>::value
std::is_class<T>::value
std::is_same<T, U>::value
std::is_base_of<Taban, Turemis>::value
std::is_nothrow_move_constructible<T>::value
```

**Tür dönüştürenler** — `type` üzerinden tür döndürür.

<!-- kod: satir-satir -->
<!-- kod-baglam
using T = const int&;
using A = int;
using B = long;
constexpr bool kosul = true;
using Ornek =
@kod@
;
-->
```cpp
std::remove_reference<T>::type
std::remove_const<T>::type
std::decay<T>::type
std::conditional<kosul, A, B>::type
```

**Kısaltmalar.** Her sorgunun `_v` ekli değişken şablonu, her dönüşümün `_t` ekli eş isim
şablonu vardır (bkz. Kısım 4.10).

<!-- kod: satir-satir -->
<!-- kod-baglam
using T = const int&;
auto ornek = sizeof(
@kod@
);
-->
```cpp
std::is_integral_v<T>          // ::value yerine
std::remove_reference_t<T>     // ::type yerine
```

Yeni kodda kısaltmaları kullanın. Uzun biçimler C++11 dönemine aittir.

`std::decay`, argümanın değerle geçirilmesi hâlinde oluşacak türü verir: referanslık ile
üst düzey `const` ve `volatile` düşer; dizi türü öğe göstericisine, fonksiyon türü
fonksiyon göstericisine **çürür** (Cilt I Kısım 4.3). Cilt I Kısım 4.2'deki
`auto x = expr;` kalıbının meta fonksiyon karşılığıdır.
