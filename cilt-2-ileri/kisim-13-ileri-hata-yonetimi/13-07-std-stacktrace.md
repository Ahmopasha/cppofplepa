---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.7 `std::stacktrace`"
kaynak: "derleyen (ders notlarında yok)"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 13.7 `std::stacktrace`

`std::source_location` (Cilt I, Kısım 7.5) tek bir yeri gösterir. Oraya hangi çağrılarla
gelindiğini ise *stack trace* gösterir: o anda sürmekte olan fonksiyon çağrılarının
listesi. C++23'te gelen `std::stacktrace` (`<stacktrace>`) bu listeyi tutar; `static` üye
fonksiyonu `current()`, çağrıldığı iş parçacığının listesini döndürür:

```cpp
#include <iostream>
#include <stacktrace>

void denetle(int n)
{
    if (n < 0)
        std::cout << std::stacktrace::current() << '\n';
}

void hesapla(int n) { denetle(n - 10); }

int main()
{
    hesapla(3);            // örneğin denetle, hesapla ve main satırları yazılır
}
```

Liste en içteki çağrıdan dışa doğru sıralanır: ilk kayıt `current()`'ın çağrıldığı yeri,
son kayıt iş parçacığının ilk fonksiyonunu gösterir. `main`'den önce çalışan başlatma kodu
da listede yer alabilir. Her kayıt bir `std::stacktrace_entry` nesnesidir:

```cpp
for (const std::stacktrace_entry& kayit : std::stacktrace::current())
    std::cout << kayit.description() << " | " << kayit.source_file() << ':'
              << kayit.source_line() << '\n';
```

**Listenin eksiksiz olduğuna güvenmeyin.** Standart yalnızca yaklaşık bir gösterim ister:
bir çağrı listede görünmeyebilir. `description()` yazısının biçimi belirtilmemiştir, yazı
boş da olabilir; dosya bilinmiyorsa `source_file()` boş yazı, satır bilinmiyorsa
`source_line()` 0 döndürür. Liste hiç alınamazsa `current()` hata göndermez, boş bir
nesne döndürür. *Stack trace* bu yüzden programın kararlarında değil, hata ayıklarken ve
günlük tutarken kullanılır.

### Hatanın gönderildiği yeri saklamak

`catch` bloğuna gelindiğinde yığın geri sarılmıştır (Cilt I, Kısım 18.5); orada alınan
liste hatanın gönderildiği yeri göstermez. Liste, hata nesnesi oluşturulurken alınıp
nesnenin içinde saklanır:

```cpp
class IzliHata : public std::runtime_error {
public:
    explicit IzliHata(const std::string& mesaj,
                      std::stacktrace iz = std::stacktrace::current())
        : std::runtime_error{mesaj}, iz_{std::move(iz)} { }

    const std::stacktrace& iz() const noexcept { return iz_; }

private:
    std::stacktrace iz_;
};

void dosya_ac(const std::string& ad)
{
    throw IzliHata{ad + " açılamadı"};       // liste burada, dosya_ac'ta alınır
}

void calistir()
{
    try {
        dosya_ac("ayarlar.txt");
    }
    catch (const IzliHata& ex) {
        std::cerr << ex.what() << '\n' << ex.iz() << '\n';
    }
}
```

`current()` burada `std::source_location`'daki gibi varsayılan argümandır: kurucu işlevin
içinde değil, onu çağıran `dosya_ac`'ta değerlendirilir. Bir fonksiyon listeyi kendi
gövdesinde alıyor ama kendisinin görünmesini istemiyorsa `current(1)` yazar; argüman, en
içten kaç kaydın atlanacağını belirtir.

`std::stacktrace`'i, dolayısıyla `IzliHata`'yı kopyalamak bellek ayırabilir ve hata
gönderebilir. Bu yüzden nesneyi örnekteki gibi referansla yakalayın: değerle yakalarken
kopyalama hata gönderirse program sonlanır.

Kayıtların açıklamasını, dosyasını ve satırını sorgulamak ağır bir işlem olabilir;
`IzliHata` bu yüzden hazır bir yazı değil, listenin kendisini saklar. Listeyi sık çalışan
bir kodda almadan önce maliyetini ölçün.

> **Standart Notu — C++23**
> **C++23 öncesi:** Standart kütüphanede sürmekte olan çağrıların listesini almanın bir
> yolu yoktur.
> **C++23 ile:** `<stacktrace>` başlık dosyası ve `std::stacktrace` eklendi.
