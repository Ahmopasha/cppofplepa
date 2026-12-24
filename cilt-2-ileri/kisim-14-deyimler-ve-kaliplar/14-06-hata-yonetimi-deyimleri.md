---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.6 Hata yönetimi deyimleri"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 14.6 Hata yönetimi deyimleri

**Exception Tracker** *(construction tracker)*, kurucu işlevde hangi veri elemanı
kurulurken hata gönderildiğinin izlenmesini sağlar. Veri elemanlarının ilk değer
almasında oluşan hatayı fonksiyon `try` bloğu yakalar (Kısım 13.5), ama hangi elemanın
gönderdiğini söylemez; aynı türden birkaç eleman varsa hata nesnesinden de
anlaşılmayabilir. Bunun için kurulmakta olan eleman, kurucu işlevin bir parametresinde
tutulur:

```cpp
class Soket {
public:
    explicit Soket(const std::string& adres);     // açılamazsa hata gönderir
};

class Baglanti {
    enum class Adim { sunucu, yedek, govde };
    Soket sunucu;
    Soket yedek;
public:
    Baglanti(const std::string& s, const std::string& y, Adim adim = Adim::sunucu)
    try : sunucu((adim = Adim::sunucu, s)),
          yedek((adim = Adim::yedek, y))
    {
        adim = Adim::govde;
        // gövde
    }
    catch (const std::exception& h) {
        if (adim == Adim::sunucu)
            std::cerr << "sunucu: " << h.what() << '\n';
        else if (adim == Adim::yedek)
            std::cerr << "yedek: " << h.what() << '\n';
    }                                             // hata yeniden gönderilir
};
```

İçteki parantezler virgülü argüman ayıran işaret olmaktan çıkarıp operatör yapar: önce
soldaki atama yapılır, sonra sağdaki değer kurucu işleve verilir. `adim` bu yüzden her
elemandan hemen önce güncellenir; `catch` bloğuna gelindiğinde en son kurulmaya başlanan
elemanı gösterir. Gövdenin başındaki `adim = Adim::govde` ataması, gövdeden çıkan
hatanın `yedek`'e mal edilmesini önler. Hata gönderebilecek her elemanın ilk değeri bu
virgüllü biçimde yazılmalıdır; yoksa bir önceki adım bildirilir. Elemanın kurucu işlevine
parantez içinde birden çok argüman geçiriliyorsa argümanların hesaplanma sırası
belirtilmemiştir; atamadan önce hesaplanan bir argüman hata gönderirse yine önceki adım
bildirilir. Bilgi, nesnenin static olmayan bir veri elemanında tutulamaz, çünkü kurucu
işlevin fonksiyon `try` bloğuna ait `catch` bloğunda böyle bir elemana erişmek tanımsız
davranıştır. Parametre ise uygun yerdir: `catch` bloğundan erişilebilir ve her kurucu
işlev çağrısına özgüdür.

**Exception Dispatcher**, yakalama mantığını tek yerde toplar. Her `catch` zincirini
tekrarlamak yerine, hata bir fonksiyona devredilir:

<!-- kod-baglam
void riskli();
-->
```cpp
void isle()
{
    try { throw; }                        // yeniden gönder, burada yakala
    catch (const std::bad_alloc&)    { /* ... */ }
    catch (const std::logic_error&)  { /* ... */ }
}

// kullanım
try { riskli(); }
catch (...) { isle(); }
```

Parametresiz `throw;` işlenmekte olan hatayı yeniden gönderir; yazıldığı yerin bir `catch`
bloğu olması gerekmez. Bu yüzden bir `catch` bloğundan **çağrılan** bir fonksiyonun içinde
de çalışır; deyimin dayandığı nokta budur. İşlenmekte olan bir hata yokken çalışırsa
`std::terminate` çağrılır.
