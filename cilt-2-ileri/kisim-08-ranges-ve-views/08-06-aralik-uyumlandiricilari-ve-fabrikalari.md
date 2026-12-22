---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.6 Aralık uyumlandırıcıları ve fabrikaları"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 8.6 Aralık uyumlandırıcıları ve fabrikaları

**Aralık uyumlandırıcısı** *(range adaptor)*, bir aralık alıp yeni bir görünüm üreten
fonksiyon nesnesidir. **Aralık fabrikası** *(range factory)* ise girdi olarak aralık
almadan görünüm üretir.

Sık kullanılan uyumlandırıcılar:

| Uyumlandırıcı | Ne yapar |
|---|---|
| `std::views::filter` | Yüklemi sağlayan elemanları geçirir |
| `std::views::transform` | Her elemana fonksiyon uygular |
| `std::views::take` | İlk `n` elemanı alır |
| `std::views::take_while` | Yüklem bozulana kadar alır |
| `std::views::drop` | İlk `n` elemanı atlar |
| `std::views::reverse` | Ters sırayla dolaşır |
| `std::views::join` | İç içe aralıkları düzleştirir |
| `std::views::split` | Ayırıcıya göre böler |
| `std::views::keys` / `std::views::values` | Çiftlerin ilk veya ikinci öğesi |
| `std::views::elements<N>` | Demetlerin `N`. öğesi |

Fabrikalar:

| Fabrika | Ne üretir |
|---|---|
| `std::views::iota` | Artan sayı dizisi; ikinci argüman verilmezse sonsuz |
| `std::views::empty` | Boş aralık |
| `std::views::single` | Tek elemanlı aralık |
| `std::views::istream` | Akımdan okunan aralık |

C++23 birkaçını daha ekledi: `std::views::stride` (belirli aralıklarla atlar),
`std::views::chunk` (parçalara böler), `std::views::zip` (birden fazla aralığı eşler),
`std::views::enumerate` (sıra numarasıyla eşler).

> **Standart Notu — C++23**
> **C++23 öncesi:** `std::views::stride`, `std::views::chunk`, `std::views::zip` ve
> `std::views::enumerate` yoktur.
> **C++23 ile:** Bunlar standart kütüphaneye eklendi.
