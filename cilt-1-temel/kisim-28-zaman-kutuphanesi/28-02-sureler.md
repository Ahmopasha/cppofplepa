---
cilt: "I — Temel"
kisim: "28 — Zaman Kütüphanesi"
baslik: "28.2 Süreler: `std::chrono::duration`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 28.2 Süreler: `std::chrono::duration`

**`std::chrono::duration<Rep, Period>` bir süreyi, tik *(tick)* sayısı ve bir tikin
uzunluğuyla temsil eder.** **Tik**, sürenin sayıldığı birimdir. Bu sınıf şablonu
`<chrono>` başlık dosyasındadır ve C++11'de eklenmiştir; zaman kütüphanesinin türleri ve
fonksiyonları `std::chrono` isim alanındadır; süre son ekleri ise ayrı bir isim
alanındadır (aşağıda). `Rep` tik sayısının türüdür; genellikle bir aritmetik türdür,
aritmetik tür gibi davranan bir sınıf da olabilir. Bu bölümdeki kurallar aritmetik tik
türleri için anlatılıyor. `Period` bir tikin kaç saniye olduğunu gösteren pozitif bir
`std::ratio` türüdür (Kısım 28.1); varsayılan şablon argümanı `std::ratio<1>`, yani bir
saniyedir. Tik sayısını `count` üye fonksiyonu verir; sürenin kendisi tik sayısı ile bir
tikin uzunluğunun çarpımıdır.

**Sık kullanılan birimler için tür eş isimleri vardır.** Tik türleri işaretli tamsayı
türleridir; standart hangi tür olduğunu belirtmez, yalnızca aşağıdaki en az genişlikleri
belirler:

| Eş isim | Bir tik | Tik türü en az |
|---|---|---|
| `std::chrono::nanoseconds` | `std::nano` | 64 bit |
| `std::chrono::microseconds` | `std::micro` | 55 bit |
| `std::chrono::milliseconds` | `std::milli` | 45 bit |
| `std::chrono::seconds` | `std::ratio<1>` | 35 bit |
| `std::chrono::minutes` | `std::ratio<60>` | 29 bit |
| `std::chrono::hours` | `std::ratio<3600>` | 23 bit |

