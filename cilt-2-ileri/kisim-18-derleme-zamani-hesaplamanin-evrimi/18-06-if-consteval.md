---
cilt: "II — İleri"
kisim: "18 — Derleme Zamanı Hesaplamanın Evrimi"
baslik: "18.6 `if consteval`"
kaynak: "derleyen (ders notlarında yok)"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 18.6 `if consteval`

`constexpr` bir fonksiyon derleme zamanında da çalışma zamanında da çağrılabilir. Bazen
iki durumda ayrı kod istenir: çalışma zamanında `constexpr` olmayan bir kütüphane
fonksiyonu, derleme zamanında aynı işi yapan bir döngü. C++23'te gelen `if consteval` bu
seçimi yapar:

```cpp
constexpr std::size_t uzunluk(const char* s)
{
    if consteval {
        std::size_t n = 0;               // derleme zamanında
        while (s[n] != '\0')
            ++n;
        return n;
    }
    else {
        return std::strlen(s);           // çalışma zamanında; constexpr değil
    }
}

static_assert(uzunluk("merhaba") == 7);
```

Koşul yazılmaz, dalların küme parantezleri zorunludur. `else` dalı isteğe bağlıdır;
yalnızca çalışma zamanında istenen kod için `if !consteval { ... }` yazılır. İki dal aynı
sonucu vermelidir; yoksa fonksiyonun değeri çağrıldığı yere göre değişir.

`if constexpr`'den (Kısım 5.4) farklıdır. `if constexpr` dalı derlenirken seçer; şablonda
seçilmeyen dal örneklenmez. `if consteval`'in ise iki dalı da fonksiyonda kalır, şablonda
ikisi de örneklenir; hangisinin çalışacağı çağrının yapıldığı yere bağlıdır.

### Hangi dal çalışır?

İlk dal, çağrı **derleme zamanında değerlendirildiği kesin olan** *(manifestly
constant-evaluated)* bir ifadenin içindeyse çalışır. Sabit ifade gereken yerler böyledir:
`constexpr` değişkenin ilk değeri, `static_assert` koşulu, dizi boyutu, şablon argümanı.
İvedi fonksiyon çağrısı da böyle bir ifadedir; `consteval` bir fonksiyon
değerlendirilirken onun içinden yapılan çağrılar da ilk dalı seçer (Kısım 18.3). Sabit
ifadelerde kullanılabilen ya da sabit ilk değer alan (Kısım 17.5) öteki değişkenlerin ilk
değeri de böyledir. Aşağıdaki `dal`, seçilen dal görünsün diye bilerek farklı değerler
döndürür:

```cpp
constexpr int dal()
{
    if consteval { return 1; }
    else { return 2; }
}

void dene()
{
    constexpr int a = dal();      // 1
    const int b = dal();          // 1: b sabit ifadelerde kullanılabilir
    static int c = dal();         // 1: c sabit ilk değer alır
    int d = dal();                // 2
}
```

Tek başına `const` yetmez: sabit olmayan bir `y` için `const int z = y + dal();` yazılırsa
ilk değer sabit ifade değildir ve çağrı ikinci dalı seçer.

Derleyici `d`'nin değerini optimizasyonla önceden hesaplayabilir; bu sonucu değiştirmez.

### İvedi fonksiyon çağırmak

İvedi fonksiyon bağlamı dışında, `consteval` bir fonksiyonun çağrısı kural olarak sabit
ifade olmalıdır (istisnaları Kısım 18.3'te). `if consteval`'in ilk dalı ise ivedi
fonksiyon bağlamıdır; orada bu koşul aranmaz:

```cpp
consteval int kare(int x) { return x * x; }

constexpr int f(int x)
{
    if consteval {
        return kare(x);           // geçerli: x sabit ifade olmasa da
    }
    else {
        return x * x;
    }
}
```

> **Standart Notu — C++23**
> **C++23 öncesi:** Aynı soru, C++20'de gelen `std::is_constant_evaluated()` fonksiyonuyla
> (`<type_traits>`) sorulurdu: `if (std::is_constant_evaluated())`. Bu sıradan bir `if`
> olduğu için yukarıdaki `f`'te dalına `kare(x)` yazmak sentaks hatasıdır. Aynı koşul
> `if constexpr` ile yazılırsa her zaman ilk dal seçilir: `if constexpr` koşulunun
> kendisi derleme zamanında değerlendirilir.
> **C++23 ile:** `if consteval` yazılır. `std::is_constant_evaluated()` hâlâ geçerlidir
> ve sıradan bir `if`'te `if consteval` ile aynı dalı seçer.
> **Neden değişti:** `constexpr` bir fonksiyon, parametresinin değerini bir `consteval`
> fonksiyona veremiyordu; `if constexpr` ile yazılan koşul da derleniyor, ama çalışma
> zamanında yanlış dalı seçiyordu (P1938R3).
