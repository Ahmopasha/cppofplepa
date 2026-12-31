---
cilt: "I — Temel"
kisim: "14 — Operator Overloading"
baslik: "14.5 Sık overload edilen operatörler"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++20)"
---

## 14.5 Sık *overload* edilen operatörler

**Aritmetik operatörler.** Üye olmayan fonksiyon olarak, sınıfın bulunduğu isim alanında
(Kısım 16.2) yazın; `const` referans alın, değer döndürün.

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

**Akım operatörleri.** Sınıfın üyesi olamazlar (Kısım 14.3). Sınıfın bulunduğu isim
alanında yazın; argümana bağlı isim arama onları orada bulur (Kısım 16.5). Akımı
referansla alır ve referansla döndürürler; zincirleme kullanım bu sayede çalışır.
`private` bölüme erişmeleri gerekiyorsa Kısım 14.4'teki gibi `friend` yapılırlar:

```cpp
class Kesir {
    int pay{}, payda{1};
public:
    friend std::ostream& operator<<(std::ostream& os, const Kesir& k)
    {
        return os << k.pay << '/' << k.payda;
    }

    friend std::istream& operator>>(std::istream& is, Kesir& k)
    {
        int p{}, q{};
        char ayirici{};

        if (is >> p >> ayirici >> q) {
            if (ayirici == '/' && q != 0) {
                k.pay = p;
                k.payda = q;
            }
            else {
                is.setstate(std::ios::failbit);     // geçersiz giriş: okuma başarısız
            }
        }
        return is;
    }
};
```

`operator>>` okuduğu değeri nesneye yazacağı için onu `const` olmayan referansla alır.
Okuma başarısız olursa nesneyi değiştirmez; çağıran kod başarısızlığı akımın durumundan
(Kısım 26.3) anlar: `if (std::cin >> k)`.

**Çağrı operatörü** *(function call operator)*. Üye fonksiyon olmak zorundadır;
Kısım 14.2'deki operand sayısı kuralı ona uygulanmaz, parametre sayısını siz seçersiniz.
`operator()` tanımlayan bir sınıfın nesnesi fonksiyon gibi çağrılabilir. Böyle
çağrılabilen nesnelere **fonksiyon nesnesi** *(function object)* denir:

```cpp
class Buyuktur {
    int esik;
public:
    explicit Buyuktur(int e) : esik{e} { }
    bool operator()(int x) const { return x > esik; }
};

int main()
{
    Buyuktur b{10};
    bool sonuc = b(15);         // b.operator()(15): true
}
```

Fonksiyondan farkı, veri elemanlarında bilgi taşıyabilmesidir; buradaki `esik` böyledir.
Lambda ifadeleri (Kısım 24) böyle bir sınıfı sizin yerinize yazdırmanın kısa yoludur.

**`*` ve `->` operatörleri.** Gösterici gibi kullanılan sınıflarda, örneğin akıllı
göstericilerde (Kısım 25) ve iteratörlerde (Kısım 23.2) çoğunlukla birlikte *overload*
edilir. `operator->` üye fonksiyon olmak zorundadır ve bir gösterici ya da kendisi de `->`
ile kullanılabilen bir nesne döndürür: `p->f()` ifadesi `(p.operator->())->f()` demektir.

```cpp
class YaziGosterici {
    std::string* p;
public:
    explicit YaziGosterici(std::string* ptr) : p{ptr} { }
    std::string& operator*() const { return *p; }
    std::string* operator->() const { return p; }
};

int main()
{
    std::string s{"merhaba"};
    YaziGosterici yp{&s};

    *yp = "selam";              // s artık "selam"
    auto n = yp->size();        // s.size()
}
```

İkisi de `const` üye fonksiyondur, çünkü `YaziGosterici` nesnesinin kendisini
değiştirmezler; gösterilen nesnenin değiştirilebilmesi bundan etkilenmez.
