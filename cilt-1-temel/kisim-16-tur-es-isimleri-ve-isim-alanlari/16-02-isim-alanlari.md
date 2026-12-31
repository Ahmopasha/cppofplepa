---
cilt: "I — Temel"
kisim: "16 — Tür Eş İsimleri ve İsim Alanları"
baslik: "16.2 İsim alanları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 16.2 İsim alanları

Büyük projelerde ve kütüphanelerde aynı ismin farklı anlamlarda kullanılması
kaçınılmazdır. **İsim alanı** *(namespace)*, isimleri gruplayarak çakışmayı önler.

```cpp
namespace grafik {
    class Nokta { /* ... */ };
    void ciz(const Nokta&);
}

grafik::Nokta n;
grafik::ciz(n);
```

İsim alanları iç içe yazılabilir. C++17 bunun için kısa bir yazım ekledi:

```cpp
namespace a::b::c { /* ... */ }      // C++17
```

Aynı isim alanı **birden fazla yerde açılabilir**; parçalar birleşir. Standart kütüphane
de bu şekilde, `std` isim alanını onlarca başlık dosyasına dağıtarak çalışır. Ama `std`'yi
siz açıp içine kendi bildirimlerinizi ekleyemezsiniz: standardın açıkça izin verdiği
durumlar dışında (ör. standardın yasaklamadığı bir sınıf şablonunu, şablonun gereklerine
uyarak kendi türünüz için özelleştirmek; Cilt II, Kısım 14.7) bu, tanımsız davranıştır.

İsim alanına **isim alanı eş ismi** *(namespace alias)* verilebilir:

<!-- kod-baglam
namespace grafik::ileri_seviye { }
-->
```cpp
namespace gfx = grafik::ileri_seviye;
```

Dosyanın en dış kapsamında, hiçbir isim alanının içinde olmadan bildirilen isimler
**global isim alanı** *(global namespace)* içindedir ve `::` ile nitelenebilir (bkz. Kısım
2.2). Yerel değişkenler ve sınıf üyeleri global isim alanında değildir.
