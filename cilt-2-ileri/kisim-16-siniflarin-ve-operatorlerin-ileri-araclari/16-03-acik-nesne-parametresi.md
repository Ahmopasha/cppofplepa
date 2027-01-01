---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.3 Açık nesne parametresi"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 16.3 Açık nesne parametresi

C++23, `this`'in gizli parametre olmaktan çıkıp **açıkça yazılabilmesini** sağladı.
İngilizcede *deducing this* olarak anılır.

```cpp
class Myclass {
public:
    void func(this Myclass& self) { /* ... */ }
};
```

Parametre listesinin ilk parametresi `this` ile bildirilirse o parametre, üye fonksiyonun
çağrıldığı nesneyle sıradan bir parametre gibi ilk değer alır: türü referanssa nesnenin
kendisine bağlanır, değer türündense nesneden ilk değer alan ayrı bir nesnedir: L-Value
nesneden kopyalanır, R-Value nesneden taşınabilir (Kısım 2). Gövdede `this` göstericisi
kullanılamaz; üyelere bu parametre üzerinden erişilir (`self` yalnızca örneklerde seçilen
addır).

Çözdüğü problemlerden biri, Kısım 16.2'deki sürüm tekrarıdır. `const` olan ve olmayan,
L-Value ve R-Value nesneler için ayrı sürümler yazmak yerine tek şablon yazılır:

```cpp
class Sarmal {
    std::vector<int> veri;
public:
    template<typename Self>
    auto&& al(this Self&& self) { return std::forward<Self>(self).veri; }
};
```

`Self`, nesnenin kategorisini ve `const`luğunu taşır; bu, Kısım 1.2'deki *forwarding
reference* mekanizmasının üye fonksiyonlara uygulanmış hâlidir. Nesne ifadesinin
**türünü** de taşır: `al`, statik türü `Sarmal`'dan türeyen bir sınıf olan bir ifadeyle
çağrılırsa `Self` türemiş sınıfa göre çıkarılır (L-Value nesnede türemiş sınıfa referans
olarak) ve `self.veri` türemiş sınıfta aranır; orada da `veri` adlı bir eleman varsa
`Sarmal`'ınki yerine o bulunur: erişilebiliyorsa o döndürülür, erişilemiyorsa (ör.
`private` ise) çağrı sentaks hatası olur. Bu şablon Kısım 16.2'deki iki sürümle aynı şeyi
yapmaz: `const` olmayan L-Value nesnede `const std::vector<int>&` yerine
`std::vector<int>&` döndürür, yani `veri` değiştirilebilir. `const` olmayan R-Value
nesnede `veri`'yi değer olarak değil `std::vector<int>&&` olarak döndürür (`const` R-Value
nesnede `const std::vector<int>&&`). Dönen referans nesnenin `veri` elemanını gösterir;
nesne geçiciyse `veri` de onunla birlikte ömrünü yitirir; `auto&& r = Sarmal{}.al();`
satırından sonra `r` ömrü bitmiş bir nesneyi gösterir ve onu kullanmak tanımsız
davranıştır.

İkinci kullanımı, özyinelemeli lambda ifadeleridir (bkz. Kısım 12.6). Üçüncüsü, CRTP
deyimini `static_cast` yazmadan kurabilmektir (bkz. Kısım 6.13).

> **Standart Notu — C++23**
> **C++23 öncesi:** Açık nesne parametresi yoktur; `const` ve referans nitelikli sürümler
> ayrı ayrı yazılır (Kısım 16.2).
> **C++23 ile:** Nesne parametresi açıkça yazılabilir ve tek şablonla bütün sürümler
> karşılanabilir.
