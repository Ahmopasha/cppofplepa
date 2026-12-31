---
cilt: "I — Temel"
kisim: "17 — Kalıtım"
baslik: "17.10 Kaçınılması gereken üç şey"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 17.10 Kaçınılması gereken üç şey

**Kod paylaşmak için kalıtım kurmayın.** Taban sınıfın arayüzünde türemiş sınıf için
anlamsız olan bir öğe varsa o sınıftan kalıtım yapılmamalıdır. Bu duruma **improper
inheritance** denir; doğru araç *composition*'dır.

**Kurucu ve sonlandırıcı işlevlerin içinden sanal fonksiyon çağırmayın.** Taban sınıfın
kurucu işlevi çalışırken nesne henüz türemiş tür değildir; sanal çağrı türemiş sınıfa
gitmez, taban sınıfta kalır. Fonksiyon taban sınıfta saf sanalsa (Kısım 17.8) böyle bir
sanal çağrı, fonksiyonun gövdesi yazılmış olsa bile tanımsız davranıştır. Sonlandırıcı
işlevde durum simetriktir. Sebebi Cilt II, Kısım 6.2'de anlatılıyor; şimdilik kural olarak
alın.

**Geçersiz kılan fonksiyonda farklı varsayılan argüman vermeyin.** Varsayılan argümanlar
çalışma zamanında değil, derleme zamanında ve göstericinin ya da referansın **statik
türüne** *(static type)*, yani derleme zamanında bilinen türüne göre (Kısım 19.1) seçilir.
Aşağıdaki kod, çağrılan gövde ile kullanılan argümanın uyuşmadığı, bulunması zor bir hata
üretir:

```cpp
class Base {
public:
    virtual void f(int x = 10);
    virtual ~Base() = default;
};

class Der : public Base {
public:
    void f(int x = 20) override;    // yapmayın
};

Der d;
Base* p = &d;
p->f();     // Der::f çağrılır ama argüman 10 olur
```
