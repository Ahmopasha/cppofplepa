---
cilt: "I — Temel"
kisim: "11 — `inline`"
baslik: "11.3 Örtülü olarak `inline` olanlar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 11.3 Örtülü olarak `inline` olanlar

Bazı durumlarda anahtar sözcüğü yazmanıza gerek kalmaz; başlıcaları şunlardır.

**Sınıf bloğu içinde tanımlanan üye fonksiyonlar.** Sınıflar Kısım 12'de anlatılır. Sınıf
tanımı genellikle başlık dosyasında durur ve her yere dahil edilir; sınıf bloğu içinde
tanımlanan üye fonksiyonlar örtülü olarak `inline`'dır (adlandırılmış bir modüle bağlı
sınıflar dışında).

```cpp
class Myclass {
public:
    int get() const { return x; }    // örtülü inline
private:
    int x;
};
```

**Derleyicinin yazdığı özel üye fonksiyonlar.** Kısım 13'teki altı fonksiyonun örtülü
olarak bildirilen hâlleri `inline`'dır.

**`constexpr` ve `consteval` fonksiyonlar.** Kısım 6.6'daki bu **belirteçlerle**
*(specifier)* bildirilen fonksiyonlar örtülü olarak `inline`'dır.
