---
cilt: "II — İleri"
kisim: "1 — Değer Kategorileri ve Referans Semantiği"
baslik: "1.2.6 Her `&&` forwarding reference değildir"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

### 1.2.6 Her `&&` forwarding reference değildir

Bu, konunun en çok hata yapılan yeridir. `&&` yazılışı *forwarding reference* için yeterli
değildir; **parametrenin türü cv nitelemesiz `T&&` biçiminde olmalı, `T` fonksiyon
şablonunun kendi şablon parametresi olmalı ve o çağrıdan çıkarılmalıdır.** (`auto&&`
parametresi bunun kısaltılmış yazımıdır; Kısım 1.2.1.)

Aşağıdakilerin hiçbiri *forwarding reference* değildir; `T` bir L-Value referans türü
olmadıkça (Kısım 1.2.2) hepsi düz R-Value referanstır:

```cpp
template<typename T>
void f1(const T&& arg);          // const var: çıkarım kuralı bozuldu

template<typename T>
void f2(std::vector<T>&& arg);   // T çıkarılır, ama biçim T&& değil: std::vector<T>&&

template<typename T>
class Myclass {
public:
    void f3(T&& arg);            // T sınıfın parametresi, çağrıda çıkarılmıyor
};

void f4(std::string&& arg);      // f4 şablon değil: çıkarım yok
```

Üçüncüsü özellikle sinsidir: `Myclass<int>` nesnesi oluşturulduğunda `T` çoktan `int`
olmuştur, dolayısıyla `f3`'ün parametresi `int&&`'dir. Sınıf şablonunun `Myclass(T&&)`
biçimindeki kurucu işlevinde de durum aynıdır: `T`, argümandan çıkarılsa bile (CTAD,
Kısım 4.7) sınıfın parametresidir ve parametre *forwarding reference* olmaz. Aynı sınıfın
üye fonksiyonunda parametreyi *forwarding reference* yapmak için fonksiyona **kendi**
şablon parametresi verilmelidir:

```cpp
template<typename T>
class Myclass {
public:
    template<typename U>
    void f3(U&& arg);            // artık forwarding reference
};
```
