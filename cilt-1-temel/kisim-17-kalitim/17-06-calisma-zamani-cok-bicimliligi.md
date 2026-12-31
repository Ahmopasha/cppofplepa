---
cilt: "I — Temel"
kisim: "17 — Kalıtım"
baslik: "17.6 Çalışma zamanı çok biçimliliği"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 17.6 Çalışma zamanı çok biçimliliği

Şimdiye kadar hangi fonksiyonun çağrılacağına derleyici derleme zamanında karar veriyordu;
buna **static binding** denir. Kalıtım, kararın çalışma zamanına bırakılmasına imkân
verir; buna **dynamic binding** veya **late binding** denir. Aynı çağrının, nesnenin
gerçek türüne göre farklı fonksiyonları çalıştırmasına **çok biçimlilik** *(polymorphism)*
denir.

Bunun için taban sınıftaki fonksiyonu `virtual` olarak bildirirsiniz; böyle bir fonksiyona
**sanal fonksiyon** *(virtual function)*, türemiş sınıfta aynı isim, parametre listesi ve
niteleyicilerle (ör. `const`) yeniden bildirilmesine **geçersiz kılma** *(overriding)*
denir. En az bir sanal fonksiyon bildiren ya da devralan sınıfa **çok biçimli sınıf**
*(polymorphic class)* denir. Karar çalışma zamanına ancak çağrı gösterici ya da referans
üzerinden yapılırsa bırakılır; üye fonksiyonun içinden yapılan nitelenmemiş çağrı da
`this` göstericisi (Kısım 12.6) üzerinden yapılmış sayılır (bkz. Kısım 17.9; istisnalar
Cilt II, Kısım 6.2):

```cpp
class Sekil {
public:
    virtual void ciz() const;
    virtual ~Sekil();
};

class Daire : public Sekil {
public:
    void ciz() const override;
};

void goster(const Sekil& s)
{
    s.ciz();     // hangi ciz()? Çalışma zamanında belli olur.
}
```

`goster` fonksiyonu `Daire` sınıfını tanımaz, tanımak zorunda da değildir. Yarın
yazacağınız yeni bir `Sekil` türü için de aynı fonksiyon çalışır. Kazanç budur.

**`override` yazın.** Yazmasanız da olur, ama yazarsanız derleyici gerçekten bir taban
sınıf fonksiyonunu geçersiz kıldığınızı doğrular. İmzada ufak bir hata yaptığınızda
sessizce yeni bir fonksiyon tanımlamış olmazsınız, hata alırsınız.

Türemiş sınıfta `virtual` anahtar sözcüğünü tekrar yazmak gerekmez; sanal bir fonksiyonu
geçersiz kılan fonksiyon da sanaldır ve hiyerarşinin geri kalanında öyle kalır. Aynı
isimli ama parametre listesi ya da `const` niteleyicisi farklı bir fonksiyon ise geçersiz
kılmaz, Kısım 17.5'teki gibi tabandaki ismi gölgeler.

**`final` ile geçersiz kılmayı ya da türetmeyi kapatabilirsiniz.** Sanal bir fonksiyonun
bildiriminde `final` yazılırsa, o fonksiyonu bu sınıftan türemiş sınıflarda geçersiz
kılmak sentaks hatasıdır. Sınıf tanımında sınıf adından sonra `final` yazılırsa o sınıf
taban sınıf olarak kullanılamaz; ondan sınıf türetmek sentaks hatasıdır. Böylece bir sanal
fonksiyonun artık geçersiz kılınmayacağını ya da bir sınıfın türetilmek için
tasarlanmadığını derleyiciye denetletirsiniz:

<!-- kod-baglam
class Sekil {
public:
    virtual void ciz() const;
    virtual ~Sekil();
};
-->
```cpp
class Kare : public Sekil {
public:
    void ciz() const override final;     // Kare'den türeyenler ciz'i geçersiz kılamaz
};

class KoseliKare : public Kare {
public:
    void ciz() const override;           // sentaks hatası: ciz Kare'de final
};

class Ucgen final : public Sekil {       // Ucgen'den sınıf türetilemez
public:
    void ciz() const override;
};

class DikUcgen : public Ucgen {};        // sentaks hatası: Ucgen final

class Ayar final {};                     // taban sınıfı olmayan sınıf da final olabilir
```

`override` ile `final` birlikte yazılabilir; sıraları önemli değildir. Üye fonksiyonlarda
ikisi de yalnızca sanal bir fonksiyonun sınıf içindeki bildiriminde yazılır: sanal olmayan
bir fonksiyona yazmak da, sınıf dışındaki tanımda (Kısım 12.5) yazmak da sentaks
hatasıdır. `override` ve `final` aslında anahtar sözcük değil, birer **özel anlamlı isim**
*(identifier with special meaning)* sayılır: yalnızca üye fonksiyon bildiriminde parametre
listesi ve niteleyicilerden sonra (`final` ayrıca sınıf tanımında sınıf adından hemen
sonra) özel anlam taşırlar, başka yerde sıradan isimdir; örneğin `int final = 0;`
geçerlidir.
