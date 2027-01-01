---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.5 `std::future` ve `std::promise`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.5 `std::future` ve `std::promise`

İki iş parçacığı arasında **tek seferlik bir değer kanalı** kurar. `std::promise` yazan
taraftır, `std::future` okuyan.

```cpp
#include <future>
#include <thread>
#include <utility>

void uretici(std::promise<int> p)
{
    p.set_value(42);
}

int main()
{
    std::promise<int> p;
    std::future<int> f = p.get_future();

    std::jthread t{uretici, std::move(p)};

    int sonuc = f.get();      // değer gelene kadar bloklar
}
```

**Hata da bu kanaldan taşınır.** Üretici tarafta oluşan bir hata `set_exception` ile
saklanır ve `get()` çağrısında yeniden gönderilir. Bu, Kısım 13.4'teki
`std::exception_ptr` mekanizmasının hazır bir uygulamasıdır. Tek yol değildir:
`std::exception_ptr`, senkronizasyonla korunan sıradan bir değişkenle de başka bir iş
parçacığına aktarılabilir. `std::thread` ya da `std::jthread`'e verilen fonksiyondan
yakalanmadan kaçan hatada ise `std::terminate` çağrılır.

**`get()` yalnızca bir kez çağrılabilir.** Sonucu alır ve `std::future`'ın kanalla bağını
keser; ardından `valid()` `false` döndürür ve `get()`'i yeniden çağırmak tanımsız
davranıştır. Aynı sonucu birden çok iş parçacığı bekleyecekse `share()` ile bir
`std::shared_future` elde edilir. `std::shared_future` kopyalanabilir, `get()` de birden
çok kez çağrılabilir; her iş parçacığına kendi `std::shared_future` kopyası verilir:

```cpp
void dagit()
{
    std::promise<int> p;
    std::shared_future<int> f = p.get_future().share();

    std::jthread t0{uretici, std::move(p)};

    std::jthread t1{[f] { std::cout << f.get() + 1; }};
    std::jthread t2{[f] { std::cout << f.get() + 2; }};  // ikisi de 42'yi alır
}
```
