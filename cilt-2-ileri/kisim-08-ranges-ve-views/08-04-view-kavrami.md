---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.4 `view` kavramı"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 8.4 `view` kavramı

**Görünüm** *(view)*, `std::ranges::enable_view` ile görünüm olarak işaretlenmiş,
`std::movable` kavramını sağlayan, taşıyarak kurulması (kopyalanabiliyorsa kopyalayarak
kurulması da) sabit zamanlı olan bir aralıktır. Görünümlerin çoğu veriyi sahiplenmez,
üzerinde durduğu aralığa bakar. `std::ranges::single_view` (Kısım 8.6) ve
`std::ranges::owning_view` (Kısım 8.5) gibi veriyi sahiplenen görünümler de vardır.

Kısım 11.2 ve 11.3'teki `std::string_view` ve `std::span` da birer görünümdür. Aralık
uyumlandırıcılarının (Kısım 8.6) ürettiği görünümler ise bir **dönüşüm** de uygulayabilir.

```cpp
std::vector<int> v{1, 2, 3, 4, 5};

auto ciftler = v | std::views::filter([](int x) { return x % 2 == 0; });
```

`ciftler` yeni bir kap değildir. Hiçbir bellek ayrılmaz, hiçbir eleman kopyalanmaz.
Üzerinde dolaşıldığında, `v`'nin elemanları teker teker süzgeçten geçirilir.
