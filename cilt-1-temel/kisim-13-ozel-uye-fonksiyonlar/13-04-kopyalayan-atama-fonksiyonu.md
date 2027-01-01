---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.4 Kopyalayan atama fonksiyonu"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 13.4 Kopyalayan atama fonksiyonu

Hayattaki bir nesneye aynı türden bir L-Value atandığında çağrılır (`const` olmayan bir
R-Value atandığında, varsa taşıyan atama fonksiyonu seçilir; Kısım 13.7). Geleneksel
olarak, zincirleme atamayı mümkün kılmak için geri dönüş türü sınıfın kendisine
referanstır ve gövde `return *this;` ile biter (Kısım 12.6). Bildirimi şöyledir:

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
