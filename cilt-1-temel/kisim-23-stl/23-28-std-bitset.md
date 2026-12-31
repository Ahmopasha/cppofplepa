---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.28 `std::bitset`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.28 `std::bitset`

**`std::bitset<N>`, sayısı derleme zamanında belli olan `N` biti tutan bir sınıf
şablonudur** (`<bitset>`). Bir kap değildir: iteratörü yoktur, bitlere konumlarıyla
erişilir. Konumlar **en düşük anlamlı bitten** *(least significant bit)*, yani basamak
değeri 1 (2'nin 0. kuvveti) olan bitten başlar; 0. bit, yazdırıldığında en sağdaki
karakterdir:

```cpp
std::bitset<8> a;             // 00000000
std::bitset<8> b{42u};        // 00101010
std::bitset<8> c{"1101"};     // 00001101
std::bitset<4> d{0xF3u};      // 0011: sığmayan yüksek bitler atılır
std::bitset<4> e{std::string{"110100"}};  // 1101: baştaki 4 karakter

std::cout << b << '\n';       // 00101010
```

Yazı `N`'den uzunsa baştaki `N` karakteri kullanılır. Kullanılmayan karakterler de içinde
olmak üzere yazıda `'0'` ve `'1'` dışında bir karakter varsa `std::invalid_argument`
gönderilir.

### Bitleri değiştirmek ve sorgulamak

| Fonksiyon | Ne yapar |
|---|---|
| `set()`, `set(i)` | Bütün bitleri ya da `i`. biti 1 yapar; `set(i, deger)` verilen değeri yazar |
| `reset()`, `reset(i)` | Bütün bitleri ya da `i`. biti 0 yapar |
| `flip()`, `flip(i)` | Bütün bitleri ya da `i`. biti tersine çevirir |
| `test(i)` | `i`. bit 1 ise `true` döndürür |
| `count()`, `size()` | 1 olan bitlerin sayısı; bütün bitlerin sayısı (`N`) |
| `any()`, `none()`, `all()` | En az biri, hiçbiri, hepsi 1 mi |

Değiştiren fonksiyonlar nesnenin kendisine referans döndürür, bu yüzden çağrılar
zincirlenebilir:

```cpp
std::bitset<8> b;
b.set(0).set(1).flip(7);                // 10000011
std::cout << b.count() << '\n';         // 3
std::cout << b.any() << b.all();        // 10
```

`test`, `set`, `reset` ve `flip` konumu denetler: geçersiz konumda `std::out_of_range`
gönderirler. **`[]` operatörünün ön koşulu konumun geçerli olmasıdır; değilse davranış
tanımsızdır.**

`b[i]`, `const` nesnede doğrudan `bool` döndürür; `const` olmayan nesnede ise bir `bool`
değil, o bite erişen `std::bitset<N>::reference` türünden bir vekil nesnedir (Kısım
23.3). Bite değer atamak bu sayede mümkündür, ama `auto` ile saklanan sonuç bir kopya
değildir:

```cpp
std::bitset<4> b{"1000"};
b[2] = b[3];                  // 1100
b[0] = !b[1];                 // 1101

auto vekil = b[0];            // b'nin 0. bitine bağlı
bool deger = b[0];            // değerin kopyası: true
b.reset(0);                   // vekil artık false, deger hâlâ true
```

### Operatörler ve dönüşümler

`~` ile `&`, `|`, `^`, `<<`, `>>` operatörleri ve bu son beşinin atamalı biçimleri
kullanılabilir; `&`, `|` ve `^` için iki `std::bitset` aynı uzunlukta olmalıdır.
Kaydırma operatörleri akıma yazan `<<` ile aynı önceliktedir ve soldan sağa gruplanır;
bu yüzden kaydırılmış değer yazdırılırken parantez içine alınır. `&`, `^` ve `|`
operatörlerinin önceliği `<<`'den düşüktür, bu yüzden onların sonucu da yazdırılırken
parantez içine alınır:

```cpp
std::bitset<8> a{0b0000'1101u}, b{0b0000'0110u};

std::cout << (a & b) << '\n';     // 00000100
std::cout << (a ^ b) << '\n';     // 00001011
std::cout << (a << 3) << '\n';    // 01101000
std::cout << a << 3 << '\n';      // 000011013: önce a, sonra 3 yazılır
```

`to_ulong()` ve `to_ullong()` işaretsiz tamsayıya, `to_string()` yazıya dönüştürür. Değer
hedef türe sığmazsa ilk ikisi `std::overflow_error` gönderir.

Tamsayıların bitlerini doğrudan inceleyen `<bit>` fonksiyonları Kısım 23.29'dadır.

`std::bitset` nesneleri `==` ile karşılaştırılır, ama `<` operatörü yoktur. Bu yüzden
karşılaştırma ölçütü verilmeden `std::set`'in elemanı ya da `std::map`'in anahtarı olamaz;
`std::unordered_set`'te ise doğrudan kullanılabilir, çünkü standart kütüphane
`std::bitset` için bir karma fonksiyonu sağlar.

`std::bitset` nesneleri `std::vector` gibi kaplarda eleman olarak saklanabilir:

```cpp
std::vector<std::bitset<8>> satirlar(4);
satirlar[0].set(3);  // 00001000
```

### Bayraklar

Bit konumlarına bir numaralandırmayla ad verilirse `std::bitset`, Kısım 14.7'deki elle
yazılmış bayrakların yerini tutabilir:

```cpp
enum Yetki { Oku, Yaz, Calistir, YetkiSayisi };

std::bitset<YetkiSayisi> yetkiler;
yetkiler.set(Oku).set(Calistir);
if (yetkiler.test(Yaz))       // false: Yaz biti 0
    std::cout << "yazabilir\n";
```

Burada numaralar 1, 2, 4 değil, konumlardır: 0, 1, 2. Bu yüzden numaralandırıcılar `|` ile
birleştirilmez, her bit için ayrı `set` çağrılır; `set(Oku | Yaz)` derlenir, ama yalnızca
`Yaz` bitini 1 yapar. Son numaralandırıcı da bit sayısını verir. Örnek,
kapsamlandırılmamış `enum` numaralandırıcılarının tamsayıya örtülü dönüşmesine dayanır;
`enum class` kullanılırsa numaralandırıcılar `static_cast` ile açıkça dönüştürülmelidir
(Kısım 5.3).
