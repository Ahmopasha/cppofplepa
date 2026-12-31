---
cilt: "I — Temel"
kisim: "9 — Function Overloading ve Overload Resolution"
baslik: "9.2 İmza neyi içerir"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 9.2 İmza neyi içerir

Derleyicinin bir fonksiyonu ötekilerden ayırt ederken baktığı özelliklerin bütününe
**imza** *(signature)* denir:

| İmzanın parçası | İmzanın parçası değil |
|---|---|
| Fonksiyon ismi ve bulunduğu isim alanı (Kısım 16.2); üye fonksiyonlarda üyesi olduğu sınıf (Kısım 12) | Geri dönüş türü (şablon olmayan fonksiyonlarda; şablonlar: Kısım 22.2) |
| Parametre türleri ve sırası | Parametre isimleri |
| Üye fonksiyonlarda `const`luk (Kısım 12.7) | Değer parametrelerdeki üst düzey `const` |
| Üye fonksiyonlarda referans niteleyicisi (Cilt II, Kısım 16.2) | Varsayılan argümanlar |
| Varsa sondaki `requires` cümlesi (Cilt II, Kısım 7.2) | |

Geri dönüş türünün imzaya dahil olmaması önemlidir:

```cpp
int  func(int);
double func(int);      // sentaks hatası — yalnızca geri dönüş türü farklı
```

Değer parametrelerdeki üst düzey `const` da yok sayılır. Aşağıdaki iki bildirim birbirinin
*overload*'u değildir; ikisi de aynı fonksiyonu bildirir. **Bu örnekte sentaks hatası
ancak aynı fonksiyon ikinci kez tanımlandığında çıkar:**

```cpp
void func(int);
void func(const int);         // geçerli — aynı fonksiyonun yeniden bildirimi

void func(const int x) { }    // geçerli — ilk tanım
void func(int x) { }          // sentaks hatası — aynı fonksiyon ikinci kez tanımlanıyor
```

Tanımdaki `const` yalnızca gövdenin içini ilgilendirir: o gövdede `x` değiştirilemez.

Ama referanslarda ve göstericinin gösterdiği nesnede `const` imzanın parçasıdır
(göstericinin kendi `const`u üst düzeydir, yok sayılır):

```cpp
void func(int&);
void func(const int&); // geçerli overload
```
