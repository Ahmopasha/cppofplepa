---
cilt: "I — Temel"
kisim: "24 — Lambda İfadeleri"
baslik: "24.3 Yakalama"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
kutular: ["Standart Notu — C++20"]
---

## 24.3 Yakalama

Köşeli parantez, lambdanın çevresindeki yerel değişkenlerden hangilerinin gövdede nasıl
kullanılacağını belirler. Buna **yakalama** *(capture)* denir. Global ve `static`
değişkenler yakalanmaz: gövdede doğrudan kullanılırlar; böyle bir `s` değişkenini `[s]` ya
da `[&s]` biçiminde yakalamak sentaks hatasıdır.

<!-- kod: satir-satir -->
<!-- kod-baglam
void ornek()
{
    int a = 10, b = 20;
    auto l =
@kod@
    ;
}
-->
```cpp
int a = 10, b = 20;

[]        { }              // hiçbir şey yakalanmaz
[a]       { }              // a kopyalanarak yakalanır
[&a]      { }              // a referansla yakalanır
[a, &b]   { }              // a kopya, b referans
[=]       { }              // kullanılan yerel değişkenler kopyalanarak
[&]       { }              // kullanılan yerel değişkenler referansla
[=, &b]   { }              // b referansla, kullanılan ötekiler kopyalanarak
[&, a]    { }              // a kopyalanarak, kullanılan ötekiler referansla
```

Yakalama listesinin başında tek başına duran `=` ya da `&` simgesine (`[=]`, `[&]`,
`[&, x]` gibi) **varsayılan yakalama** *(capture default)* denir. Varsayılan yakalamada
yerel değişkenlerden yalnızca gövdede gerçekten kullanılanlar örtülü olarak yakalanır.
`[=]` da `static` bir değişkeni kopyalamaz; lambda çağrıldığında değişkenin o andaki
değerini görür.

Seçim kuralı şudur:

> **Lambda, referansla yakaladığı nesneden daha uzun yaşayacaksa referansla yakalamayın.**
> Referansla yakalanan yerel bir değişken, lambda çalıştığında çoktan yok olmuş olabilir;
> sonuç bir *dangling reference*'tır.

```cpp
auto olustur()
{
    int x = 10;
    return [&x] { return x; };    // geçerli; dönen lambdayı çağırmak tanımsız davranış
}
```

Lambda, tanımlandığı ifadenin içinde hemen kullanılıyorsa referansla yakalamak güvenlidir
ve büyük nesnelerin kopyalanmasını önler. Saklanacak, döndürülecek veya başka bir iş
parçacığına geçirilecekse kopyalayarak yakalayın.

Sınıf üye fonksiyonunun içinde `[=]` yazmak, veri elemanlarını **kopyalamaz**: gövdede
`static` olmayan bir üye (veri elemanı ya da üye fonksiyon) kullanılınca nesnenin kendisi
(`*this`) referansla yakalanır ve bu üyeye o nesne üzerinden erişilir. Veri elemanı
lambdanın kopyası değil asıl nesnenin elemanı olduğu için Kısım 24.4'teki kopya kısıtı ona
uygulanmaz. Nesne yok olduktan sonra lambda çağrılırsa tanımsız davranıştır
(*dangling reference*). `[*this]` ise C++17'den itibaren nesneyi kopyalar.

> **Standart Notu — C++20**
> **C++20 öncesi:** `[=]`, gövdede `static` olmayan bir üye (veri elemanı ya da üye
> fonksiyon) kullanılınca `*this`'i örtülü olarak referansla yakalardı; `[=, this]` yazımı
> sentaks hatasıydı.
> **C++20 ile:** `*this`'in `[=]` ile örtülü olarak yakalanması hâlâ geçerlidir ama
> artık önerilmiyor (Kısım 5.2); aynı anlam için C++20'den itibaren `[=, this]` yazılır.
