---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.6 `static_assert`"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 5.6 `static_assert`

Derleme zamanında bir koşulu denetler; sağlanmazsa derlemeyi durdurur. Koşulu çalışma
zamanında denetleyen `assert` makrosu Cilt I, Kısım 18.11'dedir.

```cpp
template<typename T>
class Kutu {
    static_assert(std::is_copy_constructible_v<T>,
                  "Kutu yalnızca kopyalanabilir türlerle kullanılabilir");
};
```

Mesajsız biçimi C++17'den beri geçerlidir:

```cpp
static_assert(sizeof(int) == 4);
```

Kazancı, hatanın **erken** ve **sizin seçtiğiniz bir mesajla** bildirilmesidir: koşul
sağlanmazsa program sentaks hatasıdır ve standart, tanı mesajının yazdığınız metni
içermesini önerir. Şablonun derinlerinde oluşan bir hatanın tanısının biçimini ise
standart belirtmez; asıl sebebi göstermeyebilir.

Bunun daha ileri ve daha okunabilir hâli C++20'nin kavramlarıdır: **Kısım 7.**
