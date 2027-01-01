---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.8 Atomik işlemler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.8 Atomik işlemler

Cilt I Kısım 27.2'de anlatılan *data race*'ten `std::mutex` kullanmadan kaçınmanın
yollarından biridir. Atomik bir işlem bölünemez; yarım görülemez.

```cpp
#include <atomic>

std::atomic<int> sayac{0};

void artir() { ++sayac; }        // kilit gerekmez
```

`std::atomic<T>` bir sınıf şablonudur. Temel işlemleri: `load`, `store`, `exchange`,
`compare_exchange_weak` ve `compare_exchange_strong`.

`is_lock_free()` üye fonksiyonu, nesnenin atomik işlemlerinin **kilitsiz** *(lock-free)*
olup olmadığını bildirir. `is_always_lock_free` (C++17) ise türün işlemlerinin her zaman
kilitsiz olup olmadığını derleme zamanında bildirir; değeri `true` ise `is_lock_free()` de
`true` döner. Kilitsiz olmayan işlemler bloklayabilir. İşlemleri kilitsiz olmayan bir
atomik tür de *data race*'i önler; standart performans hakkında bir şey söylemez.

C++20'ye kadar **her zaman kilitsiz olma garantisi veren** tek tür `std::atomic_flag`'ti.
C++20'den beri **barındırılan** *(hosted)*, yani standart kütüphanenin tamamını sunan
gerçeklemelerde `std::atomic_signed_lock_free` ve `std::atomic_unsigned_lock_free` tür eş
isimleri de her zaman kilitsizdir. `std::atomic_flag`'in işlemleri `test_and_set` ve
`clear`'dı; C++20 `test`, `wait`, `notify_one` ve `notify_all`'ı ekledi. İlkel bir kilit
kurmaya yeter.

### Bellek sıralaması

Atomik işlemlerin üye fonksiyon biçimleri bir `std::memory_order` değeri alabilir;
operatör biçimleri (`=`, `++`, `T`'ye dönüşüm) her zaman varsayılanı kullanır. Varsayılan
`std::memory_order::seq_cst`'dir (Kısım 15.1).

| Sıralama | Ne garantiler |
|-------------------------|--------------------------------------------------------------|
| `std::memory_order::seq_cst` | Bütün `std::memory_order::seq_cst` işlemleri için tek bir toplam sıra; en güçlü |
| `std::memory_order::acquire` / `std::memory_order::release` / `std::memory_order::acq_rel` | `std::memory_order::release` işlemiyle, onun yazdığı değeri okuyan `std::memory_order::acquire` işlemi arasında sıralama (*synchronizes-with*, Kısım 15.1); `std::memory_order::acq_rel` okuyup yazan işlemlerde ikisini birden yapar. Eşleşen yazma ve okuma için yeterlidir; farklı atomik nesnelerdeki işlemler arasında tek bir toplam sıra kurmaz |
| `std::memory_order::relaxed` | Yalnızca atomiklik; başka verilere sıralama getirmez, ama aynı atomik nesne üzerindeki değişikliklerin tek bir sırası yine vardır |

Altıncı değer `std::memory_order::consume`'dur; standart bir notta onun yerine
`std::memory_order::acquire` kullanılmasını önerir.

> **Varsayılanı değiştirmeyin.** Gevşetilmiş sıralamalar yalnızca ölçümle kanıtlanmış bir
> darboğaz varsa ve modelin tamamı anlaşılmışsa kullanılır. Yanlış kullanımı, test
> ortamında hiç ortaya çıkmayan hatalar üretir.

Sayaç artırma gibi bağımsız işlemlerde `std::memory_order::relaxed` güvenlidir; bayrak ve
kilit kurulumunda `std::memory_order::acquire`/`std::memory_order::release` gerekir.

### `std::atomic<std::shared_ptr>`

Aynı kaynağı paylaşan ayrı `std::shared_ptr` nesneleri, farklı iş parçacıklarında
senkronizasyonsuz kopyalanabilir, atanabilir ve yok edilebilir.
**Aynı `std::shared_ptr` nesnesine** bir iş parçacığı yazarken bir başkası erişiyorsa
*data race* oluşur. C++20'de `std::shared_ptr` ve `std::weak_ptr` için gelen `std::atomic`
özelleştirmeleri (`<memory>`) bunu önler:

```cpp
struct Ayar {
    std::string sunucu = "yerel";
    int bekleme = 30;
};

std::atomic<std::shared_ptr<const Ayar>> ayar{std::make_shared<const Ayar>()};

void kullan()
{
    std::shared_ptr<const Ayar> a = ayar.load();     // a yaşadıkça nesne de yaşar
    std::cout << a->sunucu << ' ' << a->bekleme << '\n';
}

void degistir()
{
    ayar.store(std::make_shared<const Ayar>(Ayar{"uzak", 60}));
}
```

`kullan`, `load`'u bir kez çağırıp dönen kopyayla çalıştığı için ya eski ayarı ya da yeni
ayarı görür, ikisinin karışımını görmez. **Atomik olan yalnızca göstericidir**;
gösterdiği nesne korunmaz. Burada nesne `const` olduğu ve hiç değiştirilmediği için
ayrıca kilit gerekmez. İşlemlerin kilitsiz olup olmadığı gerçeklemeye bağlıdır ve
`is_lock_free()` ile sorgulanabilir.
