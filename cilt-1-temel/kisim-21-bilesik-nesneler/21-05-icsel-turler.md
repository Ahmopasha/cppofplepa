---
cilt: "I — Temel"
kisim: "21 — Composition"
baslik: "21.5 İçsel türler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 21.5 İçsel türler

Sınıf bloğu içinde tanımlanan türler Kısım 12.18'de ele alındı; burada tekrarlanmıyor.

Tipik kullanımları, bir sınıfın yalnızca kendi içinde anlamlı olan yardımcı türleri
barındırmasıdır:

```cpp
class BagliListe {
    struct Dugum {             // yalnızca BagliListe için anlamlı
        int veri;
        Dugum* sonraki;
    };
    Dugum* bas{};
};
```

`Dugum` ismi `private` bölümde olduğu için sınıfın üyesi ya da `friend`'i olmayan kod bu
ismi kullanamaz. Bu, ayrı bir dosyada global bir `Dugum` sınıfı tanımlamaktan hem daha
güvenli hem daha okunaklıdır.

Bu örnekte *composition* yoktur: `bas` bir `Dugum` değil, `Dugum`'u gösteren bir
göstericidir. Düğümlerin belleğini `BagliListe` yönetecekse Kısım 21.3'teki kolaylık da
geçerli olmaz; düğümleri silen bir sonlandırıcı işlev yazılmalı, kopyalama fonksiyonları
da Kısım 13.5'teki nedenle ya yazılmalı ya da silinmelidir (Kısım 13.10).
