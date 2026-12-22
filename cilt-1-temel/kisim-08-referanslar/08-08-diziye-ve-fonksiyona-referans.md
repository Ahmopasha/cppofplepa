---
cilt: "I — Temel"
kisim: "8 — Referanslar"
baslik: "8.8 Diziye ve fonksiyona referans"
kaynak: "ders notları"
son_kontrol: "2026-10 (C++20)"
---

## 8.8 Diziye ve fonksiyona referans

Referans yalnızca sıradan nesnelere bağlanmaz.

```cpp
int a[5]{};
int (&ra)[5] = a;        // diziye referans — boyut türün parçası

void foo(int);
void (&rf)(int) = foo;   // fonksiyona referans
rf(10);                  // foo(10) çağrılır
```

Diziye referans, dizinin boyutunu tür bilgisi olarak koruduğu için göstericiye
dönüşmenin bilgi kaybını önler. İkisi de günlük kodda sık kullanılmaz; şablon yazarken
karşınıza çıkar.
