---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.3 İlk değerli yakalama"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 12.3 İlk değerli yakalama

C++14, yakalama listesinde **yeni bir değişken tanımlamayı** mümkün kıldı. Bu yazıma
**ilk değerli yakalama** *(init-capture)* denir: `[ad = ifade]` biçimindeki yakalama,
`auto ad = ifade;` ile bildirilmiş bir değişkeni yakalamak gibi davranır.

```cpp
auto p = std::make_unique<Myclass>();

auto f = [p = std::move(p)] { p->func(); };     // taşıyarak yakala
```

Cilt I Kısım 24.3'teki yakalama biçimleri mevcut bir değişkeni ya da nesneyi yalnızca
kopyalayabiliyor veya referansla alabiliyordu; taşımak mümkün değildi. `std::unique_ptr`
gibi kopyalanamaz bir türü kopyalayarak yakalamak sentaks hatasıdır; referansla yakalamak
ise sahipliği lambdaya geçirmez. Sahipliği kapanış nesnesine taşımanın yolu ilk değerli
yakalamadır.

İkinci kullanımı, kapanış nesnesine **bir ifadenin sonucunu** koymaktır:

```cpp
auto f = [n = v.size()] { return n; };          // n'nin türü v.size()'ın türü
auto g = [s = std::string{"ön ek: "}] { };      // yeni nesne oluştur
```

Sınıf üye fonksiyonunda `this` yerine nesnenin kopyasını yakalamak da bu yolla yapılırdı;
C++17'den itibaren `[*this]` yazımı daha kısa. Bir parametre paketini taşıyarak yakalamak:
Kısım 12.9.
