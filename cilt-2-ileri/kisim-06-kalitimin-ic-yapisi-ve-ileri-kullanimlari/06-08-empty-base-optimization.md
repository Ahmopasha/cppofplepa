---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.8 Empty Base Optimization"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 6.8 Empty Base Optimization

Statik olmayan veri elemanı bulunmayan bir sınıf ne işe yarar? Etiketleme, ilke sınıfı
(Kısım 14.8) ve derleme zamanı bilgisi taşıma için kullanılır.

Böyle bir sınıfın `sizeof` değeri sıfır olamaz; tam bir nesnenin ve sıradan bir veri
elemanının boyutu sıfırdan büyük olmalıdır. Ancak boş sınıf bir **taban sınıf** olarak
kullanıldığında ona yer ayrılmayabilir. Buna **empty base optimization** denir. Sanal
fonksiyonu ya da sanal tabanı (Kısım 6.11), boyutu sıfırdan büyük bir alt nesnesi ya da
uzunluğu sıfırdan büyük adsız bit alanı olan bir sınıf türünden alt nesnenin boyutu her
zaman sıfırdan büyüktür. Bunların dışında, boş sınıf **standart düzenli**
*(standard-layout)* bir sınıfsa taban alt nesnesinin boyutu sıfırdır; öteki boş sınıflarda
durum gerçeklemeye bağlıdır. Boş bir sınıfın standart düzenli olması için sanal fonksiyonu
ya da sanal tabanı olmamalı, aynı türden birden fazla taban alt nesnesi de bulunmamalıdır.

```cpp
struct Bos { };

struct Uye   { Bos b; int x; };     // b için en az bir bayt yer ayrılır
struct Taban : Bos { int x; };      // Bos alt nesnesinin boyutu sıfır
```

Standart kütüphane gerçeklemeleri, örneğin bellek ayırıcı ve karşılaştırıcı nesnelerini
kap sınıflarında tutarken bu tekniği sık kullanır; standart bunu istemez. Boş tabanın yer
harcamaması, `private` kalıtımın *composition*'a üstün geldiği üçüncü durumdur. C++20'den
itibaren veri elemanı da yer harcamayabilir (aşağıdaki kutu), ama sıfır boyut güvencesi
yalnızca standart düzenli boş taban sınıf için vardır.

> **Standart Notu — C++20**
> **C++20 öncesi:** Boş bir nesneyi yer harcamadan saklamanın yolu, onu taban sınıf
> yapmaktı.
> **C++20 ile:** Statik olmayan veri elemanına `[[no_unique_address]]` yazılabilir:
> `struct Uye { [[no_unique_address]] Bos b; int x; };`. Eleman sıfır boyutlu olabilir;
> o zaman başka bir elemanla ya da taban sınıf alt nesnesiyle, türleri farklıysa, aynı
> adresi paylaşabilir. Sıfır boyutlu olup olmadığı gerçeklemeye bağlıdır.
> **Neden değişti:** Taban sınıf yolu `final` sınıflarda kullanılamaz, taban sınıf
> erişilemez olsa bile üye adları türemiş sınıfı kullanan koda karışır ve doğal olarak
> veri elemanı olacak bir durumu taban sınıfa taşımayı gerektirir.
