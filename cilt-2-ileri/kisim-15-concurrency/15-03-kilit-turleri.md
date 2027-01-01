---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.3 Kilit türleri"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2027-01 (C++23)"
---

## 15.3 Kilit türleri

Standart kütüphane altı `mutex` türü sunar:

| Tür | Ne zaman |
|---|---|
| `std::mutex` | Varsayılan |
| `std::recursive_mutex` | Aynı iş parçacığı aynı kilidi birden fazla alabilmeli |
| `std::timed_mutex` | Kilit için zaman aşımı gerekiyor |
| `std::recursive_timed_mutex` | İkisi birden |
| `std::shared_mutex` | Çok okuyan, az yazan (C++17) |
| `std::shared_timed_mutex` | Çok okuyan, az yazan; zaman aşımıyla (C++14) |

`std::shared_mutex`, okuyucuların **aynı anda** girmesine izin verir; yazıcı ise kilidi
tek başına alır.

```cpp
std::shared_mutex m;

void oku()  { std::shared_lock kilit{m};       /* birden fazla okuyucu */ }
void yaz()  { std::unique_lock kilit{m};       /* tek yazıcı */ }
```

Kilit sarmalayıcıları da dörde ayrılır:

| Sarmalayıcı | Özelliği |
|------------------------|---------------------------------------------------------------|
| `std::lock_guard` | En basit; taşınamaz, ertelenemez |
| `std::unique_lock` | Taşınabilir, ertelenebilir, `std::condition_variable` ile çalışır |
| `std::scoped_lock` | **Birden fazla** kilidi *deadlock*'a yol açmadan alır (C++17) |
| `std::shared_lock` | Paylaşımlı erişim (C++14); paylaşımlı kilitlenebilen türlerle çalışır, ör. `std::shared_timed_mutex` (C++14) ve `std::shared_mutex` (C++17) |

### Deadlock

**Deadlock**, iş parçacıklarının birbirini, kimi zaman da tek bir iş parçacığının
kendisini beklediği için ilerleyememesidir. En sık görülen biçimi, iki kilidin ters
sırada alınmasıdır:

```cpp
class Tampon {
    std::vector<char> veri;
    std::mutex m;
public:
    explicit Tampon(std::size_t n) : veri(n) { }

    void degistir(Tampon& diger)
    {
        if (this == &diger)
            return;
        std::lock_guard k1{m};
        std::lock_guard k2{diger.m};        // deadlock olabilir
        veri.swap(diger.veri);
    }
};
```

Bir iş parçacığı `x.degistir(y)`, öteki aynı anda `y.degistir(x)` çağırırsa ilki `x`'in,
ikincisi `y`'nin kilidini alabilir. Bundan sonra her biri ötekinin tuttuğu kilidi bekler;
ikisi de sonsuza kadar bekler.

`std::scoped_lock` bütün kilitleri birlikte alarak bunu önler. `degistir`'deki iki satırın
yerine tek satır yazılır:

<!-- kod-baglam
struct Tampon { std::mutex m; } diger;
std::mutex m;
-->
```cpp
std::scoped_lock kilit{m, diger.m};         // yazılma sırası fark etmez
```

`std::scoped_lock` birden çok kilidi `std::lock` fonksiyonuyla alır. Standart,
`std::lock`'un kilitleri hangi sırayla deneyeceğini belirtmez, ama bu denemelerin
*deadlock*'a yol açmayacağını garanti eder. Garanti, **aynı çağrıda alınan kilitler**
içindir. İş parçacığı başka bir kilidi zaten tutuyorken yenisini alıyorsa ters sıra sorunu
geri gelebilir; bu durumda kilitler programın her yerinde aynı sırayla alınmalıdır. Aynı
`std::mutex`'i listeye iki kez yazmak ise tanımsız davranıştır; `this == &diger` denetimi
bu yüzden gereklidir.

`std::lock` yalnızca kilitleri alır, bırakmayı üstlenmez. Doğrudan kullanıldığında
bırakma işi bir sarmalayıcıya verilir. Bunun yaygın iki yolu vardır:

<!-- kod-baglam
std::mutex m1, m2;
-->
```cpp
void once_al()
{
    std::lock(m1, m2);
    std::lock_guard k1{m1, std::adopt_lock};    // zaten alınmış kilidi üstlenir
    std::lock_guard k2{m2, std::adopt_lock};
}

void sonra_al()
{
    std::unique_lock k1{m1, std::defer_lock};   // kilidi almadan kurulur
    std::unique_lock k2{m2, std::defer_lock};
    std::lock(k1, k2);
}
```

> **Standart Notu — C++17**
> **C++17 öncesi:** Birden çok kilit `std::lock` ile alınır, her biri için
> `std::adopt_lock` ile ayrı bir `std::lock_guard` kurulurdu.
> **C++17 ile:** `std::scoped_lock kilit{m1, m2};` ikisini birden yapar.
> **Neden değişti:** İki adımlı yazım, tek kilitli duruma göre daha karmaşıktı; bu
> yüzden kodda sık sık *deadlock*'a açık biçimde ayrı ayrı alınan kilitlere ya da hata
> gönderildiğinde kilidi bırakmayan elle `unlock` çağrılarına rastlanıyordu (P0156R2).

