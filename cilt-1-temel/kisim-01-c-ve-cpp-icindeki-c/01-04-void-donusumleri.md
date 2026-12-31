---
cilt: "I — Temel"
kisim: "1 — C ve C++ İçindeki C"
baslik: "1.4 `void*` dönüşümleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 1.4 `void*` dönüşümleri

C'de `void*` türünden herhangi bir nesne göstericisine örtülü dönüşüm vardır. C++'ta
yoktur.

<!-- kod: c -->
```cpp
void* vp = malloc(100);
int* p = vp;                        // C'de geçerli, C++'ta sentaks hatası
int* q = static_cast<int*>(vp);     // C++'ta doğrusu (bkz. Kısım 10.2)
```

Bu, `malloc` kullanan C kodunun C++'ta derlenmemesinin sık görülen sebeplerindendir.
