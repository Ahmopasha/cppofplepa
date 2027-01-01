---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.4 `std::exception_ptr`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 13.4 `std::exception_ptr`

Bir hatayı yakalayıp **işlemeyi başka bir yere ertelemenizi** sağlar. C++11 ile geldi.

<!-- kod-baglam
void riskli();
-->
```cpp
#include <exception>

std::exception_ptr tutulan;

try {
    riskli();
}
catch (...) {
    tutulan = std::current_exception();     // hatayı sakla
}

// ... başka bir zamanda, başka bir yerde
if (tutulan)
    std::rethrow_exception(tutulan);        // yeniden gönder
```

Üç fonksiyon birlikte çalışır. `std::current_exception` genellikle bir `catch` bloğu
içinde çağrılır ve işlenmekte olan hatayı ya da onun bir kopyasını gösteren bir
`std::exception_ptr` döndürür; hangisinin döndüğü belirtilmemiştir. İşlenmekte olan bir
hata yoksa boş bir değer döndürür. `std::rethrow_exception` gösterilen hatayı ya da onun
bir kopyasını yeniden gönderir; kopya yapılıp yapılmadığı belirtilmemiştir. Bu fonksiyon
boş bir `std::exception_ptr` ile çağrılmamalıdır; bu ön koşulun ihlali tanımsız
davranıştır. İki fonksiyonda da kopya gerekir ama yapılamazsa asıl hatanın yerini,
kopyalama sırasında oluşan hata alır (örneğin bellek yetmezse `std::bad_alloc`);
`std::current_exception`'da bu yeni hata da gösterilemiyorsa onun yerini
`std::bad_exception` alır. `std::make_exception_ptr` ise bir fabrika fonksiyonudur
(Kısım 14.9); elinizdeki hata nesnesinin kopyasını gösteren bir `std::exception_ptr`
üretir.

Asıl kullanım alanı **iş parçacıkları arasıdır.** Bir iş parçacığında oluşan hata diğerine
kendiliğinden geçmez; `std::thread` ya da `std::jthread`'e verilen fonksiyondan
yakalanmadan çıkan hatada `std::terminate` çağrılır. `std::future` hatayı başka bir iş
parçacığına taşıyabilir: `std::promise::set_exception` hatayı `std::exception_ptr` olarak
alır, `std::future::get` çağrıldığında saklanan hata yeniden gönderilir (bkz. Kısım 15.5).
