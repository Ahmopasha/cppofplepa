---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.4 İsim arama ve gönderim deyimleri"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 14.4 İsim arama ve gönderim deyimleri

### Overloader

Birden fazla lambdayı tek bir çağrılabilir nesnede birleştirir. `std::visit` ile
kullanmak için yazılır (bkz. Kısım 11.5).

```cpp
template<typename... Ts>
struct Overloader : Ts... { using Ts::operator()...; };

template<typename... Ts>
Overloader(Ts...) -> Overloader<Ts...>;         // deduction guide
```

<!-- kod-baglam
std::variant<int, std::string> v;
-->
```cpp
std::visit(Overloader{
    [](int i)                { std::cout << "tamsayı: " << i; },
    [](const std::string& s) { std::cout << "yazı: " << s; }
}, v);
```

Deyim, değişken sayıda parametreli kalıtımı ve `using` bildirimiyle paket açmayı (bkz.
Kısım 4.5) birlikte kullanır. C++17'de bunlara bir *deduction guide* eklemek gerekir (bkz.
Kısım 4.7). `Overloader` lambdalardan kurulduğunda kurucu işlev bildirmez, kalıtımla da
almaz; sanal fonksiyonu yoktur, tabanları `public`'tir ve sanal değildir. Bu yüzden bir
**bileşik türdür** (Cilt I Kısım 3.10). C++17'den itibaren taban sınıfları olan sınıflar
da bu koşullarla bileşik tür olabilir; küme parantezindeki değerler önce taban alt
nesnelerine verilir. C++20'den itibaren, *deduction guide* yazılmamışsa, bileşik bir sınıf
şablonu için boş olmayan bir ilk değer listesinden çıkarım yapan ek bir aday kullanılır;
yukarıdaki örnekteki *deduction guide* satırı silinirse lambda türleri bu adayla çıkarılır;
yani C++20'de o satır gerekmez.

### ADL Fallback

Kullanıcının kendi türü için özelleştirebileceği bir fonksiyonu, özelleştirmediğinde
varsayılan bir sürüme düşecek şekilde çağırmaktır.

```cpp
namespace detay {
    using std::swap;                 // varsayılanı görünür kıl
    template<typename T>
    void takasla(T& a, T& b) { swap(a, b); }    // nitelenmemiş çağrı
}
```

`swap` nitelenmeden çağrıldığı için, `T`'nin isim alanında bir `swap` varsa ADL onu bulur
(bkz. Cilt I Kısım 16.5); yoksa `using` ile getirilen `std::swap` kullanılır.

### Return Type Resolver

Geri dönüş türünün, `=` ile ilk değer verdiği değişkenin türüne göre belirlenmesini
sağlar. Normalde mümkün değildir; tür dönüştürme operatör fonksiyonu şablonu ile kurulur
(bkz. Kısım 16.1).

```cpp
struct Olustur {
    template<typename T>
    operator T() const { return T{}; }
};

int x = Olustur{};                  // T = int
std::string s = Olustur{};          // T = std::string
```

Var olan bir nesneye atamada her türde çalışmaz: `s = Olustur{};` sentaks hatasıdır, çünkü
`std::string`'in atama *overload*'larından hangisinin seçileceği çift anlamlıdır. Küme
paranteziyle ilk değer vermede ise (`std::string s{Olustur{}};` ya da
`std::string s = {Olustur{}};`) kod derlenir, ama `T = char` seçilir ve boş yazı yerine
tek karakterlik bir yazı oluşur.
