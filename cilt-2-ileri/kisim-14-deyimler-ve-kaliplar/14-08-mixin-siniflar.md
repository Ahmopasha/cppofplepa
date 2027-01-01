---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.8 Mixin sınıflar"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 14.8 Mixin sınıflar

**Mixin**, bir sınıfa bağımsız bir davranış parçası eklemek için yazılan, tek başına
kullanılması amaçlanmayan sınıftır. Tekniğin kilit noktası, *mixin*'in **kendi taban
sınıfını şablon parametresi olarak almasıdır.**

```cpp
template<typename Taban>
class Sayilabilir : public Taban {
    mutable int erisim{};
public:
    using Taban::Taban;                        // kalıtımla alınan kurucu işlevler
    int erisim_sayisi() const { return erisim; }
protected:
    void say() const { ++erisim; }
};
```

Sıradan kalıtımda türemiş sınıf hangi tabandan türeyeceğini bilir. *Mixin*'de tersidir:
**taban, kullanım anında belirlenir.**

```cpp
class Cekirdek { public: void islem(); };

Sayilabilir<Cekirdek> nesne;
nesne.islem();                                 // Cekirdek'ten geldi
nesne.erisim_sayisi();                         // mixin'den geldi
```

### Zincirleme

Asıl kazanç, birden fazla *mixin*'in üst üste bindirilebilmesidir. Her biri bir öncekinin
üzerine bir katman ekler.

<!-- kod-baglam
class Cekirdek { };
-->
```cpp
template<typename Taban> class Gunlukleyen  : public Taban { /* ... */ };
template<typename Taban> class Kilitleyen   : public Taban { /* ... */ };
template<typename Taban> class Sayilabilir  : public Taban { /* ... */ };

using Nesne = Gunlukleyen<Kilitleyen<Sayilabilir<Cekirdek>>>;
```

Üç davranış birbirinden bağımsız yazılmıştır ve istediğiniz sırayla, istediğiniz
bileşimde kullanılabilir. Aynı şeyi sıradan kalıtımla yapmak, her bileşim için ayrı bir
sınıf yazmayı gerektirirdi.

Sıra önemlidir: dıştaki *mixin*, içtekinin üzerine kurulur. `Kilitleyen<Gunlukleyen<...>>`
ile `Gunlukleyen<Kilitleyen<...>>` farklı davranır; birinde günlükleme kilit altında,
diğerinde değildir.

### CRTP'den farkı

İkisi de şablon ve kalıtımı birleştirir ama yönleri terstir.

| | Bilgi yönü | Yazım |
|---|---|---|
| **CRTP** | Taban, türemiş sınıfı bilir | `class Somut : public Taban<Somut>` |
| **Mixin** | Türemiş sınıf, tabanını yalnızca şablon parametresi olarak bilir | `class Mixin : public Taban` (Taban parametre) |

CRTP'de amaç, taban sınıfın türemiş sınıfın fonksiyonlarını çağırabilmesidir; statik çok
biçimlilik kurulur (bkz. Kısım 6.13). *Mixin*'de amaç, davranışı katman katman
eklemektir; çok biçimlilik hedeflenmez.

İkisi birlikte de kullanılır: bir *mixin*, aynı zamanda CRTP tabanı olabilir.

### *Empty base optimization*

*Mixin*'lerin çoğu **durumsuzdur**; yalnızca fonksiyon ekler, veri elemanı eklemez. Böyle
bir katman nesneye kendi verisini katmaz. Zincirdeki bütün katmanlar böyleyse ve
`Cekirdek` de boşsa, en dıştaki katman dışında zincirdeki her sınıf boş bir taban sınıf
olur; boş ve standart düzenli bir taban sınıfın alt nesnesi sıfır boyutludur, en dıştaki
katmandan oluşturulan tam nesnenin boyutu ise sıfırdan büyüktür (bkz. Kısım 6.8). Boş ama
standart düzenli olmayan bir katmanın alt nesnesinin sıfır boyutlu olup olmadığı
gerçeklemeye bağlıdır (Kısım 6.8); sanal fonksiyonlu ya da sanal taban sınıflı bir
katmanın boyutu ise sıfırdan büyüktür. `Cekirdek` veri taşıyorsa katmanlar boş taban sınıf
değildir; boyutun artmayacağını standart güvence altına almaz.

Aynı davranışları *composition* ile eklemek — her katmanı veri elemanı yapmak — her katman
için en az bir bayt getirir. C++20'den itibaren `[[no_unique_address]]` ile veri elemanı
da sıfır boyutlu olabilir, ama bu gerçeklemeye bağlıdır (Kısım 6.8).

### İlke sınıflarıyla karşılaştırma

**İlke sınıfı** *(policy class)* yaklaşımında, değiştirilebilir davranışlar şablon
parametresi olarak verilir ama kalıtım zorunlu değildir:

```cpp
template<typename Kilit, typename Gunluk>
class Nesne {
    Kilit kilit;
    Gunluk gunluk;
};
```

Aradaki fark, davranışın **arayüze çıkıp çıkmadığıdır.** *Mixin*'de eklenen fonksiyonlar
nesnenin `public` arayüzünde görünür; yukarıdaki gibi veri elemanı olarak tutulan ilke
sınıflarının fonksiyonları görünmez, sınıf onları içeride kullanır.

Seçim kuralı şudur: eklenen davranışı kullanıcının **doğrudan çağırması** gerekiyorsa
*mixin*, yalnızca sınıfın iç işleyişini değiştiriyorsa ilke sınıfı.

Standart kütüphanede ilke yaklaşımı yaygındır; `std::vector`'ün bellek ayırıcı parametresi
(bkz. Kısım 17.7) ve birleşik kapların karşılaştırıcı parametresi ilke sınıflarıdır.
