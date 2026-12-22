---
cilt: "I — Temel"
kisim: "32 — Çağrılabilir Nesneler"
baslik: "32.3 Üye Göstericileri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 32.3 Üye Göstericileri

**Üye göstericisi *(pointer to member)*, bir nesneyi değil, bir sınıfın hangi üyesinin
kullanılacağını gösterir.** Hangi nesnenin üyesi olduğu, kullanılırken `.*` ya da `->*`
operatörüyle belirtilir.

### Veri elemanı göstericisi

```cpp
struct Nokta { int x = 1, y = 2; };

Nokta n;
int* a = &n.x;                 // sıradan gösterici: n nesnesinin x'i
int Nokta::* p = &Nokta::x;    // üye göstericisi: herhangi bir Nokta'nın x'i

n.*p = 10;                     // n.x: 10
Nokta* np = &n;
p = &Nokta::y;
np->*p = 20;                   // n.y: 20
```

`p`'nin türü `int Nokta::*`'dır; `auto p = &Nokta::x;` de yazılabilir. Üye göstericisi
`nullptr` olabilir ve o durumda kullanılması tanımsız davranıştır.

### Üye fonksiyon göstericisi

```cpp
class Hesap {
    int bakiye = 0;
public:
    void yatir(int n) { bakiye += n; }
    void cek(int n) { bakiye -= n; }
    int oku() const { return bakiye; }
    static int faiz(int n) { return n / 10; }
};

void (Hesap::*f)(int) = &Hesap::yatir;
int (Hesap::*g)() const = &Hesap::oku;
int (Hesap::*k)() = &Hesap::oku;   // sentaks hatası

Hesap h;
(h.*f)(100);                   // h.yatir(100)
f = &Hesap::cek;
(h.*f)(30);                    // h.cek(30)
std::cout << (h.*g)();         // 70
h.*f(30);                      // sentaks hatası
```

- `&` zorunludur: sıradan fonksiyon isminden farklı olarak `Hesap::yatir` kendiliğinden
  göstericiye dönüşmez.
- `(h.*f)` parantezi zorunludur, çünkü çağrının önceliği `.*`'dan yüksektir. Sınıfın kendi
  üye fonksiyonu içinde `(this->*f)(100)` yazılır.
- `const`, türün parçasıdır: `&Hesap::oku`, `const`'suz `int (Hesap::*)()` türüne
  atanamaz.

`static` üye fonksiyon çağrılmak için bir nesneye ihtiyaç duymadığı için (Kısım 12.14)
göstericisi sıradan bir fonksiyon göstericisidir:

```cpp
int (*s)(int) = &Hesap::faiz;
std::cout << s(200);           // 20
```

Türün yazımı uzundur; tür eş ismi (Kısım 16.1) okunurluğu artırır. Aşağıda bir dizide
tutulan üye fonksiyon göstericileri sırayla kullanılıyor:

```cpp
using Islem = void (Hesap::*)(int);

Islem islemler[] = {&Hesap::yatir, &Hesap::cek};
Hesap hesap;
for (Islem i : islemler)
    (hesap.*i)(50);            // önce yatir(50), sonra cek(50)
```

Üye göstericileri `std::invoke` ile (Cilt II, Kısım 4.13) ya da `std::mem_fn` ile
sarılarak (Kısım 32.4) öteki çağrılabilirlerle aynı biçimde çağrılabilir.
