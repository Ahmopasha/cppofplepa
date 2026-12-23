---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.9 Named constructor ve fabrika fonksiyonları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 14.9 *Named constructor* ve fabrika fonksiyonları

### *Named constructor*

Kurucu işleve ad verilemez; bu yüzden aynı parametreleri alan iki kurucu işlevi adlarıyla
ayıramazsınız. Bir karmaşık sayı hem gerçek ve sanal kısımla hem uzunluk ve açıyla
verilebilir. İkisi de iki `double` ister; bunlar için iki ayrı kurucu işlev bildirilemez.
*Named constructor* deyiminde kurucu işlevler `private` yapılır, nesneyi adı ne yaptığını
söyleyen `static` üye fonksiyonlar oluşturur:

```cpp
class Karmasik {
public:
    static Karmasik kartezyen(double gercek, double sanal)
    {
        return Karmasik{gercek, sanal};
    }
    static Karmasik kutupsal(double uzunluk, double aci)
    {
        return Karmasik{uzunluk * std::cos(aci), uzunluk * std::sin(aci)};
    }
    double gercek() const { return gercek_; }
    double sanal() const { return sanal_; }
private:
    Karmasik(double gercek, double sanal) : gercek_{gercek}, sanal_{sanal} { }
    double gercek_;
    double sanal_;
};

auto a = Karmasik::kartezyen(3.0, 4.0);
auto b = Karmasik::kutupsal(5.0, 0.0);     // gerçek kısım 5, sanal kısım 0
Karmasik c{3.0, 4.0};                      // sentaks hatası: kurucu işlev private
```

`static` üye fonksiyon sınıfın üyesi olduğu için `private` kurucu işlevi çağırabilir.
`return` ifadesi PR-Value olduğundan nesne ayrıca kopyalanmaz ya da taşınmaz (Kısım 3.3).

**Nesnenin nerede oluşturulacağı da böyle sınırlanabilir.** Aşağıdaki sınıfın nesneleri
yalnızca dinamik ömürlü olabilir:

```cpp
class Oturum {
public:
    static std::unique_ptr<Oturum> olustur(int no)
    {
        return std::unique_ptr<Oturum>{new Oturum{no}};
    }
    Oturum(const Oturum&) = delete;
    Oturum& operator=(const Oturum&) = delete;
    int no() const { return no_; }
private:
    explicit Oturum(int no) : no_{no} { }
    int no_;
};

auto p = Oturum::olustur(7);
Oturum yerel{7};                           // sentaks hatası: kurucu işlev private
```

Kopyalayan kurucu işlev silinmeseydi `Oturum k = *p;` ile yine dinamik ömürlü olmayan bir
nesne oluşturulabilirdi. Burada `std::make_unique` kullanılamaz: `new` ifadesi o zaman
kütüphane fonksiyonunun içinde kalır, o da `private` kurucu işleve erişemez.

### Fabrika fonksiyonu

Nesneyi oluşturup çağırana veren fonksiyona **fabrika fonksiyonu** *(factory function)*
denir; *named constructor* da bunun bir biçimidir. Hangi türden nesne oluşturulacağı
çalışma zamanında belli olacaksa fabrika fonksiyonu taban sınıf türünden bir
`std::unique_ptr` döndürür:

```cpp
class Sekil {
public:
    virtual ~Sekil() = default;
    virtual double alan() const = 0;
};

class Kare : public Sekil {
public:
    explicit Kare(double k) : k_{k} { }
    double alan() const override { return k_ * k_; }
private:
    double k_;
};

class Daire : public Sekil {
public:
    explicit Daire(double r) : r_{r} { }
    double alan() const override { return std::numbers::pi * r_ * r_; }
private:
    double r_;
};

std::unique_ptr<Sekil> sekil_olustur(std::string_view ad, double x)
{
    if (ad == "kare")
        return std::make_unique<Kare>(x);
    if (ad == "daire")
        return std::make_unique<Daire>(x);
    return nullptr;                        // bilinmeyen ad
}
```

Çağıran `Kare` ve `Daire` türlerini bilmek zorunda değildir. Dönen değer bir
`std::shared_ptr`'a da verilebilir; sahipliğin paylaşılıp paylaşılmayacağına çağıran
karar verir: `std::shared_ptr<Sekil> s = sekil_olustur("kare", 2.0);`.

**Sahiplik imzadan okunur.** `std::unique_ptr` döndüren fonksiyon sahipliği çağırana
verir. `std::unique_ptr`'ı değerle alan fonksiyon *(sink)* sahipliği üzerine alır.
İkisini birden yapan fonksiyon nesneyi alır, işler ve geri verir:

<!-- kod-baglam
#include <memory>
#include <string_view>
#include <utility>
class Sekil { public: virtual ~Sekil() = default; };
std::unique_ptr<Sekil> sekil_olustur(std::string_view ad, double x);
-->
```cpp
void tuket(std::unique_ptr<Sekil> s) { }                  // nesne bu çağrıyla yok edilir

std::unique_ptr<Sekil> isle(std::unique_ptr<Sekil> s)
{
    // ... *s üzerinde çalış
    return s;                                             // std::move gerekmez
}

void kullan()
{
    auto s = isle(sekil_olustur("kare", 2.0));
    tuket(std::move(s));                                  // s artık boş
}
```
