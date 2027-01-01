---
cilt: "II — İleri"
kisim: "18 — Derleme Zamanı Hesaplamanın Evrimi"
baslik: "18.3 `consteval`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 18.3 `consteval`

Fonksiyonda `constexpr` bir imkân, `consteval` ise bir **zorunluluk** bildirir.
`consteval` bir fonksiyon yalnızca derleme zamanında çağrılabilir.

```cpp
consteval int kare(int x) { return x * x; }

constexpr int a = kare(5);     // geçerli

int oku();
int b = kare(oku());           // sentaks hatası — argüman sabit ifade değil
```

Bu tür fonksiyonlara **ivedi fonksiyon** *(immediate function)* denir. Değerlendirilmeyen
bağlamlar (ör. `sizeof` ve `decltype` operandları) dışında, böyle bir fonksiyonun **ivedi
fonksiyon bağlamı** *(immediate function context)* dışındaki çağrısı derleme zamanında bir
sabite dönüşmek zorundadır; aksi hâlde sentaks hatası olur. Örneğin bir ivedi fonksiyonun
gövdesi bu bağlamdadır; oradaki çağrı sabit ifade olmak zorunda değildir: parametresi `x`
olan `consteval` bir fonksiyonun gövdesinde `kare(x)` geçerlidir. `constexpr` bir
fonksiyonda böyle bir bağlam açmanın yolu Kısım 18.6'dadır. Ayrıca örneğin `constexpr` bir
şablondan örneklenen fonksiyonda ya da bir lambdanın çağrı operatöründe, sabit ifade
olmayan böyle bir çağrı sentaks hatası değildir; çağrıyı içeren fonksiyon ivedi fonksiyona
dönüşür (C++20'ye de uygulanan bir kusur raporu).

Kullanım alanı, çalışma zamanında çalışmasını **istemediğiniz** hesaplamalardır.
Örneğin bir yapılandırma değerinin derleme zamanında doğrulanması: `constexpr`
yazsaydınız, birileri onu çalışma zamanında çağırabilir ve maliyeti fark etmezdiniz.
