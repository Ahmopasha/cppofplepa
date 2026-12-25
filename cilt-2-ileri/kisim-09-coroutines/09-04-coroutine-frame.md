---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.4 Coroutine frame"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 9.4 *Coroutine frame*

*Coroutine*'in otomatik ömürlü yerel değişkenleri ve çalışma noktası, sıradan bir
fonksiyonunkilerden farklı olarak, askıya alındığında da korunmalıdır; bunlar, *coroutine*
çağrıldığında oluşturulan ***coroutine state*** içinde tutulur. Yaygın adı
***coroutine frame***'dir; çağrı yığınındaki çerçeveyle (Kısım 9.1) aynı şey değildir.

Standart, gerçeklemenin *coroutine state* için ek bellek ayırması gerekebileceğini söyler.
Gerekirse bellek bir ayırma fonksiyonuyla alınır: önce `promise_type`'ın kapsamında
`operator new` aranır, bulunmazsa global `operator new` kullanılır (bkz. Kısım 17.1).
Böylece `promise_type` içinde kendi `operator new`'ünüzü tanımlayarak ayırmayı
değiştirebilirsiniz; belleği geri veren `operator delete` de önce `promise_type`'ın
kapsamında aranır, bulunmazsa global olanı kullanılır.

Belleğin ne zaman gerekmediğini standart belirtmez; gerçekleme ayırmayı kimi durumlarda
yapmayabilir, ama buna güvenilemez.

`std::coroutine_handle`, *coroutine frame*'e erişim sağlayan tutamaktır. `resume()` ile
devam ettirilir, `done()` ile bitip bitmediği sorulur, `destroy()` ile *coroutine frame*
yok edilir.

**Tutamak bir akıllı gösterici değildir.** *Coroutine state* iki yoldan yok edilir:
`final_suspend` askıya almıyorsa akış *coroutine*'in sonuna ulaşınca kendiliğinden, ya da
tutamağın `destroy()` fonksiyonu çağrıldığında. `destroy()` yalnızca askıdaki bir
*coroutine* için çağrılabilir; durumu zaten yok edilmiş ya da o anda çalışan bir
*coroutine* için çağırmak tanımsız davranıştır. *Coroutine* sonuna ulaşmadan bırakılırsa
ya da `final_suspend` askıya aldığı (ör. `std::suspend_always` döndürdüğü) için **son
askıya alma noktasında** *(final suspend point)* durursa durumu yok etmek sizin
sorumluluğunuzdadır; bu genellikle *coroutine*'in dönüş türünün sonlandırıcı işlevinde
yapılır:

<!-- kod-baglam
class Generator {
    std::coroutine_handle<> tutamac;
public:
@kod@
};
-->
```cpp
~Generator() { if (tutamac) tutamac.destroy(); }
```
