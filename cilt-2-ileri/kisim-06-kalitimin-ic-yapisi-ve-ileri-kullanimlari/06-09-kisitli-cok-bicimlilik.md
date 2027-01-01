---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.9 Kısıtlı çok biçimlilik"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.9 Kısıtlı çok biçimlilik

Çok biçimliliğin yalnızca seçtiğiniz fonksiyonlarda başlatılabilmesini isteyebilirsiniz.
`private` kalıtımda türemiş sınıftan taban sınıfa örtülü dönüşümü yalnızca türemiş sınıfın
üyeleri ve `friend`'leri yapabilir (Kısım 6.7). Bir fonksiyonu `friend` bildirirseniz
dönüşüm o fonksiyonda da yapılabilir; oradan taban sınıf referansı alan bir fonksiyona
geçirilen nesnede sanal gönderim çalışır. Üyeler ve `friend`'ler dışındaki kodda bu
dönüşüm sentaks hatasıdır. Buna **kısıtlı çok biçimlilik** *(restricted polymorphism)*
denir:

```cpp
class Base {
public:
    virtual ~Base() = default;
    virtual void f() const { std::cout << "Base\n"; }
};

class Derived : private Base {
public:
    void f() const override { std::cout << "Derived\n"; }
    friend void izinli();
};

void kullan(const Base& b) { b.f(); }

void izinli()
{
    Derived d;
    kullan(d);      // "Derived"
}

void izinsiz()
{
    Derived d;
    kullan(d);      // sentaks hatası: taban sınıfa erişilemez
}
```

`protected` kalıtımda bu dönüşümü, türemiş sınıftan (burada `Derived`) doğrudan türeyen
sınıfların üyeleri ve `friend`'leri de yapabilir.

Erişim, sanal fonksiyonun kendisinde de daraltılabilir: onu taban sınıfta `protected`
yaparak dışarıya kapatır, hiyerarşiye açık bırakırsınız. Sınırı şudur: türemiş sınıf,
taban sınıfın statik olmayan `protected` üyesine bir nesne ifadesi üzerinden erişirken
ifadenin statik türü kendi sınıfı (ya da ondan türeyen bir sınıf) olmalıdır; ifadenin türü
taban sınıfsa, ardındaki nesne kendisi olsa bile erişim sentaks hatasıdır.
