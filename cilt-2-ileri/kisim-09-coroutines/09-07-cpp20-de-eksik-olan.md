---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.7 C++20'de eksik olan"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20", "Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 9.7 C++20'de eksik olan

C++20 *coroutine* **mekanizmasını** dile ekledi ama kullanıma hazır **tür** eklemedi.
Yani `promise_type` sözleşmesini sağlayan sınıfları kendiniz yazmanız gerekir.

Bu yüzden C++20'de *coroutine* yazmak, en basit durumda bile Kısım 9.3'teki gibi bir
altyapı kodu gerektirir.

C++23 bir üreteç türü ekledi:

```cpp
#include <generator>

std::generator<int> sayilar()
{
    co_yield 1;
    co_yield 2;
}

for (int x : sayilar())
    std::cout << x;
```

`std::generator`, kopyalanamayan ve yalnızca `std::ranges::input_range` olan bir
aralıktır. Kısım 8'deki `std::views::filter`, `std::views::transform` ve
`std::views::take` gibi uyumlandırıcılarla zincirlenebilir; daha güçlü bir aralık isteyen
`std::views::reverse` ya da `std::views::slide` ile zincirlenemez. Bir değişkende
duruyorsa zincire `std::move` ile verilir. *Asynchronous* işler için gereken *task*
türleri ise hâlâ standart dışıdır; üçüncü parti kütüphanelerden alınır ya da elle yazılır
(Kısım 9.8).

> **Standart Notu — C++23**
> **C++23 öncesi:** Standart kütüphanede hazır bir üreteç türü yoktur; C++20'de
> `promise_type` sözleşmesini sağlayan tür elle yazılır (Kısım 9.3).
> **C++23 ile:** `<generator>` başlık dosyası ve `std::generator` eklendi.

> **Standart Notu — C++20**
> **C++20 öncesi:** Askıya alınabilen fonksiyon yoktu. Üreteç yazmak için ya bütün
> değerleri önceden bir kaba doldurmak, ya durumu elle taşıyan bir iteratör sınıfı yazmak
> gerekiyordu. *Asynchronous* işlemler, kütüphane düzeyinde birbirine bağlanan devam
> fonksiyonlarıyla birleştiriliyordu.
> **C++20 ile:** `co_await`, `co_yield` ve `co_return` ile akış bölünebilir;
> *asynchronous* kod, sıradan sıralı kod gibi yazılabilir.
> **Neden değişti:** *Asynchronous* işlemleri yalnızca kütüphaneyle, devam fonksiyonları
> zinciriyle birleştirmek, döngü ve koşul gibi alışılmış denetim akışı araçlarının
> kullanılmasını engelliyordu; bir devam fonksiyonunda hata ayıklarken oraya nasıl
> gelindiğine dair pek az bilgi bulunuyordu.
