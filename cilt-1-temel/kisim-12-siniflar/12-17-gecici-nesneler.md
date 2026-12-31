---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.17 Geçici nesneler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.17 Geçici nesneler

**İsimlendirilmiş bir nesne asla geçici nesne değildir.** Geçici nesneler iki şekilde
oluşur: dilin kurallarıyla örtülü olarak (örneğin `const` bir referans farklı türden bir
değere bağlanırken, Kısım 2.4.5) ya da programcının açıkça yazdığı bir ifadeyle.

<!-- kod-baglam
struct Myclass { Myclass(int); void func(); };
-->
```cpp
Myclass{12}.func();   // programcının oluşturduğu geçici nesne
```

Geçici nesnelerin ömrü, **içinde bulundukları tam ifadenin sonunda** biter. Başlıca
istisnası Kısım 8.3'teki ömrün uzatılmasıdır.

`Myclass{12}` ya da referans döndürmeyen bir fonksiyonun çağrısı gibi ifadeler PR-Value
(Kısım 2.4.3) kategorisindedir; PR-Value'lar `const` olmayan L-Value referanslarına
bağlanamaz. C++17'den beri bir PR-Value, ancak gerektiğinde bir geçici nesneye dönüşür
(Cilt II, Kısım 1.1.5).

Bir defaya mahsus kullanılacak bir nesne için isim uydurmak yerine geçici nesne kullanmak
kodu kısaltır; C++17'den itibaren `Myclass m = Myclass{12};` yazımında ne geçici nesne ne
de kopya oluşur, `m` doğrudan `12` ile ilk değer alır. C++17 öncesiyle farkı Cilt II,
Kısım 1.1.5'te; ilk değer veren PR-Value'nun bir fonksiyon çağrısı olduğu durum Kısım
13.12'de.
