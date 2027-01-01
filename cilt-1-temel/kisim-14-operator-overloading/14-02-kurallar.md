---
cilt: "I — Temel"
kisim: "14 — Operator Overloading"
baslik: "14.2 Kurallar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 14.2 Kurallar

***Overload* edilemeyen operatörler** vardır: `.`, `.*`, `::`, `?:`, `sizeof`, `typeid`,
`alignof`, `noexcept` ve Kısım 10'daki dört tür dönüştürme operatörü (`static_cast`,
`const_cast`, `reinterpret_cast`, `dynamic_cast`).

**Yeni operatör uyduramazsınız.** `**` diye bir operatör tanımlayamazsınız.

**Önceliği, birleşme yönünü ve operand sayısını değiştiremezsiniz.** İki operandlı `+`'nın
önceliği `*`'ınkinden düşüktür, yani `a + b * c` ifadesi `a + (b * c)` demektir;
*overload* etmek bunu değiştirmez. `operator()` (Kısım 14.5) ve C++23'ten itibaren
`operator[]` (Cilt II, Kısım 16.8) ise istediğiniz sayıda parametreyle tanımlanabilir.

**En az bir operand kullanıcı tanımlı tür, yani bir sınıf ya da `enum` türü olmalıdır.**
Yerleşik türler için operatör *overload* edemezsiniz.

**Operatör fonksiyonları ya isim alanı kapsamında (Kısım 16) bir fonksiyon, ya da `static`
olmayan bir üye fonksiyon olmalıdır.** C++20'de tek istisnası, üye olarak yazıldıklarında
örtülü olarak `static` olan `operator new`, `operator delete` ve dizi biçimleri
`operator new[]`, `operator delete[]`'tir (Cilt II, Kısım 17.2); C++23'ten itibaren
`operator()` ve `operator[]` de `static` olabilir.

Dördü üye fonksiyon olmak **zorundadır**: `=`, `[]`, `()`, `->`.
