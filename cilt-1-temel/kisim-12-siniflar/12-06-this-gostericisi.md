---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.6 `this` göstericisi"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.6 `this` göstericisi

Her `static` (Kısım 12.14) olmayan üye fonksiyonun gövdesinde `this` anahtar sözcüğü,
fonksiyonun çağrıldığı nesnenin adresini verir. (C++23'ün **açık nesne parametreli**
*(explicit object parameter)* üye fonksiyonları bunun dışındadır; gövdelerinde `this`
kullanılamaz: Cilt II, Kısım 16.3.) Gerçeklemeler `this`'in değerini çoğunlukla nesnenin
adresini fonksiyona gizli bir argüman olarak geçirerek sağlar.

```cpp
class Myclass {
    int x;
public:
    void set(int x)
    {
        this->x = x;      // parametre ismi veri elemanını gölgeliyor
    }
};
```

`this`'in türü, `const` olmayan üye fonksiyonlarda `Myclass*`, `const` üye fonksiyonlarda
`const Myclass*`'tır.

`*this`, fonksiyonun çağrıldığı nesnenin kendisidir. Üye fonksiyon `return *this;` ile o
nesneye referans döndürürse çağrılar zincirlenebilir:

```cpp
class Sayac {
    int deger{};
public:
    Sayac& artir()
    {
        ++deger;
        return *this;       // fonksiyonun çağrıldığı nesneye referans
    }
};

int main()
{
    Sayac s;
    s.artir().artir();      // iki çağrı da s üzerinde çalışır
}
```

Atama operatör fonksiyonları da bu yüzden geleneksel olarak `*this`'e referans döndürür
(Kısım 13.4).
