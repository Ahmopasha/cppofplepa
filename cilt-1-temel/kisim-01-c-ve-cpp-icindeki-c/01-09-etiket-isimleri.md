---
cilt: "I — Temel"
kisim: "1 — C ve C++ İçindeki C"
baslik: "1.9 Etiket isimleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 1.9 Etiket isimleri

C'de `struct`, `union` ve `enum` isimlerine **etiket** *(tag)* denir. Etiketler ayrı bir
isim uzayındadır ve kullanırken anahtar sözcüğü tekrarlamak gerekir. (`goto` hedefi olan
etiketle, *label*, karıştırmayın.)

```c
struct Nokta { int x, y; };
struct Nokta n;        // C'de "struct" zorunlu
```

C++'ta tür ismi doğrudan kullanılır:

<!-- kod-baglam
struct Nokta { int x, y; };
-->
```cpp
Nokta n;               // C++'ta yeterli
```

Bu yüzden C kodunda sık görülen `typedef struct Nokta Nokta;` yazımı C++'ta gereksizdir.
