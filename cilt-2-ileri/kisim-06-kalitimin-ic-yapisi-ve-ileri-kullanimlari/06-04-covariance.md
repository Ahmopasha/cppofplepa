---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.4 Covariance"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.4 Covariance

Geçersiz kılan fonksiyonun geri dönüş türü, taban sınıftakiyle aynı olmak zorunda
değildir. Taban sınıf `B*` döndürüyorsa türemiş sınıf, `B`'den türetilmiş bir `D*`
döndürebilir. Buna **covariant return type** denir.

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

Referanslar için de geçerlidir: iki dönüş türü de sınıf göstericisi, ikisi de L-Value
referans ya da ikisi de R-Value referans olmalıdır. Taban sınıftaki dönüş türünün sınıfı,
türemiş sınıftakiyle aynı sınıf ya da onun çift anlamlı olmayan ve erişilebilir bir tabanı
olmalıdır. Sınıflar farklıysa türemiş sınıftaki dönüş türünün sınıfı, geçersiz kılan
fonksiyonun bildirildiği yerde tamamlanmış bir tür (Cilt I, Kısım 2.6) ya da türemiş
sınıfın kendisi olmalıdır. İki gösterici ya da referansın kendi `const`/`volatile`
nitelemesi aynı olmalıdır; türemiş sınıftaki dönüş türünün sınıfı, tabandakinde olmayan
bir `const`/`volatile` niteleme taşıyamaz. Kazancı, türemiş türle çalışan kodun `cast`
yapmak zorunda kalmamasıdır.
