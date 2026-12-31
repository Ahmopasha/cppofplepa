---
cilt: "I — Temel"
kisim: "6 — Sabitler"
baslik: "6.3 Göstericilerde `const`un iki yeri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 6.3 Göstericilerde `const`un iki yeri

`const` anahtar sözcüğünün gösterici bildirimlerindeki yeri anlamı değiştirir.

```cpp
int x = 5;

const int* p1 = &x;         // *p1 değiştirilemez, p1 başkasını gösterebilir
int* const p2 = &x;         // p2 başkasını gösteremez, *p2 değiştirilebilir
const int* const p3 = &x;   // ne p3 ne *p3 değiştirilebilir
```

`const int*` yazmak, gösterilen nesneyi `const` yapmaz; yalnızca nesnenin **o gösterici
üzerinden** değiştirilmesini engeller. Örnekteki `x` `const` değildir ve `x = 1;`
geçerlidir.

Okuma kuralı: `const`, kendisinden hemen soldaki şeyi niteler; solunda bir şey yoksa
sağındakini niteler.

Kendisi `const` olan göstericiye ilk değer vermek zorunludur ve sonradan başka bir
nesneye yönlendirilemez; bu yönüyle referansa benzer.
