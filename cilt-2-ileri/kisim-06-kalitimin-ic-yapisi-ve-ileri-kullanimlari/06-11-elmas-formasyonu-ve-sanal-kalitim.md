---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.11 Elmas formasyonu ve sanal kalıtım"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.11 Elmas formasyonu ve sanal kalıtım

En tepede bir taban sınıf, ondan ayrı ayrı türetilen iki sınıf ve o ikisinden çoklu
kalıtımla türetilen bir dördüncü sınıf. Bu şekle **elmas formasyonu**
*(diamond formation)* denir.

```
        Device
        /    \
     Fax      Modem
        \    /
      FaxModem
```

`FaxModem` nesnesinin içinde **iki adet** `Device` alt nesnesi bulunur: biri `Fax`
üzerinden, biri `Modem` üzerinden. Bu iki soruna yol açar.

**Birincisi derleme zamanına ilişkindir:** `FaxModem` üzerinden `Device`'ın statik olmayan
bir veri elemanına ya da fonksiyonuna erişmeye çalıştığınızda bunun hangi alt nesneye ait
olduğu belli değildir, çift anlamlılık hatası alırsınız. Niteleyerek çözülebilir ama bu,
semptomu gizlemekten ibarettir.

**İkincisi mantıksaldır:** iki `Device` alt nesnesinden birinde yaptığınız değişiklik
diğerine yansımaz. Problem alanında tek bir cihaz varken bellekte iki tane vardır.

Çözüm **sanal kalıtımdır** *(virtual inheritance)*. Ara sınıflar taban sınıftan `virtual`
olarak türetilirse, en alttaki sınıfta yalnızca bir adet taban sınıf alt nesnesi bulunur.

```cpp
class Device { };
class Fax      : virtual public Device { };
class Modem    : virtual public Device { };
class FaxModem : public Fax, public Modem { };
```

Aşağıdaki şekilde solda `Fax` ve `Modem`'in `Device`'tan `virtual` olmadan, sağda
`virtual` ile türetildiği durumdaki `FaxModem` nesnesi vardır. Sağdaki oklar `Fax` ve
`Modem`'in aynı `Device` alt nesnesini paylaştığını gösterir, nesnede saklanan bir
gösterici anlamına gelmez. Şekil alt nesnelerin sayısını gösterir; bellekte hangi sırayla
durdukları standartta belirtilmemiştir:

![Solda, sanal kalıtım yokken, FaxModem nesnesinin içindeki Fax ve Modem alt nesnelerinin her birinde ayrı bir Device vardır. Sağda, sanal kalıtımla, doğrudan FaxModem'in içinde tek bir Device vardır; Fax ve Modem'den ona birer ok gider, ikisi bu alt nesneyi paylaşır.](../../diyagramlar/elmas-kalitim.svg)

**Sanal kalıtımın getirdiği üçüncü problem.** Normal çoklu kalıtımda en alttaki sınıfın
kurucu işlevi, doğrudan taban sınıflarının kurucu işlevlerini çağırır; onlar da kendi
tabanlarını çağırır. Sanal kalıtımda bu zincir çalışmaz: paylaşılan taban sınıfın kurucu
işlevini çağırmak **en alttaki sınıfın sorumluluğudur.** Ara sınıfların ilk değer verme
listesindeki çağrılar yok sayılır.

Paylaşılan taban sınıfın varsayılan kurucu işlevi yoksa en alttaki sınıfın örtülü
varsayılan kurucu işlevi silinmiş tanımlanır ve o sınıftan nesne oluşturmak sentaks
hatasıdır. Bu durumda kurucu işlevi kendiniz yazarsanız, devreden kurucu işlev (Cilt I
Kısım 12.12) olmayan her kurucu işlev paylaşılan tabanı ilk değer verme listesinde
çağırmalıdır; çağırmayan kurucu işlev sentaks hatasıdır.

Çözüm, paylaşılan taban sınıfı en alttaki sınıfın listesinde açıkça çağırmaktır:

<!-- kod-baglam
class Device {
public:
    Device(int);
};
class Fax : virtual public Device {
public:
    Fax() : Device(1) { }
};
class Modem : virtual public Device {
public:
    Modem() : Device(2) { }
};
-->
```cpp
class FaxModem : public Fax, public Modem {
public:
    FaxModem() : Device(0), Fax(), Modem() { }
};
```
