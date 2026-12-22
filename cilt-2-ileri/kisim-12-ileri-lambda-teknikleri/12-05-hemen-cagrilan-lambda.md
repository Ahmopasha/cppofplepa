---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.5 Hemen çağrılan lambda"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 12.5 Hemen çağrılan lambda

Bir lambda, tanımlandığı yerde hemen çağrılabilir. Buna **hemen çağrılan lambda**
*(IIFE, immediately invoked function expression)* denir.

<!-- kod-baglam
#include <vector>
std::vector<int> olcumler();
-->
```cpp
const auto pozitif_toplam = [] {
    int t = 0;
    for (int x : olcumler())
        if (x > 0) t += x;
    return t;
}();                                  // sondaki () çağırıyor
```

Kullanım amacı, karmaşık mantıkla hesaplanan bir değeri **`const` olarak** tanımlamaktır.
Hesaplama birden çok deyim gerektiriyorsa, lambda olmadan ya ara değişkenler kapsamda
kalır ya da ayrı bir fonksiyon yazarsınız; hemen çağrılan lambda hesaplamayı ilk değer
ifadesinin içinde tutar. Hesaplama tek bir ifadeye sığıyorsa lambda gerekmez; koşula göre
seçim için koşul operatörü (`?:`) yeter.
