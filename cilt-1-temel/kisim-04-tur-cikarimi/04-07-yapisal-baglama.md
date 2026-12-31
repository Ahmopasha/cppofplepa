---
cilt: "I — Temel"
kisim: "4 — Tür Çıkarımı"
baslik: "4.7 Yapısal bağlama"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 4.7 Yapısal bağlama

**Yapısal bağlama** *(structured binding)*, C++17'den beri, bir dizinin ya da bir sınıf
nesnesinin öğelerine tek bir bildirimle isim verir. `struct` ile tanımlanan yapılar
C++'ta birer sınıf türüdür; sınıf ile `struct` ilişkisi Kısım 12.1'de, veri elemanları
Kısım 12.2'de, `static` veri elemanları Kısım 12.14'te anlatılıyor. İsimler köşeli
parantezde yazılır:

```cpp
struct Veri { int m1, m2, m3; };

Veri foo() { return {10, 56, 67}; }

int main()
{
    int a[3]{1, 4, 7};
    auto [x, y, z] = a;          // x: 1, y: 4, z: 7

    Veri v{2, 7, 9};
    auto [vx, vy, vz]{v};        // vx: 2, vy: 7, vz: 9

    auto [fx, fy, fz](foo());    // fx: 10, fy: 56, fz: 67
}
```

İlk değer `=` ile, `{}` ile ya da `()` ile verilebilir; her biçimde ilk değer tek bir
ifadedir ve bu ifade bir dizi ya da `union` olmayan bir sınıf türünden olmalıdır.

**İsimler ayrı değişkenler değildir.** Derleyici önce koddan adıyla erişilemeyen bir
değişken oluşturur ve ilk değeri ona verir; köşeli parantezdeki isimler bu gizli
değişkenin öğelerine bağlanır. `auto` ile bu değişken ilk değerden kurulan ayrı bir
nesnedir; `a` gibi bir diziyle ilk değer verildiğinde dizi göstericiye çürümez,
kopyalanır. Özgün nesnenin öğelerini değiştirmek için referans biçimi kullanılır:

```cpp
int main()
{
    int a[2]{0, 1};

    auto [x, y] = a;
    ++x;                      // a[0] hâlâ 0

    auto& [rx, ry] = a;       // gizli değişken a'ya referanstır
    ++rx;                     // a[0] artık 1

    const auto& [cx, cy] = a;
}
```

Yapısal bağlama bildirimindeki `const` ve `&` doğrudan isimlere değil, gizli değişkene
uygulanır; isimler ancak o değişkenin öğelerine bağlandıkları için bundan etkilenir.
Bu örnekte `auto&` ile isimler `a`'nın elemanlarına, `const auto&` ile aynı elemanlara
salt okunur olarak bağlanır.

**İsim sayısı öğe sayısına eşit olmalıdır.** Dizide eleman sayısına, veri elemanları
üzerinden ayrıştırılan bir sınıfta `static` olmayan veri elemanlarının sayısına eşit
olmayan bir isim listesi sentaks hatasıdır. Kullanmayacağınız bir öğe için de bir isim
yazılır; bunun için çoğu zaman `_` seçilir. Bir fonksiyonun içinde `_` sıradan bir
isimdir, aynı kapsamda ikinci kez bildirilemez:

```cpp
struct Nokta { int x, y, z; };

int main()
{
    auto [a, b] = Nokta{};        // sentaks hatası: üç öğe var
    auto [c, d, _] = Nokta{};     // geçerli
    auto [e, _, f] = Nokta{};     // sentaks hatası: _ yeniden bildiriliyor
}
```

**Veri elemanları üzerinden ayrıştırılan bir sınıfta isimler `static` olmayan veri
elemanlarına bildirim sırasıyla bağlanır.** Sıradan veri elemanlarına (referans ve
`mutable` olmayan elemanlar; bkz. Kısım 12.10, Kısım 12.15) bağlanan bir ismin türü,
elemanın bildirilen türüdür; gizli değişken `const` ise (örneğin `const auto` ya da
`const auto&` yazıldığında, ya da `auto&` bir `const` nesneye bağlandığında) bu türe
`const` eklenir. Veri elemanı bir diziyse ismin türü de o dizi türüdür, gösterici türü
değildir:

```cpp
struct Kayit { int x; int a[10]; };

Kayit kayit_al() { return Kayit{}; }

int main()
{
    auto [i, p] = kayit_al();     // i: int, p: 10 elemanlı int dizisi
    Kayit k{};
    const auto& [ci, cp] = k;     // ci: const int
}
```

Bir sınıfın veri elemanları üzerinden ayrıştırılabilmesi için bütün `static` olmayan veri
elemanları yapısal bağlama bildiriminin bulunduğu yerde erişilebilir olmalı, hepsi aynı
sınıfta bildirilmiş olmalı ve sınıfın elemanları arasında, türüne de kendisine de ad
verilmemiş bir `union` bulunmamalıdır; erişim kontrolü Kısım 12.3'te, kalıtım Kısım 17'de
anlatılıyor. Standart kütüphanedeki `std::pair` ve `std::tuple` gibi bazı türler de, veri
elemanları üzerinden değil kütüphanenin sağladığı bir arayüz üzerinden ayrıştırılabilir;
bu türlerde öğe sayısını ve sırasını bu arayüz belirler (Cilt II, Kısım 4.14).
