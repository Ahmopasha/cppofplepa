---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.1 Tür dönüştürme operatör fonksiyonları"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 16.1 Tür dönüştürme operatör fonksiyonları

Cilt I Kısım 12.13'te, dönüştüren kurucu işlevin **başka türden sizin türünüze** dönüşüm
sağladığını görmüştük. Ters yön, yani **sizin türünüzden başka türe** dönüşüm, tür
dönüştürme operatör fonksiyonuyla sağlanır.

```cpp
class Kesir {
    int pay, payda;
public:
    Kesir(int p, int q) : pay{p}, payda{q} { }
    operator double() const { return static_cast<double>(pay) / payda; }
};

Kesir k{1, 2};
double d = k;          // 0.5
```

Yazımın üç özelliği vardır: geri dönüş türü **yazılmaz** (isimden anlaşılır), nesne
parametresi dışında parametre almaz ve `static` olamaz. Neredeyse her zaman `const`
olmalıdır. C++23'ten itibaren nesne parametresi açıkça da yazılabilir (Kısım 16.3).

Hedef tür bir referans da olabilir: `operator int&()` tanımlayan bir sınıfın nesnesiyle
ilk değer alan `int&` türünden bir referans, fonksiyonun döndürdüğü `int` nesnesine
doğrudan bağlanır; geçici bir `int` oluşmaz.

Bu fonksiyonlar örtülü dönüşüm zinciri oluşturur ve beklenmedik yerlerde devreye girer:

```cpp
if (k) { }             // double'a dönüşür, sonra bool'a
k + 1;                 // double aritmetiği
```

> **Tür dönüştürme operatör fonksiyonlarını `explicit` yapın.** Dönüştüren kurucu işlevler
> için verilen tavsiyenin (Cilt I 12.13) aynısı; sebep de aynı.

<!-- kod: satir-satir -->
<!-- kod-baglam
struct Kesir { explicit operator double() const; };
void ornek(Kesir k)
{
@kod@
}
-->
```cpp
explicit operator double() const;

double d = k;                          // sentaks hatası
double d = static_cast<double>(k);     // açık çağrı
```

`explicit operator bool()` özel bir durumdur: örneğin `if` ve `while` koşullarında,
yerleşik `!`, `&&` ve `||` operatörlerinin operandlarında **açık çağrı olmadan** devreye
girer. Bu konumlardaki ifade, `bool t(e);` bildirimindeki gibi doğrudan ilk değer
verilerek `bool`'a dönüştürülür; buna **`bool`'a bağlamsal dönüşüm**
*(contextual conversion to bool)* denir. Bu dönüşümde `explicit` bir tür dönüştürme
operatör fonksiyonu da kullanılabilir, ama yalnızca `bool`'a dönüştürüyorsa;
`explicit operator double()` bu yoldan da devreye girmez. Akıllı göstericiler ve akım
sınıfları bu mekanizmayı kullanır; `if (p)` ve `while (std::cin >> x)` böyle çalışır.
