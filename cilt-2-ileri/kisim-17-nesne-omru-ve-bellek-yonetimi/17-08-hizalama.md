---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.8 Hizalama"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.8 Hizalama

Her türün, nesnelerinin bellekte hangi adreslerde durabileceğini belirleyen bir
**hizalama** *(alignment)* değeri vardır. Adres, bu değerin katı olmak zorundadır.

`alignof` operatörü bir türün hizalamasını verir:

```cpp
alignof(char);        // 1
alignof(int);         // gerçeklemeye bağlı
alignof(double);      // gerçeklemeye bağlı
```

Bir sınıfın hizalaması, en az, statik olmayan veri elemanlarının ve taban sınıflarının en
katı hizalamalısınınki kadardır. Bit alanları ve referans türündeki elemanlar bu alt
sınırın dışındadır: bit alanlarının hizalaması gerçeklemeye bağlıdır, bir referansın yer
kaplayıp kaplamadığı ise belirtilmemiştir. Derleyici, elemanlar arasına ve nesnenin sonuna
gerektiğinde **dolgu** *(padding)* ekler; bu yüzden `sizeof`, elemanların boyutları
toplamından büyük olabilir.

`alignas` belirteci, hizalamayı artırmak için kullanılır:

```cpp
alignas(16) int dizi[4];              // 16 baytlık sınıra hizalı
alignas(std::max_align_t) char t[64]; // her skaler tür için uygun hizalama
```

16, `alignof(std::max_align_t)`'den büyükse bir **genişletilmiş hizalama**
*(extended alignment)* olur; desteklenip desteklenmediği gerçeklemeye bağlıdır.

Yalnızca **artırabilirsiniz**: bir bildirimdeki `alignas`'ların birlikte istediği
hizalama, hiçbiri yazılmasaydı gerekecek olandan küçükse sentaks hatasıdır.
`alignas(0)`'ın etkisi yoktur.

Başlıca iki kullanım alanı vardır.

**Ham tampon üzerinde nesne oluşturmak.** Kısım 17.3'teki `placement new` örneğinde tampon
`alignas(Myclass)` ile bildirilmişti; onsuz, nesne için uygun olmayan bir adrese
yerleştirme yapılabilir ve sonuç tanımsız davranıştır.

```cpp
alignas(Myclass) unsigned char tampon[sizeof(Myclass)];
Myclass* p = new (tampon) Myclass{10};
```

**Değişkenleri ayrı önbellek satırlarına koymak.** *Concurrent* kodda, farklı iş
parçacıklarının sık yazdığı iki değişken aynı **önbellek satırına** *(cache line)*
düşerse, mantıksal olarak bağımsız oldukları hâlde birbirlerini yavaşlatırlar. Buna
**yanlış paylaşım** *(false sharing)* denir.

```cpp
struct Sayaclar {
    alignas(std::hardware_destructive_interference_size) std::atomic<int> a;
    alignas(std::hardware_destructive_interference_size) std::atomic<int> b;
};
```

`std::hardware_destructive_interference_size`, C++17 ile eklenen bir sabittir: farklı iş
parçacıklarının eriştiği iki nesnenin birbirini böyle yavaşlatmaması için aralarında
bulunması önerilen en küçük uzaklığı bildirir. Değeri gerçeklemeye bağlıdır.
