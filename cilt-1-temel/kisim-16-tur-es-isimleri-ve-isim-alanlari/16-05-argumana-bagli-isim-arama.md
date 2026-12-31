---
cilt: "I — Temel"
kisim: "16 — Tür Eş İsimleri ve İsim Alanları"
baslik: "16.5 Argümana bağlı isim arama"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 16.5 Argümana bağlı isim arama

Aşağıdaki kod niçin derlenir?

```cpp
std::string s1, s2;
auto s3 = s1 + s2;              // operator+ nerede?
getline(std::cin, s1);          // std:: yazmadık
```

`std::operator+` ve `std::getline`, `std` isim alanının içindedir ama nitelenmeden
kullanılmışlardır. Çalışmalarının sebebi argümana bağlı isim arama (ADL) mekanizmasıdır.

Kural şudur: nitelenmemiş bir fonksiyon çağrısında ve operatör ifadelerinde, isim yalnızca
normal kapsamlarda değil, **argümanların türlerinin ait olduğu isim alanlarında da**
aranır. Argümanın türü bir sınıfsa taban sınıflarının (Kısım 17), bir şablondan
üretilmişse (Kısım 22) tür olan şablon argümanlarının isim alanları da buna dahildir.

Bu ek arama her nitelenmemiş fonksiyon çağrısında yapılmaz. Normal arama bir sınıf üyesi,
blok içinde yazılmış bir fonksiyon bildirimi (`using` bildirimi bunun dışındadır) ya da
fonksiyon veya fonksiyon şablonu olmayan bir şey (ör. bir değişken) bulursa argümanların
isim alanlarına bakılmaz. Örneğin `swap` adlı bir üye fonksiyonun içinden, gövdede
`using std::swap;` gibi bir bildirim yokken nitelenmeden yazılan `swap(a, b)`,
argümanların isim alanındaki `swap`'i bulmaz. Operatör ifadelerinde ise sınıfın üye
operatör fonksiyonları bu aramayı engellemez.

`std::cin`'in türü `std::istream` olduğu için `getline` ismi `std` isim alanında da aranır
ve bulunur. Argüman yerleşik bir türdense ya da yerleşik türden bir göstericiyse, ADL'in
bakacağı bir isim alanı yoktur. Bu yüzden `std::vector<int> v;` için
`sort(v.begin(), v.end())` yazımının derlenmesi garanti değildir (`v.begin()` ve
`v.end()`, öğelerin konumunu gösteren, göstericiye benzer nesneler, yani iteratör
döndürür; `std::sort` bu aralığı sıralar; bkz. Kısım 23.2 ve 23.7): `std::vector`'ün
iteratör türü gerçeklemeye bağlıdır ve `int*` olabilir. `std::sort` yazın.

ADL olmasaydı, başka bir isim alanında bildirilmiş bir operatör fonksiyonunu `a + b`
biçiminde kullanmak için önce bir `using` bildirimi ya da direktifi gerekirdi; yoksa her
seferinde `std::operator+(a, b)` gibi bir fonksiyon çağrısı yazardınız, çünkü operatör
ifadesine isim alanı yazılamaz. ADL, operatörlerin nitelenmeden yazılabilmesini sağlar
(bkz. Kısım 14.4).

İki ek nokta. Sınıf içinde `friend` olarak bildirilen fonksiyonların isimleri de,
argümanlardan biri o sınıf türündeyse, ADL yoluyla bulunur; operatör fonksiyonlarını sınıf
içinde `friend` olarak tanımlamak bu sayede mümkündür (bkz. Kısım 12.16 ve 14.4). Ve ADL,
*function overloading*'in aday listesini genişletir; Kısım 9.3'teki birinci aşamanın bir
parçasıdır.

ADL'i şablonlarla birlikte kullanan bir deyim: **Cilt II, Kısım 14.4.**
