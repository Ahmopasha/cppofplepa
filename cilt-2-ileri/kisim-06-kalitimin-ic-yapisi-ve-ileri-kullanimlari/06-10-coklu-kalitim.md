---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.10 Çoklu kalıtım"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.10 Çoklu kalıtım

Bir sınıf birden fazla taban sınıftan türetilebilir; buna **çoklu kalıtım**
*(multiple inheritance)* denir. Kalıtımların hepsi `public` ise iki taraflı is-a ilişkisi
kurulur.

```cpp
class A { public: void fA(); virtual void vfA(); };
class B { public: void fB(); virtual void vfB(); };

class AB : public A, public B {
public:
    void vfA() override;
    void vfB() override;
};
```

**Kalıtım biçimini her taban sınıf için ayrı yazın.** `class AB : public A, B` yazarsanız
`B`'den `private` kalıtım yapmış olursunuz; türemiş sınıf `struct` ile tanımlanmışsa
varsayılan `public`'tir.

**İsim arama.** Ad önce türemiş sınıf kapsamında aranır. Bulunamazsa taban sınıfların
hepsinde **aynı anda** aranır. Ayrı tabanlarda ayrı bildirimler bulunur ve bunlardan biri
ötekini gizlemezse çift anlamlılık hatası oluşur; *function overloading* devreye girmez,
çünkü kapsamlar farklıdır. Böyle bir gizleme, ortak bir sanal tabandaki adı ara
sınıflardan yalnızca biri yeniden bildirdiğinde oluşur. Tür adlarında karşılaştırılan,
gösterilen türdür: iki taban aynı türü gösteren birer tür eş ismi bildiriyorsa hata
oluşmaz. Adın bulunduğu tabanların hepsinde bütünüyle aynı bildirimlere ulaşılıyorsa hata,
yalnızca ad statik olmayan bir veri elemanının ya da fonksiyonun adıysa ve nesnede
bildirimin ait olduğu tabandan birden fazla alt nesne varsa oluşur (Kısım 6.11).

```cpp
class A  { public: void func(int);    };
class B  { public: void func(double); };
class AB : public A, public B { };

AB x;
x.func(87);      // çift anlamlılık hatası
x.func(1.9);     // çift anlamlılık hatası
x.A::func(87);   // nitelenerek çözülür
```

**Taban sınıfların yazılma sırası** kurulma sırasını belirler: sanal olmayan doğrudan
taban sınıflar bildirimdeki sırayla kurulur (sanal taban sınıflar bunlardan önce kurulur;
Kısım 6.11). Nesne içindeki yerleşim sırası ise belirtilmemiştir. Türemiş nesnenin içinde
iki taban sınıfın da ayrı birer alt nesnesi vardır. Yukarıdaki ilk örnekteki `A` ve `B`
sanal fonksiyon taşıdığı için alt nesneleri sıfır boyutlu olamaz; bu yüzden `A*` ve `B*`
dönüşümleri aynı adresi vermez.

**Kopyalama ve taşıma.** Derleyicinin yazdığı fonksiyonlar taban sınıf kısımlarını
bildirimdeki sırayla, her birini kendi türüne uygun biçimde kopyalar ya da taşır. Siz
yazarsanız her taban sınıfı ayrıca anmanız gerekir; anmadığınız taban sınıf kurucu işlevde
varsayılan kurucu işleviyle kurulur, atamada eski değerinde kalır (Cilt I, Kısım 17.11):

<!-- kod-baglam
class A { };
class B { };
-->
```cpp
class AB : public A, public B {
public:
    AB() = default;
    AB(const AB& other) : A(other), B(other) { }
    AB& operator=(const AB& other)
    {
        A::operator=(other);
        B::operator=(other);
        return *this;
    }
};
```

İlk değer verme listesine önce `B(other)` yazsanız da kurucu işlevler bildirimdeki sırayla
çağrılır.

**Kalıtımla alınan kurucu işlevler** (Cilt I, Kısım 17.12). Kurucu işlevleri alınacak
her taban sınıf `using` ile ayrıca anılır. Seçilen kurucu işlev yalnızca geldiği taban
sınıf kısmını kurar; öteki taban sınıflar varsayılan kurucu işlevleriyle kurulur:

```cpp
class Konum {
public:
    Konum() = default;
    explicit Konum(int x) : x_{x} { }
private:
    int x_{0};
};

class Renk {
public:
    Renk() = default;
    explicit Renk(int kod) : kod_{kod} { }
    explicit Renk(const std::string& ad) : kod_{static_cast<int>(ad.size())} { }
private:
    int kod_{0};
};

class Simge : public Konum, public Renk {
public:
    using Konum::Konum;
    using Renk::Renk;
};

Simge s{std::string{"mavi"}};    // Konum() ve Renk(const std::string&)
Simge t{5};                      // çift anlamlılık hatası: Konum(int) mi, Renk(int) mi?
```

Çözüm, türemiş sınıfta o parametrelerle kendi kurucu işlevinizi yazmaktır:
`explicit Simge(int x) : Konum(x), Renk(x) { }`. Taban sınıflardan birinin varsayılan
kurucu işlevi yoksa ötekinden alınan kurucu işlevle nesne kurmak sentaks hatasıdır.
