---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.5 `std::declval`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 5.5 `std::declval`

Bir türden nesne **oluşturmadan**, o türden bir ifadeye sahipmiş gibi davranmayı sağlar.

```cpp
template<typename T>
std::add_rvalue_reference_t<T> declval() noexcept;  // yalnızca değerlendirilmeyen bağlamda
```

Yalnızca **değerlendirilmeyen bağlamlarda** *(unevaluated operand)* kullanılır: böyle bir
yerde ifadenin yalnızca türüne ve özelliklerine bakılır, ifade çalıştırılmaz. `decltype`
ve `sizeof` operandları böyle bağlamlardır. Değerlendirilmeyen bir bağlam dışında
kullanılırsa program sentaks hatasıdır; bu yüzden tanımına ihtiyaç duyulmaz.

Çözdüğü problem şudur: bir fonksiyonun geri dönüş türünü sormak istiyorsunuz ama o
fonksiyonu çağırabilmek için bir nesneye ihtiyacınız var; nesneyi oluşturmak için de
kurucu işleve. Sınıfın varsayılan kurucu işlevi yoksa sıkışırsınız.

```cpp
template<typename T>
using SonucTuru = decltype(std::declval<T>().func());
```

`std::declval<T>()` gerçekte hiçbir nesne üretmez; `T` referans değilse derleyiciye "farz
et ki elimde `T` türünden bir ifade var" der. `T` bir nesne türüyse ifade bir X-Value'dur
(Kısım 1.1.3).

Dönüş türünün değer değil referans olması kasıtlıdır: diziler ve fonksiyonlar değerle
döndürülemez. `std::add_rvalue_reference_t`, `T` L-Value referanssa referans çökmesiyle
(Kısım 1.2.2) L-Value referans, `void` ise `void` verir; böylece `std::declval<int&>()`
bir L-Value olur, `std::declval<void>()` da yazılabilir.
