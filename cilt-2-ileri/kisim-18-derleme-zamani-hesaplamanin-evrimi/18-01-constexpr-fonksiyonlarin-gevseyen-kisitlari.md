---
cilt: "II — İleri"
kisim: "18 — Derleme Zamanı Hesaplamanın Evrimi"
baslik: "18.1 `constexpr` fonksiyonların gevşeyen kısıtları"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 18.1 `constexpr` fonksiyonların gevşeyen kısıtları

Cilt I, Kısım 6.6'da `constexpr` fonksiyonların sabit ifadede yürütülen koduna sınır
konduğu söylenmiş, bu sınırların standarttan standarda gevşediği buraya bırakılmıştı.

**C++11.** Gövdede `return` dışında yalnızca boş deyimler, `static_assert` bildirimleri,
sınıf ya da numaralandırma tanımlamayan `typedef` ve tür eş ismi bildirimleri, `using`
bildirimleri ve yönergeleri bulunabilirdi; çalışan tek deyim bir `return`'dü. Döngü, yerel
değişken, `if` deyimi yazılamazdı. Koşullu hesaplama `?:`, `&&` ve `||` ile
yapılabiliyordu; tekrarlama için genellikle özyineleme kullanılıyordu.

```cpp
constexpr int faktoriyel(int n)          // C++11
{
    return n <= 1 ? 1 : n * faktoriyel(n - 1);
}
```

**C++14.** Döngüler, `if` ve `switch` deyimleri, birden fazla `return` ve yerel
değişkenler serbest bırakıldı; yerel değişken `static` ya da `thread_local` olamazdı, ilk
değeri verilmeli ve türü **literal tür** *(literal type)* olmalıydı (şartları
Kısım 18.2'de). `constexpr` fonksiyonlar büyük ölçüde sıradan fonksiyonlar gibi
yazılabilir hâle geldi.

```cpp
constexpr int faktoriyel(int n)          // C++14
{
    int sonuc = 1;
    for (int i = 2; i <= n; ++i)
        sonuc *= i;
    return sonuc;
}
```

**C++17.** `if constexpr` gövdede kullanılabilir hâle geldi (Kısım 5.4). Lambda
ifadelerinin çağrı operatörü de `constexpr` fonksiyon şartlarını sağladığında örtülü
olarak `constexpr` oldu (Kısım 12.7).

**C++20.** En büyük adım burada atıldı. `try`/`catch` blokları, sanal fonksiyon çağrıları,
`union`'da başka bir üyeyi etkin kılma, ilk değeri verilmemiş yerel değişkenler,
`constexpr` sonlandırıcı işlevler ve — en önemlisi — **geçici dinamik bellek ayırma**
serbest bırakıldı.

Geçici olması şu demektir: bir sabit ifade değerlendirilirken ayrılan bellek, aynı
değerlendirme içinde geri verilmek zorundadır; ayrılmış bellek bir `constexpr` değişkende
saklanamaz. Bellek ayırmanın serbest kalmasıyla `std::vector` ve `std::string` derleme
zamanında kullanılabilir hâle geldi.

> **Standart Notu — C++23**
> **C++23 öncesi:** `constexpr` fonksiyon gövdesinde `static` ya da `thread_local`
> değişken ile türü literal tür olmayan yerel değişken tanımlanamaz; `case` ile `default`
> dışındaki etiketler ve `goto` da yer alamaz. Cilt I, Kısım 6.6 `constexpr` fonksiyonun
> sabit ifadedeki sınırlarını anlatır.
> **C++23 ile:** Aşağıdaki gevşemeler geçerlidir; `goto` ile birlikte bu etiketlerin
> yasağı da kalkar.

**C++23.** Gövdeye yazılabilecekler yeniden genişledi. `static` ve `thread_local`
değişkenler, türü literal tür olmayan yerel değişkenler ve `goto` artık gövdede yer
alabilir. `static` ya da `thread_local` değişkenin bildirimine ve `goto`'ya **derleme
zamanında yürütülen yolda gelinmemelidir**; gelinirse o çağrı sabit ifade olmaz. Türü
literal tür olmayan yerel değişkende ise şart farklıdır: değişkeni oluşturan kurucu işlev
ya da sonlandırıcı işlev `constexpr` değilse bildirimine gelindiğinde çağrı sabit ifade
olmaz. Sabit ifadelerde kullanılabilen `static` ve `thread_local` değişkenler (ör.
`static constexpr`) ise gelinmeme kuralının dışındadır; derleme zamanında da
kullanılabilir:

```cpp
constexpr char onaltilik(int n)          // C++23
{
    static constexpr char basamak[] = "0123456789abcdef";
    return basamak[n];
}

static_assert(onaltilik(11) == 'b');   // derleme zamanında
```

Ayrıca şablon olmayan ve gövdesi yüzünden hiçbir argümanla derleme zamanında
çalıştırılamayan bir `constexpr` fonksiyon (ör. gövdesinde koşulsuz olarak `constexpr`
olmayan bir fonksiyonu çağıran) C++23 öncesinde derleyicinin bildirmek zorunda olmadığı
bir hataydı (şablonda ise ancak hiçbir özelleştirmesi derleme zamanında
çalıştırılamıyorsa); artık ikisi de geçerlidir. Sabit ifade gerektiren bir yerde
çağrılırsa sentaks hatası olur. Parametre ve dönüş türlerinin literal tür olma zorunluluğu
da kalktı.

Değişmeyen temel kural şudur: **`constexpr` fonksiyon, derleme zamanında çalışmak zorunda
değildir.** Belirleyici olan, çağrının nerede yapıldığıdır: sabit ifade gereken yerde
derleme zamanında çalışır, öteki yerlerde bunun genel bir güvencesi yoktur (Kısım 18.6;
statik ömürlü değişkenlerin ilk değeri için Kısım 17.5). Anahtar sözcük bir garanti değil,
bir imkân bildirir.
