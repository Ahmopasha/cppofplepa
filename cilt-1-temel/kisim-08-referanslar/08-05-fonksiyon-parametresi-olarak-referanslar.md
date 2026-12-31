---
cilt: "I — Temel"
kisim: "8 — Referanslar"
baslik: "8.5 Fonksiyon parametresi olarak referanslar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 8.5 Fonksiyon parametresi olarak referanslar

Referansların asıl kullanım yeri burasıdır. Parametreyi L-Value referans yapmanın iki ayrı
sebebi olabilir ve hangisi için yaptığınızı `const` ile belirtirsiniz. (Argümanın
kaynağını devralmak için kullanılan `T&&` parametre Kısım 13.7'de.)

**Okumak için alıyorsanız `const T&`.** Kopyalama maliyeti doğmaz, çağıran koda kısıtlama
gelmez.

```cpp
void yazdir(const std::string& s);
```

**Değiştirmek için alıyorsanız `T&`.** Fonksiyonun çağıranın nesnesini değiştireceği,
imzadan (Kısım 9.2) okunur.

```cpp
void buyut(std::string& s);
```

> **Parametre referans ya da gösterici olacaksa, okumak için `const T&` ya da `const T*`,
> değiştirmek için `T&` ya da `T*` kullanın** (Kısım 6.4). Bu ayrımı tutarlı uygularsanız,
> fonksiyon imzası tek başına ne yaptığını anlatır.

Yerleşik türlerde (`int`, `double`, gösterici) okuma için referans kullanmanın kazancı
yoktur; değerle geçin. Referans, kopyalaması pahalı olan türler içindir.

Argümanı değerle geçirmek (parametre, argümandan ilk değer alan ayrı bir nesnedir)
**call-by-value**, referansla geçirmek **call-by-reference** diye anılır. Birinin diğerine
mutlak üstünlüğü yoktur; hangisinin doğru olduğu türün kopyalama maliyetine ve fonksiyonun
niyetine bağlıdır.
