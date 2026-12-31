---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.6 İteratör geçersizleşmesi"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.6 İteratör geçersizleşmesi

Kaba ekleme veya silme yapmak, elinizdeki iteratörleri kullanılamaz hâle getirebilir. Buna
**iteratör geçersizleşmesi** *(iterator invalidation)* denir. Geçersiz bir iteratörü
kullanmak tanımsız davranıştır.

```cpp
std::vector<int> v{1, 2, 3};
auto it = v.begin();
v.push_back(4);       // std::vector yeniden yer ayırmış olabilir
*it;                  // yeniden yer ayrıldıysa tanımsız davranış
```

Kurallar kaba göre değişir. `std::vector`'de ekleme sırasında kabın önceden ayırdığı yer
(`capacity()`) yetmezse yeniden yer ayrılır ve bu, bütün iteratörleri geçersiz kılar.
Aşağıdaki tablo, ekleme ve silmenin hangi iteratörleri, hangi referans ve göstericileri
geçersiz kıldığını gösterir. "Hepsi" ve "sonrakiler" `end()`'i de kapsar:

| Kap | Eklemede geçersizleşen iteratörler | Eklemede geçersizleşen referans ve göstericiler | Silmede geçersizleşen iteratör, referans ve göstericiler |
|--------------------------|------------------------------|----------------------|----------------------|
| `std::vector` | Yeniden yer ayrılırsa hepsi, ayrılmazsa eklenen konumdakiler ve sonrakiler | İteratörlerle aynı | Silinen konumdakiler ve sonrakiler |
| `std::deque`, başta ya da sonda | Hepsi | Hiçbiri | Silinenler; son eleman silinirse `end()` de |
| `std::deque`, ortada | Hepsi | Hepsi | Hepsi |
| `std::list`, `std::forward_list` | Hiçbiri | Hiçbiri | Silinenler |
| `std::set`, `std::map` ve `multi` sürümleri | Hiçbiri | Hiçbiri | Silinenler |
| Sırasız birleşik kaplar | Kovalar yeniden düzenlenirse hepsi | Hiçbiri | Silinenler |

`std::array`'in eleman sayısı değişmez. `std::string`'in kuralı `std::vector`'ünkünden
daha geniştir: ekleme ve silme bütün iteratörleri, referansları ve göstericileri geçersiz
kılabilir (Kısım 23.24). Kovaların ne zaman yeniden düzenlendiği Kısım 23.15'tedir.
`std::vector`'de `reserve`, `shrink_to_fit` ve `swap`'in, `std::array` dışındaki sıralı
kaplarda `=` ile atamanın ve `assign`'ın iteratörlere etkisi Kısım 23.8'de, `std::deque`
ve `std::string`'de `shrink_to_fit`'inki Kısım 23.9 ve 23.24'te, sırasız birleşik
kaplarda `rehash`, `extract` ve `merge`'ünki Kısım 23.15'te anlatılır.

Döngü içinde silme yaparken `erase`'in döndürdüğü iteratörü kullanın:

```cpp
for (auto it = v.begin(); it != v.end(); ) {
    if (*it % 2 == 0)
        it = v.erase(it);      // erase, sonraki konumu döndürür
    else
        ++it;
}
```
