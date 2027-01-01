---
cilt: "II — İleri"
kisim: "7 — Concepts"
baslik: "7.4 `requires` ifadesi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 7.4 `requires` ifadesi

**`requires` ifadesi** *(requires-expression)*, kısıtın kendisini yazmanın aracıdır.
`requires` cümlesiyle karıştırılmamalıdır: cümle kısıt **uygular**, ifade kısıt
**oluşturur.**

```cpp
template<typename T>
concept Toplanabilir = requires(T a, T b) {
    a + b;
};
```

Parantez içindeki değişkenler gerçek değildir; yalnızca gövdedeki ifadeleri yazabilmek
için vardır. Gövdedeki ifadeler **çalıştırılmaz**; yalnızca gövdede yazılan koşulların
sağlanıp sağlanmadığına bakılır. Koşullardan biri sağlanmıyorsa, örneğin bir ifade
geçersizse, `requires` ifadesinin değeri `false` olur. Geçersiz bir ifade ya da tür, ancak
geçersizlik şablon argümanları yerine konurken doğrudan bağlamda (Kısım 4.8) ortaya
çıkıyorsa `false` verir; şablon dışında yazılmışsa sentaks hatasıdır. Hiçbir argümanla
geçerli olamayacak biçimde yazılmışsa da program hatalıdır, ama derleyici bunu bildirmek
zorunda değildir.

Dört tür **gereklilik** *(requirement)* yazılabilir.

**Basit gereklilik** *(simple requirement)*. İfade geçerli olmalıdır.

<!-- kod-baglam
template<typename T>
concept Ornek =
@kod@
-->
```cpp
requires(T a) { a.func(); };
```

**Tür gerekliliği** *(type requirement)*. Belirtilen tür var olmalıdır.

<!-- kod-baglam
template<typename T>
concept Ornek =
@kod@
-->
```cpp
requires { typename T::value_type; };
```

**Bileşik gereklilik** *(compound requirement)*. İfade geçerli olmalıdır; `->` yazılmışsa
ifadenin `decltype((ifade))` türü (Kısım 1.1.4; ifade PR-Value değilse bu bir referans
türüdür) `->` sağındaki kavramı, bu tür ilk argüman olarak eklenmiş hâliyle sağlamalı,
`noexcept` yazılmışsa ifade hata gönderebilecek bir ifade olmamalıdır.

<!-- kod-baglam
template<typename T>
concept Ornek =
@kod@
-->
```cpp
requires(T a) {
    { a.size() } -> std::convertible_to<std::size_t>;
    { a.func() } noexcept;
};
```

Süslü parantez zorunludur ve `->` sağındaki, bir türü değil bir **kavramı** belirtir.

**İç içe gereklilik** *(nested requirement)*. Başka bir kısıtın sağlanmasını ister.

<!-- kod-baglam
template<typename T>
concept Ornek =
@kod@
-->
```cpp
requires(T a) {
    requires std::integral<T>;
    a + a;
};
```

İçerideki `requires` olmadan yazarsanız, gereklilik, `std::integral<T>` için yalnızca "bu
ifade geçerli mi" diye sorar ve **her zaman sağlanır**; değeri denetlenmez.