**Süreler son ekli sayılarla da yazılabilir (C++14'ten itibaren).** `h`, `min`, `s`, `ms`,
`us` ve `ns` son ekleri bir tamsayı sabitine eklendiğinde yukarıdaki türlerden birinin
değerini verir: `76324721ns` bir `std::chrono::nanoseconds`, `45min` bir
`std::chrono::minutes` değeridir. Son ek bir gerçek sayı sabitine eklenirse (`2.5s`) tik
türü, belirtilmemiş bir gerçek sayı türü olur (standart hangisi olduğunu söylemez). Bu son
ekler `std::chrono_literals` isim alanındadır ve `using namespace std::chrono_literals;`
ya da `using namespace std::chrono;` direktifiyle (Kısım 16.3) kullanılabilir. Son ekin
nasıl tanımlandığı Cilt II Kısım 16.5'te.

**İstenen birimde bir süre türü tanımlanabilir.** Tik türü ve tikin uzunluğu şablon
argümanı olarak verilir:

```cpp
using YarimSaniye = std::chrono::duration<long long, std::ratio<1, 2>>;
using Kare        = std::chrono::duration<double, std::ratio<1, 10>>;
using Gun         = std::chrono::duration<int, std::ratio<86400>>;

YarimSaniye x{128};                              // 64 saniye
++x;                                             // 129 yarım saniye
long long t = x.count();                         // 129
auto kare = Kare{x};                             // 645 kare (64.5 saniye)
auto gun  = std::chrono::duration_cast<Gun>(x);  // 0 gün
```

Süre türleri arasındaki dönüşüm, `std::chrono::duration_cast` ve `++` aşağıda anlatılıyor.

**Kesir atılamayacak dönüşüm örtülü yapılır.** Hedefin tik türü bir gerçek sayı türüyse ya
da kaynağın tik türü tamsayı ve kaynağın bir tiki hedefin tam sayıda tikine karşılık
geliyorsa bir süre başka bir süre türüne örtülü olarak dönüşür. `std::chrono::seconds`
türünden `std::chrono::milliseconds` türüne dönüşüm böyledir; tersi ise kesir
atılabileceği için örtülü yapılmaz. Karar değere değil, iki sürenin türlerine göre
verilir:

```cpp
using namespace std::chrono;

milliseconds m = 3s;                   // 3000 ms
seconds s = 3000ms;                    // sentaks hatası
milliseconds n = 1.5s;                 // sentaks hatası
duration<double> k = 3500ms;           // 3.5 s
milliseconds y = YarimSaniye{131};     // 65500 ms
```

**Kesir atılabilecek dönüşüm fonksiyonlarla yapılır.** Koşul sağlanmıyorsa ilk bloktaki
`Kare{x}` gibi bir yazım da sentaks hatasıdır: `std::chrono::seconds{3500ms}` ya da
`static_cast<std::chrono::seconds>(3500ms)` derlenmez; dönüşüm aşağıdaki fonksiyonlarla
yapılır. `std::chrono::duration_cast<Hedef>`, hedefin tik türü tamsayıysa kesri sıfıra
doğru atar. Aynı durumda `std::chrono::floor` aşağıya, `std::chrono::ceil` yukarıya
yuvarlar; `std::chrono::round` en yakın değere yuvarlar, iki değer eşit uzaklıktaysa tik
sayısı çift olanı seçer (`std::chrono::floor`, `std::chrono::ceil` ve `std::chrono::round`
C++17'den itibaren vardır; `std::chrono::round` yalnızca hedefin tik türü tamsayıysa
kullanılabilir):

```cpp
microseconds us{7654777};

auto a = duration_cast<milliseconds>(us);   // 7654 ms
auto b = floor<milliseconds>(us);           // 7654 ms
auto c = ceil<milliseconds>(us);            // 7655 ms
auto d = round<milliseconds>(us);           // 7655 ms
auto e = round<seconds>(2500ms);            // 2 s
auto h = round<seconds>(3500ms);            // 4 s
auto f = duration_cast<seconds>(-1500ms);   // -1 s
auto g = floor<seconds>(-1500ms);           // -2 s
```

**Sürelerle aritmetik yapılır ve farklı birimdeki süreler karşılaştırılabilir.** İki
sürenin toplamı ve farkı, tiki iki tik uzunluğunu da tam bölen en uzun süre olan bir
türdedir: `1s + 500ms` 1500 milisaniyedir. Süre bir sayıyla çarpılıp bölünebilir; iki
sürenin bölümü bir sayıdır (iki tik türü de tamsayıysa kesir atılır: `10s / 4s` 2'dir);
`%` kalanı yine bir süre olarak verir (iki tarafın da türü tamsayıysa: iki sürenin tik
türleri ya da sürenin tik türü ile sayının türü). `++` ve `--` tik sayısını bir artırır ya
da azaltır. Karşılaştırma operatörleri iki süreyi ortak birime çevirip tik sayılarını
karşılaştırır: `1s == 1000ms` doğrudur. `std::chrono::duration_cast` ve `%` ile bir süre
büyük birimden küçüğe doğru parçalarına ayrılabilir:

```cpp
milliseconds sure{123'456'789};

auto sa  = duration_cast<hours>(sure);           // 34 h
auto dk  = duration_cast<minutes>(sure % 1h);    // 17 min
auto sn  = duration_cast<seconds>(sure % 1min);  // 36 s
auto kal = sure % 1s;                            // 789 ms
```

**C++20'den itibaren süreler akıma doğrudan yazdırılabilir.** Önce tik sayısı, ardından
birimin kısaltması yazılır (mikrosaniyenin kısaltması gerçeklemeye bağlı olarak `µs` ya da
`us` olur): `std::cout << 11ms` `11ms`, `std::cout << 2min` `2min` yazar. `std::atto`'dan
`std::exa`'ya kadar SI ön eklerinin (Kısım 28.1) ve günün de kısaltması vardır
(`std::cout << Gun{2}` `2d` yazar). Hazır bir kısaltması olmayan birimde tikin uzunluğu
köşeli parantez içinde yazılır ve ardından `s` gelir; payda 1 ise yalnızca pay yazılır:
`std::cout << YarimSaniye{3}` `3[1/2]s`, tiki 300 saniye olan iki tiklik bir süre
`2[300]s` yazar.
