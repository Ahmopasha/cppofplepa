---
cilt: "I — Temel"
kisim: "17 — Kalıtım"
baslik: "17.11 Türemiş sınıfta kopyalama ve taşıma"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 17.11 Türemiş sınıfta kopyalama ve taşıma

Kopyalama ve taşıma fonksiyonlarını yazmazsanız derleyicinin yazdıkları türemiş sınıfta
da doğru sırayı izler: önce taban sınıf kısmını, sonra veri elemanlarını kopyalar ya da
taşır (Kısım 13.2). Çoğu sınıfta yapmanız gereken bir şey yoktur.

**Bu fonksiyonları kendiniz yazarsanız taban sınıf kısmı da sizin sorumluluğunuzdadır.**
Kopyalayan ya da taşıyan kurucu işlevin ilk değer verme listesinde taban sınıfı
anmazsanız, taban sınıf kısmı kopyalanmaz ya da taşınmaz; taban sınıfın varsayılan
kurucu işleviyle kurulur:

```cpp
class Hesap {
public:
    Hesap() = default;
    explicit Hesap(int no) : no_{no} { }
    int no() const { return no_; }
private:
    int no_{0};
};

class VadeliHesap : public Hesap {
public:
    VadeliHesap(int no, int gun) : Hesap(no), gun_{gun} { }
    VadeliHesap(const VadeliHesap& other) : gun_{other.gun_} { }   // taban sınıf unutuldu
    int gun() const { return gun_; }
private:
    int gun_;
};

VadeliHesap a{42, 90};
VadeliHesap b = a;           // b.gun() == 90, ama b.no() == 0
```

Program derlenir, ama `b` yarım bir kopyadır. Taban sınıfın varsayılan kurucu işlevi
olmasaydı unutmak sentaks hatası olurdu (Kısım 17.3).

Doğrusu, kaynağı taban sınıfın kurucu işlevine de geçirmektir. `other` bir türemiş sınıf
nesnesidir, ama taban sınıfın `const Hesap&` parametresi onun taban sınıf kısmına bağlanır
(Kısım 17.4). Atama fonksiyonunda aynı iş, taban sınıfın atama fonksiyonunu adıyla
çağırarak yapılır:

<!-- kod-baglam
#include <string>
#include <utility>
class Hesap {
public:
    Hesap() = default;
    explicit Hesap(int no) : no_{no} { }
    int no() const { return no_; }
private:
    int no_{0};
};
-->
```cpp
class VadeliHesap : public Hesap {
public:
    VadeliHesap(int no, std::string sube) : Hesap(no), sube_{std::move(sube)} { }

    VadeliHesap(const VadeliHesap& other) : Hesap(other), sube_{other.sube_} { }

    VadeliHesap(VadeliHesap&& other) noexcept
        : Hesap(std::move(other)), sube_{std::move(other.sube_)} { }

    VadeliHesap& operator=(const VadeliHesap& other)
    {
        Hesap::operator=(other);              // taban sınıf kısmı
        sube_ = other.sube_;
        return *this;
    }

    VadeliHesap& operator=(VadeliHesap&& other) noexcept
    {
        Hesap::operator=(std::move(other));
        sube_ = std::move(other.sube_);
        return *this;
    }

    const std::string& sube() const { return sube_; }
private:
    std::string sube_;
};
```

- **Taban sınıfın atama fonksiyonunu çağırmazsanız** taban sınıf kısmı eski değerinde
  kalır. Bu da derlenir.
- **Çağrıyı `Hesap::` ile niteleyin.** Yalnızca `operator=(other)` yazarsanız türemiş
  sınıftaki isim taban sınıftakini gölgeler (Kısım 17.5) ve fonksiyon kendisini çağırır.
- **`std::move(other)`'ı taban sınıfa geçirmek `sube_`'yi etkilemez.** `std::move` bir
  şey taşımaz (Kısım 2.4.7); taban sınıfın fonksiyonu yalnızca kendi kısmını taşır. Bu
  yüzden sonraki satırda `other.sube_` hâlâ kullanılabilir.

Örnekteki dört fonksiyon yalnızca kuralı göstermek içindir; yazılmasalar derleyicinin
yazdıkları aynı işi yapardı. *Rule of Zero* (Kısım 13.9) türemiş sınıflar için de
geçerlidir: bu fonksiyonları yalnızca türemiş sınıfın kendisi bir kaynak yönetiyorsa
yazın.
