---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.5 Ortak işlemler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.5 Ortak işlemler

Aşağıdaki işlemlerin hepsi `std::vector`'de vardır:

<!-- kod-baglam
std::vector<int> v;
int x = 0;
auto konum = v.begin();
-->
```cpp
v.size();      v.empty();     v.clear();
v.push_back(x);               v.pop_back();
v.insert(konum, x);           v.erase(konum);
v.front();     v.back();
```

Hepsi `std::deque` ve `std::list`'te de vardır; öteki kapların bazılarında ise bir kısmı
bulunmaz. `empty` bütün kaplarda, `size` `std::forward_list` dışındaki bütün kaplarda
vardır. Birleşik ve sırasız birleşik kaplarda `push_back`, `pop_back`, `front` ve `back`;
`std::forward_list`'te bunlardan `front` dışındakiler ile `insert` ve `erase` yoktur
(yerlerini `push_front`, `insert_after` gibi fonksiyonlar tutar; Kısım 23.12).
`std::array`'in eleman sayısı değişmediği için ekleyen, silen ve boşaltan fonksiyonları
yoktur.

`emplace` ailesi, nesnenin kendisini değil, onu kuracak argümanları alır. `emplace_back`
ve `emplace_front`, nesneyi bu argümanlarla kabın içinde **doğrudan oluşturur**; dışarıda
oluşturup kopyalamaz. `std::vector` ve `std::deque`'te araya eleman ekleyen `emplace` ise
nesneyi önce dışarıda oluşturup sonra yerine taşıyabilir.

<!-- kod-baglam
std::vector<Myclass> v;
-->
```cpp
v.push_back(Myclass{1, 2});    // oluştur, sonra taşı
v.emplace_back(1, 2);          // doğrudan kabın içinde oluştur
```

`emplace_back`, argümanlarını kurucu işleve, L-Value mu R-Value mu oldukları korunarak
iletir; bu mekanizma Cilt II, Kısım 1.2'de anlatılan **mükemmel gönderimdir**
*(perfect forwarding)*.
