---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.15 Vekil nesne (proxy)"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 14.15 Vekil nesne *(proxy)*

**Vekil nesne**, başka bir nesnenin yerine geçer ve ona erişimi kendi üzerinden geçirir.
Standart kütüphanedeki örnekleri `std::vector<bool>` ve `std::bitset`'in `operator[]`
fonksiyonlarının, `const` olmayan nesnelerde döndürdüğü nesnelerdir (Cilt I, Kısım 23.3 ve
23.28). Kendi sınıfınızda en sık gereken yer de `operator[]`'dir: `int&` döndüren bir
`operator[]`, çağıranın elemanı okuyacağını mı değiştireceğini mi bilemez. Vekil nesne
ikisini ayırır:

```cpp
class Tablo {
public:
    class Vekil {
    public:
        Vekil(const Vekil&) = default;
        operator int() const { return t.v[i]; }                    // okuma
        Vekil& operator=(int x)                                    // yazma
        {
            t.v[i] = x;
            t.degisti_ = true;
            return *this;
        }
        Vekil& operator=(const Vekil& d) { return *this = static_cast<int>(d); }
    private:
        friend class Tablo;
        Vekil(Tablo& tablo, std::size_t indis) : t{tablo}, i{indis} { }
        Tablo& t;
        std::size_t i;
    };

    explicit Tablo(std::size_t n) : v(n) { }
    Vekil operator[](std::size_t i) { return Vekil{*this, i}; }
    int operator[](std::size_t i) const { return v[i]; }
    bool degisti() const { return degisti_; }
private:
    std::vector<int> v;
    bool degisti_ = false;
};
```

<!-- kod-baglam
struct Tablo {
    struct Vekil {
        operator int() const;
        Vekil& operator=(int);
        Vekil& operator=(const Vekil&);
    };
    explicit Tablo(std::size_t n);
    Vekil operator[](std::size_t i);
    bool degisti() const;
};
-->
```cpp
Tablo t(3);
int a = t[0];                  // int'e dönüşüm; t.degisti() == false
t[1] = 7;                      // Vekil::operator=(int); t.degisti() == true
t[2] = t[1];                   // kopyalayan atama: değer yazılır
```

Kopyalayan atama fonksiyonunun yazılması gerekir: referans türünden veri elemanı olan
sınıfta derleyicinin bildirdiği atama silinmiştir; `t[2] = t[1]` derlenmezdi.

**Vekil nesne gerçek bir referans değildir.** Başlıca sonuçları şunlardır:

- `auto x = t[0];` bir `int` değil vekil nesne tanımlar; `x` okundukça elemanın o anki
  değeri görülür, `t` yok olduktan sonra kullanılırsa davranış tanımsızdır. `x = 5;`
  ataması yerel bir kopyayı değil `t[0]`'ı değiştirir. Değeri almak için türü açıkça
  yazın: `int x = t[0];`. Şablon parametresi çıkarımında da tür `Vekil` olur; bu yüzden
  `std::max(t[0], 3)` sentaks hatasıdır.
- `int& r = t[0];` ve `auto& r = t[0];` sentaks hatasıdır. `const int& r = t[0];`
  derlenir, ama `r` elemana değil, o anki değeri taşıyan geçici bir `int`'e bağlanır;
  eleman sonradan değişirse `r` değişmez.
- Değeri yalnızca okuyan yerleşik operatörler (`t[0] + 5`, `t[0] == 3`) `int`'e
  dönüşümle çalışır; elemanı değiştiren operatörler (`+=`, `++` gibi) vekil sınıfta
  ayrıca yazılmalıdır: `t[0] += 5` için `operator+=` gerekir.
