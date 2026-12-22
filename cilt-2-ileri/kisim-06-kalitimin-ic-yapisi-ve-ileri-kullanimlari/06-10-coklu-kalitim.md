---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.10 Çoklu kalıtım"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 6.10 Çoklu kalıtım

Bir sınıf birden fazla taban sınıftan türetilebilir. Kalıtımların hepsi `public` ise iki
taraflı is-a ilişkisi kurulur.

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
hepsinde **aynı anda** aranır. Birden fazla tabanda bulunursa çift anlamlılık hatası
oluşur; fonksiyon yüklemesi devreye girmez, çünkü kapsamlar farklıdır.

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
