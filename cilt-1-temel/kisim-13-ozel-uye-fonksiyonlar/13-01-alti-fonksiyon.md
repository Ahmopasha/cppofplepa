---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.1 Altı fonksiyon"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 13.1 Altı fonksiyon

Her sınıf için siz bildirmediğinizde derleyicinin örtülü olarak bildirebileceği altı üye
fonksiyon vardır; bunlara **özel üye fonksiyonlar** *(special member functions)* denir:

| Fonksiyon | Ne zaman devreye girer |
|---|---|
| Varsayılan kurucu işlev | Argümansız nesne oluşturulurken |
| Sonlandırıcı işlev | Nesnenin hayatı biterken |
| **Kopyalayan kurucu işlev** *(copy constructor)* | Aynı türden bir nesneden **hayata gelirken** |
| **Kopyalayan atama fonksiyonu** *(copy assignment operator)* | Hayattaki bir nesneye aynı türden atama yapılırken |
| Taşıyan kurucu işlev | Kaynağı devralınacak bir nesneden hayata gelirken |
| Taşıyan atama fonksiyonu | Hayattaki bir nesneye kaynak devralınarak atanırken |

Kurucu ile atama arasındaki ayrım sürekli karıştırılır. Ölçüt tektir: **nesne o anda
hayata mı geliyor, yoksa zaten hayatta mı?**

```cpp
Myclass a;
Myclass b = a;      // b hayata geliyor    → kopyalayan kurucu
Myclass c;
c = a;              // c zaten hayatta     → kopyalayan atama
```
