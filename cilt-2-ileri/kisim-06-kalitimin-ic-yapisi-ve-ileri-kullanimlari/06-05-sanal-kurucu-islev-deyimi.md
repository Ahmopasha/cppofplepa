---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.5 Sanal kurucu işlev deyimi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.5 Sanal kurucu işlev deyimi

C++'ta kurucu işlevler `virtual` olamaz: kurucu bildiriminde belirteç olarak yalnızca
`friend`, `inline`, `constexpr`, `consteval` ve `explicit` yazılabilir. Sanal çağrı var
olan bir nesnenin dinamik türüne dayanır; kurucu işlev çalışmadan önce o türden bir nesne
yoktur. Ama elinizde bir taban sınıf göstericisi varken, ardındaki nesnenin **kendi
türünden** bir kopyasını oluşturmak isteyebilirsiniz.

Çözüm, işi sanal bir fonksiyona devretmektir. Bu deyime **sanal kurucu işlev**
*(virtual constructor)* denir:

```cpp
class Sekil {
public:
    virtual Sekil* clone() const = 0;
    virtual ~Sekil() = default;
};

class Daire : public Sekil {
public:
    Daire* clone() const override { return new Daire(*this); }
};

void kopyala(const Sekil& s)
{
    Sekil* yeni = s.clone();    // s bir Daire ise *yeni de bir Daire
    delete yeni;                // kopyayı, clone'u çağıran siler
}
```

Kısım 6.4'teki covariance sayesinde `Daire::clone` doğrudan `Daire*` döndürebilir.

Somut her sınıf `clone`'u kendisi geçersiz kılmalıdır. `Daire`'den türetilen bir sınıf
bunu yapmazsa onun nesnesi için `Daire::clone` çalışır ve kopya yalnızca bir `Daire` olur;
nesne dilimlenir.
