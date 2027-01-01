---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.4 `if constexpr`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2027-01 (C++23)"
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

Sıradan `if`'ten farkı belirleyicidir: şablon örneklenirken **seçilmeyen dal
örneklenmez.** Yukarıdaki kodda `T` örneğin `int` ise `*t` ifadesi o özelleştirme için hiç
örneklenmez. Sıradan `if` kullanılsaydı iki dal da örneklenir ve `*t` sentaks hatası
verirdi. Şablon dışında ise iki dal da denetlenir; ancak seçilmeyen dalda kullanılan bir
fonksiyonun ya da değişkenin tanımı, dalın denetlenmesi için gerekmiyorsa programda
bulunmayabilir. Buna karşılık dönüş türü `auto` ile çıkarılan bir fonksiyonun tanımı,
çağrıdan önce yine görülmelidir. Seçilmeyen daldaki `return` deyimleri, şablon içinde de
dışında da fonksiyonun dönüş türü çıkarılırken sayılmaz (Cilt I, Kısım 4.6).

İki sınır vardır. Koşul derleme zamanında bilinmelidir. Ve seçilmeyen dal, örneklenmese de
şablon tanımının parçası olarak denetlenir: sözdizimi geçerli olmalıdır ve şablon
parametresine bağlı olmayan isimler tanım noktasında aranır (Kısım 4.9). Seçilmeyen dalda
tanım noktasında bildirimi bulunmayan bağımsız bir ismi kullanmak (ör.
`bildirilmemis_isim();`) yine sentaks hatasıdır. Bu dalda şablon parametresine bağlı
olmayan başka bir yanlış (ör. `int* p = 3.5;`) ise derleyicinin bildirmek zorunda olmadığı
bir hatadır. Şablon hiç örneklenmemişse, hiçbir şablon argümanı için geçerli olamayacak
bir dal da böyledir. Koşulu sağlanmayan `static_assert` ise bunların dışındadır: şablonun
içindeki bir `if constexpr`'ın seçilmeyen dalında hata değildir (Kısım 5.6).

`if constexpr`, Kısım 5.2'deki *tag dispatching* kalıbının ve Kısım 4.8'deki
`std::enable_if` kullanımlarının büyük kısmının yerini almıştır.

> **Standart Notu — C++17**
> **C++17 öncesi:** Derleme zamanında dallanmak için *tag dispatching*, `std::enable_if`
> ile SFINAE, veya sınıf şablonu özelleştirmesi kullanılırdı. Üçü de niyeti gizleyen
> dolaylı yöntemlerdi.
> **C++17 ile:** `if constexpr` ile doğrudan yazılır.
> **Neden değişti:** Derleme zamanında karar vermek için birden çok *overload* yazmak ve
> *overload resolution* ile SFINAE'nin ayrıntılarını bilmek gerekiyordu; `if constexpr`
> kararı tek bir yerde, basit kodla yazdırır.
