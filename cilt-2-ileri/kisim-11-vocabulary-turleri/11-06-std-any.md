---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.6 `std::any`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 11.6 `std::any`

Kopyalanabilir **herhangi bir türü** tutar. `std::variant`'tan farkı, tür kümesinin
önceden belirtilmemesidir.

```cpp
#include <any>

std::any a = 42;
a = std::string{"merhaba"};

std::any_cast<std::string>(a);      // yanlış türse std::bad_any_cast
a.type();                           // std::type_info
a.has_value();
```

Tür bilgisi çalışma zamanında taşınır; bu, RTTI'ye dayanır (bkz. Cilt I Kısım 19).
`std::any`, tuttuğu değer için dinamik bellek ayırabilir.

`std::variant` ile karşılaştırması: `std::variant` kapalı bir tür kümesinden bir değer
tutar; olası türler derleme zamanında bilinir ve `std::visit` hepsinin ele alınmasını
zorunlu kılar. `std::any`'de tür kümesi açıktır; doğru türle erişilip erişilmediği
yalnızca çalışma zamanında anlaşılır. İkisinin hızını standart belirtmez. Hangi türlerin
geleceğini biliyorsanız `std::variant` kullanın.

`std::any` en çok eklenti mimarilerinde ve tür bilgisinin gerçekten önceden bilinemediği
yerlerde yararlıdır. İhtiyacınız olmadığı hâlde kullanmak, tür sistemini devre dışı
bırakmak demektir.
