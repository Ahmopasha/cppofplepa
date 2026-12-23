---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.4 `if constexpr`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2026-11 (C++23)"
---

## 5.4 `if constexpr`

Derleyiciye derleme zamanında kod seçimi yaptırır.

```cpp
template<typename T>
void yazdir(const T& t)
{
    if constexpr (std::is_pointer_v<T>)
        std::cout << *t;
    else
        std::cout << t;
}
```

Sıradan `if`'ten farkı belirleyicidir: şablon örneklenirken
**seçilmeyen dal örneklenmez.** Yukarıdaki kodda `T` örneğin `int` ise `*t` ifadesi o
özelleştirme için hiç örneklenmez. Sıradan `if` kullanılsaydı iki dal da örneklenir ve
`*t` sentaks hatası verirdi. Şablon dışında ise iki dal da denetlenir; seçilmeyen dalda
kullanılan varlıkların tanımı gerekmez.

İki sınır vardır. Koşul derleme zamanında bilinmelidir. Ve seçilmeyen dal, örneklenmese de
şablon tanımının parçası olarak denetlenir: sözdizimi geçerli olmalıdır ve şablon
parametresine bağlı olmayan isimler tanım noktasında aranır (Kısım 4.9). Seçilmeyen dalda
tanım noktasında bildirimi bulunmayan bağımsız bir ismi kullanmak (ör.
`bildirilmemis_isim();`) yine sentaks hatasıdır.

`if constexpr`, Kısım 5.2'deki tag dispatching kalıbının ve Kısım 4.8'deki
`std::enable_if` kullanımlarının büyük kısmının yerini almıştır.

> **Standart Notu — C++17**
> **C++17 öncesi:** Derleme zamanında dallanmak için tag dispatching, `std::enable_if` ile
> SFINAE, veya sınıf şablonu özelleştirmesi kullanılırdı. Üçü de niyeti gizleyen
> dolaylı yöntemlerdi.
> **C++17 ile:** `if constexpr` ile doğrudan yazılır.
> **Neden değişti:** Derleme zamanında karar vermek için birden çok *overload* yazmak ve
> *overload resolution* ile SFINAE'nin ayrıntılarını bilmek gerekiyordu; `if constexpr`
> kararı tek bir yerde, basit kodla yazdırır.
