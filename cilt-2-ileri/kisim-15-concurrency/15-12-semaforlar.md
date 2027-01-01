---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.12 Semaforlar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.12 Semaforlar

**Semafor** *(semaphore)*, içinde bir sayaç tutan senkronizasyon nesnesidir; sayaç, kalan
izinlerin sayısıdır. `acquire()` bir izin alır: sayaç sıfırdan büyükse onu bir azaltır,
sıfırsa bir izin verilene kadar bekler. `release()` sayacı bir artırır; izin bekleyen iş
parçacıkları varsa uyandırır.

C++20'de gelen `<semaphore>` başlığında bir sınıf şablonu ile onun bir tür eş ismi
vardır. `std::counting_semaphore` şablonun kendisidir: **sayaçlı semafor**
*(counting semaphore)*. `std::binary_semaphore` ise `std::counting_semaphore<1>`
demektir: **ikili semafor** *(binary semaphore)*.

### Aynı anda girenleri sınırlamak

`std::mutex`, **kritik bölgeye** *(critical section)*, yani paylaşılan bir kaynağı
kullandığı için aynı anda sınırlı sayıda iş parçacığının çalıştırması gereken koda, tek
bir iş parçacığı alır. Semaforla bu sayıyı siz belirlersiniz:

```cpp
#include <semaphore>

std::counting_semaphore<3> izin{3};      // başta üç izin var

void indir()
{
    izin.acquire();                      // izin kalmadıysa bekler
    // kritik bölge: aynı anda en çok üç iş parçacığı
    izin.release();
}

int main()
{
    std::vector<std::jthread> isler;
    for (int i = 0; i < 24; ++i)
        isler.emplace_back(indir);
}
```

Birden çok izinli semafor yalnızca içeridekilerin sayısını sınırlar, onları birbirine
karşı korumaz; ortak veriyi değiştiriyorlarsa ayrıca `std::mutex` ya da atomik işlem
gerekir.

İki `3`'ün anlamı farklıdır. Kurucu işlevin argümanı sayacın **başlangıç değeridir**;
sıfır da olabilir. Şablon argümanı ise sayacın en az hangi değere kadar çıkabilmesi
gerektiğini bildirir. Gerçekleme daha büyük bir üst sınır seçebilir; onu `max()` döndürür.
Başlangıç değeri en az 0, en çok `max()` olmalıdır; aksi tanımsız davranıştır. Şablon
argümanı yazılmazsa (`std::counting_semaphore<>`) varsayılan değer gerçeklemeye bağlıdır.

`release(n)` sayacı `n` artırır; `n` negatif olamaz. Başlangıç değeri üst sınır değildir:
fazladan bir `release()` çağrısı, sayacı `max()`'ın üstüne çıkarmıyorsa geçerlidir ve
kritik bölgeye bir iş parçacığı daha alır; bu sınırı aşan her çağrı ise tanımsız
davranıştır. Standart yalnızca şablon argümanı kadarını güvence altına alır; taşınabilir
kod sayacı bunun üstüne çıkarmamalıdır.

`acquire()` ile `release()` arasında hata gönderilirse izin geri verilmez. Bunu
`std::mutex`'teki gibi RAII önler (Cilt I, Kısım 18.6), ama `std::lock_guard` semaforla
kullanılamaz: semaforun `lock()` ve `unlock()` üyeleri yoktur. İzni sonlandırıcı işlevinde
geri veren küçük bir sınıfı kendiniz yazarsınız.

### Bir iş parçacığından ötekine haber vermek

`std::mutex`'i kim kilitlediyse o bırakmalıdır; başka bir iş parçacığının `unlock()`
çağırması tanımsız davranıştır. Semaforun ise sahibi yoktur: `release()`'i, hiç
`acquire()` çağırmamış bir iş parçacığı da çağırabilir. Bu yüzden sıfırdan başlayan bir
semafor, "veri hazır" haberini taşıyabilir:

```cpp
std::string veri;
std::binary_semaphore hazir{0};          // başta izin yok

void hazirla()
{
    veri = "hesap sonucu";
    hazir.release();                     // haber ver
}

void kullan()
{
    hazir.acquire();                     // haberi bekle
    std::cout << veri << '\n';           // hesap sonucu
}

int main()
{
    std::jthread t1{kullan};
    std::jthread t2{hazirla};
}
```

`release()`'ten önce yazılanları, onun verdiği izni alan iş parçacığı görür; `veri`
üzerinde *data race* yoktur. `hazirla` önce davranırsa haber kaybolmaz: sayaç bir olur ve
`acquire()` beklemeden döner. `std::condition_variable` ise bildirimi saklamaz; bu yüzden
yanında bir koşul ve bir `std::mutex` gerekir (Kısım 15.4). Her `release()` tek bir
`acquire()`'ı geçirir. İkili semaforda önceki haber alınmadan yeniden `release()`
çağrılmamalıdır; sayaç `max()`'ı aşarsa davranış tanımsızdır.

İki semaforla iki iş parçacığı sırayla çalıştırılabilir:

```cpp
std::binary_semaphore ping_sirasi{1};    // ping başlar
std::binary_semaphore pong_sirasi{0};

void ping()
{
    for (int i = 0; i < 100; ++i) {
        ping_sirasi.acquire();
        std::cout << "ping\n";
        pong_sirasi.release();           // sırayı pong'a ver
    }
}

void pong()
{
    for (int i = 0; i < 100; ++i) {
        pong_sirasi.acquire();
        std::cout << "pong\n";
        ping_sirasi.release();           // sırayı ping'e ver
    }
}
```

İki fonksiyon ayrı iş parçacıklarında çalıştırıldığında çıktı her zaman `ping`, `pong`,
`ping`, `pong` … sırasındadır.

### Beklemeden ya da süreyle denemek

Üç üye fonksiyon izni almayı dener ve sonucu `bool` olarak bildirir:

| Fonksiyon | Ne kadar bekler |
|---|---|
| `try_acquire()` | Hiç beklemez |
| `try_acquire_for(süre)` | İzin çıkmazsa, en az o süre geçene kadar |
| `try_acquire_until(zaman)` | İzin çıkmazsa, o zaman noktası geçene kadar |

İzin alındıysa `true` döner; `false` döndüyse izin alınmamıştır ve `release()`
çağrılmaz. `try_acquire()`, sayaç sıfırdan büyükken de `false` döndürebilir; standart
gerçeklemeye bu izni verir.

<!-- kod-baglam
std::counting_semaphore<3> izin{3};
-->
```cpp
using namespace std::chrono_literals;

if (izin.try_acquire_for(100ms)) {
    // kritik bölge
    izin.release();
}
else {
    // 100 ms içinde izin alınamadı
}
```
