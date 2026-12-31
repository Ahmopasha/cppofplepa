---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.4 Kaplar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.4 Kaplar

Üç ana grup vardır: **sıralı kaplar** *(sequence containers)*, **birleşik kaplar**
*(associative containers)* ve **sırasız birleşik kaplar**
*(unordered associative containers)*. Sıralı kaplarda elemanlar konuldukları düzende
durur; birleşik kaplar elemanları anahtarlarına göre dizer, sırasız birleşik kaplar
dizmez.

### Sıralı kaplar

| Kap | Yapısı | Güçlü olduğu yer |
|---|---|---|
| `std::vector` | Dinamik dizi | Sona ekleme, indisle erişim |
| `std::deque` | Parçalı dinamik dizi | Başa ve sona ekleme |
| `std::list` | Çift yönlü bağlı liste | Ortadan ekleme/silme |
| `std::forward_list` | Tek yönlü bağlı liste | Bellek kısıtlı durumlar |
| `std::array` | Sabit boyutlu dizi | Boyutu derleme zamanında bilinen veriler |

> **Varsayılan tercihiniz `std::vector` olsun.** Elemanları bellekte bitişik durur; bu
> yerleşimde dolaşırken işlemci önbelleğinden iyi yararlanılır. (`std::array` de
> bitişiktir, ama eleman sayısı değişmez.) `std::list`'in "ortadan ekleme hızlıdır"
> avantajı, pratikte o konuma ulaşmak için gereken dolaşma yüzünden çoğu zaman kaybolur.

### Birleşik kaplar

Elemanları anahtarlarına göre, varsayılan olarak küçükten büyüğe dizili tutar; arama
logaritmik zamandadır.

| Kap | Tutar |
|---|---|
| `std::set` | Benzersiz anahtarlar |
| `std::multiset` | Tekrarlı anahtarlar |
| `std::map` | Benzersiz anahtar–değer çiftleri |
| `std::multimap` | Tekrarlı anahtar–değer çiftleri |

```cpp
std::map<std::string, int> yas;
yas["ahmet"] = 30;
yas.insert({"mehmet", 25});

if (auto it = yas.find("ahmet"); it != yas.end())
    std::cout << it->second;
```

`std::map` üzerinde `[]` operatörü, anahtar yoksa **onu oluşturur.** Yalnızca okumak
istiyorsanız `find` veya `at` kullanın.

### Sırasız birleşik kaplar

Aynı dört kabın **karma tablosuna** *(hash table)* dayanan sürümleridir:
`std::unordered_set`, `std::unordered_map`, `std::unordered_multiset`,
`std::unordered_multimap`. Bir elemanın yeri, anahtara uygulanan **karma fonksiyonunun**
*(hash function)* sonucuna göre belirlenir.

Arama ortalama sabit zamandadır ama elemanlar sıralı değildir. Sıraya ihtiyacınız yoksa ve
anahtarlarınız karma fonksiyonu olan türlerdense bunları tercih edin.

### Kap uyumlandırıcıları

**Kap uyumlandırıcıları** *(container adaptors)*, mevcut kapların üzerine kurulur ve
farklı bir arayüz sunar. C++20'de üç tanedir: `std::stack`, `std::queue`,
`std::priority_queue`. Bu üçü kendi başlarına kap değildir; içeride bir kap kullanır ve
onun arayüzünü kısıtlarlar. C++23'ün ekledikleri Cilt II, Kısım 19'dadır.

### Hangi kabı seçmeli

Yukarıdaki tablolar kaptan yola çıkar; bu tablo ihtiyaçtan:

| İhtiyacınız | Seçin | Ayrıntısı |
|----------------------------------------|------------------------------------------|------------------|
| Aşağıdakilerin hiçbiri; sona ekleme ve indisle erişim de buraya girer | `std::vector` | Kısım 23.8 |
| Eleman sayısı derleme zamanında belli ve değişmiyor | `std::array` | Kısım 23.10 |
| Yalnızca sonda değil başta da sık ekleme ya da silme; `std::stack` ve `std::queue` yetmiyor | `std::deque` | Kısım 23.9 |
| Ortada, iteratörü elde olan konumlarda sık ekleme ve silme; indisle erişim gerekmiyor | `std::list`; bellek kısıtlıysa, tek yönlü dolaşma yetiyorsa ve ekleme ile silme hep eldeki konumun hemen sonrasında yapılıyorsa `std::forward_list` | Kısım 23.11, 23.12 |
| Anahtarla arama, her anahtar bir kez; anahtar sırası gerekli (örneğin sıralı dolaşma) ya da anahtarın karma fonksiyonu yok | `std::map`, yalnızca anahtar varsa `std::set` | Kısım 23.13, 23.14 |
| Anahtarla arama, her anahtar bir kez; sıra önemsiz ve anahtarın karma fonksiyonu var | `std::unordered_map`, yalnızca anahtar varsa `std::unordered_set` | Kısım 23.15 |
| Anahtarla arama, aynı anahtardan birden çok eleman | `std::multimap`, yalnızca anahtar varsa `std::multiset`; sıra önemsizse ve anahtarın karma fonksiyonu varsa `std::unordered_multimap`, yalnızca anahtar varsa `std::unordered_multiset` | Kısım 23.13, 23.14, 23.15 |
| Son eklenen eleman ilk çıkacak; elemanlar ayrıca dolaşılmayacak | `std::stack` | Kısım 23.16 |
| İlk eklenen eleman ilk çıkacak; elemanlar ayrıca dolaşılmayacak | `std::queue` | Kısım 23.16 |
| Her seferinde ölçüte göre en büyük eleman çıkacak; elemanlar ayrıca dolaşılmayacak | `std::priority_queue` | Kısım 23.16 |

Ekleme ya da silmeden sonra eldeki iteratörlerin ya da referans ve göstericilerin geçerli
kalması gerekiyorsa, seçtiğiniz sıralı, birleşik ya da sırasız birleşik kabı
Kısım 23.6'daki tablodan ayrıca denetleyin.
