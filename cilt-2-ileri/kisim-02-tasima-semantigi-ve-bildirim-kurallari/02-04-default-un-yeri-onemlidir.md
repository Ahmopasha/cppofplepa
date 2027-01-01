---
cilt: "II — İleri"
kisim: "2 — Taşıma Semantiği ve Bildirim Kuralları"
baslik: "2.4 `= default`'un yeri önemlidir"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 2.4 `= default`'un yeri önemlidir

Özel üye fonksiyonların bazıları **trivial**'dır. Bir fonksiyonun *trivial* olabilmesi için
kendisi kullanıcının sağladığı bir fonksiyon olmamalı, taban sınıflar ve sınıf türünden
(ya da böyle bir türün dizisi olan) statik olmayan veri elemanları için seçilen
fonksiyonlar da *trivial* olmalıdır. Başka koşullar da vardır; örneğin sanal fonksiyonu olan
bir sınıfın kurucuları *trivial* olamaz.

`= default`'u sınıf tanımı içinde, fonksiyonun **ilk bildiriminde** yazarsanız fonksiyon
kullanıcının sağladığı sayılmaz; öteki koşullar da sağlanıyorsa *trivial* olur. Sınıf
dışında yazarsanız kullanıcının sağladığı sayılır ve *trivial* olamaz.

```cpp
class A { public: A() = default; };        // trivial kalır

class B { public: B(); };
B::B() = default;                           // trivial DEĞİL
```

Fark, özellik sorgularına ve dolayısıyla kütüphanelerin seçtiği kod yollarına yansır.
Örnekteki fark varsayılan kurucudadır: `std::is_trivially_default_constructible_v<A>`
doğru, `std::is_trivially_default_constructible_v<B>` yanlıştır.
`std::is_trivially_copyable` ise varsayılan kurucuya bakmaz; kopyalayan ya da taşıyan
fonksiyonlardan biri veya sonlandırıcı sınıf dışında `= default` yapıldığında yanlış olur.
Görünürde aynı olan iki yazımın farklı sonuç vermesi, şablon kodu yazarken karşınıza
çıkar.
