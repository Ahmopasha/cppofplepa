---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.16 Şablonlarda `friend` bildirimi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.16 Şablonlarda `friend` bildirimi

`friend` bildirimlerinin genel kuralları Cilt I, Kısım 12.16'dadır. Bir sınıf şablonunda
`friend` bildirimi o şablondan üretilen her özelleştirme için ayrı ayrı geçerli olur; bu
yüzden erişim hakkının tek bir özelleştirmeye mi, hepsine mi verildiği ayrıca belirtilir.

### Sınıflara `friend` vermek

```cpp
template<typename T> class Dugum;               // friend class Dugum<T> için gerekli

template<typename T>
class Liste {
    friend class Dugum<T>;                      // yalnızca aynı T'li Dugum
    template<typename U> friend class Liste;    // Liste'nin bütün özelleştirmeleri
    friend T;                                   // T'nin kendisi
};
```

- **Tek özelleştirme.** `Liste<int>`, `Dugum<int>`'e erişim verir, `Dugum<long>`'a vermez.
- **Şablonun tamamı.** Kısmi ve tam özelleştirmeler de buna dahildir. Yalnızca bir kısmi
  özelleştirmeye `friend` verilemez.
- **Şablon parametresi.** `T` bir sınıf türü değilse bildirimin etkisi yoktur;
  `Liste<int>` geçerlidir.

İkinci biçim, bir şablonun özelleştirmeleri birbirinin `private` bölümüne erişecekse
gerekir, çünkü `Sayac<int>` ile `Sayac<double>` ayrı sınıflardır:

```cpp
template<typename T>
class Sayac {
    template<typename U> friend class Sayac;
    T deger;
public:
    explicit Sayac(T ilk) : deger{ilk} { }

    template<typename U>
    explicit Sayac(const Sayac<U>& s) : deger{static_cast<T>(s.deger)} { }
};

Sayac<int> a{7};
Sayac<double> b{a};         // Sayac<double>, a.deger'e erişir
```

`friend` bildirimi olmasaydı `s.deger` sentaks hatası olurdu; Cilt I, Kısım 22.4'teki
`Sayac` bu yüzden `al()` fonksiyonunu kullanıyor.

### Fonksiyonlara `friend` vermek

**Fonksiyonu sınıf içinde tanımlamak en kısa yoldur (Cilt I, Kısım 14.4).**

```cpp
template<typename T>
class Kesir {
    T pay, payda;
public:
    Kesir(T p, T q = 1) : pay{p}, payda{q} { }

    friend Kesir operator*(const Kesir& x, const Kesir& y)
    {
        return {x.pay * y.pay, x.payda * y.payda};
    }
};

Kesir<int> yarim{1, 2};
Kesir<int> k1 = yarim * 3;      // 3, Kesir<int>'e dönüştürülür
Kesir<int> k2 = 3 * yarim;
```

`Kesir<int>` için oluşan `operator*` şablon değildir; parametreleri `const Kesir<int>&`
olan sıradan bir fonksiyondur ve ADL ile bulunur (*hidden friend*, Kısım 14.2). Bu yüzden
argümanlarda örtülü dönüşüm yapılabilir. Aynı operatör sınıf dışında
`template<typename T>` ile yazılsaydı `yarim * 3` sentaks hatası olurdu: `Kesir<T>`
parametresine verilen `3`'ten `T` çıkarılamaz, çıkarım `int`'ten `Kesir<int>`'e dönüşümü
hesaba katmaz.

Sınıf içinde tanımlanan `friend` fonksiyonun, `requires` cümlesi (Kısım 7.2) yoksa,
parametre türleri şablonun her özelleştirmesinde farklı olmalıdır; bunun en kolay yolu
parametrelerden birini sınıfın kendi türünden (`const Kesir&` gibi) yapmaktır, ADL de
fonksiyonu bu sayede bulur. `requires` cümlesi olmayan `friend` fonksiyonun parametre
türleri aynı kalırsa ikinci özelleştirme örneklendiğinde fonksiyon yeniden tanımlanmış
olur; bu sentaks hatasıdır.

