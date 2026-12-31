---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.7 `const` üye fonksiyonlar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.7 `const` üye fonksiyonlar

Parametre listesinin ardına `const` yazılan üye fonksiyon, çağrıldığı nesnenin **problem
alanındaki değerini değiştirmeyeceğini** taahhüt eder.

```cpp
class Myclass {
    int x;
public:
    int get() const { return x; }    // const üye fonksiyon
    void set(int v) { x = v; }
};
```

İki sonucu vardır. Gövdesinde, fonksiyonun çağrıldığı nesnenin veri elemanlarını doğrudan
ya da `this` üzerinden değiştiremezsiniz (`mutable` olanlar dışında, Kısım 12.15). Ve
**`const` bir nesne ya da `const` nesneye bağlı referans veya `const` nesneyi gösteren
gösterici (`const Myclass&`, `const Myclass*`) üzerinden, `static` olmayan üye
fonksiyonlardan yalnızca `const` olanlar çağrılabilir** (sonlandırıcı işlev, Kısım 12.9,
ve C++23'te nesne parametresi `const` nesneyi kabul eden açık nesne parametreli üye
fonksiyonlar, Cilt II, Kısım 16.3, bunun dışındadır).

```cpp
/*
 * const nesne ilk değer almalı (bkz. 6.1);
 * {} value-initialization yapar, x sıfırlanır (bkz. 3.3)
 */
const Myclass cm{};
cm.get();      // geçerli
cm.set(10);    // sentaks hatası
```

> **Nesnenin durumunu değiştirmeyen her üye fonksiyonu `const` yapın.** Bunu ihmal
> ederseniz sınıfınız `const` nesnelerle ve `const` referanslarla kullanılamaz hâle gelir.
> Sonradan eklemek zincirleme değişiklik getirebilir: fonksiyonun aynı nesne için
> çağırdığı öteki üye fonksiyonların da `const` nesneyle çağrılabilmesi, yani çoğunlukla
> `const` olması gerekir.

`const` ve `const` olmayan iki sürüm aynı anda bildirilebilir; `const`luk
*function overloading*'de ayırt edici bir özelliktir.
