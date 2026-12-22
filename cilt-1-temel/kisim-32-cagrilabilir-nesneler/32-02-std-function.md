---
cilt: "I — Temel"
kisim: "32 — Çağrılabilir Nesneler"
baslik: "32.2 `std::function`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 32.2 `std::function`

Her lambdanın türü ayrıdır; bir fonksiyonun göstericisi ile bir fonksiyon nesnesinin türü
de farklıdır. **`std::function<R(Args...)>`, `Args...` türünden argümanlarla çağrılıp `R`
veren farklı çağrılabilirleri aynı türle tutar** (`<functional>`).
`std::function<int(int)>`, bir `int` ile çağrılıp `int` veren çağrılabilirleri tutar:

```cpp
int kare(int n) { return n * n; }

struct Carp {
    int k;
    int operator()(int n) const { return k * n; }
};

int main()
{
    std::function<int(int)> f = kare;       // fonksiyon
    std::cout << f(5) << ' ';               // 25
    f = Carp{3};                            // fonksiyon nesnesi
    std::cout << f(5) << ' ';               // 15
    int ek = 100;
    f = [ek](int n) { return n + ek; };     // lambda
    std::cout << f(5) << '\n';              // 105
}
```

İmzanın birebir aynı olması gerekmez: `int` ile çağrılabilmesi ve sonucun `int`'e örtülü
dönüşebilmesi yeterlidir.

### Nerede kullanılır

Çağrılabilirin **çalışma zamanında seçildiği ya da saklandığı** yerlerde. Fonksiyon
parametresi, geri dönüş değeri, veri elemanı ya da kap öğesi olabilir. Aşağıdaki
fonksiyon, seçtiği çağrılabiliri döndürüyor:

```cpp
std::function<int(int, int)> sec(char islem)
{
    switch (islem) {
    case '+': return [](int a, int b) { return a + b; };
    case '*': return std::multiplies<int>{};     // hazır fonksiyon nesnesi
    default:  return nullptr;               // boş
    }
}
```

`switch`'in dallarındaki türler farklıdır; hepsi aynı dönüş türüne dönüşür. Çağrılabiliri
yalnızca hemen çağıracak bir fonksiyonda ise şablon parametresi yeter; `std::function`
çağrıyı dolaylı yapar ve bunun ek bir maliyeti olabilir (Cilt II, Kısım 14.3).

### Boş `std::function`

Varsayılan kurucu işlevle ya da `nullptr` ile oluşturulan nesne boştur. `bool`'a dönüşümle
sınanır; boş nesneyi çağırmak `std::bad_function_call` türünden bir hata gönderir
(Kısım 18.4):

```cpp
std::function<int(int, int)> f = sec('?');

if (f)
    std::cout << f(3, 4) << '\n';

try {
    f(3, 4);
}
catch (const std::bad_function_call&) {
    std::cout << "boş\n";                   // yazılır
}
```

### Çağrılabilir kopyalanır

`std::function`, verilen nesnenin bir kopyasını tutar; `std::function` kopyalanınca o da
kopyalanır. Bu yüzden tutulan nesne kopyalanabilir olmalıdır: `std::unique_ptr`'yi
kendi içine taşıyan bir lambda (`[p = std::move(p)]`) verilemez. Durumu olan bir
nesnenin kendisi çağrılsın isteniyorsa `std::ref` kullanılır:

```cpp
struct Sayac {
    int n = 0;
    void operator()() { ++n; }
};

Sayac s;
std::function<void()> f = s;
f();                           // kopya artar; s.n: 0
f = std::ref(s);
f();                           // s.n: 1
```
