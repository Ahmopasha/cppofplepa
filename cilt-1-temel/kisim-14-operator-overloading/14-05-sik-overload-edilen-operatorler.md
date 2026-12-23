---
cilt: "I — Temel"
kisim: "14 — Operator Overloading"
baslik: "14.5 Sık overload edilen operatörler"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++20)"
---

## 14.5 Sık *overload* edilen operatörler

**Aritmetik operatörler.** Global yazın, `const` referans alın, değer döndürün.

```cpp
Kesir operator+(const Kesir&, const Kesir&);
```

`+=` biçimini üye fonksiyon olarak yazıp `+`'yı ona dayandırmak yaygın bir düzendir; tek
yerde mantık, iki operatör.

**Karşılaştırma operatörleri.** C++20 öncesinde altı karşılaştırma operatörünün her biri
ayrı yazılırdı; `==` ve `<` yazıp diğerlerini bunlar cinsinden tanımlamak yaygındı.
C++20'de `!=` ifadeleri `==` kullanılarak, sıralama ifadeleri de
**üç yollu karşılaştırma operatörü** *(three-way comparison operator)* `<=>` tanımlıysa o
kullanılarak yeniden yazılabilir; operatörü ayrıca yazdıysanız hangisinin kullanılacağına
*overload resolution* (Kısım 9) karar verir: **Cilt II, Kısım 16.4.**

**İndisleme operatörü.** Üye fonksiyon olmak zorundadır. `const` ve `const` olmayan iki
sürüm yazılır:

<!-- kod-baglam
class Dizi {
public:
@kod@
};
-->
```cpp
int&       operator[](std::size_t i);
const int& operator[](std::size_t i) const;
```

Köşeli parantezin içine parantezsiz bir virgül operatörü yazmak C++20'de artık
önerilmiyordu; C++23'te ise buradaki virgül argümanları ayırır. Virgül operatörü
gerçekten isteniyorsa ifade parantez içine alınır:

```cpp
int a[5]{};

a[(1, 2)] = 31;        // a[2]: C++20'de de C++23'te de geçerli
```

> **Standart Notu — C++23**
> **C++23 öncesi:** `a[1, 2]` içindeki virgül, virgül operatörüydü; soldaki operandın
> değerini atıp sağdakini verdiği için ifade `a[2]` demekti. C++20'de bu yazım artık
> önerilmiyordu.
> **C++23 ile:** Virgül argümanları ayırır; yerleşik `[]` ve tek parametreli bir
> `operator[]` tek argüman aldığı için aynı ifade sentaks hatasıdır.
> **Neden değişti:** Köşeli parantezdeki virgül operatörü kafa karıştırıyor ve hataya yol
> açıyordu; bu yazım çok boyutlu erişim için daha yararlıydı (P1161R3, P2128R6).

**Akım operatörleri.** Global olmak zorundadır. Akımı referansla alır ve referansla
döndürür; zincirleme kullanım bu sayede çalışır.

```cpp
std::ostream& operator<<(std::ostream& os, const Kesir& k)
{
    return os << k.pay << '/' << k.payda;
}
```
