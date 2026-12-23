---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.7 `constexpr` lambda"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 12.7 `constexpr` lambda

C++17'den itibaren bir lambdanın çağrı operatörü, `constexpr` fonksiyon koşullarını
(Kısım 18.1) sağlıyorsa siz yazmasanız da `constexpr`'dır. Böyle bir lambda, sabit ifade
gereken yerlerde çağrılabilir:

<!-- kod-baglam
int oku();
-->
```cpp
auto kare = [](int x) { return x * x; };      // constexpr yazılmadı

constexpr int a = kare(5);                    // 25, derleme zamanında hesaplanır
std::array<int, kare(3)> dizi;                // 9 elemanlı

int n = oku();
int b = kare(n);                              // çalışma zamanında çalışır
```

`constexpr`, istenirse parametre listesinden sonra açıkça da yazılır:
`[](int x) constexpr { return x * x; }`. Bu yazım niyeti gösterir; öbür `constexpr`
fonksiyonlarda olduğu gibi, çağrının derleme zamanında yapılacağını garanti etmez.
`noexcept` anlamına da gelmez: `noexcept(kare(5))` ifadesinin değeri `false`'tur (Kısım
13.2).

Çağrının sabit ifade olması, yürütülen koda da bağlıdır. Statik ömürlü bir sayaç tutan
lambda çalışma zamanında çağrılabilir, ama çağrısı sabit ifade olamaz (Kısım 18.1):

```cpp
auto sayac = [](int x) {
    static int n = 0;
    return x * ++n;
};

int c = sayac(5);                  // geçerli: çalışma zamanında çalışır
static_assert(sayac(5) > 0);       // sentaks hatası: sabit ifade değil
```

**Yakalanan bir değer sabit ifadede, o ifadenin dışında oluşturulmuş bir kapanış
nesnesinden okunacaksa o nesne `constexpr` olmalıdır.** Yakalanan değer kapanış
nesnesinin içindedir (Kısım 12.1). `kare` hiçbir şey yakalamadığı için `constexpr`
bildirilmeden kullanılabildi; yakaladığı değeri kapanış nesnesinden okuyan bir lambdanın
önceden oluşturulmuş nesnesinde ise bu bildirim gerekir. Kapanış nesnesi aynı
değerlendirme içinde geçici ya da yerel nesne olarak oluşturuluyorsa `constexpr`
bildirilmesi gerekmez:

```cpp
constexpr auto carpan(int k)
{
    return [k](int x) { return x * k; };
}

constexpr auto uc_kat = carpan(3);
static_assert(uc_kat(5) == 15);

auto dort_kat = carpan(4);
static_assert(dort_kat(5) == 20);  // sentaks hatası: dort_kat constexpr değil
static_assert(carpan(4)(5) == 20); // geçerli: nesne bu ifadenin içinde oluşturulur
```

En yararlı olduğu iki yer şunlardır. Birincisi, `constexpr` bir fonksiyonun içinde
algoritmalara geçirilen koşul ve karşılaştırmalardır; `<algorithm>` içindeki
algoritmaların çoğu C++20'den itibaren `constexpr`'dır. İkincisi, hemen çağrılan lambdayla
(Kısım 12.5) derleme zamanında hesaplanan tablolardır:

```cpp
constexpr auto kareler = [] {
    std::array<int, 10> d{};
    for (int i = 0; i < 10; ++i)
        d[i] = i * i;
    return d;
}();

static_assert(kareler[7] == 49);
```

C++20'den itibaren `constexpr` yerine `consteval` de yazılabilir. Çağrı operatörü o zaman
ivedi fonksiyon (Kısım 18.3) olur ve yalnızca derleme zamanında çağrılabilir:

<!-- kod-baglam
int oku();
-->
```cpp
auto kup = [](int x) consteval { return x * x * x; };

constexpr int a = kup(3);          // 27

int n = oku();
int b = kup(n);                    // sentaks hatası: n'nin değeri sabit ifade değil
```
