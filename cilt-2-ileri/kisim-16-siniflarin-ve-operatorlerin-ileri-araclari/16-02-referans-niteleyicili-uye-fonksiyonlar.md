---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.2 Referans niteleyicili üye fonksiyonlar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 16.2 Referans niteleyicili üye fonksiyonlar

Cilt I Kısım 12.7'de `const` üye fonksiyonlar anlatılmıştı. `const`luk, `this`'in türünü
(`const Myclass*`) ve dolayısıyla fonksiyonun `const` nesneler için seçilip
seçilemeyeceğini belirler. **Referans niteleyicisi** *(ref-qualifier)* ise üye fonksiyonun
hangi **değer kategorisindeki** nesne ifadeleri için seçilebileceğini belirler: `const`
olmayan `&` sürümü yalnızca L-Value, `&&` sürümü yalnızca R-Value nesneler için seçilir.
`const&` sürümü R-Value nesnelere de bağlanabilir; `&&` sürümü de varsa `const` olmayan
R-Value nesnede o tercih edilir.

```cpp
class Myclass {
public:
    void func() &  { std::cout << "L-Value nesne\n"; }
    void func() && { std::cout << "R-Value nesne\n"; }
};

Myclass m;
m.func();               // L-Value nesne
Myclass{}.func();       // R-Value nesne
std::move(m).func();    // R-Value nesne
```

Adı, parametreleri ve `const` nitelemesi aynı olan iki sürümden birini referans
niteleyicili, ötekini referans niteleyicisiz bildiremezsiniz: `void func();` ile
`void func() &;` bir arada sentaks hatasıdır. `const` nitelemesi farklıysa, örneğin
`void func() const;` ile `void func() &&;`, C++23'ten itibaren ikisi bir arada
bildirilebilir.

Asıl kullanım yeri, içerideki kaynağı döndüren fonksiyonlardır. Nesne bir R-Value ise
kaynağı kopyalamak yerine taşıyabilirsiniz:

```cpp
class Sarmal {
    std::vector<int> veri;
public:
    const std::vector<int>& al() const&  { return veri; }
    std::vector<int>        al() &&      { return std::move(veri); }
};
```

Birinci sürüm kopyalamayı önler, ikincisi geçici nesnenin kaynağını devralır. Bu, Kısım
2'deki taşıma semantiğinin üye fonksiyon düzeyindeki karşılığıdır.

Bir kullanım daha vardır: atama operatörünü R-Value nesnelerde kapatmak.

<!-- kod-baglam
class Myclass {
public:
@kod@
};
-->
```cpp
Myclass& operator=(const Myclass&) & ;    // yalnızca L-Value nesnelere atama
```

Bu olmadan `Myclass{} = m;` yazımı geçerlidir ve hiçbir anlamı yoktur.
