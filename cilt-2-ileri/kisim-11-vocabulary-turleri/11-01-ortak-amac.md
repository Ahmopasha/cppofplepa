---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.1 Ortak amaç"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 11.1 Ortak amaç

Bu bölümdeki türlerin ortak yanı, **arayüzlerde ortak bir kelime dağarcığı**
oluşturmalarıdır. İngilizcede bunlara **vocabulary types** denmesinin sebebi budur.

Her proje kendi "isteğe bağlı değer" veya "şu türlerden biri" sınıfını yazarsa, iki
kütüphane bir araya geldiğinde birbirine dönüştürme kodu gerekir. Standart kütüphanenin
bu türleri sunması, arayüzlerin ortak bir dilde konuşmasını sağlar.

Çoğu iki gruba ayrılır. **Görünüm türleri** (`std::string_view`, `std::span`,
`std::mdspan`) sahiplenmeden gösterir. **Sarmalayıcı türler** (`std::optional`,
`std::variant`, `std::any`, `std::expected`) değerin sahibidir. Bunlardan `std::mdspan`
(Kısım 11.10) ile `std::expected` (Kısım 11.9) C++23 ile geldi. Baytlarla çalışmak için
kullanılan `std::byte` ve `std::endian` bu iki grubun dışındadır.
