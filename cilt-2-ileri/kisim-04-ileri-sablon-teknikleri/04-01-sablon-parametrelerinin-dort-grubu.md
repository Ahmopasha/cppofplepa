---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.1 Şablon parametrelerinin üç biçimi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.1 Şablon parametrelerinin üç biçimi

Cilt I Kısım 22.3 üç biçimi tanıtmış, ilk ikisini kullanmıştı.

**Tür parametreleri.**

<!-- kod-baglam
@kod@
void ornek(T);
-->
```cpp
template<typename T>
```

**Tür olmayan parametreler.** Türleri bir **yapısal tür** *(structural type)* olmalıdır:
tamsayı, `enum`, gerçek sayı türü, gösterici, üye göstericisi ve `std::nullptr_t` gibi
skaler türler; L-Value referanslar; bütün taban sınıfları ve statik olmayan veri
elemanları `public` olan ve `mutable` olmayan, bunların türleri de yapısal tür ya da
yapısal türlerin (çok boyutlu olabilen) dizisi olan literal (Kısım 18.2) sınıf türleri.
C++17'den itibaren tür yerine `auto` da yazılabilir (Kısım 4.15). Gerçek sayı türleri ve
sınıf türleri C++20 ile eklendi.

```cpp
template<typename T, std::size_t N>
class Dizi { T veri[N]; };
```

**Şablon şablon parametreleri.** Parametrenin kendisi bir şablondur.

```cpp
template<typename T, template<typename, typename> class Kap>
class Sarmalayici {
    Kap<T, std::allocator<T>> veri;
};

Sarmalayici<int, std::vector> s;
```

Kullanım alanı dardır; kap şablonunun kendisini parametre yapmak istediğinizde gerekir.
Çoğu durumda `typename Kap` yazıp argüman olarak `std::vector<int>` gibi hazır bir tür
beklemek daha esnektir.

Üç biçimin her biri `...` ile bildirilirse bir parametre paketi olur; konusu Kısım 4.5.
