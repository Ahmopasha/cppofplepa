---
cilt: "I — Temel"
kisim: "1 — C ve C++ İçindeki C"
baslik: "1.10 C kütüphanesini C++'tan çağırmak"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 1.10 C kütüphanesini C++'tan çağırmak

C ile yazılmış bir kütüphanenin fonksiyonlarını kullanırken bu fonksiyonların C++
tarafında C **dil bağlantısıyla** *(language linkage)* bildirilmesi gerekir.
Gerçeklemeler, bir fonksiyonun adının nesne dosyasında nasıl yer aldığı ve nasıl
çağrıldığı gibi, dilden dile değişebilen özellikleri dil bağlantısına göre belirleyebilir.
Bunun sebebi ve yazımı Kısım 9.9'da (`extern "C"`) anlatılır.

C başlık dosyalarının C++ karşılıkları da vardır: `<stdio.h>` yerine `<cstdio>`,
`<stdlib.h>` yerine `<cstdlib>`. Bu biçimdeki başlıklar makrolar dışındaki isimleri `std`
isim alanına (bkz. Kısım 16.2) yerleştirir; bu isimlerin global isim alanında (Kısım 2.2),
yani `std::` yazılmadan da bulunup bulunmayacağı belirtilmemiştir (bkz. Kısım 2.5).
