---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.9 `std::deque`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.9 `std::deque`

**`std::deque`, hem başa hem sona sabit zamanda ekleme ve silme yapılabilen, elemanlarına
indisle sabit zamanda erişilebilen bir sıralı kaptır.** `<deque>` başlık dosyasında
bildirilir; şablon parametreleri `std::vector`'ünkilerle aynıdır (Kısım 23.8). Ortadaki
bir konuma tek eleman eklemek ya da oradan tek eleman silmek, o konumun başa ve sona
uzaklığından küçük olanıyla orantılı zaman alır.

Kurucu işlevler, `=` ve `assign`, `[]` ve `at`, `front` ve `back`, `insert` ve `erase`
*overload*'ları, `push_back`, `emplace_back`, `emplace`, `pop_back`, `resize`, `swap` ve
karşılaştırma `std::vector`'deki gibi kullanılır (Kısım 23.8; `emplace` ailesi için Kısım
23.5). Başa ekleme ve baştan silme için `std::vector`'de olmayan `push_front`,
`emplace_front` ve `pop_front` üye fonksiyonları vardır:

```cpp
std::deque<int> d;

for (int i = 1; i <= 6; ++i) {
    if (i % 2 == 0)
        d.push_front(i);     // çift sayılar başa
    else
        d.push_back(i);      // tek sayılar sona
}
// d: 6 4 2 1 3 5
d.pop_front();               // d: 4 2 1 3 5
d.emplace_front(9);          // d: 9 4 2 1 3 5
```

Boş bir kapta `pop_front` çağrısı tanımsız davranıştır.

**`std::deque`'in elemanlarının bitişik olma garantisi yoktur.** Bu yüzden `data()` üye
fonksiyonu yoktur; iteratörleri rastgele erişimlidir ama bitişik iteratör olmaları garanti
edilmez (Kısım 23.2). Kapasite sorgulanamaz ve önceden ayrılamaz: `capacity()` ve
`reserve()` üye fonksiyonları bulunmaz. `shrink_to_fit()` vardır; bellek kullanımını
azaltmak için bağlayıcı olmayan bir istektir ve eleman sayısını değiştirmez. Bu çağrı
bütün iteratörleri (`end()` dahil), referansları ve göstericileri geçersiz kılabilir.

**Uçlara ekleme bütün iteratörleri (`end()` dahil) geçersiz kılar, ama mevcut
elemanların bellekteki yerini değiştirmez.** Bu yüzden elemanları gösteren referanslar
ve göstericiler geçerli kalır. Ortaya ekleme ise bütün iteratörleri (`end()` dahil),
referansları ve göstericileri geçersiz kılar. Silmede kural şudur:

- Son elemanı silen bir işlem yalnızca `end()` iteratörünü ve silinen elemanları gösteren
  iteratörleri, referansları ve göstericileri geçersiz kılar.
- İlk elemanı silen ama son elemanı silmeyen bir işlem yalnızca silinen elemanları
  gösteren iteratörleri, referansları ve göstericileri geçersiz kılar.
- İlk ve son elemandan hiçbirini silmeyen bir işlem bütün iteratörleri (`end()` dahil),
  referansları ve göstericileri geçersiz kılar.

`pop_front` ve `pop_back` de birer silme işlemidir. Bu kurallar `std::vector`'ünkilerden
(Kısım 23.6) farklıdır:

```cpp
std::deque<int> d{1, 2, 3};
int& r = d[1];               // r, 2 değerindeki elemanı gösterir
auto it = d.begin();

d.push_front(0);
d.push_back(4);
r;                           // geçerli: r hâlâ 2 değerindeki elemanı gösterir
*it;                         // tanımsız davranış: it geçersizleşti
```

**`std::deque<bool>` gerçekten `bool` nesneleri tutar.** Standart, `std::vector`
şablonunun `bool` için ayrı yazılmış bir tanımını, yani bir özelleştirmesini (Cilt II,
Kısım 4.4) verir; amacı yer kazandırmaktır ve `const` olmayan bir `std::vector<bool>`'un
elemanlarına vekil nesneyle erişilir (Kısım 23.3). `std::deque` için böyle bir
özelleştirme yoktur. `const` olmayan bir `std::deque<bool>`'un `[]` operatörü `bool&`
döndürür ve elemanlarının adresi `bool*` türünden bir göstericiye atanabilir.
