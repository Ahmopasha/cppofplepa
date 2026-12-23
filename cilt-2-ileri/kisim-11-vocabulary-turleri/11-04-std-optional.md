---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.4 `std::optional`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 11.4 `std::optional`

Bir değeri **taşıyabilen veya taşımayabilen** sarmalayıcıdır. C++17 ile geldi.

```cpp
#include <optional>

std::optional<int> ara(const std::string& anahtar);

if (auto sonuc = ara("x")) {
    std::cout << *sonuc;
}
```

Çözdüğü problem, "değer yok" durumunu bildirmenin standart bir yolunun olmamasıdır.
Önceki çözümler ya özel bir değer ayırmak (`-1`, `npos`), ya gösterici döndürmek, ya da
çıkış parametresi kullanmaktı; üçü de niyeti gizler.

```cpp
std::optional<int> o;              // boş
o = 42;                            // değer aldı
o.has_value();                     // true
o.value();                         // değer yoksa std::bad_optional_access gönderir
*o;                                // denetimsiz; değer yoksa tanımsız davranış
o.value_or(0);                     // yoksa varsayılan
o.reset();                         // boşalt
o = std::nullopt;                  // aynı şey
```

Değer nesnenin **içinde** tutulur; dinamik bellek ayrılmaz. `bool` bağlamında
kullanılabilmesi, Kısım 16.1'deki `explicit operator bool` mekanizmasının uygulamasıdır.

### Değer varsa sürdürmek: `and_then`, `transform`, `or_else`

Birkaç adımın her biri değer döndürmeyebiliyorsa araya denetimler girer:

```cpp
std::optional<std::string> ayar_bul(const std::string& ad);
std::optional<int> saniye_oku(const std::string& yazi);

int sure_ms()
{
    if (auto yazi = ayar_bul("sure"))
        if (auto saniye = saniye_oku(*yazi))
            return *saniye * 1000;
    return 5000;
}
```

C++23'te gelen üç üye fonksiyon denetimi üstlenir:

<!-- kod-baglam
std::optional<std::string> ayar_bul(const std::string& ad);
std::optional<int> saniye_oku(const std::string& yazi);
-->
```cpp
int sure_ms()
{
    return ayar_bul("sure")
        .and_then(saniye_oku)                                    // ayar yoksa çağrılmaz
        .transform([](int saniye) { return saniye * 1000; })     // saniye yoksa çağrılmaz
        .value_or(5000);
}
```

- **`transform(f)`**, değer varsa `f`'i onunla çağırır ve sonucu yeni bir
  `std::optional`'a koyar; `f` `void` ya da referans döndüremez. Değer yoksa `f`
  çağrılmaz, boş bir `std::optional` döner.
- **`and_then(f)`** da böyledir, ama `f`'in kendisi bir `std::optional` döndürmelidir;
  sonuç olduğu gibi döner. Yukarıda `and_then` yerine `transform` yazılsaydı sonuç
  `std::optional<std::optional<int>>` olurdu.
- **`or_else(f)`** tersini yapar: değer varsa `std::optional` olduğu gibi döner, yoksa `f`
  argümansız çağrılır. `f` aynı türden bir `std::optional` döndürmelidir; örneğin ayarı
  ikinci bir kaynakta arayabilir.

Standart bunlara *monadic* işlemler der. Ortak yanları, verilen fonksiyonun değerin
bulunup bulunmamasına göre çağrılması ve sonucun yine bir sarmalayıcı olmasıdır. Çağrılar
bu sayede art arda yazılabilir.

> **Standart Notu — C++23**
> **C++23 öncesi:** `std::optional`'da bu üç fonksiyon yoktur; adımlar ilk örnekteki gibi
> elle denetlenir.
> **C++23 ile:** Adımlar `and_then`, `transform` ve `or_else` ile zincirlenebilir.
