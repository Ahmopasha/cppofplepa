---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.13 Çalışma zamanı çok biçimliliğine alternatifler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.13 Çalışma zamanı çok biçimliliğine alternatifler

Üç alternatif vardır. İlk ikisi, türler derleme zamanında biliniyorsa kullanılabilir ve
çoğunlukla Kısım 6.1'deki maliyet önem kazandığında düşünülür; üçüncüsünün amacı maliyeti
azaltmak değil, ortak taban sınıf zorunluluğunu kaldırmaktır.

**CRTP** *(Curiously Recurring Template Pattern)*. Türemiş sınıf, taban sınıf şablonuna
kendisini şablon argümanı olarak geçirir. Çok biçimlilik derleme zamanında çözülür: sanal
fonksiyon yoktur, çağrılan fonksiyon statik türe göre belirlenir ve satır içi
yerleştirilebilir.

```cpp
template<typename Der>
class Taban {
public:
    void arayuz() { static_cast<Der*>(this)->impl(); }
};

class Somut : public Taban<Somut> {
public:
    void impl();
};
```

Bedeli, ortak bir taban tür kalmamasıdır; `Taban<A>` ile `Taban<B>` ilgisiz türlerdir,
dolayısıyla hepsini tek bir kapta tutamazsınız.

**`std::variant`.** Tür kümesi kapalı ve önceden biliniyorsa, kalıtım yerine
`std::variant` ile modelleyip `std::visit` ile dağıtım yapabilirsiniz. Dinamik bellek
kullanılmaz.

**Type erasure.** Ortak bir taban sınıf gerektirmeden çok biçimli davranış elde etmenin
yoludur; `std::function` bunun standart kütüphanedeki örneğidir.

`std::variant` Kısım 11.5'te, *type erasure* Kısım 14.3'te ayrıntılı olarak ele alınıyor.
CRTP'nin *mixin* sınıflarla karşılaştırması Kısım 14.8'de, yanlış türden türetmeye karşı
`friend` ile alınan önlem Kısım 4.16'dadır.
