---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.7 Karma fonksiyonunu özelleştirme"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 14.7 Karma fonksiyonunu özelleştirme

Kendi sınıf türünüzü `std::unordered_map` (bkz. Cilt I Kısım 23.4) anahtarı yapmanın iki
yolu vardır: `std::hash` şablonunu o tür için özelleştirmek ya da kabın şablon argümanı
olarak kendi karma türünüzü vermek. Kap, karma türü verilmezse `std::hash`'i kullanır.
Numaralandırma türleri için `std::hash` hazırdır; özelleştirme gerekmez.

```cpp
struct Nokta { int x, y; bool operator==(const Nokta&) const = default; };

template<>
struct std::hash<Nokta> {
    std::size_t operator()(const Nokta& n) const noexcept
    {
        return std::hash<int>{}(n.x) ^ (std::hash<int>{}(n.y) << 1);
    }
};
```

Standart kütüphanenin bir sınıf şablonunu özelleştirmek, açıkça yasaklanmadıkça
serbesttir; yeter ki özelleştirme bir **program tanımlı türe** *(program-defined type)*,
yani standart kütüphanenin ya da gerçeklemenin tanımlamadığı bir sınıf ya da
numaralandırma türüne bağlı olsun ve asıl şablonun gereklerini karşılasın.
`std::hash<Nokta>` bu koşulları sağlar. Bu izin sınıf şablonları içindir. Standart
kütüphanenin değişken şablonları yalnızca belirtimlerinde açıkça izin verilmişse
özelleştirilebilir (ör. `std::ranges::enable_view`, Kısım 8.4); aksi hâlde davranış
tanımsızdır. Standart kütüphanenin fonksiyon şablonlarını özelleştirmek de tanımsız
davranıştır; örneğin `std::swap`'i özelleştirmek yerine türün kendi isim alanında bir
`swap` *overload*'u yazılır ve `swap` nitelenmeden çağrılır (bkz. Kısım 14.4).

> **Standart Notu — C++20**
> **C++20 öncesi:** Koşulları sağlayan her standart kütüphane şablonu, fonksiyon
> şablonları da (ör. `std::swap`) dahil, kullanıcı tanımlı bir türe bağlı olarak
> özelleştirilebilirdi.
> **C++20 ile:** Genel izin yalnızca sınıf şablonları içindir. Standart kütüphanenin
> fonksiyon şablonlarını ve açıkça izin verilmeyen değişken şablonlarını özelleştirmek
> tanımsız davranıştır.
> **Neden değişti:** Fonksiyon şablonlarını, özellikle `std` içinde, özelleştirmenin
> pratikte sorunlu olduğu görüldü (P0551R3).

İkinci gereklilik anahtarların eşitliğidir. Kap, iki anahtarın eşdeğer olup olmadığına
eşitlik karşılaştırıcısıyla karar verir; varsayılanı `std::equal_to`, yani `operator==`.
Eşdeğer anahtarların karma değerleri de eşit olmalıdır. Örnekteki `= default` yazımı (bkz.
Kısım 16.4) `operator==`'ı tek satırda sağlar.
