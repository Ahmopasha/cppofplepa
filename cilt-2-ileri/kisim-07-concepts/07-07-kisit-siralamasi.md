---
cilt: "II — İleri"
kisim: "7 — Concepts"
baslik: "7.7 Kısıt sıralaması"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 7.7 Kısıt sıralaması

İki *overload* öteki bütün ölçütlerde eşitse ve şablon parametre listeleri ile fonksiyon
parametre türleri eşdeğerse, **daha kısıtlı olan** seçilir. Kısıtlar arasındaki bu sıraya
**kısıt sıralaması** *(partial ordering by constraints)* denir. Bir kısıtın ötekini
içermesine **kapsama** *(subsumption)* denir.

```cpp
template<std::integral T>          void func(T);     // 1
template<std::signed_integral T>   void func(T);     // 2

func(5);        // 2 seçilir — std::signed_integral daha kısıtlı
```

Derleyici, kısıtları **atomik kısıtlara** *(atomic constraints)* ayırıp birinin diğerini
kapsayıp kapsamadığına bakar. `std::signed_integral`, tanımı gereği `std::integral`'i
içerdiği için daha kısıtlıdır.

Bu, C++20 öncesinde `std::enable_if` ile yapılan "en özel olanı seç" düzenlerinin yerini
alır ve onlardan farklı olarak derleyici tarafından anlaşılır.

**Sıralama, kısıtların aynı kaynaktan gelmesine dayanır.** İki atomik kısıt ancak kaynak
kodda aynı yerde yazılmış aynı ifadeden doğuyor ve eşdeğer şablon argümanlarına
eşleniyorsa özdeş sayılır; bu yüzden ortak kısıt bir kavram olarak adlandırılır.
`std::is_integral_v<T>` yazan bir kısıt ile `std::integral<T>` yazan bir kısıt arasında
sıralama kurulamaz. `requires std::is_integral_v<T>` yazan bir şablon ile
`requires std::is_integral_v<T> && std::is_signed_v<T>` yazan bir şablon arasında bile
ikincisi daha kısıtlı sayılmaz; `int` argümanlı bir çağrı çift anlamlıdır.
