---
cilt: "I — Temel"
kisim: "22 — Şablonlara Giriş"
baslik: "22.4 Sınıf şablonları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 22.4 Sınıf şablonları

Sınıflar da şablonlaştırılabilir. Standart kütüphanenin kapları böyle tanımlanmıştır.

```cpp
template<typename T>
class Kutu {
    T icerik;
public:
    Kutu(const T& i) : icerik{i} { }
    const T& al() const { return icerik; }
};

Kutu<int> k1{42};
Kutu<std::string> k2{"merhaba"};
```

C++17'den itibaren, kurucu işlev argümanlarından çıkarım yapılabilir:

```cpp
Kutu k3{42};      // Kutu<int> — C++17
```

Bu mekanizmaya **CTAD** *(class template argument deduction)* denir; sınırları:
**Cilt II, Kısım 4.7.**

**Sınıf şablonunun üye fonksiyonları sınıf dışında da tanımlanabilir.** Tanım, sınıf
şablonunun `template<...>` başlığıyla başlar (varsayılan şablon argümanları burada
yazılamaz); fonksiyonun adı `Sayac<T>::` ile nitelenir (Kısım 12.5). Tanımlar yine başlık
dosyasına konur (Kısım 22.5):

```cpp
template<typename T>
class Sayac {
public:
    explicit Sayac(T ilk);
    T al() const;
    Sayac operator++(int);      // Sayac<T> demektir
private:
    T deger;
};

template<typename T>
Sayac<T>::Sayac(T ilk) : deger{ilk} { }

template<typename T>
T Sayac<T>::al() const { return deger; }

template<typename T>
Sayac<T> Sayac<T>::operator++(int)     // geri dönüş türünde <T> yazılır
{
    Sayac eski{*this};                  // Sayac<T> demektir
    ++deger;
    return eski;
}
```

Sınıf şablonunun kapsamında şablonun adı tek başına tür adı olarak kullanılırsa, ardına
şablon parametreleri açılı parantez (`<>`) içinde eklenmiş gibi anlaşılır: `Sayac`,
`Sayac<T>` demektir. Sınıf dışındaki tanımda sınıf kapsamı, fonksiyonun nitelenmiş adından
(`Sayac<T>::operator++`) sonra başlar. Parametre listesi ve gövde kapsamın içindedir;
ondan önce yazılan geri dönüş türü ise dışındadır; orada `Sayac` adı `<T>` olmadan
yazılırsa sentaks hatası olur.

**Bir sınıfın ya da sınıf şablonunun içinde şablon bildirilebilir.** Böyle bir şablona
**üye şablon** *(member template)* denir. Sınıf şablonunun parametresini kullanan sıradan
bir üye fonksiyon üye şablon değildir; aşağıdaki `Kap<int>` için `ekle`'nin parametre türü
`const int&` olarak bellidir; üye şablon `donusturup_ekle`'nin `U`'su ise her çağrıda,
açıkça yazılmamışsa argümandan çıkarılır (Kısım 22.2):

```cpp
class Yazici {
public:
    template<typename T>
    void yaz(const T& deger);                   // üye şablon
};

template<typename T>
class Kap {
public:
    void ekle(const T& deger);                  // üye şablon değil
    template<typename U>
    void donusturup_ekle(const U& deger);       // üye şablon
};
```

Üye şablonların tipik bir kullanımı, aynı sınıf şablonundan farklı şablon argümanlarıyla
üretilmiş sınıfları birbirine bağlamaktır. `Sayac<long>` ile `Sayac<int>` ayrı
sınıflardır; derleyicinin yazdığı kopyalayan atama fonksiyonu (Kısım 13.2) `Sayac<long>`
için `const Sayac<long>&` parametrelidir; `Sayac<int>` nesnesi bu parametreye bağlanamaz,
bu yüzden `Sayac<int>` nesnesini `Sayac<long>` nesnesine atamak sentaks hatasıdır.
`Sayac`'a eklenen şablon bir atama fonksiyonu bunu mümkün kılar:

```cpp
template<typename T>
class Sayac {
public:
    explicit Sayac(T ilk) : deger{ilk} { }
    T al() const { return deger; }

    template<typename U>
    Sayac& operator=(const Sayac<U>& diger)
    {
        deger = diger.al();
        return *this;
    }
private:
    T deger;
};

Sayac<long> sl{21};
Sayac<int> si{5};
Sayac<std::string> ss{"abc"};

sl = si;    // geçerli: U = int; long'a int atanır
```

Gövde `diger.deger` yerine `diger.al()` kullanıyor: `U` ile `T` farklıysa `Sayac<U>`
başka bir sınıftır ve onun `private` elemanına `Sayac<T>`'nin üye fonksiyonu erişemez
(Kısım 12.3). `sl = ss;` yazılırsa şablon `U = std::string` ile örneklenir (Kısım 22.5)
ve gövdedeki `deger = diger.al();` ataması sentaks hatası olur: `long`'a `std::string`
atanamaz.

**Şablon bir atama fonksiyonu kopyalayan atama fonksiyonu sayılmaz.** Bu yüzden şablon bir
atama fonksiyonunun varlığı, derleyicinin kopyalayan atama fonksiyonunu yazmasını
engellemez. `Sayac<long>` türünden bir değişken `sl`'ye atanırken şablondan üretilen aday
ile kopyalayan atama fonksiyonu dönüşümler bakımından eşittir ve şablon olmayan fonksiyon
seçilir (Kısım 22.2). Kurucu işlev şablonu da aynı biçimde kopyalayan kurucu işlev
sayılmaz.

Şablon içinde, şablon parametresine bağlı bir tür ya da o türden bir nesne üzerinden üye
şablona şablon argümanlarını açıkça yazarak (`<...>`) erişirken gerekebilen `template`
sözcüğü: **Cilt II, Kısım 4.9.**
