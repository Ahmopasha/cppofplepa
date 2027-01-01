---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.1 Meta fonksiyon kavramı"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 5.1 Meta fonksiyon kavramı

Sıradan bir fonksiyon değer alır, değer döndürür. **Meta fonksiyon** *(metafunction)* tür
alır, tür veya değer döndürür. Çalıştığı yer çalışma zamanı değil, derleme zamanıdır.

C++'ta meta fonksiyon diye ayrı bir dil öğesi yoktur; sınıf şablonları bu amaçla
kullanılır. Sonuç, sınıfın bir üyesi olarak sunulur.

```cpp
template<typename T>
struct KaldirConst { using type = T; };

template<typename T>
struct KaldirConst<const T> { using type = T; };     // kısmi özelleştirme

KaldirConst<const int>::type x;      // int
```

Bu örnek Kısım 4.4'teki kısmi özelleştirmeye dayanır: `const` bir türde özelleştirme,
ötekilerde asıl şablon seçilir ve seçilenin `type` üyesi okunur.

Tür döndüren meta fonksiyonlarda sonuç `type`, değer döndürenlerde `value` adıyla sunulur.
Bu bir dil kuralı değil, standart kütüphanenin yerleştirdiği bir sözleşmedir.
