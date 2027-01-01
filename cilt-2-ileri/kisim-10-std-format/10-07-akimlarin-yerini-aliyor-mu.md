---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.7 Akımların yerini alıyor mu"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 10.7 Akımların yerini alıyor mu

Tamamen değil. `std::format` **çıktı biçimlendirmesini** devralır; akımların diğer iki
görevi yerinde kalır.

| İş | Araç |
|---|---|
| Çıktı biçimlendirme | `std::format` / `std::print` |
| Girdi ayrıştırma | Akımlar (`>>`, `std::getline`) |
| Dosya ve bellek üzerinde akım soyutlaması | Akımlar |

Cilt I Kısım 26.1'deki hiyerarşi hâlâ geçerli ve `std::ostream&` parametreli fonksiyon
yazma alışkanlığı da öyle. `std::print` ve `std::println`'in (Kısım 10.6), çıktının
gideceği yeri ilk argüman olarak alan biçimleri de vardır: C akımı için `std::FILE*`
alanlar `<print>`'te, `std::ostream&` alanlar `<ostream>`'dadır:

<!-- kod-baglam
std::ofstream dosya_akimi;
int x = 0;
-->
```cpp
std::print(dosya_akimi, "{}\n", x);
```

> **Standart Notu — C++20**
> **C++20 öncesi:** Biçimlendirme için ya tür güvenli olmayan `std::printf`, ya
> ayrıntılı ve çoğu kalıcı durum taşıyan akım manipülatörleri kullanılırdı.
> `std::printf` kullanıcı tanımlı türler için genişletilemez.
> **C++20 ile:** `std::format` kısa, tür güvenli ve genişletilebilir bir üçüncü yol
> sunar. Biçim dizgisi derleme zamanında denetlenir.
> **Neden değişti:** C++'ın iki standart biçimlendirme aracı vardı. Akımlar güvenlik ve
> genişletilebilirlik için genellikle önerilse de `std::printf`'in tartışmaya açık olsa
> da daha doğal bir çağrı biçimi, iletinin argümanlardan ayrı yazılması ve çoğu zaman
> daha kısa kaynak ve ikili kod gibi üstünlükleri vardı; `std::format`, `std::printf`
> ailesine güvenli ve genişletilebilir bir seçenek olarak, akımları tamamlamak üzere
> önerildi.
