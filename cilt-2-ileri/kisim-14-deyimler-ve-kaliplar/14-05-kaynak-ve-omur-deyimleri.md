---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.5 Kaynak ve ömür deyimleri"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 14.5 Kaynak ve ömür deyimleri

### Scope Guard

Kapsam bittiğinde çalışacak bir temizlik işi kaydeder. RAII'nin genelleştirilmiş hâlidir;
her kaynak için ayrı bir sınıf yazmak yerine tek bir sınıf kullanılır.

```cpp
template<typename F>
class ScopeGuard {
    F temizle;
    bool aktif{true};
public:
    explicit ScopeGuard(F f) : temizle{std::move(f)} { }
    ~ScopeGuard() { if (aktif) temizle(); }
    void iptal() noexcept { aktif = false; }

    ScopeGuard(const ScopeGuard&) = delete;
    ScopeGuard& operator=(const ScopeGuard&) = delete;
};
```

<!-- kod-baglam
#include <cstdio>
#include <utility>
template<typename F>
class ScopeGuard {
    F temizle;
    bool aktif{true};
public:
    explicit ScopeGuard(F f) : temizle{std::move(f)} { }
    ~ScopeGuard() { if (aktif) temizle(); }
    void iptal() noexcept { aktif = false; }
    ScopeGuard(const ScopeGuard&) = delete;
    ScopeGuard& operator=(const ScopeGuard&) = delete;
};
void kullan()
{
@kod@
}
-->
```cpp
std::FILE* f = std::fopen("veri.txt", "r");
if (f) {                                    // açılamadıysa kapatılacak bir şey yok
    ScopeGuard kapat{[&] { std::fclose(f); }};
    // f ile çalış
}
```

`iptal()` fonksiyonu, işlem başarılı olduğunda geri almayı durdurmaya yarar; işlem
tabanlı kodda kullanılır.

### Nifty Counter

Farklı çeviri birimlerindeki statik ömürlü nesnelerin dinamik ilk değer alma sırası kural
olarak belirtilmemiştir (istisnaları Kısım 17.5'te). *Nifty Counter*, bir global nesnenin,
ona bağımlı başka bir çeviri birimindeki nesnelerden önce hayata gelmesini garantilemek
için kullanılır.

Tek bir kaynak dosyada ilk değeri sıfır olan ortak bir sayaç tanımlanır; statik ilk değer
verme her dinamik ilk değer vermeden önce tamamlandığı için sayaç, yardımcı nesneler
kurulmaya başladığında sıfırdır (bkz. Kısım 17.5). Başlık dosyasına ise iç bağlantılı
(Cilt I Kısım 6.5), statik ömürlü bir yardımcı nesne konur. Başlığı dahil eden her çeviri
biriminde bu nesnenin ayrı bir kopyası olur ve o birimde başlıktan sonra tanımlanan sıralı
değişkenlerden (bkz. Kısım 17.5) önce ilk değer alır. Kurucu işlevi ortak sayacı artırır,
sonlandırıcı işlevi azaltır. Ortak sayaç sıfırdan bire çıktığında asıl nesne hizalı bir
tamponda `placement new` ile oluşturulur (bkz. Kısım 17.3); birden sıfıra düştüğünde asıl
nesnenin sonlandırıcı işlevi elle çağrılır.

Standart, `std::cout` ve öteki akım nesneleri için benzer bir davranış ister:
`<iostream>`'u dahil etmenin sonucu, sanki başlık statik ömürlü bir `std::ios_base::Init`
nesnesi tanımlıyormuş gibidir. Akım nesneleri bu türden ilk nesne oluşturulurken ya da
ondan önce ve her durumda `main` fonksiyonunun gövdesi çalışmaya başlamadan önce kurulur
ve program boyunca yok edilmez.
