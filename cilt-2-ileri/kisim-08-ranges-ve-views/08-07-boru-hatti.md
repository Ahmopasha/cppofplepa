---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.7 Boru hattı"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 8.7 Boru hattı

Uyumlandırıcılar `|` operatörüyle zincirlenir. Bir uyumlandırıcının ürettiği görünüm,
bir sonrakinin girdisi olur.

```cpp
auto sonuc = v
    | std::views::filter([](int x) { return x % 2 == 0; })
    | std::views::transform([](int x) { return x * x; })
    | std::views::take(3);

for (int x : sonuc)
    std::cout << x << ' ';
```

Okuma sırası soldan sağadır ve işlem sırasıyla aynıdır. Aynı işi eski STL ile yazmak
iki ara kap ve üç algoritma çağrısı gerektirirdi.

**Zincirin tamamı tek geçişte çalışır.** Ara kap oluşmaz; elemanlar zincirden teker teker
geçer, `std::views::filter`'ın elediği eleman sonraki adımlara ulaşmaz.
`std::views::take(3)` yüzünden de üç eleman üretilecek kadar iş yapılır. Ancak
`std::views::filter` gibi ilerlerken sonraki eşleşmeyi arayan bir görünümün üzerinde,
üçüncü elemandan sonraki ilerleme o görünümü bir sonraki eşleşmeye ya da sona kadar
götürür; yüklem o kadar elemanda da çalışır.
