---
cilt: "II — İleri"
kisim: "2 — Taşıma Semantiği ve Bildirim Kuralları"
baslik: "2.3 Kopyalanabilirlik ve taşınabilirlik tasarımı"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 2.3 Kopyalanabilirlik ve taşınabilirlik tasarımı

Tablodan iki yaygın tasarım doğrudan okunur.

**Ne kopyalanabilir ne taşınabilir:**

```cpp
class Myclass {
public:
    Myclass(const Myclass&) = delete;
    Myclass& operator=(const Myclass&) = delete;
};
```

Kopyalayan fonksiyonları bildirmek taşıyanları *not declared* yapar; ayrıca silmeye gerek
yoktur. `std::mutex` bu gruptadır.

**Kopyalanamaz ama taşınabilir.** Böyle türlere *move-only*, yani yalnızca taşınabilir tür
denir. `std::unique_ptr`, `std::thread` ve `std::unique_lock` *move-only*'dir.

```cpp
class Baglanti {
public:
    Baglanti() = default;
    Baglanti(const Baglanti&) = delete;
    Baglanti& operator=(const Baglanti&) = delete;
    Baglanti(Baglanti&&) noexcept = default;
    Baglanti& operator=(Baglanti&&) noexcept = default;
};
```

Taşıyan fonksiyonları bildirmek kopyalayanları zaten siler. Yine de `= delete` satırlarını
yazmak, kopyalamanın bilerek kapatıldığını okura gösterir.

*Move-only* bir nesne, değerle alan bir fonksiyona ancak taşınarak ya da orada
oluşturularak verilebilir:

```cpp
void kullan(Baglanti);

void f()
{
    Baglanti b;
    kullan(Baglanti{});               // parametre doğrudan oluşturulur
    kullan(std::move(b));             // parametre b'den taşınarak oluşturulur
    kullan(b);                        // sentaks hatası: kopyalayan kurucu işlev silinmiş
}
```

Kaplar *move-only* elemanlarla kullanılabilir; yalnızca kopyalama gerektiren işlemler
yapılamaz. Bunlardan biri `std::initializer_list` ile kurmaktır: listedeki
elemanlar `const` olduğu için kap onları taşıyamaz, kopyalaması gerekir. Elemanlar tek tek
eklenir:

```cpp
std::vector<std::unique_ptr<int>> v;  // v{std::make_unique<int>(1)} derlenemezdi
v.push_back(std::make_unique<int>(1));
auto p = std::make_unique<int>(2);
v.push_back(std::move(p));            // p artık boş
```

`std::sort`, `std::unique`, `std::remove` ve `std::remove_if` elemanları taşıyarak
çalışır, bu yüzden *move-only* elemanlarla da kullanılabilir. Son üçünün aralığın sonunda
bıraktığı elemanların kaynağı devralınmış olabilir (Kısım 2.5).
