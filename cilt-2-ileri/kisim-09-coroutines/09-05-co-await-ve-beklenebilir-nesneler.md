---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.5 `co_await` ve beklenebilir nesneler"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 9.5 `co_await` ve beklenebilir nesneler

`co_await` operatörünün operandı bir **beklenebilir** *(awaitable)* ifadedir. Açıkça
yazılmış bir `co_await`'te operand önce, `promise_type` kapsamında `await_transform`
bulunursa ona verilir (`co_yield`'in ve `initial_suspend`/`final_suspend`'in örtük
`co_await`'lerinde bu adım atlanır); ortaya çıkan nesne için uygulanabilir bir
`operator co_await` varsa onun sonucu, yoksa nesnenin kendisi kullanılır. Elde edilen
nesne üç üye fonksiyon sunmalıdır:

```cpp
struct Bekleyici {
    bool await_ready();                                 // hemen hazır mı
    void await_suspend(std::coroutine_handle<> h);      // askıya alınırken
    void await_resume();                                // devam ederken
};
```

Sıra şudur. Önce `await_ready` çağrılır; doğru dönerse askıya alma hiç olmaz. Yanlış
dönerse *coroutine* askıya alınmış sayılır ve ardından `await_suspend` çağrılır; tutamak
bu fonksiyona verilir, *coroutine* askıda kaldığı sürece daha sonra bu tutamakla devam
ettirilebilir; son askıya alma noktasındaki bir *coroutine*'i devam ettirmek tanımsız
davranıştır. `await_suspend` `void`, `bool` ya da bir `std::coroutine_handle`
döndürebilir: `void` döndürürse ya da `bool` olarak `true` verirse denetim *coroutine*'i
çağırana ya da devam ettirene döner; `bool` döndürür ve `false` verirse *coroutine* hemen
devam eder; tutamak döndürürse o tutamağın gösterdiği *coroutine* devam ettirilir.
*Coroutine* devam ettiğinde (ya da hiç askıya alınmadıysa hemen) `await_resume` çağrılır
ve döndürdüğü değer `co_await` ifadesinin değeri olur.

C++20 iki hazır beklenebilir sunar: `std::suspend_always` her zaman askıya alır,
`std::suspend_never` hiç almaz.

`operator co_await` *overload* edilerek, bir türün `co_await` operandı olması da
sağlanabilir.
