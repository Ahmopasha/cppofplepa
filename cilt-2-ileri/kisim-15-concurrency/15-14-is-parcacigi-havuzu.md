---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.14 İş parçacığı havuzu"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.14 İş parçacığı havuzu

Her görev için yeni bir iş parçacığı başlatmak maliyetlidir. **İş parçacığı havuzu**
*(thread pool)* belirli sayıda iş parçacığını baştan oluşturur. Görevler bir kuyruğa
konur; boşta olan bir iş parçacığı sıradaki görevi alıp çalıştırır. C++23 standart
kütüphanesinde hazır bir havuz yoktur, ama önceki alt bölümlerdeki araçlarla
(Kısım 15.2, 15.4 ve 15.7) kurulabilir:

```cpp
class Havuz {
public:
    explicit Havuz(unsigned adet)             // adet > 0 olmalı
    {
        for (unsigned i = 0; i < adet; ++i)
            isciler.emplace_back([this](std::stop_token dur) { calis(dur); });
    }

    template <typename F>
    std::future<void> ekle(F f)
    {
        std::packaged_task<void()> gorev{std::move(f)};
        std::future<void> sonuc = gorev.get_future();
        {
            std::lock_guard kilit{m};
            gorevler.push(std::move(gorev));
        }
        cv.notify_one();
        return sonuc;
    }

private:
    void calis(std::stop_token dur)
    {
        for (;;) {
            std::unique_lock kilit{m};
            if (!cv.wait(kilit, dur, [this] { return !gorevler.empty(); }))
                return;                       // durma istendi ve kuyruk boş
            std::packaged_task<void()> gorev = std::move(gorevler.front());
            gorevler.pop();
            kilit.unlock();
            gorev();                          // kilit bırakıldıktan sonra
        }
    }

    std::mutex m;
    std::condition_variable_any cv;
    std::queue<std::packaged_task<void()>> gorevler;
    std::vector<std::jthread> isciler;        // en son bildirilmeli
};
```

Havuz kullanılırken yalnızca görevler verilir:

```cpp
int main()
{
    std::vector<int> kare(8);
    Havuz havuz{std::max(1u, std::thread::hardware_concurrency())};
    std::vector<std::future<void>> sonuclar;

    for (int i = 0; i < 8; ++i)
        sonuclar.push_back(havuz.ekle([&kare, i] { kare[i] = i * i; }));

    for (auto& s : sonuclar)
        s.get();                              // görev bitene kadar bekler

    for (int k : kare)
        std::cout << k << ' ';                // 0 1 4 9 16 25 36 49
}
```

Her görev `kare`'nin ayrı bir öğesine yazdığı ve `main`'in `kare`'yi okuması `get`
çağrıları sayesinde görevlerden sonraya sıralandığı için *data race* yoktur. Görevlerin
referansla kullandığı nesneler havuzdan önce tanımlanmalıdır (Kısım 15.2).
`hardware_concurrency()` 0 döndürebildiğinden (Kısım 15.2) ve iş parçacığı olmayan
havuzda görevler hiç çalışmayacağından en az bir iş parçacığı istenir.

Tasarımın dört noktası önemlidir.

**Bekleme, durma isteğiyle de biter.** `std::condition_variable` (Kısım 15.4) yalnızca
`std::unique_lock<std::mutex>` ile, `std::condition_variable_any` ise başka kilit
türleriyle de çalışır. `std::condition_variable_any`'nin `wait` fonksiyonu, C++20'den
itibaren, `std::condition_variable`'ınkinden farklı olarak bir `std::stop_token` da
alabilir. Durma istendiğinde bekleme sona erer ve `wait` yüklemin değerini döndürür.
Kuyrukta görev varsa bu değer `true`'dur; havuz bu yüzden kuyruktaki görevleri bitirmeden
kapanmaz.

**Görev, kilit bırakıldıktan sonra çalıştırılır.** Kilit görev boyunca tutulsaydı aynı
anda yalnızca bir görev çalışabilirdi.

**`isciler` en son bildirilir.** Veri elemanları bildirim sırasının tersine yok edilir;
böylece kuyruk ve mutex, onları kullanan iş parçacıkları bittikten sonra yok edilir.

**Görevin gönderdiği hata havuzu etkilemez.** `std::packaged_task` hatayı saklar;
`std::future` nesnesinin `get` fonksiyonu onu yeniden gönderir. `get` çağrılmazsa
görevin hatası fark edilmeden kaybolur.

Bir görev, aynı havuza eklediği başka bir görevin bitmesini beklememelidir. Bütün iş
parçacıkları böyle beklerse kuyruktaki görevleri çalıştıracak iş parçacığı kalmaz:
*deadlock* (Kısım 15.3) oluşur.
