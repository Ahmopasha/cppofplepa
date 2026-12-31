---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.1 Sınıf nedir"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.1 Sınıf nedir

Sınıf, veriyi ve o veri üzerinde çalışan fonksiyonları tek bir tür altında toplamanın
yoludur. Bir **kullanıcı tanımlı tür** *(user-defined type)* oluşturursunuz ve o türden
nesneler, yerleşik türlerden nesneler gibi kullanılır.

`class` ve `struct` ile tanımlanan sınıflar arasındaki tek fark **varsayılan erişim
belirleyicisidir** (Kısım 12.3):

```cpp
class  A { int x; };    // x private
struct B { int x; };    // x public
```

Kalıtımda da aynı ayrım geçerlidir; belirleyici olan türemiş sınıfın tanımında kullanılan
anahtar sözcüktür (Kısım 17.2). Sınıf tanımında bunların dışında farkları yoktur.
