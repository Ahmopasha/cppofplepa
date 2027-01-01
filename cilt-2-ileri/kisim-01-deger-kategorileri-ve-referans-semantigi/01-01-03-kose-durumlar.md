---
cilt: "II — İleri"
kisim: "1 — Değer Kategorileri ve Referans Semantiği"
baslik: "1.1.3 Köşe durumlar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

### 1.1.3 Köşe durumlar

Cilt I'deki liste sık karşılaşılanlarla sınırlıydı. Aşağıdakiler kütüphane yazarken
karşınıza çıkar.

**Fonksiyon isimleri L-Value'dur**, geri dönüş türlerinden bağımsız olarak:

```cpp
void moo();  int foo();  int& bar();  int&& baz();

moo   // L-Value
foo   // L-Value
bar   // L-Value
baz   // L-Value
```

İstisna statik olmayan üye fonksiyonlardır. Böyle bir fonksiyona ister nesne üzerinden
(`nesne.uye`, `p->uye`) ister nitelenmiş adla (`Myclass::uye`; tekli `&`'nin operandı
olduğu durum dışında) başvuran ifade L-Value değildir. Nesne üzerinden erişen ifade
PR-Value'dur ve yalnızca bir çağrının sol tarafında kullanılabilir. Statik üye fonksiyona
nesne üzerinden erişilse bile ifade L-Value'dur.

**Geri dönüş türü bir nesne türüne R-Value referans olan (`T&&`, `T` bir nesne türü)
fonksiyon çağrısı X-Value üretir:**

<!-- kod-baglam
int&& baz();
-->
```cpp
baz()   // X-Value
```

**Geri dönüş türü bir fonksiyon türüne R-Value referans olan çağrı ise L-Value üretir.**
**Fonksiyona L-Value ya da R-Value referans türüne dönüştürülen bir fonksiyon da L-Value
kalır:**

<!-- kod-baglam
void moo();
-->
```cpp
std::move(moo)                   // L-Value — X-Value değil
static_cast<void(&&)()>(moo)     // L-Value
```

**Lambda ifadesi PR-Value'dur:**

<!-- kod-baglam
auto ornek =
@kod@
;
-->
```cpp
[]() { return 31; }   // PR-Value
```

**Statik olmayan bir veri elemanına erişimde kategori, nesnenin kategorisine bağlıdır.**
Statik veri elemanında ve sınıfın içinde bildirilmiş bir numaralandırıcıda bağlı değildir:
ilki L-Value, ikincisi PR-Value'dur.

```cpp
struct Nec { int x{}; static int sx; };

Nec neco;
neco.x                 // L-Value
Nec{}.x                // X-Value — R-Value nesnenin statik olmayan elemanı
std::move(neco).x      // X-Value
std::move(neco).sx     // L-Value — statik eleman, nesneden bağımsız
```

R-Value bir nesnenin statik olmayan veri elemanı **referans türündense**, o erişim ifadesi
yine L-Value olur.

**Koşul operatöründe** (`?:`) ikinci ve üçüncü operand aynı türden ve aynı kategoriden
GL-Value ise sonuç o tür ve kategoridedir (L-Value ya da X-Value). Türler farklıysa bir
operand öbürünün türüne ve kategorisine dönüştürülmeye çalışılır. Sınıf türü olmayan
operandlarda bu yalnızca ikisi aynı kategoriden GL-Value ise ve türleri yalnızca cv
nitelemesiyle farklıysa olur (ör. `int` ile `const int`). Operandlardan en az biri sınıf
türündense deneme iki yönde de yapılır: bir operand, öbürünün türüne o kategoride bir
referansla doğrudan bağlanabilmelidir (ör. türemiş ile taban sınıf; `operator int&()` tür
dönüştürme operatör fonksiyonu olan bir nesne ile `int` türünde bir L-Value). Hedef
L-Value ise referans bir GL-Value'ya bağlanmalıdır, PR-Value'dan oluşan geçici nesne
yetmez; bu yüzden `S{}` ile `const S` türünde bir L-Value'nun sonucu `const S` türünde bir
PR-Value'dur. Bu bağlanma kurulamazsa (ya da hedef operand PR-Value ise), öbür operandın
türüne PR-Value olarak dönüşüm de denenir (ör. dönüştüren bir kurucu işlevle). Türler
yalnızca cv nitelemesiyle farklı aynı sınıfsa bu ikinci deneme, nitelemesi eksik olan türe
doğru yapılmaz; bu yüzden `S` ile `const S` türünden iki L-Value'nun sonucu `const S`
türünde bir L-Value'dur. Denemeler iki yönde de bir dönüşüm buluyorsa ya da dönüşüm çift
anlamlıysa ifade sentaks hatasıdır. Yalnızca bir yönde buluyorsa o operand dönüştürülür;
operandlar böylece aynı tür ve kategoriden GL-Value olursa sonuç o tür ve kategoridedir.
Diğer durumlarda, ifade geçerliyse sonuç PR-Value'dur. Operandlardan biri `throw`
ifadesiyse sonuç diğer operandın türünde ve kategorisindedir:

```cpp
int i{}, j{}, k{};
long l{};
i < 100 ? j : k       // L-Value
i < 100 ? 100 : k     // PR-Value
i < 100 ? j : 100     // PR-Value
i < 100 ? j : l       // PR-Value — türler farklı
i < 100 ? j : throw 1 // L-Value — diğer operand j
```

**Yerleşik virgül operatörünün sonucu, sağ operandın kategorisidir.** Sol operandın
kategorisi sonucu etkilemez. Operatör *overload* edilmişse kategoriyi, her fonksiyon
çağrısında olduğu gibi, geri dönüş türü belirler.
