---
cilt: "I — Temel"
kisim: "0 — C++'a Giriş"
baslik: "0.2 Standartlar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 0.2 Standartlar

C++ bir şirketin ürünü değil, ISO tarafından standartlaştırılan bir dildir. Standart
2011'den beri üç yılda bir yenilenir.

| Standart | Öne çıkanlar |
|------------------|---------------------------------------------------------------------|
| C++98 / C++03 | İlk standart; STL *(Standard Template Library)*, şablonlar *(templates)*, exception |
| **C++11** | `auto`, lambda, taşıma semantiği *(move semantics)*, akıllı göstericiler *(smart pointers)*, `nullptr`, `enum class` |
| C++14 | Küçük düzeltmeler, `decltype(auto)`, genelleştirilmiş lambda *(generic lambda)* |
| **C++17** | Zorunlu kopyalama eliminasyonu *(copy elision)*, `std::optional`, `std::variant`, `std::string_view`, yapısal bağlama *(structured binding)* |
| C++20 | Concepts, ranges, coroutines, modüller *(modules)*, `std::format` |
| C++23 | Küçük eklemeler, kütüphane genişlemeleri |

Tablo özellikleri yalnızca adlarıyla anıyor; kitapta yer alanlar kendi bölümlerinde
anlatılıyor. C++11 ve C++17 kalın yazıldı, çünkü dilin yazılma biçimini en çok değiştiren
ikisi onlardır. "Modern C++" ifadesi genellikle C++11 ve sonrasını kasteder.

Bu kitapta, davranışın bir standartla değiştiği ya da eski yöntemin hâlâ yaygın olduğu
başlıca yerler ile C++23 ile gelen özelliklerin asıl anlatıldığı yerler **Standart Notu**
kutusuyla belirtilir.
