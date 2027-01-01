---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.3 Çok biçimlilik deyimleri"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 14.3 Çok biçimlilik deyimleri

### Type Erasure

Ortak bir taban sınıf gerektirmeden çok biçimli davranış elde etmenin yoludur. Kısım
6.13'te alternatif olarak anılmıştı; mekanizması şudur.

Dışarıdan görünen sınıf şablon değildir; içeride şablon bir sarmalayıcı tutar. Şablon
sarmalayıcı, soyut bir taban sınıftan türer ve gerçek türü bilir; dış sınıf ise yalnızca
taban sınıf göstericisi tutar.

```cpp
class Cizilebilir {
    struct Taban {
        virtual void ciz() const = 0;
        virtual ~Taban() = default;
    };

    template<typename T>
    struct Sarmal : Taban {
        T nesne;
        Sarmal(T n) : nesne{std::move(n)} { }
        void ciz() const override { nesne.ciz(); }     // T'nin ciz'i
    };

    std::unique_ptr<Taban> p;
public:
    template<typename T>
    Cizilebilir(T n) : p{std::make_unique<Sarmal<T>>(std::move(n))} { }

    void ciz() const { p->ciz(); }
};
```

`Cizilebilir` nesnesi, kendi türünden bir R-Value'dan örtülü olarak kurulabilen (taşıyan
kurucu işlevi `= delete` edilmemiş kopyalanabilir türler de böyledir) ve `const` nesnede
çağrılabilen bir `ciz()` üye fonksiyonu olan **herhangi bir türü** tutabilir; o türün
hiçbir taban sınıftan türemesi gerekmez.

`std::function` (Cilt I, Kısım 32.2) bu deyimin standart kütüphanedeki uygulamasıdır;
`std::any` de öyle.

### Strategy

Bir algoritmanın değişken kısmını dışarıdan alınabilir hâle getirir. C++'ta üç yolla
kurulur: sanal fonksiyonla, şablon parametresiyle, veya çağrılabilir nesneyle.

```cpp
// Çağrılabilir ile — en esneği
class Siralayici {
    std::function<bool(int, int)> olcut;
public:
    Siralayici(std::function<bool(int, int)> o) : olcut{std::move(o)} { }
};
```

Şablon parametresiyle kurulan biçim derleme zamanında çözülür; çağrı için sanal fonksiyon
ya da `std::function` gibi bir sarmalayıcı gerekmez. STL kaplarının karşılaştırıcı ve
bellek ayırıcı (bkz. Kısım 17.7) parametreleri bu biçimdedir.

### Polymorphic Exception

Elinizde taban sınıf referansıyla tutulan bir hata nesnesi varsa, onu `throw h;` ile
göndermek dilimlenmeye yol açar: yeni hata nesnesinin türü referansın statik türünden
alınır (bkz. Cilt I Kısım 18.7). Parametresiz `throw;` dilimlemez, ama yalnızca işlenmekte
olan hatayı yeniden gönderir (Kısım 14.6). Elinizdeki nesne işlenmekte olan hata değilse
çözüm, hata sınıfına sanal bir `raise()` fonksiyonu eklemektir:

```cpp
struct Hata {
    virtual void raise() const { throw *this; }
    virtual ~Hata() = default;
};

struct AltHata : Hata {
    void raise() const override { throw *this; }        // doğru tür gönderilir
};
```
