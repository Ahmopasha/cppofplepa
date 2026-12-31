---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.23 Sayısal algoritmalar"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2026-12 (C++20)"
---

## 23.23 Sayısal algoritmalar

**`std::accumulate` ve `std::iota`, Kısım 23.18–23.22'deki algoritmaların aksine
`<algorithm>` değil, `<numeric>` başlık dosyasındadır.** Bu alt bölüm `<numeric>`'teki
algoritmalardan bu ikisini anlatır: bir aralığın elemanlarını tek bir değerde toplayan
`std::accumulate` ve bir aralığa ardışık değerler yazan `std::iota`.

**`std::accumulate` aralığın elemanlarını, verilen ilk değerden başlayarak sırayla toplar
ve sonucu döndürür.** Algoritma, ilk değerle başlayan bir toplayıcı tutar ve aralığın her
elemanı için baştan sona sırayla toplayıcıya `std::move(toplayıcı) + eleman` sonucunu atar
(taşıma: Kısım 13.7). İlk değer her zaman verilir; aralık boşsa sonuç ilk değerin
kendisidir. Girdi iteratörü yeterlidir (Kısım 23.2):

```cpp
std::vector<int> v{1, 3, 5, 7, 9};
int toplam = std::accumulate(v.begin(), v.end(), 0);     // 25
int bos = std::accumulate(v.begin(), v.begin(), 100);    // 100, aralık boş
```

**Toplayıcının ve sonucun türü, ilk değerin türüdür.** Her adımın sonucu toplayıcıya
atanır; toplayıcının türü değişmez. Bu yüzden `double` elemanları `0` ilk değeriyle
toplamak her adımda kesirli kısmı keser; ilk değer `0.0` verilmelidir. Aynı nedenle
`std::string` elemanları birleştirirken ilk değer bir `std::string` olmalıdır: `"ad: "`
gibi bir yazı sabiti verilirse toplayıcının türü `const char*` olur ve `const char*` ile
`std::string`'in toplamı olan `std::string` bu toplayıcıya atanamaz:

```cpp
std::vector<double> d{0.5, 0.5, 0.5};
auto a = std::accumulate(d.begin(), d.end(), 0);      // a int türünden, değeri 0
auto b = std::accumulate(d.begin(), d.end(), 0.0);    // b double türünden, değeri 1.5

std::vector<std::string> s{"ali", "veli", "ayse"};
auto c = std::accumulate(s.begin(), s.end(), std::string{"ad: "});  // "ad: aliveliayse"
```

**`std::accumulate` dördüncü argüman olarak, toplama yerine kullanılacak iki parametreli
bir çağrılabilir alabilir.** Çağrılabilirin birinci parametresi toplayıcı, ikincisi
sıradaki elemandır; toplayıcı çağrılabilire taşınarak (`std::move(toplayıcı)`) verildiği
için birinci parametre `const` olmayan bir L-Value referansı olamaz. Çağrılabilirin
döndürdüğü değer toplayıcıya atanır. Çağrılabilir aralığın elemanlarını değiştirmemeli ve
aralığın iteratörlerini geçersiz kılmamalıdır; aksi hâlde davranış tanımsızdır. Elemanları
çarpmak için ilk değer elemanların türünden `1` verilir (ör. `double` için `1.0`);
elemanların bir özelliğini toplamak için ilk değer o özelliğin türünden seçilir:

```cpp
int carpim = std::accumulate(v.begin(), v.end(), 1,
                             [](int x, int y) { return x * y; });          // 945
auto harf = std::accumulate(s.begin(), s.end(), std::size_t{0},
                            [](std::size_t n, const std::string& isim) {
                                return n + isim.size();
                            });                                            // 11
```

> **Standart Notu — C++20**
> **C++20 öncesi:** Toplayıcı `std::move` uygulanmadan, L-Value olarak verilirdi:
> `toplayıcı + eleman`, `çağrılabilir(toplayıcı, eleman)`. Bu yüzden `std::string` gibi
> türlerde `+` her adımda toplayıcının bir kopyasını üretirdi; çağrılabilirin birinci
> parametresi `const` olmayan bir L-Value referansı da olabilirdi.
> **C++20 ile:** İki biçimde de toplayıcı taşınarak verilir: `std::move(toplayıcı)`;
> birinci parametre artık `const` olmayan bir L-Value referansı olamaz.
> **Neden değişti:** `std::string` gibi türlerde her adımda bütün toplayıcının
> kopyalanmasını önlemek için (P0616R0).

**`std::iota` aralığın elemanlarına, verilen değerden başlayarak ardışık değerler atar.**
Aralığın her elemanına sırayla değerin o anki hâli atanır ve değere ön ek `++` operatörü
uygulanır (`int`, `double` gibi sayısal türlerde bu, 1 eklemektir); aralık kaç elemanlıysa
o kadar atama ve artırma yapılır. İleri iteratör ister. Değerin türü için ön ek `++`
geçerli olmalı ve bu tür elemanın türüne dönüşebilmelidir; değilse çağrı sentaks
hatasıdır. Ön ek `++` operatörünü *overload* eden bir sınıf türü de kullanılabilir
(Kısım 14.6). `int` ve `double` ile:

```cpp
std::vector<int> n(5);
std::iota(n.begin(), n.end(), 10);      // n: 10 11 12 13 14

std::vector<double> x(3);
std::iota(x.begin(), x.end(), 0.5);     // x: 0.5 1.5 2.5
```
