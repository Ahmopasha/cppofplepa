---
cilt: "I — Temel"
kisim: "12 — Sınıflar"
baslik: "12.11 Sınıf içi ilk değer verme"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 12.11 Sınıf içi ilk değer verme

`static` olmayan bir veri elemanına, bildirildiği yerde varsayılan bir değer verilebilir
(`static` veri elemanları için Kısım 12.14). Buna sınıf içi ilk değer denir (Kısım 3.10).

```cpp
class Myclass {
    int x{10};
    std::string s{"bos"};
public:
    Myclass() = default;            // x 10, s "bos"
    Myclass(int a) : x{a} { }       // x a, s "bos"
};
```

Kurucu işlev ilk değer verme listesinde aynı elemana değer verilirse, **listedeki
kazanır.** Sınıf içi değer yalnızca liste sessiz kaldığında devreye girer.

Bu, birden fazla kurucu işlevi olan sınıflarda tekrarı ortadan kaldırır.

### Bit alanları

Bir veri elemanının kaç bit tutacağı, isminin ardına iki nokta ve bir genişlik yazılarak
belirtilebilir. Böyle bir elemana **bit alanı** *(bit-field)* denir; küçük değerleri bir
arada, az yer kaplayacak biçimde tutmak için kullanılır. C++20'den itibaren bit alanlarına
da sınıf içi ilk değer verilebilir:

```cpp
struct Ayarlar {
    unsigned kip : 3 = 5;       // 3 bit: 0 ile 7 arası
    unsigned acik : 1 {1};      // 1 bit: 0 ya da 1
    unsigned sayac : 4;         // sınıf içi ilk değeri yok
};
```

Bit alanı `static` (Kısım 12.14) olamaz; türü bir tamsayı türü (`bool` ve karakter
türleri dahil) ya da bir `enum` türü olmalıdır. Bit alanına sığmayan bir değer verilirse
alacağı değer gerçeklemeye bağlıdır. **Bit alanının adresi alınamaz ve ona `const`
olmayan bir referans bağlanamaz.** Bit alanlarının nesne içindeki yerleşimi de
gerçeklemeye bağlıdır; bu yüzden bir dosya ya da ağ biçimini bit alanlarıyla tarif etmek
taşınabilir değildir.
