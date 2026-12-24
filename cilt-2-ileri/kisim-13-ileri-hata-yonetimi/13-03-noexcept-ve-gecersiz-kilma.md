---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.3 `noexcept` ve geçersiz kılma"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2026-11 (C++23)"
---

## 13.3 `noexcept` ve geçersiz kılma

Sanal bir fonksiyonu geçersiz kılarken `noexcept` **eklenebilir, kaldırılamaz.**

```cpp
class Base                { public: virtual void f(int);          };
class Der  : public Base  { public: void f(int) noexcept override; };   // geçerli

class Base2               { public: virtual void f(int) noexcept; };
class Der2 : public Base2 { public: void f(int) override;         };   // sentaks hatası
```

Sebep şudur: taban sınıf göstericisi üzerinden yapılan bir çağrıda `noexcept` sorusu taban
sınıftaki bildirime, yani statik türe göre cevaplanır; çalışan gövde ise dinamik türe göre
seçilir (Kısım 6.3). Taban sınıf "hata göndermem" demişse çağıran kod buna güvenir;
türemiş sınıf bu vaadi bozamaz. Tersi serbesttir: daha güçlü bir vaat, çağıranın güvendiği
vaadi bozmaz.

> **Standart Notu — C++17**
> **C++17 öncesi:** `noexcept` bir fonksiyonun türünün parçası değildi. Geçersiz kılmadaki
> kural ve fonksiyon göstericisine atamadaki benzer denetim yine vardı: `noexcept` bir
> göstericiye `noexcept` olmayan bir fonksiyon atanamazdı. Ama göstericiyi gösteren
> gösterici gibi dolaylı durumlar denetlenmiyordu.
> **C++17 ile:** `noexcept` fonksiyon türünün parçası oldu. `void(*)() noexcept` ile
> `void(*)()` artık farklı türlerdir; `noexcept` fonksiyonun göstericisi `noexcept`
> olmayan göstericiye dönüşür, tersi olmaz.
> **Neden değişti:** Belirtecin türün parçası olmaması tür sisteminde boşluklar
> bırakıyordu; önerge (P0012R1) bunları kapatmak için belirteci türe kattı.
