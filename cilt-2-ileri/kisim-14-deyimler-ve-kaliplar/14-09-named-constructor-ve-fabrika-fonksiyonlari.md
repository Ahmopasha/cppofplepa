---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.9 Named constructor, fabrika fonksiyonları ve Singleton"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 14.9 *Named constructor*, fabrika fonksiyonları ve *Singleton*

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
`return` ifadesi PR-Value olduğundan kopyalayan ya da taşıyan kurucu işlev gerekmez
(Kısım 3.3).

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

### *Singleton*

*Singleton*, bir sınıf türünden yalnızca tek bir nesne oluşturulabilmesini sağlayan
kalıptır. Kurucu işlev `private` yapılır, tek nesneyi `static` bir üye fonksiyon verir.
Eski kodda sık görülen biçimi bir gösterici kullanır:

```cpp
class Gunluk {
public:
    static Gunluk& ornek()
    {
        if (!p_)
            p_ = new Gunluk;
        return *p_;
    }
    Gunluk(const Gunluk&) = delete;
    Gunluk& operator=(const Gunluk&) = delete;

private:
    Gunluk() = default;
    static Gunluk* p_;
};

Gunluk* Gunluk::p_ = nullptr;
```

Bu biçimin iki kusuru vardır. Nesne hiç yok edilmez, sonlandırıcı işlevi çalışmaz. İki iş
parçacığı `ornek`'i aynı anda ilk kez çağırırsa `p_` üzerinde *data race* oluşur (Cilt I,
Kısım 27.2). Kısım 17.5'teki *Meyers singleton*, tek nesneyi yerel `static` nesne yaparak
ikisini de giderir:

```cpp
class Gunluk {
public:
    static Gunluk& ornek()
    {
        static Gunluk g;                   // ilk çağrıda, bir kez oluşturulur
        return g;
    }
    Gunluk(const Gunluk&) = delete;
    Gunluk& operator=(const Gunluk&) = delete;
    void yaz(std::string_view s) { std::cout << s << '\n'; }

private:
    Gunluk() = default;
};

void f()
{
    Gunluk::ornek().yaz("basladi");
    auto& g = Gunluk::ornek();             // aynı nesne
    auto k = Gunluk::ornek();              // sentaks hatası: kopyalama silinmiş
    g.yaz("bitti");
}
```

Kopyalayan fonksiyonlar silinmeseydi son `auto` satırı ikinci bir `Gunluk` nesnesi
oluştururdu. Onları bildirmek taşıyan fonksiyonların bildirilmesini de engeller (Kısım
2.2).

Aynı kod birçok sınıf için gerekiyorsa CRTP (Kısım 6.13) ile bir kez yazılabilir:

```cpp
template<typename T>
class Singleton {
public:
    static T& ornek()
    {
        static T nesne;
        return nesne;
    }
    Singleton(const Singleton&) = delete;
    Singleton& operator=(const Singleton&) = delete;

protected:
    Singleton() = default;
};

class Ayarlar : public Singleton<Ayarlar> {
public:
    int duzey() const { return duzey_; }

private:
    friend class Singleton<Ayarlar>;       // ornek, private kurucu işlevi çağırabilsin
    Ayarlar() = default;
    int duzey_ = 3;
};

int d = Ayarlar::ornek().duzey();          // 3
```

Türemiş sınıf, kurucu işlevini `private` yapmalı, `ornek` onu çağırabilsin diye de
`Singleton<T>`'yi `friend` bildirmelidir; kurucu işlev `public` olsaydı ikinci bir nesne
oluşturulabilirdi. Kopyalama yasağı taban sınıftan gelir.

*Singleton* nesnesine programın her yerinden erişilebilir; bu yüzden global bir değişkenin
sakıncalarını taşır. Bir fonksiyonun onu kullandığı bildiriminden anlaşılmaz ve sınamada
yerine kolayca başka bir nesne konamaz. Nesneyi parametre olarak vermek bu bağımlılığı
görünür kılar (Kısım 14.11).
