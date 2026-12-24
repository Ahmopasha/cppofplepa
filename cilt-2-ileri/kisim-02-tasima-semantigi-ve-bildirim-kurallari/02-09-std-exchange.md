---
cilt: "II — İleri"
kisim: "2 — Taşıma Semantiği ve Bildirim Kuralları"
baslik: "2.9 `std::exchange`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 2.9 `std::exchange`

**`std::exchange(x, yeni)`, `x`'e yeni değeri atar ve `x`'in eski değerini döndürür**
(`<utility>`, C++14). Eski değer `x`'ten `std::move` ile alınır; türün taşıyan kurucu
işlevi varsa eski değer kopyalanmaz.

Asıl kullanım yeri taşıyan fonksiyonlardır. Taşımanın iki adımı, kaynağı almak ve
kaynağı devralınmış nesneyi güvenli bir duruma getirmek (Cilt I, Kısım 13.7), tek
ifadede birleşir:

```cpp
class Yazi {
    char* p = nullptr;
public:
    // öteki kurucu işlevler gösterilmedi
    ~Yazi() { delete[] p; }
    Yazi(Yazi&& other) noexcept : p{std::exchange(other.p, nullptr)} { }

    Yazi& operator=(Yazi&& other) noexcept
    {
        if (this != &other) {
            delete[] p;
            p = std::exchange(other.p, nullptr);
        }
        return *this;
    }
};
```

`if (this != &other)` denetimi *self-move assignment* içindir (Kısım 2.5).

`p{std::move(other.p)}` aynı işi görmez: göstericiler ve aritmetik türler için taşıma
kopyalamadır, `other.p` eski değerinde kalır ve bellek iki kez serbest bırakılır.

### Başka kullanımlar

Eski değer hem okunacak hem değiştirilecekse geçici bir değişken yazmaktan kurtarır:

```cpp
bool degisti = true;
if (std::exchange(degisti, false))        // oku ve sıfırla
    std::cout << "kaydedildi\n";

std::vector<int> v{1, 2, 3};
auto eski = std::exchange(v, {});         // eski: 1 2 3, v boş

long long a = 0, b = 1;
for (int i = 0; i < 8; ++i) {
    std::cout << a << ' ';                // 0 1 1 2 3 5 8 13
    a = std::exchange(b, a + b);
}
```

İkinci argümana `{}` yazılabilir, çünkü bu parametrenin türü çıkarılamadığında varsayılan
olarak birinci argümanın türü kullanılır.

C++20'den itibaren `constexpr`'dır. C++23'ten itibaren, türün taşınarak kurulması ve yeni
değerin atanması hata göndermiyorsa `noexcept`'tir.

`std::exchange` atomik değildir; aynı değişkene birden çok iş parçacığı erişiyorsa
`std::atomic`'in `exchange` üye fonksiyonu kullanılır (Kısım 15.8).
