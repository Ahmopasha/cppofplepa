---
cilt: "I — Temel"
kisim: "9 — Function Overloading ve Overload Resolution"
baslik: "9.3 Üç aşama"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 9.3 Üç aşama

Bir fonksiyon çağrısı şu sırayla çözülür (Kısım 2.3):

1. **İsim arama** — isim hangi kapsamda bulunursa, o kapsamda çağrı noktasında görünen
   aynı isimli bütün fonksiyonlar listelenir; listedeki her fonksiyona **aday**
   *(candidate)* denir. **Argümana bağlı isim arama**
   *(argument-dependent name lookup, ADL)* listeye ek adaylar getirebilir (Kısım 16.5). Bu
   aşamada parametrelere ve geri dönüş türlerine bakılmaz.
2. ***Overload resolution*** — listeden en iyi eşleşen fonksiyon seçilir (Kısım 9.4–9.7).
3. **Erişim kontrolü** — seçilen fonksiyona erişim hakkı var mı bakılır.

Üçüncü aşamanın en sonda olması şu sonucu doğurur: seçilen *overload*'a çağrının yapıldığı
yerden erişilemiyorsa (ör. sınıf dışından `private` (Kısım 12.3) bir üyeye) başka bir
*overload* denenmez; çağrı sentaks hatasıdır.
