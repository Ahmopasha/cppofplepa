---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.1 Sanal gönderim nasıl çalışır"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.1 Sanal gönderim nasıl çalışır

Standart yalnızca sonucu belirler: sanal bir fonksiyon bir gösterici ya da referans
üzerinden çağrıldığında, nesnenin dinamik türündeki **son geçersiz kılan**
*(final overrider)* fonksiyon çalışır. Tekli kalıtımda bu, fonksiyonun dinamik türden
tabana doğru çıkıldığında rastlanan ilk bildirimidir. Çalışacak fonksiyonun böyle, çalışma
zamanında seçilmesine **sanal gönderim** *(virtual dispatch)* denir (Cilt I, Kısım 17.6'da
*dynamic binding* adıyla anlatılan kavram). Bunun nasıl sağlanacağını standart belirtmez.
Yaygın gerçekleme şudur: sanal fonksiyonu olan her sınıf için fonksiyon adreslerinden
oluşan bir tablo, *vtable* üretilir; böyle bir sınıf türünden her nesneye de bu tabloyu
gösteren gizli bir gösterici, *vptr* eklenir.

```cpp
class Base {
public:
    virtual void f();
    virtual void g();
private:
    int x{};
};

class Derived : public Base {
public:
    void f() override;
private:
    int y{};
};

Derived d;
Base* p = &d;
p->f();     // Derived::f çalışır
p->g();     // Base::g çalışır
```

Aşağıdaki şekil bu örneğin yaygın gerçeklemedeki karşılığıdır; nesnenin içinde `vptr`'nin
yerini de taban sınıf alt nesnesinin yerini de standart belirlemez:

![p, d nesnesini gösterir. Nesnede başta vptr, ardından Base'den gelen x ve Derived'ın y üyesi bulunur. Nesnedeki vptr, Derived sınıfının tablosunu gösterir. Tablonun f satırında Derived::f, g satırında Base::g fonksiyonunun adresi vardır.](../../diyagramlar/vptr-yerlesimi.svg)

`p->f()` çağrısında nesnenin `vptr`'sinden tabloya, tablonun `f` satırından da
`Derived::f`'ye ulaşılır. `Derived`, `g`'yi geçersiz kılmadığı için kendi tablosunun `g`
satırında `Base::g`'nin adresi durur.

Bu gerçeklemenin tipik sonuçları (standart bunları istemez):

- Sanal fonksiyonu olan bir sınıfın nesneleri gizli göstericiyi taşıdığı için büyür.
- Sanal çağrı bir dolaylılık katmanı ekler; çağrılacak fonksiyon derleme zamanında
  bilinmediğinde satır içi yerleştirme (Cilt I Kısım 11.2) genellikle yapılamaz.
- Nesnenin dinamik türü, çalışma zamanında `vptr`'nin hangi tabloyu gösterdiğinden okunur.

Bu maliyet çoğu uygulamada önemsizdir. Önem kazandığı yerler için Kısım 6.13'teki
alternatiflere bakın.
