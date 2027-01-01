---
cilt: "I — Temel"
kisim: "6 — Sabitler"
baslik: "6.6 `constexpr` fonksiyonlar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 6.6 `constexpr` fonksiyonlar

`constexpr` olarak nitelenen bir fonksiyon **sabit ifadelerde (Kısım 6.5) de
çağrılabilir**: çağrı, argümanlarıyla birlikte sabit ifadenin koşullarına uyuyorsa
(başlıcaları aşağıda) sonucu da derleme zamanında hesaplanabilir.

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
ya da `consteval` olmayan bir fonksiyon çağrılamaz. Değeri çalışma zamanında belli olan
bir değişken de okunamaz; yukarıdaki `kare(n)` bu yüzden sabit ifade değildir. `constexpr`
bir fonksiyon sabit ifade içinde çağrıldığında ise o çağrıda yürütülen kodun
yapabilecekleri de sınırlıdır. Giriş-çıkış gibi çalışma zamanına ait işler yapılamaz.
C++20'den itibaren dinamik bellek de ayrılabilir, ama aynı sabit ifadenin
değerlendirilmesi bitmeden geri verilmelidir. Dilin tanımsız davranış saydığı bir işlemin
(Kısım 2.5), örneğin işaretli tamsayı taşmasının yapıldığı bir çağrı da sabit ifade
olamaz. Bu kuralın taşmayı kapsamayan dar istisnaları vardır; standart kütüphanenin
tanımsız bıraktığı işlemler için ise böyle bir güvence yoktur (ikisi için Cilt II,
Kısım 18.5).

Bu sınırların C++11'den C++23'e kadar nasıl gevşediği ve `consteval` ile `constinit`
anahtar sözcükleri: **Cilt II, Kısım 18.**
