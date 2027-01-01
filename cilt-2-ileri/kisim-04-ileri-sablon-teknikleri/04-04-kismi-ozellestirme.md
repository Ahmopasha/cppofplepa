---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.4 Kısmi özelleştirme"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.4 Kısmi özelleştirme

**Kısmi özelleştirme** *(partial specialization)*, belirli bir kalıba uyan bütün
argümanlar için ayrı bir tanım yazmaktır: örneğin bir parametre sabitlenebilir ya da
argümanın biçimi sınırlanabilir. Tek bir argüman kümesine değil bir kalıba uygulandığı
için tam özelleştirmeden daha kapsayıcıdır.

```cpp
template<typename T, typename U>
class Cift { };

template<typename T>
class Cift<T, int> { };         // ikinci parametre int olanlar

template<typename T>
class Cift<T*, T*> { };         // ikisi de aynı türden gösterici olanlar
```

**Kısmi özelleştirme yalnızca sınıf şablonlarında ve değişken şablonlarında yapılabilir.**
Fonksiyon şablonlarında mümkün değildir; orada yine *function overloading* kullanılır.

Bir türe birden fazla kısmi özelleştirme uyarsa daha özel olanı seçilir; hiçbiri
ötekilerden daha özel değilse kullanım sentaks hatasıdır. Dizi türleri buna iyi bir
örnektir. Boyut türün parçası olduğu için `int[3]` ile `int[4]` farklı türlerdir; boyutu
yazılmayan `int[]` de ayrı bir türdür ve **boyutu belirtilmemiş dizi** *(array of unknown
bound)* diye anılır:

```cpp
template<typename T>
struct Tur { static constexpr int no = 0; };          // asıl şablon

template<typename T>
struct Tur<T[]> { static constexpr int no = 1; };     // boyutu belirtilmemiş diziler

template<typename T, std::size_t N>
struct Tur<T[N]> { static constexpr int no = 2; };    // boyutu belli bütün diziler

template<typename T>
struct Tur<T[4]> { static constexpr int no = 3; };    // 4 elemanlı diziler

template<>
struct Tur<int[12]> { static constexpr int no = 4; }; // tam özelleştirme

int a = Tur<int>::no;           // 0
int b = Tur<int[]>::no;         // 1
int c = Tur<int[2]>::no;        // 2
int d = Tur<double[4]>::no;     // 3: T[4], T[N]'den daha özel
int e = Tur<int[12]>::no;       // 4: tam özelleştirme önce gelir
```

**Asıl şablon** *(primary template)* ile özelleştirmenin parametre sayısı aynı olmak
zorunda değildir: `Tur<T[N]>`'de `T` ile `N`, verilen dizi türünden çıkarılır.

`std::unique_ptr`'ın dizi sürümü (Cilt I, Kısım 25.2) bu yolla yazılmıştır:
`std::unique_ptr<int[]>`, şablonun `T[]` için kısmi özelleştirmesini kullanır.

Boyutu belirtilmemiş dizi tamamlanmamış bir türdür (Cilt I, Kısım 2.6); `sizeof`'a
verilemez ve bu türden nesne oluşturulamaz. İlk değer verilen bir tanımda ise boyut ilk
değerden bulunur (aşağıda listedeki değerlerin sayısıdır) ve nesnenin türü boyutu belli
bir dizi olur:

```cpp
using Dizi = int[];

Dizi dolu{1, 2, 3};      // türü int[3]
Dizi bos;                // sentaks hatası: boyut belli değil
```

Cilt II Kısım 1.1.7'deki değer kategorisi tespit kodu, değişken şablonunun kısmi
özelleştirmesine dayanıyordu; oradaki `p<T&>` ve `p<T&&>` tanımları bu mekanizmanın
örnekleridir.
