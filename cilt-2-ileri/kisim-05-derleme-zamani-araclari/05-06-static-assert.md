---
cilt: "II — İleri"
kisim: "5 — Derleme Zamanı Araçları"
baslik: "5.6 `static_assert`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 5.6 `static_assert`

Derleme zamanında bir koşulu denetler; sağlanmazsa derlemeyi durdurur. Koşulu çalışma
zamanında denetleyen `assert` makrosu Cilt I, Kısım 18.11'dedir.

```cpp
template<typename T>
class Kutu {
    static_assert(std::is_copy_constructible_v<T>,
                  "Kutu yalnızca kopyalanabilir türlerle kullanılabilir");
};
```

Mesajsız biçimi C++17'den beri geçerlidir:

```cpp
static_assert(sizeof(int) == 4);
```

Kazancı, hatanın **erken** ve **sizin seçtiğiniz bir mesajla** bildirilmesidir: koşul
sağlanmazsa program sentaks hatasıdır ve standart, tanı mesajının yazdığınız metni
içermesini önerir. Şablonun içindeki bir `static_assert`'in koşulunun sağlanmaması ise
ancak örneklemede hatadır: örneklenmeyen bir şablonda ya da şablonun içindeki bir
`if constexpr`'ın örneklemede seçilmeyen dalında hata değildir. Şablonun derinlerinde
oluşan bir hatanın tanısının biçimini ise standart belirtmez; asıl sebebi göstermeyebilir.

> **Standart Notu — C++23**
> **C++23 öncesi:** Bir şablonda doğrudan yazılan `static_assert(false)`, bulunduğu şablon
> ya da `if constexpr` dalı örneklenmese de derleyicinin bildirmek zorunda olmadığı bir
> hataydı. Bu yüzden koşul, şablon parametresine bağlı ve bir özelleştirmeyle `true`
> olabilecek bir ifadeyle, ör. asıl tanımı `false` veren bir değişken şablonuyla
> yazılırdı.
> **C++23 ile:** `static_assert(false)` doğrudan yazılabilir; yalnızca bildirimin kendisi
> örneklendiğinde hata verir. Değişiklik bir kusur raporudur (CWG 2518), önceki
> standartlara da uygulanır.
> **Neden değişti:** Bir `if constexpr` zincirinin son dalına düşülmesini engellemenin
> akla ilk gelen yolu buydu; yerine geçen dolambaçlı yazımların ayrıca öğretilmesi
> gerekiyordu (P2593R1).

Şablon argümanlarını `static_assert` ile denetlemenin daha ileri ve daha okunabilir hâli
C++20'nin kavramlarıdır: **Kısım 7.**
