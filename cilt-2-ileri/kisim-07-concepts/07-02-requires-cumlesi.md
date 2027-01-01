---
cilt: "II — İleri"
kisim: "7 — Concepts"
baslik: "7.2 `requires` cümlesi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 7.2 `requires` cümlesi

**`requires` cümlesi** *(requires-clause)*, bir şablona kısıt eklemenin en açık yoludur.
`requires` sözcüğünden sonra derleme zamanında değerlendirilen bir ifade gelir; `&&` ve
`||` ile birleştirilen her parça (ifade tek parçaysa kendisi), türü tam olarak `bool` olan
bir sabit ifade olmalıdır, `bool`'a dönüşüm yapılmaz. Bu ifade, **birincil ifadelerin**
*(primary expressions)* tek başına ya da `&&` ve `||` ile birleşimi olabilir. Örneğin
adlar, kavram kullanımları, `true`/`false` gibi sabitler ve parantez içine alınmış
ifadeler birincil ifadedir; `requires sizeof(T) > 1` sentaks hatasıdır,
`requires (sizeof(T) > 1)` geçerlidir.

```cpp
template<typename T>
requires std::integral<T>
void func(T t);
```

Şablon parametre listesinden sonra yazılabildiği gibi, fonksiyon bildiriminden sonra da
yazılabilir:

```cpp
template<typename T>
void func(T t) requires std::integral<T>;
```

İkinci biçim, sınıf şablonunun şablon olmayan üye fonksiyonlarında gereklidir: kendi
şablon parametre listeleri olmadığından sınıfın şablon parametrelerine kısıt ancak böyle
konur. Sınıf şablonunun şablon olmayan üyesi yine de **şablonlu** *(templated)* bir
fonksiyondur (kendisi şablon olan ya da şablonlu bir varlığın üyesi olan veya onun içinde
tanımlanan fonksiyon; şablonun içinde tanımlanan sınıflar da şablonludur); şablonlu
olmayan bir fonksiyonda sondaki `requires` cümlesi sentaks hatasıdır.

Kısıtlar mantık operatörleriyle birleştirilir:

```cpp
template<typename T>
requires std::integral<T> || std::floating_point<T>
void func(T t);
```
