---
cilt: "I — Temel"
kisim: "3 — İlk Değer Verme"
baslik: "3.2 Default-initialization"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 3.2 Default-initialization

İlk değer verme ifadesi hiç yazılmaz.

Yerleşik türlerde sonuç, değişkenin **ömür kategorisine** *(storage duration)* bağlıdır
(Kısım 15.1). **Otomatik ömürlü** değişkenler **belirsiz değer** *(indeterminate value)*,
yaygın adıyla çöp değer tutar; o değeri okumak, `unsigned char`, `std::byte` ve işaretsiz
olduğu gerçeklemelerde `char` için tanınan dar istisnalar dışında, tanımsız davranıştır.
**Statik ömürlü** değişkenler ise önce sıfırlanır.

```cpp
int g;              // global — 0

int main()
{
    int x;          // yerel — çöp değer
    std::cout << x; // tanımsız davranış
}
```

Sınıf türlerinde **varsayılan kurucu işlev** *(default constructor)* (Kısım 12.8)
çağrılır. Bu, elemanların değer aldığı anlamına gelmez: siz kurucu işlev yazmadıysanız
derleyicinin yazdığı varsayılan kurucu işlev, **sınıf içi ilk değeri**
*(default member initializer)* (Kısım 12.11) olmayan yerleşik türden elemanlara değer
vermez. Bir fonksiyonun içinde `struct Nokta { int x; int y; };` türünden `Nokta n;`
tanımlarsanız `n.x` ve `n.y` belirsiz değer tutar. Sınıfın kullanılabilir bir varsayılan
kurucu işlevi yoksa sentaks hatası alırsınız.
