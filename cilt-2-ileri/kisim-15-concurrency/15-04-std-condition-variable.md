---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.4 `std::condition_variable`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.4 `std::condition_variable`

Bir iş parçacığının, belirli bir koşul sağlanana kadar beklemesini sağlar. Meşgul bekleme
*(busy wait)* yerine iş parçacığı uyutulur.

```cpp
#include <condition_variable>

std::mutex m;
std::condition_variable cv;
bool hazir = false;

void bekleyen()
{
    std::unique_lock kilit{m};
    cv.wait(kilit, [] { return hazir; });      // koşullu bekleme
    // hazir artık true ve kilit elimizde
}

void bildiren()
{
    { std::lock_guard kilit{m}; hazir = true; }
    cv.notify_one();
}
```

Bir işi, kilit altında denetlenen bir koşul sağlanana kadar iş parçacığını bloklayarak
bekletip ondan sonra yapmaya **guarded suspension** denir; `bekleyen` bunun en yalın
örneğidir. Üç nokta önemlidir.

**`std::unique_lock` gerekir**, `std::lock_guard` yetmez; `wait` çağrısı kilidi geçici
olarak bırakır ve uyandığında yeniden alır.

**Koşul yüklemi yazılmalıdır.** Yüklemsiz `wait`, bir bildirim gelmeden de uyanıp
dönebilir: buna **yalancı uyanma** *(spurious wakeup)* denir. Ayrıca bildirim, bekleme
başlamadan önce gelmiş olabilir. Yüklemli biçim `while (!pred()) wait(lock);` ile
eşdeğerdir: koşulu beklemeden önce ve her uyanışta yeniden denetler. Yüklemsiz biçim ancak
böyle bir döngünün içinde doğru kullanılır.

**Koşulu değiştiren kod kilit altında olmalıdır**, aksi hâlde bildirim kaçırılabilir.
Koşul atomik değilse, bekleyenin okumasıyla arasında *happens-before* ilişkisi
(Kısım 15.1) kurulmayan kilitsiz bir yazma ayrıca *data race*'tir, yani tanımsız
davranıştır.

`notify_one` bir bekleyeni, `notify_all` hepsini uyandırır.
