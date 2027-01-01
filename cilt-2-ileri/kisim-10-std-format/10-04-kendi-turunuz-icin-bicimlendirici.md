---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.4 Kendi türünüz için biçimlendirici"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 10.4 Kendi türünüz için biçimlendirici

Kullanıcı tanımlı bir türü `std::format` ile kullanmak için `std::formatter` şablonunun o
tür için özelleştirilmesi gerekir. (C++23'ten itibaren, elemanları biçimlendirilebilen bir
`std::ranges::input_range` için genellikle gerekmez; standart kütüphane `std::vector` gibi
aralıkları `[1, 2, 3]` biçiminde yazar.) Bu özelleştirme, Kısım 14.7'deki `std::hash`
özelleştirmesiyle aynı mekanizmadır.

İki üye fonksiyon gerekir: `parse` *format specifier*'daki biçimi okur, `format` çıktıyı
üretir; bunlar bir taban sınıftan da gelebilir. `format`, `const` bir biçimlendirici
(`std::formatter` nesnesi) üzerinde de çağrılabilmelidir; yani `const` üye fonksiyon
olarak yazılır.

```cpp
struct Kesir { int pay, payda; };

template<>
struct std::formatter<Kesir> {
    constexpr auto parse(std::format_parse_context& ctx)
    {
        return ctx.begin();                 // biçim almıyoruz
    }

    auto format(const Kesir& k, std::format_context& ctx) const
    {
        return std::format_to(ctx.out(), "{}/{}", k.pay, k.payda);
    }
};
```

```cpp
std::format("{}", Kesir{1, 2});      // "1/2"
```

Kendi biçiminizi desteklemek isterseniz `parse` fonksiyonunda onu okur ve saklarsınız.
Daha kısa bir yol, mevcut bir biçimlendiriciden türemektir:

```cpp
template<>
struct std::formatter<Kesir> : std::formatter<std::string> {
    auto format(const Kesir& k, std::format_context& ctx) const
    {
        return std::formatter<std::string>::format(
            std::format("{}/{}", k.pay, k.payda), ctx);
    }
};
```

Bu yazımla, yazılarda kullanılan `{:>10}` gibi *format specifier*'lar kendiliğinden
çalışır.

Akımlar için `operator<<` *overload*'uyla karşılaştırması (bkz. Cilt I Kısım 14.5): orada
tek bir fonksiyon yeterliydi, burada bir sınıf şablonu özelleştirmesi gerekiyor.
Karşılığında *format specifier* içinde biçim belirtme desteği kazanıyorsunuz.
