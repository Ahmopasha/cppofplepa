---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.10 Strong type"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 14.10 *Strong type*

`double` türünden bir değer kilogram mı, metre mi olduğunu söylemez. İki `double` alan bir
fonksiyona argümanları ters sırayla geçirirseniz program derlenir. `double` için
`Kilogram` adında bir tür eş ismi bildirmek de bir şey değiştirmez; tür eş ismi yeni bir
tür oluşturmaz.

*Strong type*, başka bir türden (çoğu zaman temel türden) bir değeri yalnızca tek bir
kavram için kullanılan ayrı bir sınıfla sarmalar. Standart kütüphanedeki örneği
`std::chrono` süreleridir (Cilt I, Kısım 28.1). Her kavram için ayrı sınıf yazmak yerine
tek bir sınıf şablonu yeter:

```cpp
template<typename T, typename Etiket>
class StrongType {
public:
    explicit constexpr StrongType(T d) : deger{std::move(d)} { }
    constexpr T& get() { return deger; }
    constexpr const T& get() const { return deger; }
private:
    T deger;
};

using Kilogram = StrongType<double, struct KilogramEtiketi>;
using Metre = StrongType<double, struct MetreEtiketi>;

double kitle_indeksi(Kilogram k, Metre b) { return k.get() / (b.get() * b.get()); }

double a = kitle_indeksi(Kilogram{80.0}, Metre{2.0});    // 20
double b = kitle_indeksi(Metre{2.0}, Kilogram{80.0});    // sentaks hatası: türler ters
double c = kitle_indeksi(80.0, 2.0);                     // sentaks hatası: explicit
```

`Etiket` parametresi sınıfın içinde kullanılmaz; görevi, `Kilogram` ile `Metre`'yi ayrı
özelleştirmeler, yani ayrı türler yapmaktır. `struct KilogramEtiketi` yazımı bu türü orada
tamamlanmamış tür olarak bildirir; yalnızca adı gerektiği için tanımlanmasına gerek
yoktur. Kurucu işlevin `explicit` olması da önemlidir: `double`'dan örtülü dönüşüm
olsaydı son satır derlenirdi.

### Etiket yerine lambda

C++20'den itibaren `decltype` içine doğrudan bir lambda ifadesi yazılabilir (Kısım 12.8);
elde edilen tür, varsayılan şablon argümanı olarak da verilebilir. Varsayılan argümanın
her kullanımı ayrı bir kapanış türü verdiğinden etiket yazmak gerekmez:

```cpp
template<typename T, typename = decltype([] {})>
class Birim { /* ... */ };

using Litre = Birim<double>;
using Derece = Birim<double>;

static_assert(!std::is_same_v<Litre, Derece>);
```

Aynı sonuç tür olmayan bir parametreyle de alınır: `template<typename T, auto = [] {}>`
(Kısım 4.15).

**Başlık dosyasında bunu kullanmayın.** `using Litre = Birim<double>;` satırı bir başlık
dosyasındaysa, başlığı dahil eden her kaynak dosyada başka bir kapanış türü, dolayısıyla
başka bir `Litre` oluşur. Bir kaynak dosyada tanımlanan `void doldur(Litre);` fonksiyonu
ötekinin bildirdiği fonksiyon değildir. Birden çok kaynak dosyada kullanılacak türlerde
etikete ad verin.

### İşlemleri seçerek eklemek

Kütleler toplanabilir, müşteri numaraları toplanamaz. Her *strong type* yalnızca kendisi
için anlamlı işlemleri taşımalıdır. Bunun için her işlem ayrı bir CRTP tabanına (Kısım
6.13) konur, hangilerinin ekleneceği şablon argümanı olarak verilir:

```cpp
template<typename Der>
struct Toplanabilir {
    friend constexpr Der operator+(const Der& a, const Der& b)
    {
        return Der{a.get() + b.get()};
    }
};

template<typename Der>
struct Yazdirilabilir {
    friend std::ostream& operator<<(std::ostream& os, const Der& d)
    {
        return os << d.get();
    }
};

template<typename T, typename Etiket, template<typename> typename... Islem>
class StrongType : public Islem<StrongType<T, Etiket, Islem...>>... {
public:
    explicit constexpr StrongType(T d) : deger{std::move(d)} { }
    constexpr T& get() { return deger; }
    constexpr const T& get() const { return deger; }
private:
    T deger;
};

using Kilogram = StrongType<double, struct KilogramEtiketi, Toplanabilir, Yazdirilabilir>;
using MusteriNo = StrongType<int, struct MusteriEtiketi, Yazdirilabilir>;

auto k = Kilogram{1.5} + Kilogram{2.0};       // 3.5 kilogram
auto m = MusteriNo{1} + MusteriNo{2};         // sentaks hatası: Toplanabilir eklenmedi
```

`Islem`, şablon alan bir şablon parametresi paketidir (Kısım 4.1, 4.5); her eleman
`StrongType`'ın kendisiyle özelleştirilip taban sınıf yapılır. Operatörler *hidden friend*
olarak yazıldığından (Kısım 14.2) yalnızca ilgili tür için aday olur.

Kullanımı kısaltmak için literal operatörü (Kısım 16.5) eklenebilir. Birim dönüşümü de tek
bir yerde yapılmış olur:

<!-- kod-baglam
template<typename Der>
struct Toplanabilir {
    friend constexpr Der operator+(const Der& a, const Der& b)
    {
        return Der{a.get() + b.get()};
    }
};
class Kilogram : public Toplanabilir<Kilogram> {
public:
    explicit constexpr Kilogram(double d) : deger{d} { }
    constexpr const double& get() const { return deger; }
private:
    double deger;
};
-->
```cpp
constexpr Kilogram operator""_kg(long double d)
{
    return Kilogram{static_cast<double>(d)};
}

constexpr Kilogram operator""_g(long double d)
{
    return Kilogram{static_cast<double>(d / 1000)};
}

constexpr auto toplam = 2.5_kg + 500.0_g;     // 3 kilogram
```

`_mg` gibi öteki birimlerin literal operatörleri de aynı biçimde yazılır.
