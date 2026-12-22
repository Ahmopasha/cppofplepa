---
cilt: "I — Temel"
kisim: "29 — Rastgele Sayı Üretimi"
baslik: "29.2 Dağılımlar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 29.2 Dağılımlar

**Dağılım, motordan aldığı sayıları belirli bir olasılık kuralına göre dönüştüren bir
fonksiyon nesnesidir.** Çağrı operatörü bir motor alır: `zar(eng)` biçiminde çağrılır ve
sonucu dağılımın `result_type` türünden verir. Dağılım, motoru değerle alan
`std::generate_n`'in (Kısım 29.1) tersine, motoru kopyalamaz, referansla alır; motordan
sayı çektiğinde ilerleyen, motorun kendisidir. Bir çağrının motordan kaç sayı çektiği
gerçeklemeye bağlıdır. Geçici bir motor verilemez (Kısım 2.4.5):

```cpp
std::mt19937 eng;
std::uniform_int_distribution<int> zar{1, 6};  // 1 ile 6 arası, ikisi dahil

int z = zar(eng);                    // eng'in kendisi ilerler
/*
 * Geçici nesne std::mt19937& parametreye bağlanamaz.
 */
int z2 = zar(std::mt19937{});        // sentaks hatası

std::map<int, int> sayac;
for (int i = 0; i < 600'000; ++i)
    ++sayac[zar(eng)];
for (auto [deger, adet] : sayac)    // her değerin beklenen sayısı 100'000
    std::cout << deger << ": " << std::string(adet / 5'000, '*') << '\n';
```

Aynı motor birden çok dağılıma sayı verebilir. Dağılımların algoritması gerçeklemeye bağlı
olduğu için (Kısım 29.1) aynı tohumla bile bir dağılımın verdiği değerler gerçeklemeden
gerçeklemeye değişebilir; standart yalnızca değerlerin hangi olasılık kuralına uyduğunu
belirler. Standart kütüphanede başka dağılımlar da vardır; burada en sık kullanılan dördü
anlatılıyor.

**`std::uniform_int_distribution` kapalı bir aralıktaki tamsayıları eşit olasılıkla
verir.** `std::uniform_int_distribution<T>{a, b}`, `a` ile `b` arasındaki (ikisi dahil)
her tamsayıyı eşit olasılıkla üretir; `a ≤ b` olmalıdır (dağılımların önkoşulları
sağlanmazsa davranış tanımsızdır). `b` verilmezse `T`'nin en büyük değeri, `a` da
verilmezse 0 olur; şablon argümanının varsayılanı `int`'tir. `T` yalnızca `short`, `int`,
`long`, `long long` ya da bunların `unsigned` biçimlerinden biri olabilir; bunların
dışındaki bir türle (örneğin `char` ya da `bool`) kullanmak tanımsız davranıştır; aynı
kısıt `std::discrete_distribution` için de geçerlidir. `a()` ve `b()` üye fonksiyonları
aralığın uçlarını verir.

**`std::uniform_real_distribution` yarı açık bir aralığa düzgün yayılmış gerçek sayılar
verir.** Aralığın eşit uzunluktaki parçalarına düşme olasılıkları eşittir.
`std::uniform_real_distribution<T>{a, b}` `a ≤ x < b` koşulunu sağlayan `x` değerleri
üretir: `a` aralığa dahildir, `b` dahil değildir. `a ≤ b` olmalı ve `b − a`, `T`'nin en
büyük değerini aşmamalıdır. `b` verilmezse 1.0, `a` da verilmezse 0.0 olur; bu yüzden
1.0'dan büyük tek bir argüman `a ≤ b` önkoşulunu çiğner. Şablon argümanının varsayılanı
`double`'dır; `T` yalnızca `float`, `double` ya da `long double` olabilir; başka bir türle
(örneğin `int`) kullanmak tanımsız davranıştır. Aynı kısıt `std::normal_distribution` için
de geçerlidir.

**`std::normal_distribution` değerleri ortalama çevresinde çan eğrisi biçiminde verir.**
`std::normal_distribution<T>{ortalama, sapma}` (`sapma`, standart sapmadır) normal
dağılıma uyan gerçek sayılar üretir; değerlerin çoğu ortalamaya yakındır, ortalamadan
uzaklaştıkça sıklık azalır. Standart sapma pozitif olmalıdır. Varsayılanlar ortalama için
0.0, standart sapma için 1.0'dır; şablon argümanının varsayılanı `double`'dır:

