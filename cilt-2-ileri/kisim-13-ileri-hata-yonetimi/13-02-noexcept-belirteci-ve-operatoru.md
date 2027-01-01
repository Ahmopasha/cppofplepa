---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.2 `noexcept` belirteci ve operatörü"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2027-01 (C++23)"
---

## 13.2 `noexcept` belirteci ve operatörü

İkisi ayrı şeylerdir ve aynı anahtar sözcükle yazılırlar.

**Belirteç**, fonksiyonun dışına hata ile çıkılmayacağını bildirir. Fonksiyonun içinde
gönderilip yine içinde yakalanan hata bu taahhüdü bozmaz.

```cpp
void f() noexcept;
```

Koşullu biçimi, `bool` türüne dönüşen bir sabit ifade alır; ifade `true` ise fonksiyon
`noexcept`'tir. Koşul çoğu zaman aşağıdaki operatörle yazılır; operanda gövdedeki ifade
elle konur: bu ifade bir **hata gönderebilen ifade** *(potentially-throwing expression)*
değilse fonksiyon da `noexcept` olur. Koşulun gövdeyle uyumu denetlenmez.

```cpp
template<typename T>
void takas(T& a, T& b) noexcept(noexcept(a.swap(b)))
{
    a.swap(b);
}
```

**Operatör**, bir ifadenin hata gönderebilen bir ifade olup olmadığını derleme zamanında
sorgular: ifade hata gönderebilen bir ifade değilse `true`, öyleyse `false` üretir. Cevap
gövdelere bakılarak değil bildirimlere göre verilir: `noexcept` bildirilmemiş sıradan bir
fonksiyonun çağrısı, fonksiyon gerçekte hiç hata göndermese de `false` verir. Operandın
kendisinin ya da bir alt ifadesinin bir `throw` ifadesi, çalışma zamanında denetlenen ve
referansa dönüştüren bir `dynamic_cast` ya da çok biçimli bir sınıfın göstericisiyle
yazılmış bir `typeid(*p)` olması da sonucu `false` yapar.

<!-- kod-baglam
void f() noexcept;
-->
```cpp
void g();
static_assert(noexcept(f()));
static_assert(!noexcept(g()));     // g, noexcept bildirilmemiş
```

Operatör ifadeyi **çalıştırmaz**; operandı, `sizeof`'unki gibi, değerlendirilmeyen bir
bağlamdır (bkz. Kısım 5.5).

`noexcept` bildirilmiş bir fonksiyondan yine de hata ile çıkılmaya çalışılırsa, yani uygun
`catch` bloğu aranırken fonksiyonun en dış bloğuna ulaşılırsa, `std::terminate` çağrılır;
`std::terminate` çağrılmadan önce yığının tamamen mi, kısmen mi geri sarıldığı, yoksa hiç
mi geri sarılmadığı gerçeklemeye bağlıdır. Belirteç bir dilek değil, bir taahhüttür.

> **Standart Notu — C++17**
> **C++17 öncesi:** Bir fonksiyonun gönderebileceği hataların türleri
> `void f() throw(std::out_of_range, std::runtime_error);` biçiminde yazılabiliyordu; buna
> **dinamik hata belirtimi** *(dynamic exception specification)* denirdi. `throw()` hiçbir
> hatanın gönderilmeyeceğini bildirirdi. Fonksiyondan, listedeki türlerden ya da onlardan
> türetilmiş bir türden olmayan bir hata çıkarsa `std::unexpected` fonksiyonu çağrılırdı;
> o da başka bir fonksiyon belirtilmemişse `std::terminate`'i çağırırdı. Bu yazım
> C++11'den itibaren artık önerilmiyordu.
> **C++17 ile:** Dinamik hata belirtimi ve `std::unexpected` fonksiyonu kaldırıldı.
> Yalnızca `throw()`, `noexcept` ile aynı anlamda kaldı; o da C++20'de kaldırıldı. Eski
> koddaki `throw()` yerine `noexcept` yazılır; tür listesi olan belirtim ise silinir,
> çünkü o fonksiyon hata gönderebilir.
> **Neden değişti:** Karmaşık ve kırılgan bir özellikti; `noexcept`'in fonksiyon türünün
> parçası olduğu C++17'de tür sistemiyle uyumsuzluğu daha da belirginleşmişti (P0003R5).

C++23'te gelen `std::unexpected`'in bu fonksiyonla ilgisi yoktur; o, bir değer ya da
bir hata bilgisi tutan `std::expected` (Kısım 11.9) ile kullanılan bir sınıf şablonudur.
