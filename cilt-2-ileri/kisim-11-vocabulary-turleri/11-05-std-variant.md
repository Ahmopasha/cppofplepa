---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.5 `std::variant`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 11.5 `std::variant`

Belirtilen türlerden **tam olarak birini** tutar. Tür güvenli `union`'dır. İstisnası
şudur: tür değiştiren bir atama ya da `emplace` sırasında hata gönderilirse `std::variant`
hiçbir değer tutmayabilir; o durumda `valueless_by_exception()` doğru, `index()`
`std::variant_npos` döndürür.

```cpp
#include <variant>

std::variant<int, double, std::string> v;

v = 42;
v = 3.14;
v = "merhaba";

v.index();                    // hangi türün sırası
std::get<std::string>(v);     // yanlış türse std::bad_variant_access
std::get_if<int>(&v);         // yanlış türse nullptr
```

Erişimin asıl yolu `std::visit`'tir; bütün olasılıkları kapsamaya zorlar:

```cpp
std::visit([](const auto& deger) { std::cout << deger; }, v);
```

Dönüş türü belirtilmeden çağrılan `std::visit`'te **ziyaretçi** *(visitor)*, yani verilen
çağrılabilir nesne, her tür için çağrılabilir olmalı ve her türde aynı dönüş türünü
vermelidir; değilse sentaks hatasıdır. Genelleştirilmiş lambda (bkz. Kısım 12.4) bütün
türleri tek satırda karşılar; gövdesinin her türde geçerli olması ve aynı dönüş türünü
vermesi ise gerekir. Türlere göre farklı davranmak isterseniz *overload* edilmiş bir
çağrılabilir kullanılabilir (Kısım 14.4).

Kısım 6.13'te, `std::variant`'ın kalıtıma alternatif olduğu söylenmişti. Tür kümesi kapalı
ve önceden biliniyorsa, sanal gönderim yerine `std::visit` kullanılabilir. Değer
`std::variant` nesnesinin içinde tutulur, `std::variant` onun için dinamik bellek ayırmaz;
sınıflar sanal fonksiyon taşımadığı için yaygın gerçeklemedeki `vptr` maliyeti de ortadan
kalkar. Bedeli, yeni tür eklemenin `std::variant` bildirimine dokunmayı gerektirmesidir.
