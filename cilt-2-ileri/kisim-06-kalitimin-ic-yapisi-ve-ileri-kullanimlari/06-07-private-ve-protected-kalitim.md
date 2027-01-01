---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.7 `private` ve `protected` kalıtım"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.7 `private` ve `protected` kalıtım

`public` kalıtım is-a ilişkisi kurar. `private` kalıtım kurmaz; taban sınıfın
**gerçeklemesini** devralır, arayüzünü değil.

`private` kalıtımda:

- Taban sınıfın `public` ve `protected` öğeleri türemiş sınıfta `private` olur.
- Türemiş sınıf, taban sınıfın bir öğesini `public` bir `using` bildirimiyle açmadıkça
  dışarıdaki kod ona türemiş sınıf üzerinden erişemez.
- Türemiş sınıf göstericisi ya da referansı, taban sınıf göstericisine ya da referansına
  yalnızca tabanın erişilebilir olduğu yerde, yani türemiş sınıfın üyelerinde ve
  `friend`lerinde örtülü olarak dönüşür; dışarıda dönüşmez.

Bu, *composition*'ın yaptığı işin aynısıdır. Dolayısıyla varsayılan tercih *composition*
olmalıdır. `private` kalıtımın *composition*'a üstün geldiği iki durum vardır: taban
sınıfın `protected` öğelerine erişmeniz gerekiyorsa, ya da taban sınıfın bir sanal
fonksiyonunu geçersiz kılmanız gerekiyorsa.

Bir üçüncü durum daha vardır ve o Kısım 6.8'in konusudur.

`protected` kalıtım, `private` kalıtımla neredeyse aynıdır. Tek farkı, taban sınıfın
ilgili öğelerinin türemiş sınıfta `protected` kalması, dolayısıyla bir alt kuşağa da
görünür olmasıdır.