**Sınıf dışında tanımlanan bir fonksiyon şablonunun yalnızca eşleşen özelleştirmesine
erişim vermenin alışılmış yolu, bildirimde adın ardına şablon argüman listesi
yazmaktır.** Aşağıdaki bildirim, dışarıda tanımlanan bir fonksiyon şablonuna erişim
vermez:

```cpp
template<typename T>
class Olcum {
    T deger;
    friend std::ostream& operator<<(std::ostream& os, const Olcum& o);  // şablon değil
};
```

`friend` satırı, `Olcum<int>` için parametresi `const Olcum<int>&` olan ve **şablon
olmayan** bir fonksiyon bildirir. `std::cout << olcum` yazıldığında, sınıf dışındaki
şablonla dönüşümler bakımından eşit olan bu fonksiyon seçilir (Cilt I, Kısım 22.2); tanımı
olmadığı için de program hatalıdır; hata genellikle bağlama aşamasında görülür (Cilt I,
Kısım 0.3). Yalnızca eşleşen özelleştirmeye erişim vermek için şablon önceden bildirilir
ve `friend` bildiriminde adın ardına şablon argüman listesi (burada `<>`) yazılır:

```cpp
template<typename T> class Olcum;

template<typename T>
std::ostream& operator<<(std::ostream& os, const Olcum<T>& o);

template<typename T>
class Olcum {
    T deger;
    friend std::ostream& operator<< <>(std::ostream& os, const Olcum& o);
public:
    explicit Olcum(T d) : deger{d} { }
};

template<typename T>
std::ostream& operator<<(std::ostream& os, const Olcum<T>& o)
{
    return os << o.deger;
}
```

`<>`, bildirilenin bir fonksiyon şablonunun özelleştirmesi olduğunu söyler; şablon
argümanı parametreden çıkarılır. `<T>` de yazılabilir; argüman fonksiyonun parametre ya da
geri dönüş türünden çıkarılamıyorsa ve varsayılanı da yoksa açıkça yazılması gerekir.
`Olcum<int>` yalnızca `T = int` ile üretilen `operator<<`'ya erişim verir.
`template<typename U> friend std::ostream& operator<<(std::ostream&, const Olcum<U>&);`
bildirimi de geçerlidir; `<>` ve ileri bildirim istemez, ama şablonun bütün
özelleştirmelerine erişim verir. Aynı `operator<<`, `Kesir`'deki gibi sınıf içinde de
tanımlanabilir; o durumda ileri bildirim ve `<>` gerekmez.

### CRTP'de `friend`

**CRTP** *(Curiously Recurring Template Pattern)* kalıbında (Kısım 6.13) taban sınıfa
yanlış türün verilmesi gözden kaçabilir. Kurucu işlevi `private` yapıp şablon
parametresine `friend` vermek bu hatayı derleme zamanında yakalar:

```cpp
template<typename Der>
class Taban {
    friend Der;
    Taban() = default;
public:
    void arayuz() { static_cast<Der*>(this)->impl(); }
};

class Somut : public Taban<Somut> {
    friend Taban<Somut>;                        // impl private kalabilir
    void impl() { }
};

class Yanlis : public Taban<Somut> { };         // Taban<Yanlis> yazılmalıydı

Somut s;                                        // geçerli
Yanlis y;                                       // sentaks hatası
```

`Taban<Somut>`'un varsayılan kurucu işlevine yalnızca `Somut` erişebilir; `Yanlis y;` bu
yüzden derlenmez. Bu önlem olmasaydı `y.arayuz()`, `Somut` olmayan bir nesneyi `Somut*`
ile kullanırdı; bu tanımsız davranıştır. `Somut`'taki `friend` bildirimi ise ters
yöndedir: `arayuz()`'ün `private` bir `impl()`'i çağırabilmesini sağlar. `Somut`'a kurucu
işlev bildirilmezse C++20'den itibaren `Somut s{};` de sentaks hatasıdır: `Somut` bu
hâliyle bir bileşik türdür (Kısım 16.6); `{}` yazıldığında tabanına ilk değeri `Somut`'un
kurucu işlevi değil, bildirimin yazıldığı kod verir ve `Taban`'ın `private` kurucu
işlevine oradan erişilemez. (C++17'de `Taban` da bileşik tür sayıldığı için kurucu işlevi
çağrılmazdı.) `public` bölümde `Somut() = default;` bildirmek bunu giderir.
