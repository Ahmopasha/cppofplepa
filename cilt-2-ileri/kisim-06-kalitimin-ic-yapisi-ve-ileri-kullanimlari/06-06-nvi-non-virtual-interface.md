---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.6 NVI — Non-Virtual Interface"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.6 NVI — Non-Virtual Interface

Taban sınıfın arayüzü ile özelleştirme noktalarını ayırmaya yarar. Arayüz fonksiyonları
`public` ve sanal **değildir**; özelleştirme noktaları `private` ve sanaldır. Sonlandırıcı
işlev bu ayrımın dışındadır: nesneler taban sınıf göstericisiyle silinecekse `public` ve
sanal olmalıdır (Cilt I, Kısım 17.7).

```cpp
class Rapor {
public:
    virtual ~Rapor() = default;
    void yazdir() const          // arayüz: sanal değil
    {
        baslik();
        govde();                 // özelleştirme noktası
        altbilgi();
    }
private:
    virtual void govde() const = 0;
    void baslik() const;
    void altbilgi() const;
};
```

Türemiş sınıf `govde`'yi geçersiz kılar ama `yazdir`'ın akışını değiştiremez. Taban
sınıf, özelleştirmeden önce ve sonra kod çalıştırma hakkını elinde tutar; ön koşul ve
son koşul denetimi, kilitleme, günlükleme buraya konur.

`private` bir sanal fonksiyonun türemiş sınıfta geçersiz kılınabilmesi, geçersiz kılmanın
erişimden bağımsız olmasındandır: geçersiz kılma yalnızca ad, parametre listesi,
`const`/`volatile` ve referans niteleyicisine bakar; erişime bakmaz. `yazdir`'ın içindeki
`govde()` çağrısının çalışması ise Kısım 6.3'teki kuralın sonucudur: erişim kuralları
fonksiyonun bildirimine göre belirlenir, onu geçersiz kılan fonksiyondan etkilenmez;
erişim, geçersiz kılan fonksiyona göre değil, çağrının yapıldığı yerdeki statik türün
(`Rapor`) bildirimine göre denetlenir.
