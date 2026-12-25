---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.10 Dangling koruması"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 8.10 Dangling koruması

Geçici bir kaptan iteratör döndürmek tehlikelidir; kap yok olduğunda geriye bir
**dangling iterator**, yani elemanı artık var olmayan bir iteratör kalır. Ranges bunu tür
sisteminde yakalar.

```cpp
auto it = std::ranges::find(std::vector{1, 2, 3}, 2);
// it'in türü std::ranges::dangling
*it;                                     // sentaks hatası
```

Geçici bir aralık geçirdiğinizde algoritma, iteratör yerine `std::ranges::dangling`
türünden bir nesne döndürür. Onu kullanmaya çalışmak **derleme zamanında** yakalanır.

İstisnası **ödünç aralıklardır** *(borrowed range)*: `std::string_view`, `std::span` ve
`std::ranges::subrange` gibi türlerde nesnenin yok olması iteratörleri geçersiz kılmaz;
iteratörlerin gösterilen veriye ya da başka nesnelere bağlılığı ise sürer (Kısım 11.2). Bu
türler `std::ranges::enable_borrowed_range` ile işaretlenmiştir. Belirleyici olan bu
işarettir; sahiplenmemek tek başına yetmez. `std::ranges::filter_view`, veriyi
sahiplenmediğinde bile (ör. L-Value bir kap üzerine kurulduğunda), iteratörleri görünümün
kendisine bağlı olduğu için ödünç aralık değildir.
