---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.7 `std::byte`"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 11.7 `std::byte`

Ham belleği temsil etmeye yarayan türdür. C++17 ile `<cstddef>` başlığına eklendi.

Çözdüğü problem bir adlandırma karışıklığıdır. C++'ta ham bellek geleneksel olarak
`char` veya `unsigned char` ile temsil edilir, ama o türlerin **üç ayrı işi** vardır:
metin taşımak, küçük tamsayı tutmak, ham bayt göstermek. Bildirime bakarak hangisinin
kastedildiği anlaşılmaz.

```cpp
void islem(unsigned char* veri, std::size_t n);   // metin mi, sayı mı, bayt mı?
void islem(std::byte* veri, std::size_t n);       // ham bellek
```

### Bir sınıf değil, bir `enum class`

Tanımı şudur:

```cpp
enum class byte : unsigned char {};
```

Kapsamlandırılmış bir `enum` olduğu için (bkz. Cilt I Kısım 5.3) tamsayı türlerine
örtülü olarak dönüşmez. Doğrudan sonucu, **aritmetik işlemlere kapalı olmasıdır:**

```cpp
std::byte b{42};

b + 1;          // sentaks hatası
b * 2;          // sentaks hatası
std::cout << b; // sentaks hatası — akım operatörü tanımlı değil
```

Kütüphane operatör olarak yalnızca bit operatörlerini tanımlar: `&`, `|`, `^`, `<<`, `>>`
ve bunların bileşik atama biçimleri ile tekli `~`; kaydırmada sağ operand bir tamsayıdır.
Bunların yanında, her `enum` gibi, eşitlik ve sıralama karşılaştırmaları da
kullanılabilir.

```cpp
std::byte a{0b1100}, c{0b1010};

a & c;          // 0b1000
a | c;          // 0b1110
a << 2;         // 0b110000
```

Bu kısıtlama kasıtlıdır. Ham bellek üzerinde aritmetik yapmak neredeyse her zaman bir
hatadır; tür, o hatayı derleme zamanında yakalar.

### İlk değer verme ve dönüştürme

Küme parantezi kullanılır. C++17'den beri, **temel türü belli** *(fixed underlying type)*
bir `enum`'a (temel türü yazılmış ya da kapsamlandırılmış) tek bir değerle doğrudan küme
parantezli ilk değer verilebilir (*direct-list-initialization*, Cilt I Kısım 3.6); değer
temel türe örtülü ve daraltma olmadan dönüşebilmelidir. `int n = 7;` iken
`std::byte b{n};` bu yüzden sentaks hatasıdır; `42` gibi, değeri temel türe sığan tamsayı
türünden bir sabit ifade (Cilt I Kısım 6.5) ise daraltma sayılmaz.

```cpp
std::byte b{42};        // geçerli
std::byte c = 42;       // sentaks hatası
```

Sayıya çevirmek için `std::to_integer` kullanılır:

```cpp
int n = std::to_integer<int>(b);
std::cout << std::to_integer<int>(b);     // yazdırmak için de bu gerekir
```

Ters yön `static_cast` iledir:

```cpp
auto b2 = static_cast<std::byte>(n);
```

Her iki dönüşümün de **açıkça yazılması gerekir.** Ham bellekle sayı arasında gidip
gelmek, koda bakan kişinin görmesi gereken bir karardır.

### Örtüşme kuralının istisnası

`char`, `unsigned char` ve `std::byte`, katı örtüşme kuralının (Cilt I Kısım 10.4)
istisnasıdır: bu türlerden bir gösterici, **herhangi bir nesnenin** baytlarına bakmak için
kullanılabilir.

```cpp
Myclass nesne;
auto* p = reinterpret_cast<std::byte*>(&nesne);     // tanımlı
```

Bu üç türün dışında, bir nesnenin değerine yalnızca kendi türü, onun işaretli ya da
işaretsiz karşılığı ve bunlara **benzer** *(similar)* türler üzerinden erişilebilir;
örneğin yalnızca `const` ya da `volatile` nitelemesi, türün kendisinde ya da gösterici
zincirinin, gösterilen tür dâhil, herhangi bir düzeyinde farklı olan türler benzerdir.
Başka bir tür üzerinden erişmek tanımsız davranıştır. Bir nesnenin bitlerini başka bir
türde okumak için `std::bit_cast` kullanılır (Kısım 11.8). Serileştirme, bellek kopyalama
ve donanım erişimi gibi işlerde bu üç türe tanınan istisna kullanılır.

### Ne zaman kullanmalı

Bir bayt dizisi üzerinde çalışıyor ve içeriğinin **metin de sayı da olmadığını** ifade
etmek istiyorsanız `std::byte` kullanın: tampon yönetimi, ağ paketleri, dosya biçimleri,
kriptografi.

Metin işliyorsanız `char`, küçük sayı tutuyorsanız `unsigned char` veya `std::uint8_t`
doğru tercihtir. Türün kazancı, üç işi birbirinden ayırmasıdır; hepsine `std::byte`
demek kazancı ortadan kaldırır.
