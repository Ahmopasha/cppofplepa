---
cilt: "I — Temel"
kisim: "9 — Function Overloading ve Overload Resolution"
baslik: "9.7 Birden fazla parametre"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 9.7 Birden fazla parametre

Karşılaştırma çağrıdaki her argüman için ayrı ayrı yapılır. Üye fonksiyon çağrısında,
fonksiyonun üzerinde çağrıldığı nesne de bir argüman gibi karşılaştırılır; `const` ve
`const` olmayan iki sürümden (Kısım 12.7) hangisinin seçileceğini bu belirler. Bir
fonksiyonun kazanması için diğer uygun adayların her birine karşı:

- **Hiçbir argümanda o adaydan kötü olmaması**, ve
- **En az bir argümanda o adaydan iyi olması** ya da bütün argümanlarda eşitlerse ek
  ölçütlerle öne geçmesi

gerekir. Ek ölçütlerin başlıcası, şablon olmayan fonksiyonun fonksiyon şablonuna
yeğlenmesidir (Kısım 22.2). Ötekilerin her birine karşı bu koşulları sağlayan bir aday
yoksa çift anlamlılık oluşur.

```cpp
void func(int, double);
void func(double, int);

/*
 * biri birinci, diğeri ikinci argümanda iyi
 */
func(1, 2);     // sentaks hatası: çift anlamlılık
```
