---
cilt: "II — İleri"
kisim: "1 — Değer Kategorileri ve Referans Semantiği"
baslik: "1.2.4 Neden `const T&` yetmiyor"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

### 1.2.4 Neden `const T&` yetmiyor

`T&&` parametreli bir fonksiyona gönderebildiğiniz ifadeleri, `const T&` parametreli bir
fonksiyona da gönderebilirsiniz (`volatile` nitelikli R-Value'lar dışında). Öyleyse fark
nedir?

Fark, **gövdenin içinde** ortaya çıkar. `const T&` parametreli fonksiyonun gövdesinde
argümanın L-Value mu R-Value mu olduğu ve `const`luğu **kaybolmuştur**; elinizde yalnızca
"bir şeye `const` referans" vardır. `T&&` parametreli fonksiyonun gövdesinde ise bu iki
bilgi `T`'nin içinde korunur.

Bilgiyi korumak tek başına bir amaç değildir. Amaç, o bilgiyi **bir sonraki fonksiyona
aktarabilmektir.**
