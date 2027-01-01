---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.1 Çözdüğü problem"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 10.1 Çözdüğü problem

Cilt I Kısım 26.8'de, akım mekanizmasının ayrıntılı olduğu ve manipülatörlerin kalıcı
olmasının hata kaynağı olduğu söylenmişti. C++ biçimlendirme için iki mirasa sahiptir ve
ikisinin de kendine göre sorunları vardır.

**C'den gelen `std::printf` ailesi.** Kısa ve okunaklıdır, ama **tür güvenli değildir.**
**Biçim dizgisi** *(format string)* ile argümanların türleri arasındaki uyum denetlenmez;
uyumsuzluk tanımsız davranıştır; tanı gerekmez. Kullanıcı tanımlı türler için de
genişletilemez.

```cpp
std::printf("%d\n", 3.14);      // tanımsız davranış; tanı gerekmez
```

**Akımlar.** Tür güvenlidir ve genişletilebilir, ama ayrıntılıdır ve biçim ayarlarının
çoğu kalıcıdır: `std::fixed` ya da `std::setprecision` sonraki yazımları da etkiler.
İstisnası alan genişliğidir; `std::setw` yalnızca bir sonraki yazımı etkiler (Cilt I Kısım
26.4).

```cpp
std::cout << std::setw(10) << std::fixed << std::setprecision(2) << x << '\n';
```

C++20'nin `std::format` kütüphanesi ikisinin üstünlüklerini birleştirir: `std::printf`
kadar kısa, akımlar kadar tür güvenli ve genişletilebilir.

<!-- kod-baglam
double x = 3.14159;
-->
```cpp
#include <format>

std::cout << std::format("{:10.2f}\n", x);
```
