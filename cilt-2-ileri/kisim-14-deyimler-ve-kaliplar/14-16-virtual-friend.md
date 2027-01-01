---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.16 Virtual friend"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 14.16 *Virtual friend*

Fonksiyon bildirimlerinde `virtual` yalnızca static olmayan üye fonksiyonlara
yazılabilir; üye olmayan bir fonksiyon, `friend` olarak bildirilse de, sanal olamaz.
Akıma yazan `operator<<` ise üye yapılamaz, çünkü sol operandı akımdır (Cilt I, Kısım
14.3). Buna rağmen bir sınıf hiyerarşisinde nesnenin dinamik türüne göre davranması
istenebilir. *Virtual friend* deyiminde global fonksiyon bir kez, taban sınıf için
yazılır ve işi sanal bir üye fonksiyona bırakır:

```cpp
class Arac {
public:
    virtual ~Arac() = default;
    friend std::ostream& operator<<(std::ostream& os, const Arac& a)
    {
        return a.yazdir(os);                          // sanal çağrı
    }
private:
    virtual std::ostream& yazdir(std::ostream& os) const = 0;
};

class Tesla : public Arac {
    std::ostream& yazdir(std::ostream& os) const override { return os << "Tesla"; }
};

class Volvo : public Arac {
    std::ostream& yazdir(std::ostream& os) const override { return os << "Volvo"; }
};

void goster(const Arac& a) { std::cout << a << '\n'; }
```

`goster(Tesla{})` "Tesla", `goster(Volvo{})` "Volvo" yazar. Türemiş sınıflar için ayrı bir
`operator<<` gerekmez; `std::cout << Tesla{}` de çalışır: `operator<<` bir *hidden friend*
olarak yazılmıştır (Kısım 14.2), ADL taban sınıfların `friend` fonksiyonlarını da bulur ve
`Tesla`, `const Arac&` parametresine bağlanır.

Sanal fonksiyonun `private` olması NVI'dakiyle (Kısım 6.6) aynı düşüncedir: dışarıya
yalnızca `operator<<` açılır. Aynı yol, üye olamayan ya da global olması istenen öteki
fonksiyonlar için de kullanılır.
