---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.12 Kap deyimleri"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 14.12 Kap deyimleri

Kaplarla çalışırken yinelenen kısa kalıplara **kap deyimleri** *(container idioms)* denir.
Üçü Cilt I'de anlatıldı:

| Deyim | Yeri |
|---|---|
| *Remove-erase* | Cilt I, Kısım 23.7 |
| Art arda gelen eşit elemanları silmek (`std::unique` ve `erase`) | Cilt I, Kısım 23.19 |
| Vektörü sıralı tutarak eklemek (`std::lower_bound` ve `insert`) | Cilt I, Kısım 23.21 |

### Son elemanla değiştirip silmek

`std::vector`'ün `erase` fonksiyonu, silinen elemanın arkasındaki bütün elemanları birer
konum öne taşır. Elemanların sırası önemli değilse buna gerek yoktur: son eleman silinecek
elemanın yerine taşınır, sonra `pop_back` çağrılır.

```cpp
template<typename T>
void sirasiz_sil(std::vector<T>& v, std::size_t i)      // i < v.size() olmalı
{
    if (i + 1 != v.size())
        v[i] = std::move(v.back());
    v.pop_back();
}
```

`v` vektöründe `3 6 8 9 5` varken `sirasiz_sil(v, 1)` çağrılırsa `3 5 8 9` kalır.
Yapılan iş, elemanın yerinden bağımsız olarak en çok bir taşıma ataması ve bir yok
etmedir. `if`, son eleman silinirken *self-move assignment*'ı (Kısım 2.5) önler.

### Sıralı birleşik kaptan aralık silmek

Sıralı birleşik kapların `erase` fonksiyonu iki iteratör de alır. Sınırlar `lower_bound`
ve `upper_bound` ile bulunur (Cilt I, Kısım 23.13):

```cpp
std::set<int> k{3, 4, 7, 8, 9, 12, 23, 45};

k.erase(k.lower_bound(7), k.upper_bound(12));       // 7 ile 12 arası; k: 3 4 23 45
k.erase(k.begin(), k.lower_bound(23));              // 23'ten küçükler; k: 23 45
```

Verilen değerlerin kapta bulunması gerekmez. Alt sınır üst sınırdan büyük verilirse iki
iteratör geçerli bir aralık oluşturmayabilir; bu durumda davranış tanımsızdır.

### Dosyanın tamamını yazıya okumak

```cpp
std::string dosyayi_oku(const std::string& ad)
{
    std::ifstream dosya{ad, std::ios::binary};
    if (!dosya)
        throw std::runtime_error{"dosya açılamadı: " + ad};
    std::istreambuf_iterator<char> bas{dosya};
    std::istreambuf_iterator<char> son;             // akımın sonu
    return std::string(bas, son);
}
```

`std::istreambuf_iterator` (`<iterator>`), akımın karakterlerini biçimsiz (Cilt I,
Kısım 26.9) olarak tek tek veren bir girdi iteratörüdür; boşluklar ve satır sonları
atlanmaz. Varsayılan kurucu işleviyle oluşturulanı akımın sonunu temsil eder.
`std::string`'in iki iteratör alan kurucu işlevi aradaki bütün karakterleri kopyalar.
Yazma yönündeki karşılığı, karakterleri çıktı akımına art arda yazan
`std::ostreambuf_iterator`'dır.