> **C++17'den itibaren `std::lock_guard` yerine `std::scoped_lock` kullanın.** Tek kilitle
> de çalışır; ikinci bir kilit gerektiğinde sarmalayıcıyı değiştirmeden onu listeye
> eklersiniz. Argümansız `std::scoped_lock kilit;` satırı da derlenir, ama hiçbir şeyi
> kilitlemez.

### Livelock

**Livelock**'ta iş parçacıkları bloklanmaz, ama sürekli birbirlerine yer verdikleri için
hiçbiri işini yapamaz. Dar bir koridorda karşılaşan iki kişinin hep aynı yana çekilmesi
gibidir. Çoğu zaman *deadlock*'tan kaçınmak için elle yazılan "alamazsan bırak, yeniden
dene" döngüsünden doğar:

```cpp
std::mutex m1, m2;

void calis(std::mutex& ilk, std::mutex& ikinci)
{
    while (true) {
        std::lock_guard k1{ilk};
        if (ikinci.try_lock()) {
            std::lock_guard k2{ikinci, std::adopt_lock};
            // iki kilit de alındı; işi yap
            return;
        }
    }                                       // alınamadı: ilk bırakılır, yeniden denenir
}
```

Bir iş parçacığı `calis(m1, m2)`, öteki `calis(m2, m1)` çağırırsa her biri ilk kilidini
alıp ötekinin elindekini deneyebilir; ikisi de başaramaz, kilidini bırakır ve aynı şeyi
yineler. Döngü zamanlama değişince kendiliğinden çözülebilir, ama bunun ne kadar süreceği
bilinemez; bu arada iki iş parçacığı da işlemciyi boşuna çalıştırır.

Kesin çözüm, kilitleri her yerde aynı sırayla almaktır: iş parçacıklarından biri ötekini
bekler, geri çekilmek ve yeniden denemek gerekmez. Sıra, `calis`'teki gibi çağıranlara
bağlıysa ve iki kilit aynı yerde alınıyorsa, elle döngü yazmak yerine önceki başlıktaki
`std::scoped_lock` kullanılır; standart onun *deadlock*'a yol açmayacağını güvence altına
alır. Bu güvence yalnızca *deadlock* içindir; kilitlerin hangi yöntemle alınacağı
standartta belirtilmemiştir. Bir kilit alınamadığında yeniden denemek zorunluysa
denemelerin arasına rastgele uzunlukta bir bekleme koymak *livelock* olasılığını azaltır,
ama sıfırlamaz; bekleme, ilk kilit bırakıldıktan sonra, yani `k1`'in kapsamı dışında
yapılmalıdır.

### `std::recursive_mutex`

Bir iş parçacığının zaten tuttuğu `std::mutex`'i yeniden almaya çalışması tanımsız
davranıştır (Cilt I, Kısım 27.3); standardın bir notu, programın böyle *deadlock*'a
girebileceğini belirtir. Bu genellikle, kilidi alan bir üye fonksiyon kilidi alan başka
bir üye fonksiyonu çağırdığında olur. `std::recursive_mutex`, kilidi tutan iş parçacığının
onu yeniden almasına izin verir:

```cpp
class Veritabani {
    std::recursive_mutex m;
    int tablo = 0, satir = 0;
public:
    void tablo_olustur() { std::scoped_lock kilit{m}; ++tablo; }
    void satir_ekle()    { std::scoped_lock kilit{m}; ++satir; }

    void olustur_ve_ekle()
    {
        std::scoped_lock kilit{m};
        tablo_olustur();                    // aynı kilit yeniden alınır
        satir_ekle();
    }
};
```

Kilit kaç kez alındıysa o kadar bırakılmalıdır; başka bir iş parçacığı onu ancak hepsi
bırakıldıktan sonra alabilir. Bir iş parçacığının kilidi kaç kez alabileceği
belirtilmemiştir; sınır aşılırsa `lock()` `std::system_error` türünden bir hata gönderir.

Çoğu zaman `std::mutex` ile daha yalın bir çözüm vardır: kilidi yalnızca `public`
fonksiyonlar alır; işi, kilidin zaten alındığını varsayan `private` fonksiyonlar yapar.
`public` fonksiyonlar birbirini değil, bu `private` fonksiyonları çağırır. Böylece hangi
fonksiyonun kilit alınmışken çalıştığı koddan anlaşılır; kilit yeniden alınabildiğinde
ise içteki fonksiyon, dıştakinin yarım bıraktığı bir durumu fark etmeden görebilir.

### `std::timed_mutex`

Kilidi sınırsız beklemek istemiyorsanız `std::timed_mutex` kullanılır.
`try_lock_for` verilen süre dolana kadar, `try_lock_until` verilen zaman noktasına kadar
dener; ikisi de kilidin alınıp alınmadığını `bool` olarak döndürür. `std::unique_lock`'un
süre alan kurucu işlevi `try_lock_for`'u çağırır; kilidin alınıp alınmadığı nesnenin
`bool`'a dönüşümüyle sınanır:

```cpp
std::timed_mutex m;

bool dene()
{
    using namespace std::chrono_literals;
    std::unique_lock kilit{m, 50ms};
    if (!kilit)
        return false;                       // 50 ms içinde alınamadı
    // paylaşılan veriyle çalış
    return true;
}                                           // alındıysa burada bırakılır
```

Olumsuz sonuç, kilidin o sırada başkasında olduğunu kanıtlamaz: standart, kilit boşken de
alınacağını garanti etmez. Verilen süre kesin bir üst sınır değildir; çağrı biraz daha
geç dönebilir.
