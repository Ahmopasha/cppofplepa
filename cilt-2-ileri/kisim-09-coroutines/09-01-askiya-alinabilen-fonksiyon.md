---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.1 Askıya alınabilen fonksiyon"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 9.1 Askıya alınabilen fonksiyon

Sıradan bir fonksiyon çağrıldığında baştan sona çalışır ve döner. Otomatik ömürlü yerel
değişkenlerinin ömrü fonksiyondan çıkılınca biter ve çalışma noktası korunmaz. Yaygın
gerçeklemede bu değişkenler çağrı yığınındaki bir çerçevede tutulur; standart bunu
belirtmez.

***Coroutine***, çalışmasının ortasında **askıya alınabilen** ve daha sonra
kaldığı yerden devam edebilen bir fonksiyondur. Askıya alındığında yerel değişkenleri ve
çalışma noktası korunur.

<!-- kod-baglam
struct Generator {
    struct promise_type {
        Generator get_return_object();
        std::suspend_always initial_suspend();
        std::suspend_always final_suspend() noexcept;
        std::suspend_always yield_value(int);
        void return_void();
        void unhandled_exception();
    };
};
-->
```cpp
Generator sayilar()
{
    co_yield 1;          // burada askıya alınır
    co_yield 2;          // devam edince buradan sürer
    co_yield 3;
}
```

Kullanım alanları iki gruptur. **Üreteçler** *(generators)*: değerleri talep edildikçe
üretmek, hepsini önceden hesaplayıp bir kaba doldurmak yerine. ***Asynchronous*
işlemler**: bir kaynağı beklerken iş parçacığını bloklamamak.

C++20'de dile eklendi. `<coroutine>` başlığının dahil edilmesi gerekir.
