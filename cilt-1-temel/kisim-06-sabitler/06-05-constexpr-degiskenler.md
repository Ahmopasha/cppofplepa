---
cilt: "I — Temel"
kisim: "6 — Sabitler"
baslik: "6.5 `constexpr` değişkenler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 6.5 `constexpr` değişkenler

`const`, değerin **değişmeyeceğini** söyler. `constexpr` ise değerin **derleme zamanında
biliniyor olduğunu** söyler. İkisi aynı şey değildir.

```cpp
int oku();

const int a = 10;         // derleme zamanında biliniyor
const int b = oku();      // çalışma zamanında belli oluyor — geçerli
constexpr int c = 10;     // derleme zamanında biliniyor
constexpr int d = oku();  // sentaks hatası
```

Dilin bazı yerleri **sabit ifade** *(constant expression)*, yani standardın koşullarına
uyan ve derleme zamanında değerlendirilebilen bir ifade ister: dizi bildirimlerindeki
boyutlar, `case` etiketleri, tür olmayan şablon parametrelerine (Kısım 22.3) verilen
argümanlar, `static_assert` koşulları. `constexpr` bu yerlerde kullanılabilecek bir değer
tanımladığınızı garantiler.

C dilinde `const int` bir değişken, sabit ifade gerektiren noktalarda kullanılamaz.
C++'ta, sabit ifadeyle ilk değer verilmişse kullanılabilir. `constexpr` bu imkânı
niyetinizi açıkça yazarak sağlar.

İsim alanı kapsamındaki (Kısım 2.2) `const` değişkenler C++'ta örtülü olarak iç
bağlantılıdır (Kısım 1.3): her çeviri biriminin kendi değişkeni olur. Bu sayede başlık
dosyasında tanımlanabilirler. `volatile` ya da `inline` (bkz. Kısım 11.4) olanlar, açıkça
`extern` bildirilenler, daha önce iç bağlantılı olmayan bir bildirimi bulunanlar, değişken
şablonları (bkz. Cilt II, Kısım 4.10) ve modüllerde bildirilen bazı değişkenler örtülü iç
bağlantı kuralının dışındadır.
