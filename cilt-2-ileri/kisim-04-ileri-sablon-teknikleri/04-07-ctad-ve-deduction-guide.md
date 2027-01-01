---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.7 CTAD ve deduction guide"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2027-01 (C++23)"
---

## 4.7 CTAD ve deduction guide

C++17, sınıf şablonlarında kurucu işlev argümanlarından tür çıkarımını mümkün kıldı.
Buna **CTAD** *(class template argument deduction)* denir.

```cpp
std::pair p{1, 2.5};           // std::pair<int, double>
std::vector v{1, 2, 3};        // std::vector<int>
```

Derleyici, kurucu işlevlerden örtülü çıkarım kuralları üretir; bileşik türlerde C++20'den
itibaren `{...}` ya da `(...)` içinde verilen ilk değerlerden de üretir (Kısım 14.4).
Bunlar yetmediğinde **deduction guide** yazılır (bileşik türe *deduction guide* yazılırsa
ilk değerlerden kural üretilmez):

```cpp
template<typename T>
class Kutu {
    T icerik;
public:
    Kutu(T i) : icerik{i} { }
};

Kutu(const char*) -> Kutu<std::string>;     // deduction guide

Kutu k{"merhaba"};      // Kutu<const char*> değil, Kutu<std::string>
```

*Deduction guide* sınıfın dışında, sınıfla aynı kapsamda yazılır ve bir bildirimdir;
gövdesi yoktur.

Tür olmayan parametreler de çıkarılabilir. Kurucu işlevin parametresi diziye referanssa
(Cilt I, Kısım 8.8) hem eleman türü hem eleman sayısı argümandan gelir:

```cpp
template<typename T, std::size_t N>
class Tampon {
public:
    Tampon(const T (&a)[N]) { }
};

double olcumler[]{1.0, 2.0, 3.0, 4.0};
Tampon t{olcumler};      // Tampon<double, 4>
```

C++20'den itibaren çıkarım, bir sınıf şablonunu adlandıran eş isim şablonlarıyla
(Kısım 4.10) da yapılır. Eş ismin sabitlediği argümanlar aynı kalır, yalnızca kendi
parametreleri çıkarılır. Bunun için ayrı bir *deduction guide* yazılmaz; derleyici,
adlandırılan sınıf şablonunun örtülü çıkarım kurallarından ve *deduction guide*'larından
eş isim şablonununkileri türetir:

```cpp
template<typename T>
using IntCifti = std::pair<int, T>;

IntCifti c{'a', 1.5};    // std::pair<int, double>: int eş isimden gelir
```

> **Standart Notu — C++17**
> **C++17 öncesi:** Sınıf şablonlarında tür argümanları açıkça yazılmak zorundaydı.
> Bunu aşmak için `std::make_pair` ve `std::make_tuple` gibi yardımcı fonksiyon şablonları
> yazılırdı; fonksiyon şablonlarında çıkarım zaten vardı.
> **C++17 ile:** Kurucu işlev argümanlarından çıkarım yapılabilir. `make_` fonksiyonlarına
> çoğu durumda gerek kalmadı.
> **Neden değişti:** Tür argümanları, fonksiyon şablonlarında olduğu gibi kurucu işlevin
> argümanlarından çıkarılabilirdi; `make_` fonksiyonları sınıf şablonları için ayrıca
> yazılan ve adlandırılışı tutarsız ek koddu.
