---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.9 `std::expected`"
kaynak: "derleyen (ders notlarında yok)"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 11.9 `std::expected`

`std::optional` değerin olmadığını bildirir, nedenini bildirmez. C++23'te gelen
`std::expected<T, E>` (`<expected>`) ya `T` türünden bir **değer** ya da `E` türünden bir
**hata bilgisi** tutar. Kısım 11.4'teki `saniye_oku` onunla başarısızlığın nedenini de
döndürür:

```cpp
#include <expected>

enum class AyarHatasi { bulunamadi, sayi_degil, cok_buyuk };

std::expected<int, AyarHatasi> saniye_oku(const std::string& yazi)
{
    if (yazi.empty())
        return std::unexpected{AyarHatasi::sayi_degil};

    int sonuc = 0;
    for (char c : yazi) {
        if (c < '0' || c > '9')
            return std::unexpected{AyarHatasi::sayi_degil};
        sonuc = sonuc * 10 + (c - '0');
        if (sonuc > 600)
            return std::unexpected{AyarHatasi::cok_buyuk};
    }
    return sonuc;
}
```

Değer doğrudan döndürülür, hata bilgisi `std::unexpected` ile sarılır. Hangisinin
döndürüldüğü böylece `T` ile `E` aynı tür olduğunda da bellidir.

Arayüzü `std::optional`'ınkine benzer:

<!-- kod-baglam
enum class AyarHatasi { bulunamadi, sayi_degil, cok_buyuk };
std::expected<int, AyarHatasi> saniye_oku(const std::string& yazi);
-->
```cpp
auto s = saniye_oku("90");

if (s)
    std::cout << *s << " saniye\n";
else if (s.error() == AyarHatasi::cok_buyuk)
    std::cout << "süre çok uzun\n";

s.has_value();         // true
s.value();             // 90; değer yoksa std::bad_expected_access<AyarHatasi> gönderir
s.value_or(5);         // 90; değer yoksa 5
```

`*s` ve `s.error()` denetim yapmaz: değer yokken `*s`, değer varken `s.error()` yazmak
tanımsız davranıştır. `std::bad_expected_access<E>` nesnesi hata bilgisini de taşır; ona
`error()` ile erişilir. Değer ya da hata bilgisi nesnenin **içinde** tutulur, dinamik
bellek ayrılmaz. Boş bir `std::expected` yoktur: argümansız kurulan nesne, `T` buna izin
veriyorsa, `T{}` değerini tutar.

Döndürecek değeri olmayan ama başarısız olabilen bir fonksiyon `std::expected<void, E>`
döndürür; başarıyı `return {};` ile bildirir.

### Adımları birleştirmek

Kısım 11.4'teki `and_then`, `transform` ve `or_else` burada da vardır:

<!-- kod-baglam
enum class AyarHatasi { bulunamadi, sayi_degil, cok_buyuk };
std::expected<int, AyarHatasi> saniye_oku(const std::string& yazi);
-->
```cpp
std::expected<std::string, AyarHatasi> ayar_bul(const std::string& ad);
std::string mesaj(AyarHatasi hata);

std::expected<int, std::string> sure_ms()
{
    return ayar_bul("sure")
        .and_then(saniye_oku)
        .transform([](int saniye) { return saniye * 1000; })
        .transform_error(mesaj);
}
```

Bir adım başarısız olursa sonraki `and_then` ve `transform` çağrıları verilen fonksiyonu
çalıştırmaz; hata bilgisi zincirin sonuna taşınır. `std::optional`'dan başlıca farkları
şunlardır:

- `and_then`'e verilen fonksiyon, hata bilgisinin türü aynı olan bir `std::expected`
  döndürmelidir. Yukarıda `ayar_bul` ile `saniye_oku` bu yüzden aynı `AyarHatasi`'nı
  kullanır.
- `or_else`'e verilen fonksiyon hata bilgisini argüman olarak alır ve değerinin türü aynı
  olan bir `std::expected` döndürmelidir; hata bilgisinin türü değişebilir.
- `transform_error` değere dokunmaz, hata bilgisini dönüştürür. Örnekte `AyarHatasi`
  okunabilir bir mesaja çevrilir.
- `std::expected<void, E>`'de `and_then` ve `transform`, verilen fonksiyonu argümansız
  çağırır.
- `transform`'a verilen fonksiyon `void` da döndürebilir.

`or_else` bir başarısızlığı değere çevirebilir:

<!-- kod-baglam
enum class AyarHatasi { bulunamadi, sayi_degil, cok_buyuk };
std::expected<int, AyarHatasi> saniye_oku(const std::string& yazi);
std::string mesaj(AyarHatasi hata);
-->
```cpp
std::expected<int, std::string> sinirli_sure(const std::string& yazi)
{
    return saniye_oku(yazi).or_else(
        [](AyarHatasi hata) -> std::expected<int, std::string> {
            if (hata == AyarHatasi::cok_buyuk)
                return 600;                          // başarısızlık yerine değer
            return std::unexpected{mesaj(hata)};     // hata bilgisi artık bir yazı
        });
}
```

### Hangisini seçmeli?

Değerin yokluğu tek başına yeterince açıksa, örneğin aranan bir öğe bulunamadıysa,
`std::optional` yeter. Nedenin de bilinmesi gerekiyorsa ve çağıran kod başarısızlığı
hemen ele alacaksa `std::expected` uygundur: başarısızlık olasılığı fonksiyonun geri dönüş
türünde görünür. Başarısızlık birkaç katman yukarıda ele alınacaksa ya da fonksiyonun geri
dönüş türü yoksa (kurucu işlevler gibi) hata göndermek daha uygundur (Cilt I, Kısım
18.1).

Gönderilen bir hata yakalanmazsa program sonlanır; döndürülen bir `std::expected`'e
bakılmazsa başarısızlık fark edilmez. Bu yüzden böyle fonksiyonları `[[nodiscard]]` ile
bildirin (Cilt I, Kısım 31.1); örneklerde kısalık için yazılmadı.

> **Standart Notu — C++23**
> **C++23 öncesi:** `<expected>` yoktur. Nedeni bildirmek isteyen fonksiyon hata gönderir
> ya da hata kodunu geri dönüş değeriyle veya bir çıkış parametresiyle döndürür (Cilt I,
> Kısım 18.1).
> **C++23 ile:** Değer ile hata bilgisi tek nesnede döndürülebilir.
