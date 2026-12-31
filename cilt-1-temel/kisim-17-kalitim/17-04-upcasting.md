---
cilt: "I — Temel"
kisim: "17 — Kalıtım"
baslik: "17.4 Upcasting"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 17.4 Upcasting

Türemiş sınıf göstericisi taban sınıf göstericisine, türemiş sınıf nesnesi de taban sınıf
referansına örtülü olarak dönüşür (değerle kopyalama için bkz. Kısım 17.9). Buna
**upcasting** denir. `public` kalıtımda her türemiş nesne zaten bir taban sınıf nesnesi
olduğu için dönüşüm her yerde yapılabilir (istisnası, aynı taban sınıfın nesnede birden
çok kez bulunabildiği çoklu kalıtımdır; Cilt II, Kısım 6.11). `private` ya da `protected`
kalıtımda taban sınıfa her yerden erişilemez; erişilemeyen yerde (ör. sınıfı yalnızca
kullanan kodda) bu örtülü dönüşüm sentaks hatasıdır. Nerelerde geçerli olduğu Cilt II,
Kısım 6.7'dedir.

<!-- kod-baglam
class Base {
public:
    Base(int x);
};
class Der : public Base {
public:
    Der(int x) : Base(x) { }
};
-->
```cpp
Der d{5};

Base* bp = &d;    // geçerli
Base& br = d;     // geçerli
Base  b  = d;     // geçerli, ama dikkat — bkz. 17.9
```

Çok biçimliliğin (Kısım 17.6) tamamı bu dönüşümün üzerine kuruludur: taban sınıf
göstericisi veya referansı tutarsınız, ardındaki gerçek nesnenin ne olduğunu bilmeden
çalışırsınız.
