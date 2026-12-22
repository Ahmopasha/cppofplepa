---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.5 Fonksiyon try blokları"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 13.5 Fonksiyon try blokları

**Fonksiyon `try` bloğu** *(function-try-block)*, kurucu işlevde taban sınıf kısımlarının
ve veri elemanlarının ilk değer almasında oluşan hatayı, kurucu işlevin içinde yakalamanın
tek yoludur. Bu, **ilk değer verme listesinin** yanında sınıf içi ilk değerleri ve
ikisinde de ilk değeri belirtilmeyen alt nesneleri de kapsar; kurucu işlevin gövdesi de
bloğun içindedir. Sıradan bir `try` bloğu gövdenin içindedir ve alt nesnelerin ilk değer
almasını kapsamaz.

```cpp
class Myclass {
    std::vector<int> v;
public:
    Myclass(std::size_t n)
    try : v(n)                 // liste try'ın içinde
    {
        // gövde
    }
    catch (const std::bad_alloc&) {
        // v'nin ilk değer alması başarısız oldu
    }
};
```

Bir kısıtı vardır ve önemlidir: **kurucu işlevin `catch` bloğu hatayı yutamaz.** Blok
normal biterse hata otomatik olarak yeniden gönderilir. Sebep, nesnenin hayata
gelmemiş olmasıdır; hata yutulursa çağıran kodun elinde geçersiz bir nesne kalırdı
(bkz. Cilt I Kısım 18.9).

Bu yüzden kullanım alanı dardır: hatayı **dönüştürmek** veya günlüğe yazmak için
uygundur, düzeltmek için değil.
