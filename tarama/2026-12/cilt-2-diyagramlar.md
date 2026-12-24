# Diyagramlar, Cilt II — doğrulama (Aralık 2026)

Aşama 4'te Cilt II'ye eklenen üç şeklin kaynakları ve test kodları. Bölüm adları C++23
(N4950) metnindendir.

| Şekil | Yer | Kaynak |
|---|---|---|
| `deger-kategorileri.svg` | 1.1.1 | [basic.lval]/1 (GL-Value, X-Value, L-Value, R-Value tanımları) ve /2 (her ifade üç temel kategoriden tam birine aittir) |
| `vptr-yerlesimi.svg` | 6.1 | [class.virtual]: standart yalnızca son geçersiz kılanı tanımlar; gönderimin nasıl gerçekleneceğini anlatmaz, vtable ve vptr adları orada geçmez |
| `elmas-kalitim.svg` | 6.11 | [class.mi]/4 (sanal olmayan her taban için ayrı, sanal taban için tek alt nesne); [class.derived.general]/5 (taban alt nesnelerinin sırası belirtilmemiştir) |

`vptr`'nin ve tablonun yeri test edilemez; şeklin tanıtım cümlesi bunun yaygın bir
gerçekleme olduğunu söyler. Test, şeklin gösterdiği sonuçları sınar.

```cpp
#include <iostream>
#include <type_traits>
#include <utility>

struct Base { virtual int f() { return 1; } virtual int g() { return 2; } };
struct Derived : Base { int f() override { return 3; } };

struct Device { int n{}; };
struct Fax1 : Device { };
struct Modem1 : Device { };
struct FaxModem1 : Fax1, Modem1 { };
struct Fax2 : virtual Device { };
struct Modem2 : virtual Device { };
struct FaxModem2 : Fax2, Modem2 { };

int main()
{
    int x = 1;
    static_assert(std::is_lvalue_reference_v<decltype((x))>);               // L-Value
    static_assert(std::is_rvalue_reference_v<decltype((std::move(x)))>);    // X-Value
    static_assert(!std::is_reference_v<decltype((10))>);                    // PR-Value

    Derived d;
    Base* p = &d;
    bool ok = p->f() == 3 && p->g() == 2;

    static_assert(!std::is_convertible_v<FaxModem1*, Device*>);    // iki Device: belirsiz
    static_assert(std::is_convertible_v<FaxModem2*, Device*>);     // tek Device
    FaxModem1 a;
    Device* a1 = static_cast<Fax1*>(&a);
    Device* a2 = static_cast<Modem1*>(&a);
    FaxModem2 b;
    Device* b1 = static_cast<Fax2*>(&b);
    Device* b2 = static_cast<Modem2*>(&b);
    ok = ok && a1 != a2 && b1 == b2;

    std::cout << ok << x;
    return ok ? 0 : 1;
}
```
