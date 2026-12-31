---
cilt: "I — Temel"
kisim: "11 — `inline`"
baslik: "11.1 Çözdüğü problem"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 11.1 Çözdüğü problem

Kısım 2.7'deki ODR, birkaç istisnası dışında, şunu söylüyordu: bütün programda, kullanılan
her `inline` olmayan fonksiyonun **tam olarak bir** tanımı bulunmalıdır.

Bu kural, fonksiyon tanımlarını başlık dosyasına koymanızı engeller. Başlık iki kaynak
dosyaya dahil edilirse iki tanım oluşur ve program hatalıdır; standart, gerçeklemenin bunu
bildirmesini istemez, ama bağlama adımı bunu bildirebilir (Kısım 0.3).

```cpp
// yardimci.h
int kare(int x) { return x * x; }    // tanım

// a.cpp: #include "yardimci.h"
// b.cpp: #include "yardimci.h"
// → program hatalı: kare iki kez tanımlandı
```

`inline` anahtar sözcüğü bu kısıtı kaldırır:

```cpp
inline int kare(int x) { return x * x; }
```

Artık fonksiyon birden fazla çeviri biriminde tanımlanabilir (C++20'nin adlandırılmış
modüllerinde kurallar farklıdır; kitap modülleri anlatmıyor). Karşılığında üç koşul
gelir:

- **Bütün tanımlar birbirinin aynısı olmak zorundadır** (Kısım 2.7).
- Fonksiyonun tanımı, onu kullanan her çeviri biriminde bulunmalıdır.
- Fonksiyon, bildirildiği her çeviri biriminde `inline` bildirilmelidir.

Koşullardan biri sağlanmazsa program hatalıdır; ilk ve son koşulda standart, gerçeklemenin
bunu bildirmesini de istemez. Aynı başlık dosyasını her yerde dahil ederek bu koşulları
çoğunlukla sağlarsınız; yeter ki başlığın içeriği çeviri birimine göre değişmesin ve
fonksiyon, her çeviri biriminde ayrı olan bir değişkeni ya da fonksiyonu (ör. başlıkta,
sınıfların ve fonksiyonların dışında `static` ile tanımlanmış olanları ya da `inline`
yazılmadan tanımlanmış `const` değişkenleri; Kısım 6.5) kullanmasın.
(Değeri her çeviri biriminde aynı olmak koşuluyla, tamsayı ya da gerçek sayı türünden bir
`constexpr` değişkenin ya da sabit ifadeyle ilk değer almış, tamsayı türünden bir `const`
değişkenin yalnızca değerini okumak sorun değildir; adresini almak ya da onu bir referansa
bağlamak bu istisnaya girmez.)
