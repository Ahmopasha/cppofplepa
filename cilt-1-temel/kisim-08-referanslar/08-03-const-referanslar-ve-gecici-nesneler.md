---
cilt: "I — Temel"
kisim: "8 — Referanslar"
baslik: "8.3 `const` referanslar ve geçici nesneler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
kutular: ["Standart Notu — C++23"]
---

## 8.3 `const` referanslar ve geçici nesneler

Kısım 2.4.5'te `const T&`'nin R-Value bağlayabildiğini görmüştük. R-Value, `100` gibi
geçici bir değerse bunun mekanizması şudur: derleyici geçici bir nesne oluşturur ve
referansı ona bağlar. (Var olan bir nesneyi belirten bir X-Value'ya bağlanırken türler
uyumluysa, bit alanları (Kısım 8.4) dışında, geçici nesne oluşmaz.)

```cpp
const int& r = 100;      // arka planda geçici bir nesne var
```

Normalde geçici nesnenin hayatı, onu içeren **tam ifadenin** *(full-expression)* sonunda
biter. Tam ifade, başka bir ifadenin parçası olmayan ifadedir; çoğu zaman `;` ile biten
bir deyimin ifadesidir. Bir bildirimde değişkenin ilk değer alması da ilk değer
ifadeleriyle birlikte tek bir tam ifadedir. Referansa ilk değer verilirken oluşan geçici
nesne o referansa bağlandığında ise ömrü **referansın ömrü kadar uzatılır**; başka bir
referans ya da referans döndüren bir çağrı aracılığıyla yapılan bağlanma ömrü uzatmaz. Bu,
`const T&` için de `T&&` için de geçerlidir. Buna **ömrün uzatılması**
*(lifetime extension)* denir.

```cpp
const std::string& r = std::string{"merhaba"};
std::cout << r;      // geçerli — geçici nesne hâlâ hayatta
```

Bu uzatmanın en sık karşılaşılan iki istisnası vardır ve ikisi de hata kaynağıdır.
**Fonksiyondan döndürülen referans için geçerli değildir**:
`const std::string& f() { return "abc"; }` fonksiyonunda `return` deyiminin oluşturduğu
geçici nesne o deyimin sonunda yok olur, çağırana bir *dangling reference* (Kısım 8.2)
döner. Ve **referans veri elemanı, kurucu işlevin (bkz. Kısım 12) referans parametresinden
ilk değer alıyorsa geçerli değildir**. Kurucu işleve argüman olarak verilen geçici nesne,
kurucu işlev çağrısını içeren tam ifade bitince yok olur ve veri elemanı bir *dangling
reference* olarak kalır.

İki istisnanın gerekçesi: **Cilt II, Kısım 17.6.**

> **Standart Notu — C++23**
> **C++23 öncesi:** Aralık tabanlı `for` döngüsü (Kısım 23.3), `:`'dan sonra yazılan
> ifadeyi arka planda bir referansa bağlar. Bu ifadede oluşan geçici nesneler için
> döngüye özgü bir kural yoktu, ömrün uzatılmasının genel kuralları geçerliydi: ömrü
> uzatılmayanlar döngü başlamadan yok olurdu.
> **C++23 ile:** Bu ifadede oluşan geçici nesneler, çağrılan fonksiyonların değerle
> alınan parametreleri dışında, döngü bitene kadar yaşar.
> **Neden değişti:** Geçici bir nesnenin elemanına referans döndüren bir çağrının
> sonucunda dolaşmak (`for (char c : kisi_getir().ad())` gibi) beklenmedik biçimde
> tanımsız davranışa yol açıyordu (P2644R1; standart metni P2718R0).
