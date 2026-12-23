---
cilt: "I — Temel"
kisim: "6 — Sabitler"
baslik: "6.6 `constexpr` fonksiyonlar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 6.6 `constexpr` fonksiyonlar

Bir fonksiyon `constexpr` olarak nitelenirse, **argümanları derleme zamanında biliniyorsa
sonucu da derleme zamanında hesaplanabilir** demektir.

<!-- kod-baglam
int oku();
-->
```cpp
constexpr int kare(int x) { return x * x; }

constexpr int a = kare(5);     // derleme zamanında hesaplanır
int n = oku();
int b = kare(n);               // çalışma zamanında çalışır
```

Aynı fonksiyon her iki şekilde de kullanılabilir. `constexpr`, "her zaman derleme
zamanında çalış" demek değil, "gerekirse çalışabil" demektir.

`constexpr` fonksiyonlar örtülü olarak `inline`'dır (bkz. Kısım 11.3).

**Sabit ifadede neler yapılamaz?** Sabit ifadenin değerlendirilmesi sırasında `constexpr`
ya da `consteval` olmayan bir fonksiyon çağrılamaz. `constexpr` bir fonksiyon sabit ifade
içinde çağrıldığında ise o çağrıda yürütülen kodun yapabilecekleri de sınırlıdır.
Giriş-çıkış gibi çalışma zamanına ait işler yapılamaz. C++20'den itibaren dinamik bellek
de ayrılabilir, ama aynı sabit ifadenin değerlendirilmesi bitmeden geri verilmelidir.
Tanımsız davranış (Kısım 2.5) içeren bir çağrı da sabit ifade olamaz (Cilt II, Kısım
18.5).

Bu sınırların C++11'den C++23'e kadar nasıl gevşediği ve `consteval` ile `constinit`
anahtar sözcükleri: **Cilt II, Kısım 18.**
