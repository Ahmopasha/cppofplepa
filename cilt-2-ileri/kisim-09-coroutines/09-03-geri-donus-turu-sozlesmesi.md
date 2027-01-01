---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.3 Geri dönüş türü sözleşmesi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 9.3 Geri dönüş türü sözleşmesi

*Coroutine*'in geri dönüş türü, derleyicinin makineyi kurabilmesi için **belirli bir
sözleşmeye** bağlanmış olmalıdır; `int` gibi sıradan bir tür kendiliğinden bu sözleşmeyi
sağlamaz.

*Coroutine*'in davranışını `promise_type` adlı bir tür belirler. Bu tür
`std::coroutine_traits<R, P...>::promise_type` ile bulunur (`R` dönüş türü, `P...`
parametre türleridir; statik olmayan üye fonksiyonlarda `P...` listesinin başına,
fonksiyonun `const`, `volatile` ve referans niteleyicisine göre `Myclass&`,
`const Myclass&` ya da `Myclass&&` gibi bir tür gelir; ilk parametresi `this` ile
bildirilmiş fonksiyonlarda ise o parametrenin türü gelir ve listede ikinci kez yer almaz
(bkz. Kısım 16.3)). `std::coroutine_traits`'in asıl şablonu `R::promise_type`'ı
kullandığından en yaygın yol, dönüş türünün içinde `promise_type` tanımlamaktır;
`promise_type`'ın dönüş türünün içinde tanımlanması zorunlu değildir;
`std::coroutine_traits` özelleştirilerek `promise_type` dışarıdan da verilebilir.
Özelleştirme, standart kütüphanenin ya da gerçeklemenin değil programın tanımladığı en az
bir türe bağlı olmalıdır (böyle türlere program tanımlı tür denir; bkz. Kısım 14.7).

```cpp
struct Generator {
    struct promise_type {
        int deger;

        Generator get_return_object();
        std::suspend_always initial_suspend()       { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
        void unhandled_exception()                   { std::terminate(); }
        std::suspend_always yield_value(int v)       { deger = v; return {}; }
        void return_void()                           { }
    };

    std::coroutine_handle<promise_type> tutamac;
};
```

Her üyenin bir görevi vardır:

| Üye | Ne zaman çağrılır |
|---|---|
| `get_return_object` | *Coroutine* çağrıldığında, çağırana dönecek nesneyi oluşturmak için; `initial_suspend`'den önce ve en çok bir kez |
| `initial_suspend` | Gövde çalışmaya başlamadan önce |
| `final_suspend` | Gövde bittikten sonra |
| `unhandled_exception` | Gövdede yakalanmamış hata oluştuğunda |
| `yield_value` | `co_yield` kullanıldığında |
| `return_value` / `return_void` | `co_return` kullanıldığında; `return_void` varsa gövdenin sonuna ulaşmak da `co_return;` sayılır |

`return_value` ile `return_void`'in ikisi birden `promise_type` kapsamında bulunursa
sentaks hatasıdır. `return_void` yoksa akışın gövdenin sonuna ulaşması tanımsız
davranıştır.

`initial_suspend`'in `std::suspend_always` döndürmesi, *coroutine*'in **tembel**
çalışacağı anlamına gelir; ilk `resume` çağrısına kadar gövde işlemez.
`std::suspend_never` döndürürse hemen başlar.

Bu sözleşme, C++'ın "kütüphane yazarına mekanizma ver, politikayı ona bırak" yaklaşımının
belki en uç örneğidir. Dil *coroutine* makinesini sağlar; o makinenin nasıl davranacağını
`promise_type` belirler.
