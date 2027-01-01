---
cilt: "II — İleri"
kisim: "8 — Ranges ve Views"
baslik: "8.2 `range` bir tür değil, bir kavramdır"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 8.2 `range` bir tür değil, bir kavramdır

Bunu vurgulamak gerekiyor çünkü isim yanıltıcıdır. `std::ranges::range` bir sınıf değil,
Kısım 7 anlamında bir **kavramdır**.

Kabaca şunu söyler: bir tür, üzerinde `begin()` ve `end()` çağrılabiliyorsa bir
**aralıktır** *(range)*.

```cpp
template<typename T>
concept range = requires(T& t) {
    std::ranges::begin(t);
    std::ranges::end(t);
};
```

Bunun sonucu, **STL kaplarının zaten birer aralık olmasıdır.** Yeni bir tür öğrenmiyor,
mevcut türlere yeni bir arayüzden bakıyorsunuz. Ham diziler de aralıktır. Kap
uyumlandırıcılarından `std::stack`, `std::queue` ve `std::priority_queue`, `begin()` ve
`end()` sunmadığı için aralık değildir.

Kavram hiyerarşisi vardır. Başlıcaları `std::ranges::input_range`,
`std::ranges::forward_range`, `std::ranges::bidirectional_range`,
`std::ranges::random_access_range` ve `std::ranges::contiguous_range`'dir; bunlar Cilt I,
Kısım 23.2'deki iteratör kategorilerinin aralık düzeyindeki karşılığıdır.
`std::ranges::sized_range` ise bu zincirin dışında, ayrı bir özelliktir: eleman sayısı
`std::ranges::size` ile **amortize sabit zamanda** *(amortized constant time)* alınabilen
aralık demektir. Örneğin `std::forward_list` ileri yönlü bir aralıktır, ama
`std::ranges::sized_range` değildir.

Aralıklarla çalışan şablon kodunda kabın üye fonksiyonları yerine `std::ranges` isim
alanındaki karşılıkları kullanılır; bunlar üye fonksiyonu olmayan ham dizilerde de
çalışır. `std::ranges::begin`, `std::ranges::end` ve `std::ranges::size`'ın yanında
`std::ranges::empty` aralığın boş olup olmadığını, `std::ranges::data` ise boş olmayan
bitişik bir aralığın ilk elemanının adresini verir. Türler de eş isim şablonlarıyla
sorulur: `std::ranges::range_value_t<R>` eleman türü, `std::ranges::iterator_t<R>`
iteratör türüdür:

```cpp
template<std::ranges::forward_range R>
std::ranges::range_value_t<R>
ilk_ya_da(R&& r, std::ranges::range_value_t<R> yedek)
{
    if (std::ranges::empty(r))
        return yedek;
    return *std::ranges::begin(r);
}

int dizi[]{4, 5};
int a = ilk_ya_da(dizi, 0);                      // 4
int b = ilk_ya_da(std::vector<int>{}, 0);        // 0
```
