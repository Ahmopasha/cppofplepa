---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.4 Kopyalayan atama fonksiyonu"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++20)"
---

## 13.4 Kopyalayan atama fonksiyonu

Aynı türden nesneler birbirine atandığında çağrılır. Geri dönüş türü, zincirleme atamayı
mümkün kılmak için sınıfın kendisine referanstır:

<!-- kod-baglam
class Myclass {
public:
@kod@
};
-->
```cpp
Myclass& operator=(const Myclass& other);
```

<!-- kod-baglam
Myclass a, b, c;
-->
```cpp
a = b = c;      // zincirleme atama bu sayede çalışır
```