```cpp
std::normal_distribution<> boy{175.0, 7.0};    // ortalama 175, standart sapma 7

std::map<long, int> sikliklar;
for (int i = 0; i < 100'000; ++i)
    ++sikliklar[std::lround(boy(eng))];       // en yakın tamsayıya yuvarlanır
```

`std::lround` (`<cmath>`) bir gerçek sayıyı en yakın tamsayıya yuvarlayıp `long` türünden
verir. Döngüden sonra en büyük sayımların 175 ve çevresindeki anahtarlarda olması
beklenir.

**Şablon argümanı yazılmazsa varsayılanı kullanılır ya da argümanlardan çıkarılır.** Boş
açılı parantez varsayılan şablon argümanını seçer. C++17'den itibaren CTAD (Kısım 22.4)
şablon argümanını kurucu işlevin argümanlarından da çıkarabilir:

```cpp
std::uniform_int_distribution<> d1;            // int; 0 ile int'in en büyük değeri arası
std::uniform_int_distribution d2{1, 6};        // CTAD: int
std::uniform_real_distribution<> r1;           // double; [0.0, 1.0)
std::uniform_real_distribution r2{0.0f, 1.0f}; // CTAD: float
std::normal_distribution<> n1;                 // double; ortalama 0.0, standart sapma 1.0
```

Gerçek sayı dağılımlarında CTAD kullanılırken argümanlar gerçek sayı olarak yazılmalıdır:
`{0, 1}` yazılırsa şablon argümanı `int` çıkarılır ve bu tanımsız davranıştır.

**`std::discrete_distribution` her değerin gelme olasılığını ağırlıklarla belirler.** `n`
tane ağırlık verilirse 0 ile `n − 1` arasındaki (ikisi dahil) tamsayıları üretir; `i`
değerinin gelme olasılığı, `i` indisli ağırlığın (ilk ağırlığın indisi 0) bütün
ağırlıkların toplamına oranıdır. Ağırlıklar sonlu (NaN ya da sonsuz olmayan) ve negatif
olmayan sayılar olmalı, toplamları sıfırdan büyük olmalıdır. Ağırlıklar bir iteratör
aralığıyla ya da küme parantezi içinde verilebilir. Hiç ağırlık verilmezse dağılım her
zaman 0 verir. Şablon argümanının varsayılanı `int`'tir. `probabilities` üye fonksiyonu
olasılıkları bir `std::vector<double>` olarak döndürür:

```cpp
std::array<double, 6> agirlik{10, 10, 10, 10, 10, 12};
std::discrete_distribution<int> hileli(agirlik.begin(), agirlik.end());

/*
 * 1 ile 6 arası (ikisi dahil); 6 gelme olasılığı 12.0 / 62, ötekiler 10.0 / 62
 */
int yuz = hileli(eng) + 1;
std::discrete_distribution<int> d3{5, 6, 7, 5};    // 0 ile 3 arası, ikisi dahil
std::vector<double> p = hileli.probabilities();    // p[5] yaklaşık 12.0 / 62
```

**`std::shuffle` bir aralığın elemanlarını bir motor kullanarak rastgele sıraya koyar.**
`std::shuffle(first, last, eng)` (`<algorithm>`) her sıralamanın eşit olasılıkla çıkacağı
biçimde elemanların yerini değiştirir. Rastgele erişimli iteratör ister (Kısım 23.2).
Motoru kopyalamaz; verilen motor değişkeninin kendisini kullanır. Dağılımlardan farklı
olarak geçici bir motor da kabul eder. Standart karıştırmanın yöntemini belirtmez; aynı
tohumla bile sonuç gerçeklemeden gerçeklemeye değişebilir:

```cpp
std::vector<int> deste{1, 2, 3, 4, 5, 6, 7, 8};
std::shuffle(deste.begin(), deste.end(), eng);   // deste'nin elemanları karışır
```

> Geçici motor (örneğin `std::mt19937{}`) her çağrıda yeniden kurulur ve çağrı bitince
> yok olur; aynı girdi her seferinde aynı biçimde karışabilir. Karıştırmada adlandırılmış
> bir motor kullanın.
