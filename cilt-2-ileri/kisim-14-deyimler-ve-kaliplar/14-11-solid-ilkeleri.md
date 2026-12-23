---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.11 SOLID ilkeleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 14.11 SOLID ilkeleri

**SOLID**, sınıf tasarımıyla ilgili beş ilkenin baş harflerinden oluşur. İlkeler
programlama dilinden bağımsızdır ve derleyicinin denetlediği kurallar değildir: onlara
uymayan bir program da derlenir ve çalışabilir, ama bir yerindeki değişiklik başka
yerlerini de değiştirmeyi gerektirebilir ya da program, L ilkesindeki örnekte olduğu
gibi, yanlış sonuç verebilir.

**S —** *Single Responsibility Principle*. Bir sınıfın tek bir sorumluluğu olmalıdır.
Sorumluluğun ölçüsü değişme nedenidir: bir sınıfı değiştirmek için birden çok neden
varsa birden çok sorumluluğu vardır. Aynı ölçü fonksiyonlara da uygulanır. Bir raporun
içeriği ile yazılma biçimi farklı nedenlerle değişir; bu yüzden ayrılırlar:

```cpp
class Rapor {                              // yalnızca içeriği tutar
public:
    void ekle(std::string satir) { satirlar_.push_back(std::move(satir)); }
    const std::vector<std::string>& satirlar() const { return satirlar_; }

private:
    std::vector<std::string> satirlar_;
};

void yaz(const Rapor& r, std::ostream& os) // yalnızca yazılma biçimini bilir
{
    for (const auto& s : r.satirlar())
        os << "- " << s << '\n';
}
```

**O —** *Open–Closed Principle*. Sınıf, modül, fonksiyon gibi yazılım birimleri
genişletmeye açık, değişikliğe kapalı olmalıdır: yeni bir davranış, çalışan kodu
değiştirerek değil yeni kod ekleyerek kazandırılabilmelidir. Aşağıdaki fonksiyon Kısım
14.9'daki `Sekil` sınıfıyla çalışır:

<!-- kod-baglam
class Sekil { public: virtual ~Sekil() = default; virtual double alan() const = 0; };
-->
```cpp
double toplam_alan(const std::vector<std::unique_ptr<Sekil>>& sekiller)
{
    double toplam = 0.0;
    for (const auto& s : sekiller)
        toplam += s->alan();
    return toplam;
}
```

Yeni bir şekil için `Sekil`'den yeni bir sınıf türetilir; `toplam_alan` değişmez. Şeklin
türünü bir `switch` ile ayıran bir fonksiyon ise her yeni şekilde değiştirilmek
zorundadır.

**L —** *Liskov Substitution Principle*. Taban sınıfa gösterici ya da referansla çalışan
bir fonksiyon, türemiş sınıf nesneleriyle de, türlerini bilmesi gerekmeden, doğru
çalışmalıdır. Bunun için geçersiz kılan fonksiyon çağırandan taban sınıftakinden fazlasını
istememeli, ona taban sınıftakinden azını vermemelidir. Aşağıdaki `Kare` bu ilkeyi çiğner:

```cpp
class Dikdortgen {
public:
    virtual ~Dikdortgen() = default;
    virtual void en(int x) { en_ = x; }
    virtual void boy(int x) { boy_ = x; }
    int alan() const { return en_ * boy_; }

private:
    int en_ = 0;
    int boy_ = 0;
};

class Kare : public Dikdortgen {
public:
    void en(int x) override { Dikdortgen::en(x); Dikdortgen::boy(x); }
    void boy(int x) override { en(x); }
};

int olc(Dikdortgen& d)
{
    d.en(5);
    d.boy(4);
    return d.alan();                       // Dikdortgen'de 20, Kare'de 16
}
```

`boy`'u değiştirmenin `en`'i değiştirmeyeceğine güvenen `olc`, `Kare` ile yanlış sonuç
verir. Geometride kare bir dikdörtgendir; ama eni ve boyu ayrı ayrı değiştirilebilen bir
nesne değildir. Derleyici bunu bildirmez. `public` kalıtımın is-a ilişkisi (Cilt I, Kısım
17.1) yalnızca üyeleri değil, davranışı da kapsar.

**I —** *Interface Segregation Principle*. Bir sınıfı kullanan kod, kullanmadığı
fonksiyonlara bağımlı olmaya zorlanmamalıdır. Bir büyük arayüz yerine, kullananlara göre
ayrılmış küçük arayüzler yazılır:

```cpp
class Yazici {
public:
    virtual ~Yazici() = default;
    virtual void yazdir(const std::string& belge) = 0;
};

class Tarayici {
public:
    virtual ~Tarayici() = default;
    virtual std::string tara() = 0;
};

class CokIslevliCihaz : public Yazici, public Tarayici {
public:
    void yazdir(const std::string& belge) override { std::cout << belge << '\n'; }
    std::string tara() override { return "taranan belge"; }
};

void rapor_bas(Yazici& y) { y.yazdir("rapor"); }    // Tarayici'yı bilmez
```

İki fonksiyon tek bir `Cihaz` arayüzünde olsaydı taraması olmayan bir yazıcı da `tara`'yı
geçersiz kılmak zorunda kalırdı. `rapor_bas` gibi yalnızca yazdıran kod da `tara`'nın
bildirimi her değiştiğinde yeniden derlenirdi. İki arayüzü birden sunan sınıf çoklu
kalıtımla yazılır (Kısım 6.10).

**D —** *Dependency Inversion Principle*. Üst düzey kod, alt düzey koda bağımlı
olmamalıdır; ikisi de bir soyutlamaya bağımlı olmalıdır. Soyutlama ayrıntılara değil,
ayrıntılar soyutlamaya bağımlı olmalıdır:

```cpp
class Kayitci {                            // soyutlama
public:
    virtual ~Kayitci() = default;
    virtual void kaydet(const std::string& s) = 0;
};

class Siparis {                            // üst düzey: yalnızca Kayitci'yı bilir
public:
    explicit Siparis(Kayitci& k) : kayitci_{k} { }
    void onayla(int no) { kayitci_.kaydet("onaylandi: " + std::to_string(no)); }

private:
    Kayitci& kayitci_;
};

class EkranKayitcisi : public Kayitci {    // ayrıntı
public:
    void kaydet(const std::string& s) override { std::cout << s << '\n'; }
};
```

`Siparis`, kaydın ekrana mı dosyaya mı yazıldığını bilmez. Sınamada ona, kayıtları bir
`std::vector`'de toplayan başka bir `Kayitci` verilebilir. `onayla` bunun yerine Kısım
14.9'daki `Gunluk::ornek()`'i çağırsaydı `Siparis`, `Gunluk` sınıfına bağımlı olurdu.

Her soyutlamanın da bir bedeli vardır: yeni bir sınıf ve çoğu zaman bir sanal çağrı.
İlkeler, değişmesi beklenen yerleri ayırmak içindir; her sınıfa bir arayüz yazmak için
değil.
