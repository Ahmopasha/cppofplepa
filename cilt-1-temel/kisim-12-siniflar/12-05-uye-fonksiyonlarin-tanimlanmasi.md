---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.5 Üye fonksiyonların tanımlanması"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++20)"
---

## 12.5 Üye fonksiyonların tanımlanması

Üye fonksiyon iki yerde tanımlanabilir. Sınıf bloğu içinde tanımlanırsa
**örtülü olarak `inline`** olur (adlandırılmış bir modüle bağlı sınıflar dışında, Kısım
11.3).

```cpp
class Myclass {
public:
    void f1() { /* ... */ }     // sınıf içinde — örtülü inline
    void f2();                  // bildirim
};

void Myclass::f2() { /* ... */ }    // sınıf dışında
```

Sınıf bloğunda bildirimi yapılmamış bir fonksiyonun tanımını yapamazsınız. Genel uygulama,
bildirimlerin başlık dosyasında, tanımların kaynak dosyada olmasıdır.
