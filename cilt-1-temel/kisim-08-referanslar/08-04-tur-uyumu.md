---
cilt: "I — Temel"
kisim: "8 — Referanslar"
baslik: "8.4 Tür uyumu"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 8.4 Tür uyumu

Referansın nesneye doğrudan bağlanabilmesi için türler uyumlu olmalıdır: aynı tür ya da
türemiş sınıftan bir nesne için taban sınıf türü (bkz. Kısım 17); her ikisinde de
referansa `const` eklenebilir, bağlanan ifadenin `const` niteliği ise (nesnenin kendisi
`const` olmasa bile) düşürülemez; düşürmek geçici nesne oluşturmaz, sentaks hatasıdır.
Türler uyumluysa ve referans o ifadenin değer kategorisine bağlanabiliyorsa (Kısım 2.4.5)
nesneye doğrudan bağlanır; bit alanlarına (Kısım 12.11) ise doğrudan bağlanılamaz. Türler
uyumlu olduğu hâlde değer kategorisi uymuyorsa (ör. `int` türünden bir değişkene `int&&`
bağlamak) geçici nesne oluşturulmaz, sentaks hatasıdır. Türler uyumlu değilse:

```cpp
int ival = 100;

double& dr = ival;         // sentaks hatası
const double& cdr = ival;  // geçerli
```

İkincisinin neden geçerli olduğu 8.3'ten çıkar: derleyici `ival`'den bir `double` geçici
nesnesi üretip referansı ona bağlar. Bu da `T&`'nin, yani `const` olmayan L-Value
referansın neden aynı şeyi yapamadığını açıklar: `dr = 5.0;` yazsaydınız geçici nesneyi
değiştirmiş olurdunuz, `ival` etkilenmezdi. Dil, sessizce yanlış çalışacak bu koda izin
vermez. (`double&& rr = ival;` ise geçerlidir; `rr` de `ival`'e değil, ondan üretilen
geçici nesneye bağlanır.)

Benzer biçimde, `const` bir nesneyi `const` olmayan bir referansa bağlayamazsınız:

```cpp
const int cx = 5;
int& r = cx;         // sentaks hatası — cx'in const'luğu delinirdi
const int& cr = cx;  // geçerli
```
