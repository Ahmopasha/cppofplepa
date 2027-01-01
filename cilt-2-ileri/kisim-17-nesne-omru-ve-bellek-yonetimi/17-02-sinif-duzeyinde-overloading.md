---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.2 Sınıf düzeyinde overloading"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.2 Sınıf düzeyinde *overloading*

Bir sınıf, kendi nesneleri için bellek ayırma biçimini değiştirebilir.

```cpp
class Myclass {
public:
    static void* operator new(std::size_t n)
    {
        std::cout << n << " bayt isteniyor\n";
        if (void* p = std::malloc(n))
            return p;
        throw std::bad_alloc{};
    }

    static void operator delete(void* p) noexcept
    {
        std::free(p);
    }
};
```

Dört nokta önemlidir.

**Bu fonksiyonlar örtülü olarak `static`'tir.** `static` yazmasanız da öyledirler; `this`
göstericileri yoktur. `operator new` nesne henüz yokken, `operator delete` ise kural
olarak nesne yok edildikten sonra çağrılır. (C++20'nin `std::destroying_delete_t` alan
`operator delete` biçimi bunun dışındadır: nesne yaşarken çağrılır ve onu kendisi yok
eder; o da `static`'tir.)

**İkisi eşleştirilmelidir.** Yalnızca `operator new`'u *overload* edip `operator delete`'i
etmezseniz, hem `delete` ifadesi hem de kurucu işlev hata gönderdiğinde yapılan temizlik
global `operator delete`'i çağırır. Örnekteki gibi bellek `std::malloc` ile ayrılmışsa bu,
eşleşmeyen ayırma ve bırakmadır; tanımsız davranıştır.

**Dizi biçimleri ayrıdır.** `operator new[]` ve `operator delete[]` ayrıca *overload*
edilmelidir.

**Sınıftaki `operator new`, global `operator new` biçimlerinin hepsini gizler.**
Yukarıdaki sınıfta `new (adres) Myclass` (Kısım 17.3) yazmak sentaks hatasıdır, çünkü
adres alan biçim sınıfta bildirilmemiştir. Ya o biçim de sınıfta bildirilir ya da
`::new (adres) Myclass` yazılır.

Sınıf düzeyindeki `operator delete`, boyut bilgisini ikinci parametre olarak da alabilir:

<!-- kod-baglam
class Myclass {
public:
@kod@
};
-->
```cpp
static void operator delete(void* p, std::size_t n) noexcept;
```

Sınıfta yalnızca bu biçim varsa `delete` ifadesi nesnenin boyutunu ona geçirir; boyutun
ayrıca saklanmasına gerek kalmaz. İki biçim birlikte bildirilirse boyutsuz olan seçilir.

Kullanım alanı, çok sayıda küçük nesne üreten sınıflarda **havuz ayırıcı**
*(pool allocator)* kurmaktır. Havuz ayırıcı bir kez büyük bir blok alıp onu aynı boyutlu
parçalara böler.
