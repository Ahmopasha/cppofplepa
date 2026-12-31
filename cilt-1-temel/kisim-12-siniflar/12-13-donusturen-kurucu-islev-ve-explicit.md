---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.13 Dönüştüren kurucu işlev ve `explicit`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.13 Dönüştüren kurucu işlev ve `explicit`

Tek argümanla çağrılabilen ve `explicit` olmayan kurucu işlevler, başka türden bir değerin
bu sınıfın türüne **örtülü olarak dönüşmesini** sağlar. `explicit` olmayan kurucu
işlevlere **dönüştüren kurucu işlev** *(converting constructor)* denir.

```cpp
class Myclass {
public:
    Myclass(int);
};

void func(Myclass);

func(12);           // int → Myclass örtülü dönüşümü
Myclass m = 20;     // yine örtülü dönüşüm
```

Bu dönüşüm bazen istenir, çoğu zaman istenmez. İstenmediğinde `explicit` kullanılır:

<!-- kod-baglam
class Myclass;
void func(Myclass);
-->
```cpp
class Myclass {
public:
    explicit Myclass(int);
};

func(12);              // artık sentaks hatası
Myclass m = 20;        // sentaks hatası
Myclass m2{20};        // geçerli — açık çağrı
```

> **Tek argümanla çağrılabilen kurucu işlevlerinizi `explicit` yapın** (kopyalayan ve
> taşıyan kurucu işlevler bunun dışındadır, Kısım 13). Örtülü dönüşümü bilinçli olarak
> isteyene kadar varsayılan bu olmalıdır. `explicit` olmayan bir kurucu işlev, yanlışlıkla
> yazılmış bir çağrının sessizce geçerli olmasına yol açar.

Parametre türünün `int` olması şart değildir; `double`, `const char*` ve diğer türler de
aynı sonucu doğurur. C++20'den itibaren `explicit` bir koşula da bağlanabilir (Cilt II,
Kısım 16.7).
