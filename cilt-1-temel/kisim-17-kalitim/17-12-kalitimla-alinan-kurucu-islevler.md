---
cilt: "I — Temel"
kisim: "17 — Kalıtım"
baslik: "17.12 Kalıtımla alınan kurucu işlevler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 17.12 Kalıtımla alınan kurucu işlevler

Taban sınıfın kurucu işlevleri türemiş sınıfın kurucu işlevi sayılmaz. Türemiş sınıf
bileşik tür değilse (Kısım 3.10) ve nesnesini de aynı argümanlarla kurmak isterseniz,
her biri için argümanları taban sınıfa geçiren ayrı bir kurucu işlev yazmanız gerekir
(Kısım 17.3). C++11'den itibaren bunun yerine tek bir `using` bildirimi yazılabilir:

```cpp
class Belge {
public:
    explicit Belge(std::string ad, int sayfa = 1) : ad_{std::move(ad)}, sayfa_{sayfa} { }
    Belge(int no, int sayfa) : ad_{std::to_string(no)}, sayfa_{sayfa} { }
    int sayfa() const { return sayfa_; }
private:
    std::string ad_;
    int sayfa_;
};

class Rapor : public Belge {
public:
    using Belge::Belge;                // Belge'nin kurucu işlevleri Rapor için de geçerli
    bool onayli() const { return onayli_; }
private:
    bool onayli_{false};
};

Rapor r{"yillik", 40};                 // Belge(std::string, int)
Rapor t{"aylik"};                      // sayfa sayısı varsayılan argümandan: 1
Rapor u{7, 12};                        // Belge(int, int)
```

Türemiş sınıf nesnesini kurmakta böyle kullanılan taban sınıf kurucu işlevine **kalıtımla
alınan kurucu işlev** *(inherited constructor)* denir.

**Taban sınıf kısmını bu kurucu işlev, nesnenin geri kalanını derleyici kurar.** Türemiş
sınıfın veri elemanları, varsayılan kurucu işlevi derleyici yazmış gibi hayata gelir:
sınıf içi ilk değeri (Kısım 12.11) olan onu alır, olmayana *default-initialization*
uygulanır. `onayli_`'ya ilk değer verilmeseydi, otomatik ya da dinamik ömürlü bir `Rapor`
nesnesinde değeri belirsiz kalırdı. Bu yüzden `using` ile kurucu işlev alan sınıfın veri
elemanlarına sınıf içinde ilk değer verin.

**Kurucu işlevin özellikleri değişmez.** Varsayılan argümanları geçerlidir; `explicit`
olan `explicit` kalır:

<!-- kod-baglam
#include <string>
#include <utility>
class Belge {
public:
    explicit Belge(std::string ad, int sayfa = 1) : ad_{std::move(ad)}, sayfa_{sayfa} { }
    Belge(int no, int sayfa) : ad_{std::to_string(no)}, sayfa_{sayfa} { }
private:
    std::string ad_;
    int sayfa_;
};
class Rapor : public Belge {
public:
    using Belge::Belge;
private:
    bool onayli_{false};
};
-->
```cpp
Belge b{"taslak"};

Rapor x = std::string{"taslak"};       // sentaks hatası: kurucu işlev explicit
Rapor y{b};                            // sentaks hatası: Belge'nin kopyalayanı alınmaz
```

`Rapor y{b};` satırı ayrı bir kuralı gösterir: taban sınıfın **kopyalayan ve taşıyan
kurucu işlevleri** bu yolla kullanılamaz; elinizdeki bir `Belge` nesnesinden `Rapor`
kurulmaz. Bunu istiyorsanız `const Belge&` alan bir kurucu işlevi kendiniz yazın.

**Erişimi `using` bildiriminin yeri belirlemez.** Taban sınıfta `protected` olan bir
kurucu işlev, bildirimi `public` bölüme yazsanız da dışarıdan kullanılamaz. Öteki üye
fonksiyonlarda (Kısım 17.5) ise bildirimin yazıldığı bölüm geçerlidir:

```cpp
class Cihaz {
protected:
    explicit Cihaz(int no) : no_{no} { }
    int no() const { return no_; }
private:
    int no_;
};

class Yazici : public Cihaz {
public:
    Yazici() : Cihaz(1) { }
    using Cihaz::Cihaz;
    using Cihaz::no;
};

Yazici y;
int n = y.no();                        // geçerli: using public bölümde
Yazici z{7};                           // sentaks hatası: Cihaz(int) protected
```

Türemiş sınıf kendi kurucu işlevlerini de yazabilir; aynı parametrelerle ikisi de varsa
türemiş sınıfınki seçilir. Bu `using` bildiriminde yalnızca **doğrudan** taban sınıfın adı
yazılabilir. Birden çok taban sınıfı olan sınıflar için: **Cilt II, Kısım 6.10.**

Bu bildirim en çok, taban sınıfa yeni veri elemanı eklemeyen küçük sınıflarda işe yarar;
Kısım 18.4'te kendi hata sınıfınızı yazarken karşınıza çıkacak.
