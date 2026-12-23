---
cilt: "I — Temel"
kisim: "32 — Çağrılabilir Nesneler"
baslik: "32.4 `std::mem_fn`, `std::not_fn` ve `std::bind`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2026-12 (C++20)"
---

## 32.4 `std::mem_fn`, `std::not_fn` ve `std::bind`

Bu üç fonksiyon şablonu (`<functional>`), verilen bir çağrılabilirden yeni bir
çağrılabilir üretir. Döndürdükleri tür belirtilmemiştir; sonuç `auto` ile tutulur ya da
doğrudan bir algoritmaya verilir.

### `std::mem_fn`

Üye göstericisini (Kısım 32.3) sıradan bir çağrılabilire dönüştürür. Nesne ilk argüman
olur; nesnenin kendisi, göstericisi ya da akıllı göstericisi verilebilir:

```cpp
class Tarih {
    int g, a, y;
public:
    Tarih(int gun, int ay, int yil) : g{gun}, a{ay}, y{yil} { }
    int yil() const { return y; }
};

Tarih t{17, 9, 1993};
auto f = std::mem_fn(&Tarih::yil);
std::cout << f(t) << ' ' << f(&t) << '\n';     // 1993 1993

std::vector<Tarih> tarihler{{1, 1, 2020}, {5, 3, 2024}};
std::vector<int> yillar;
std::transform(tarihler.begin(), tarihler.end(), std::back_inserter(yillar),
               std::mem_fn(&Tarih::yil));      // yillar: 2020 2024
```

Standart kütüphane sınıflarının üye fonksiyonlarını böyle kullanmayın; lambda yazın:
`[](const std::string& s) { return s.size(); }`.

> **Standart Notu — C++20**
> **C++20 öncesi:** `&std::string::size` gibi bir gösterici oluşturmak yasak değildi, ama
> gerçekleme üye fonksiyonu farklı bir imzayla bildirebildiği için göstericinin türü
> garanti değildi.
> **C++20 ile:** Böyle bir gösterici oluşturan programın davranışı belirtilmemiştir;
> program derlenmeyebilir de.
> **Neden değişti:** Programlar kütüphane fonksiyonlarının imzasına bağımlı kalmasın ve
> kütüphaneye ileride yeni *overload*'lar ya da varsayılan argümanlar eklenebilsin diye
> (P0551R3, P0921R2).

### `std::not_fn`

C++17'de gelen `std::not_fn`, çağrılabilirin sonucunun mantıksal tersini veren bir
çağrılabilir döndürür:

```cpp
bool cift_mi(int n) { return n % 2 == 0; }

std::vector<int> v{1, 2, 3, 4, 5};
auto c = std::count_if(v.begin(), v.end(), cift_mi);                 // 2
auto t = std::count_if(v.begin(), v.end(), std::not_fn(cift_mi));    // 3
```

### `std::bind`

Bir çağrılabilirin argümanlarından bazılarını ya da hepsini önceden bağlar. Çağrı
sırasında verilecek argümanların yerine `std::placeholders` isim alanındaki
**yer tutucular** *(placeholder)* yazılır: `_1` çağrının birinci, `_2` ikinci
argümanıdır.

```cpp
void yaz(int a, int b, int c)
{
    std::cout << a << ' ' << b << ' ' << c << '\n';
}

int main()
{
    using namespace std::placeholders;

    auto f = std::bind(yaz, 10, 11, 12);
    f();                                       // 10 11 12
    auto g = std::bind(yaz, _2, 11, _1);
    g(1, 2);                                   // 2 11 1
}
```

**Bağlanan argümanlar değerle saklanır:** bir değişken verilirse kopyası tutulur.
Nesnenin kendisi bağlanacaksa `std::ref` kullanılır; `std::cout` kopyalanamadığı ve
taşınamadığı için yalnızca `std::ref` ile bağlanabilir. Yer tutucuyla verilen argüman
ise kopyalanmadan iletilir:

```cpp
void artir(int& a, int& b) { ++a; ++b; }

int x = 10, y = 20;
std::bind(artir, x, std::ref(y))();                         // x: 10, y: 21
std::bind(artir, std::placeholders::_1, std::ref(y))(x);    // x: 11, y: 22
```

Üye fonksiyon da bağlanabilir; nesne ilk argümandır: `std::bind(&Tarih::yil, t)`.

**Yeni kodda lambda tercih edin.** Neyin kopyalandığı, neyin referansla alındığı ve
argümanların nereye gittiği lambdada açıkça görünür:

```cpp
int sinir = 3;
std::vector<int> v{1, 2, 3, 4, 5};

auto f = std::bind(std::greater<int>{}, std::placeholders::_1, sinir);
auto g = [sinir](int n) { return n > sinir; };

std::cout << std::count_if(v.begin(), v.end(), f) << '\n';    // 2
std::cout << std::count_if(v.begin(), v.end(), g) << '\n';    // 2
```
