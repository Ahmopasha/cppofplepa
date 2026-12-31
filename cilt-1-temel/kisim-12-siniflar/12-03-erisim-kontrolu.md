---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.3 Erişim kontrolü"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.3 Erişim kontrolü

Üç **erişim belirleyicisi** *(access specifier)* vardır: `public`, `private`, `protected`.
`private` öğelere sınıf dışından erişilemez; erişmeye çalışmak sentaks hatasıdır.
`protected` öğelere de sınıf dışından erişilemez; farkı kalıtımda (Kısım 17) ortaya çıkar:
türemiş sınıf, kendi nesnelerinin taban sınıftan gelen `protected` öğelerine erişebilir
(kuralın sınırı: Cilt II, Kısım 6.9). İki durumda da istisna, sınıfın `friend` olarak
bildirdiği fonksiyon ve sınıflardır (Kısım 12.16).

Sınıf tasarımının temel kuralı şudur: **veri elemanları `private`, arayüz `public`
olmalıdır.** Veri elemanını `public` yaparsanız, sınıfın iç yapısını değiştirdiğinizde
onu kullanan bütün kodu da değiştirmek zorunda kalırsınız.
