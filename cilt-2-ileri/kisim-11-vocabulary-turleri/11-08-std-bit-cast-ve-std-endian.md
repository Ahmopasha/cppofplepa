---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.8 `std::bit_cast` ve `std::endian`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 11.8 `std::bit_cast` ve `std::endian`

İkisi de C++20 ile gelen `<bit>` başlık dosyasındadır. Başlığın bit sayan ve kaydıran
fonksiyonları Cilt I, Kısım 23.29'dadır.

### `std::bit_cast`

**`std::bit_cast<Hedef>(kaynak)`, kaynak nesnenin bitlerini taşıyan `Hedef` türünden yeni
bir nesne döndürür.** `static_cast` değeri dönüştürür; `std::bit_cast` bitleri korur, bu
yüzden aynı bitler hedef türde başka bir değer olarak okunur:

```cpp
float f = 1.0f;

auto a = static_cast<std::uint32_t>(f);      // 1
auto b = std::bit_cast<std::uint32_t>(f);    // f'nin bitleri
```

`float`'ın gösterimi gerçeklemeye bağlıdır; 32 bitlik IEEE 754 biçiminde `b`'nin değeri
`0x3F800000`'dır.

İki türün boyutu aynı olmalı, ikisi de *trivially copyable* olmalıdır. Bunlar, değeri
yalnızca baytları kopyalanarak kopyalanabilen türlerdir: yerleşik türler ile sanal
fonksiyonu ve sanal tabanı olmayan, kopyalayan ve taşıyan kurucu işlevlerini, atama
operatörlerini ve sonlandırıcı işlevini derleyicinin yazdığı, bütün elemanları ve
tabanları da böyle olan sınıflar bunlardandır. İki koşul da derleme sırasında denetlenir:

```cpp
struct Cift {
    std::uint16_t a;
    std::uint16_t b;
};

struct Kayit {
    std::uint32_t n;
    Kayit(const Kayit&);                // kopyalayan kurucu işlevi programcı yazıyor
};

auto n = std::bit_cast<std::uint32_t>(Cift{1, 2});    // değeri bayt sırasına bağlı
auto c = std::bit_cast<Cift>(n);                      // c.a 1, c.b 2

std::bit_cast<std::uint64_t>(1.0f);     // sentaks hatası: boyutlar farklı
std::bit_cast<Kayit>(n);                // sentaks hatası: trivially copyable değil
```

`std::bit_cast`, türlerden biri ya da alt nesnelerinden birinin türü gösterici, `union`,
üye göstericisi ya da `volatile` olmadıkça ve referans eleman içermedikçe sabit ifadede
kullanılabilir:

```cpp
constexpr auto bir = std::bit_cast<std::uint32_t>(1.0f);
```

**Kaynağın bitleri hedef türün bir değerine karşılık gelmiyorsa davranış tanımsızdır.**
Kaynaktaki **dolgu bitlerinin** *(padding bits)* (dolgu baytları ya da bit alanlı bir
yapının kullanılmayan bitleri; Kısım 17.8) değeri de belirsizdir; böyle bir bit hedefteki
bir nesnenin değerini oluşturan bitlerden birine denk geliyorsa ve o nesne işaretsiz bir
karakter türünden (`unsigned char`) ya da `std::byte` türünden değilse davranış yine
tanımsızdır.

> **Standart Notu — C++20**
> **C++20 öncesi:** Bir nesnenin bitlerini başka bir türde okumanın tanımlı yolu,
> `std::memcpy` (`<cstring>`) ile hedef türden bir nesneye kopyalamaktı. Bu çağrı sabit
> ifadede kullanılamaz; boyutların eşitliğini de programcı denetler. Yaygın iki başka yol,
> `*reinterpret_cast<std::uint32_t*>(&f)` ile okumak (Kısım 11.7) ve bir `union`'ın bir
> elemanına değer verip bitleri başka türden bir elemanı üzerinden okumak, tanımsız
> davranıştır.
> **C++20 ile:** `std::bit_cast` aynı işi tek ifadeyle yapar, koşullarını derleme
> sırasında denetler ve sabit ifadede kullanılabilir.
> **Neden değişti:** `reinterpret_cast` ve `union` akla ilk gelen, ama hatalı çözümlerdi;
> doğru çözüm olan `std::memcpy` ile sabit ifadede kullanılabilen bir sürüm yazmak
> mümkün değildi (P0476R2).

### `std::endian`

Birden çok bayttan oluşan bir skaler değerin (ör. bir `int`'in) baytlarının bellekteki
sırası çalışma ortamına bağlıdır. *Little-endian* sırada en düşük anlamlı bayt,
*big-endian* sırada en yüksek anlamlı bayt önce gelir. **`std::endian::native`, programın
çalışacağı ortamın sırasını derleme zamanında verir:**

```cpp
if constexpr (std::endian::native == std::endian::little)
    std::cout << "little-endian\n";
else if constexpr (std::endian::native == std::endian::big)
    std::cout << "big-endian\n";
else
    std::cout << "karisik\n";
```

`std::endian`, numaralandırıcıları `little`, `big` ve `native` olan bir `enum class`'tır.
Bütün skaler türler *little-endian* ise `native`, `little`'a; hepsi *big-endian* ise
`big`'e eşittir. Türlerin sırası bunların ikisine de uymuyorsa `native` ikisinden de
farklıdır.

C++20 öncesinde bunun için çalışma zamanında bir tamsayının ilk baytına bakılırdı. Bu
sınama tanımlıdır, çünkü nesneye `char` üzerinden erişilir (Kısım 11.7), ama sabit ifadede
yapılamaz ve yalnızca `int`'in sırasını gösterir:

```cpp
int x = 1;
bool little = *reinterpret_cast<char*>(&x) == 1;
```

Bayt sırası, bir nesnenin baytları bir dosyaya ya da ağa olduğu gibi yazıldığında önem
kazanır (Cilt I, Kısım 26.9): farklı sırayı kullanan bir ortam aynı baytlardan başka bir
değer okur.
