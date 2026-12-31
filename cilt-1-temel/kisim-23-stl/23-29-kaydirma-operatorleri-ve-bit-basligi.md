---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.29 Kaydırma operatörleri ve `<bit>`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2026-12 (C++20)"
---

## 23.29 Kaydırma operatörleri ve `<bit>`

`std::bitset` bitlerini kendisi tutar. **Bitleri incelenecek değer zaten bir tamsayıysa
yerleşik bit operatörleri, işaretsiz bir tamsayıysa `<bit>` başlık dosyasındaki
fonksiyonlar da doğrudan ona uygulanır.**

### Negatif değerleri kaydırmak

İşaretli tamsayı türlerinde değerler **ikiye tümleyen gösterimiyle** *(two's complement)*
tutulur: 8 bitlik bir türde negatif bir `x` değerinin bitleri, işaretsiz `256 + x`
değerinin bitleriyle aynıdır (`N` bitlik türde 256'nın yerini 2'nin `N`. kuvveti alır). Bu
yüzden negatif sayıların **en yüksek anlamlı biti** *(most significant bit)* 1'dir;
`-1`'in ise bütün bitleri 1'dir.

- `a << n` bitleri sola kaydırır, sağdan 0 ekler; sonuç türünün genişliğini aşan bitler
  atılır. `a`'nın 2'nin `n`. kuvvetiyle çarpımı sonuç türüne sığıyorsa sonuç bu
  çarpımdır; `a` negatif olabilir.
- `a >> n` bitleri sağa kaydırır, soldan negatif değerlerde 1, öbürlerinde 0 ekler. Sonuç,
  `a`'nın 2'nin `n`. kuvvetine bölümünün aşağıya yuvarlanmışıdır. `/` operatörü ise sıfıra
  doğru yuvarlar; negatif sayılarda ikisi farklı sonuç verebilir:

```cpp
int a = -1;
int b = -3;

std::cout << (a << 1) << '\n';     // -2
std::cout << (a << 3) << '\n';     // -8
std::cout << (b >> 1) << '\n';     // -2: aşağıya yuvarlanır
std::cout << b / 2 << '\n';        // -1: sıfıra doğru yuvarlanır
```

**Sağdaki operand negatifse ya da soldaki operandın bit sayısından küçük değilse davranış
tanımsızdır.** Bit sayısı, soldaki operandın tamsayı yükseltmesinden (Kısım 9.6) sonraki
türüne göre sayılır. İşaretli toplama, çıkarma ve çarpmadaki taşma da tanımsız davranıştır
(Kısım 2.5); ikiye tümleyen gösterimi bunu değiştirmez.

> **Standart Notu — C++20**
> **C++20 öncesi:** Standart, işaretli tamsayılar için ikiye tümleyen dışındaki
> gösterimlere de izin veriyordu. İşaretli türlerde negatif bir değeri ya da 2'nin `n`.
> kuvvetiyle çarpımı sonuç türünün işaretsiz karşılığına da sığmayan pozitif bir değeri
> sola kaydırmak tanımsız davranıştı; negatif bir değeri sağa kaydırmanın sonucu
> gerçeklemeye bağlıydı.
> **C++20 ile:** Tek gösterim ikiye tümleyendir; iki işlemin sonucu da yukarıdaki gibi
> tanımlıdır.
> **Neden değişti:** Önergenin saptamasına göre C++ kullanılan modern makinelerin hepsi
> ikiye tümleyen gösterimini kullanıyordu; öbür gösterimlere verilen izin, uygulamada
> karşılığı olmayan tanımsız ve gerçeklemeye bağlı davranışlar doğuruyordu (P0907R4,
> P1236R1).

### `<bit>` fonksiyonları

C++20 ile gelen `<bit>` başlık dosyasındaki aşağıdaki fonksiyon şablonlarının hepsi
`constexpr`'dır (Kısım 6.6). **Aşağıdaki tabloda `x`'in türü işaretsiz bir tamsayı türü
olmalıdır:** `unsigned`, `unsigned char`, `std::uint16_t` gibi. `int`, `char` ya da
`bool` türünden bir `x` sentaks hatasıdır. Kaydırma sayısı `n`'nin türü ise `int`'tir.

| Çağrı | Sonuç |
|---|---|
| `std::rotl(x, n)`, `std::rotr(x, n)` | `x`'in bitlerinin `n` bit sola ya da sağa **dairesel kaydırılmışı** *(rotate)*: bir uçtan çıkan bit öbür uçtan girer; `n` negatifse yön tersine döner |
| `std::popcount(x)` | 1 olan bitlerin sayısı |
| `std::countl_zero(x)`, `std::countl_one(x)` | En yüksek anlamlı bitten başlayarak art arda gelen 0'ların ya da 1'lerin sayısı |
| `std::countr_zero(x)`, `std::countr_one(x)` | En düşük anlamlı bitten başlayarak art arda gelen 0'ların ya da 1'lerin sayısı |
| `std::has_single_bit(x)` | `x`, 2'nin bir kuvveti ise `true` |
| `std::bit_floor(x)` | `x`'ten büyük olmayan en büyük 2 kuvveti; `x` 0 ise 0 |
| `std::bit_ceil(x)` | `x`'ten küçük olmayan en küçük 2 kuvveti |

```cpp
std::uint16_t x{0b0001'1000'0001'1000};                     // 6168

std::cout << std::bitset<16>(std::rotl(x, 2)) << '\n';      // 0110000001100000
std::cout << std::bitset<16>(std::rotl(x, -2)) << '\n';     // 0000011000000110
std::cout << std::bitset<16>(std::rotr(x, 5)) << '\n';      // 1100000011000000

std::cout << std::popcount(x) << '\n';                      // 4
std::cout << std::countl_zero(x) << '\n';                   // 3
std::cout << std::countr_zero(x) << '\n';                   // 3

std::cout << std::bit_floor(x) << '\n';                     // 4096
std::cout << std::bit_ceil(x) << '\n';                      // 8192

std::popcount(6168);                                        // sentaks hatası: int
```

`std::bit_ceil`'in ön koşulu sonucun `x`'in türüne sığmasıdır; sığmıyorsa davranış
tanımsızdır. `std::uint8_t` türünden 200 için sonuç 256 olurdu, bu tür ise en çok 255
değerini tutar.

Dairesel kaydırmayı `<<` ve `>>` ile yazarken `int`'ten dar türlerde dikkatli olmak
gerekir: operand önce `int`'e yükseltildiği için sola kaydırılan bitler atılmaz.

```cpp
std::uint8_t y{0b1000'0001};

std::cout << (y << 1) << '\n';                 // 258: sonucun türü int
std::cout << int{std::rotl(y, 1)} << '\n';     // 3: sonucun türü std::uint8_t
```

`std::has_single_bit(x)`, C++20 öncesinde yaygın olan `x != 0 && (x & (x - 1)) == 0`
sınamasının yerini tutar. Bu ifadede `x - 1`, `x`'in en düşük anlamlı 1 bitini 0, onun
sağındaki 0'ları 1 yapar; `x`'te başka 1 biti yoksa `&` işleminin sonucu 0'dır.
`x` 0 iken de bu sonuç 0 olduğu için sıfır ayrıca elenir.

Aynı başlık dosyasındaki `std::bit_cast` ve `std::endian`: Cilt II, Kısım 11.8.
