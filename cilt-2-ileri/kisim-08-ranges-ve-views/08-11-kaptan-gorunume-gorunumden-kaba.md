---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.11 Kaptan görünüme, görünümden kaba"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20", "Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 8.11 Kaptan görünüme, görünümden kaba

Zincirin sonunda gerçek bir kap istiyorsanız C++20'de bunun için genel amaçlı, hazır bir
dönüştürme aracı yoktur; görünümün iteratör ve *sentinel* türleri farklı olsa da çalışan
bir yol, elemanları kopyalamaktır:

<!-- kod-baglam
std::vector<int> v{1, 2, 3};
auto g = v | std::views::take(2);
-->
```cpp
std::vector<int> sonuc;
std::ranges::copy(g, std::back_inserter(sonuc));
```

C++23 bunu tek çağrıya indirdi:

<!-- kod-baglam
std::vector<int> v{1, 2, 3};
auto g = v | std::views::take(2);
-->
```cpp
auto sonuc = g | std::ranges::to<std::vector>();
```

> **Standart Notu — C++23**
> **C++23 öncesi:** `std::ranges::to` yoktur; C++20'de kap, yukarıdaki `std::ranges::copy`
> çözümündeki gibi elle doldurulabilir.
> **C++23 ile:** Zincirin sonuç kabı tek çağrıyla oluşturulur.

> **Standart Notu — C++20**
> **C++20 öncesi:** Algoritmalar iteratör çiftiyle çağrılırdı; kabın tamamı üzerinde
> çalışmak için her seferinde `begin()` ve `end()` yazılırdı. Kaynağı değiştirmeden
> uygulanan ve birbirinin ürettiği elemanları kullanan işlemler çoğu zaman ara kap
> gerektirirdi. Farklı kaplardan iteratör geçirmek derleme zamanında yakalanamazdı.
> **C++20 ile:** `std::ranges` altındaki algoritmaların çoğu aralığın kendisini de alır.
> Görünümler tembel çalışır ve zincirlenebilir; ara kap oluşmaz. Aralığın kendisi
> geçirildiğinde farklı kaplardan iteratör geçirme hatası yapılamaz.
> **Neden değişti:** İteratör çifti soyutlaması, iki iteratörün aynı kaba ait olduğunu tür
> sisteminde ifade edemiyordu. Aralık, o bilgiyi tek nesnede taşır.
