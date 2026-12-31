---
cilt: "I — Temel"
kisim: "0 — C++'a Giriş"
baslik: "0.4 Başlık ve kaynak dosya ayrımı"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 0.4 Başlık ve kaynak dosya ayrımı

Kısım 2.1'deki bildirim/tanım ayrımının pratik karşılığı budur.

**Başlık dosyasına** *(header file)* konanlar: bildirimler, sınıf tanımları, `inline`
fonksiyonlar, şablonlar (sınıf şablonlarının üye tanımları da), `constexpr` fonksiyonlar.

**Kaynak dosyaya** konanlar: `inline` olmayan fonksiyon tanımları, ne `inline` ne de
`const` olan global değişkenlerin tanımları (ör. `int sayac = 0;`; `const` olanlar için
bkz. Kısım 6.5), `inline` olmayan `static` veri elemanlarının tanımları (Kısım 12.14),
yalnızca o dosyaya ait yardımcılar (bkz. Kısım 16.4). İlk üçü başlığa konsaydı ve başlık
birden fazla kaynak dosyaya dahil edilseydi, her birinde birer tanım oluşurdu; program
böyle hatalı olur (Kısım 2.7).

Bir başlık dosyası, aynı kaynak dosyaya farklı yollardan birden çok kez dahil edilebilir.
İçeriğinin aynı çeviri biriminde ikinci kez işlenmesini **başlık koruması**
*(include guard)* engeller (yönergeler Kısım 0.6'da anlatılıyor):

```cpp
#ifndef MYCLASS_H
#define MYCLASS_H
// ...
#endif
```

Koruma çeviri birimleri arasında etkili değildir: başlığı dahil eden her kaynak dosya onun
içeriğini yeniden alır. Bu yüzden koruma, `inline` olmayan bir fonksiyonu başlıkta
tanımlamayı doğru kılmaz.

Standartta tanımlı olmasa da yaygın olarak desteklenen kısa yazım (`#pragma`'nın etkisi
gerçeklemeye bağlıdır):

```cpp
#pragma once
```
