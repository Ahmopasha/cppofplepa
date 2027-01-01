---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.1 Kapanış türünün anatomisi"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 12.1 Kapanış türünün anatomisi

Cilt I Kısım 24.1'de lambdanın derleyiciye isimsiz bir sınıf yazdırdığı söylenmişti. O
sınıfa **kapanış türü** *(closure type)* denir. Şu lambdaya bakalım:

```cpp
int a = 10;
auto f = [a](int x) { return x + a; };
```

Kapanış türünün kabaca karşılığı şudur. Gerçek türün ve veri elemanlarının adı yoktur;
`Kapanis` ve `a` adları yalnızca okunsun diye verildi:

```cpp
class Kapanis {
    int a;                                  // yakalanan değişken veri elemanı oldu
public:
    Kapanis(int a_) : a{a_} { }
    int operator()(int x) const { return x + a; }    // const olduğuna dikkat
};
```

Buradan üç sonuç çıkar.

**Kopyalanarak yakalanan değişkenler veri elemanına dönüşür.** Gövdede böyle bir
değişkenin adı, kapanış nesnesindeki adsız veri elemanını gösterir. Referansla yakalanan
bir değişken için veri elemanı bildirilip bildirilmediği belirtilmemiştir; gövdedeki ad,
dışarıdaki değişkenin kendisini gösterir. Cilt I Kısım 24.3'teki *dangling reference*
tehlikesinin sebebi budur: değişken bir referans değilse ve ömrü bittikten sonra lambda
çağrılırsa ad ömrü bitmiş bir nesneyi gösterir ve ona erişmek tanımsız davranıştır.
Yakalanan değişken bir referanssa ad, bağlı olduğu nesneyi gösterir; belirleyici olan o
nesnenin ömrüdür.

**`operator()` varsayılan olarak `const`'tur.** `mutable` yazılırsa (Kısım 12.2) `const`
değildir. C++23'te `const` olmadığı iki hâl daha vardır: parametre listesinde `this` ile
bildirilen bir parametrenin bulunması (Kısım 12.6) ve lambdanın `static` ile bildirilmesi
(`[](int x) static { return x * 2; }`). Sonuncusunda çağrı operatörü statik üye
fonksiyondur; bu yüzden yakalama listesi boş olmalıdır; `static`, `mutable` ile ya da
`this` ile bildirilen bir parametreyle birlikte de yazılamaz.

> **Standart Notu — C++23**
> **C++23 öncesi:** Lambdanın çağrı operatörü statik olamazdı.
> **C++23 ile:** Yakalama listesi boş lambda `static` ile bildirilebilir.
> **Neden değişti:** Çağrı operatörünün kullanmadığı nesne argümanının geçirilmesi
> gerekmesin diye (P1169R4).

**Her lambda ifadesinin kapanış türü ayrıdır.** İki lambda birebir aynı yazılmış olsa bile
türleri farklıdır. Türün adı olmadığı için onu yazarak bildirim yapılamaz; kapanış
nesnesini tutan değişken `auto` ile bildirilir ya da tür `decltype` ile alınır.

Yakalama listesi boş olan ve `this` ile bildirilen bir parametresi bulunmayan (Kısım 12.6)
bir lambda, aynı parametre ve dönüş türlerine sahip bir fonksiyon göstericisine örtülü
olarak dönüşür:

```cpp
int (*fp)(int) = [](int x) { return x * 2; };     // yakalama listesi boş: geçerli
```

Bu dönüşüm aynı koşullarla genelleştirilmiş lambdalarda (Kısım 12.4) da vardır. Yakalama
listesi doluysa, gövde hiçbir şey yakalamasa bile (`[=]` gibi), dönüşüm yoktur; veri
taşıyabilen bir nesne fonksiyon göstericisine sığmaz. Yakalama listesi boş lambdaların
öbür özellikleri Kısım 12.8'dedir.
