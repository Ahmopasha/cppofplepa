---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.4 Covariance"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 6.4 Covariance

Geçersiz kılan fonksiyonun geri dönüş türü, taban sınıftakiyle aynı olmak zorunda
değildir. Taban sınıf `B*` döndürüyorsa türemiş sınıf, `B`'den türetilmiş bir `D*`
döndürebilir. Buna *covariant return type* denir.

```cpp
class Sekil {
public:
    virtual Sekil* clone() const;
};

class Daire : public Sekil {
public:
    Daire* clone() const override;    // Sekil* değil, Daire* — geçerlidir
};
```

Referanslar için de geçerlidir: iki dönüş türü de sınıf göstericisi, ikisi de sol taraf
referansı ya da ikisi de sağ taraf referansı olmalıdır. Taban sınıftaki dönüş türünün
sınıfı, türemiş sınıftakiyle aynı sınıf ya da onun çift anlamlı olmayan ve erişilebilir
bir tabanı olmalıdır. İki gösterici ya da referansın kendi `const`/`volatile` nitelemesi
aynı olmalıdır; türemiş sınıftaki dönüş türünün sınıfı, tabandakinde olmayan bir
`const`/`volatile` niteleme taşıyamaz. Kazancı, türemiş türle çalışan kodun `cast` yapmak
zorunda kalmamasıdır.
