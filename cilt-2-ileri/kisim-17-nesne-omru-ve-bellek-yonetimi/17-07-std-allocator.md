---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.7 `std::allocator`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.7 `std::allocator`

Standart kapların varsayılan bellek ayırıcısıdır (Cilt I, Kısım 23.8); belleği global
`::operator new` ile alır. Kabın bellek ayırma biçimini değiştirmek için ilgili şablon
parametresine başka bir bellek ayırıcı verilir. Bunun Kısım 17.2'deki `operator new`
*overload*'undan farkı, **kap düzeyinde** çalışmasıdır; sınıfı değil, kabı özelleştirir.

<!-- kod-baglam
template<typename T>
struct KendiAyiricim {
    using value_type = T;
    T* allocate(std::size_t);
    void deallocate(T*, std::size_t) noexcept;
};
-->
```cpp
std::vector<int, KendiAyiricim<int>> v;
```

Bir bellek ayırıcının sunması gereken asgari arayüz şunlardır: `value_type` tür üyesi,
`allocate` ve `deallocate` üye fonksiyonları, `==` karşılaştırması, başka bir türe yeniden
bağlanmış bellek ayırıcıdan dönüştüren kurucu işlev ve kopyalama ile taşıma (çoğu zaman
örtülü olanlar yeter); bu kurucu işlevler, `==` ve `deallocate` hata göndermemelidir.
Kalanını `std::allocator_traits` varsayılan değerlerle tamamlar. Yalnızca `rebind` için
varsayılan, bellek ayırıcının tür parametreleri alan ve ilk parametresi `value_type` olan
bir şablon olmasına bağlıdır. Değilse (ör. tür olmayan bir şablon parametresi varsa)
`rebind` üye şablonunu bellek ayırıcı sağlamalıdır.

Bellek ayırıcılar, *empty base optimization*'ın (Kısım 6.8) tipik kullanım alanıdır: kap,
durumsuz bir bellek ayırıcıyı bu yolla tutarak boyutunu artırmayabilir. Standart bunu
zorunlu kılmaz.

Özel bellek ayırıcı yazmanın üç tipik gerekçesi vardır: çok sayıda küçük nesne için havuz
kurmak, gömülü sistemlerde sabit bir bellek bölgesiyle çalışmak ve *concurrent* kodda
genel amaçlı bellek ayırıcının oluşturduğu darboğazı kaldırmak (bkz. Kısım 15.10).
