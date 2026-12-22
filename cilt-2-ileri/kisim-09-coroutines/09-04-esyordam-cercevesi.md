---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.4 Eşyordam çerçevesi"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 9.4 Eşyordam çerçevesi

Eşyordamın otomatik ömürlü yerel değişkenleri ve çalışma noktası, sıradan bir
fonksiyonunkilerden farklı olarak, askıya alındığında da korunmalıdır; bunlar, eşyordam
çağrıldığında oluşturulan **eşyordam durumunda** *(coroutine state)* tutulur. Yaygın adı
**eşyordam çerçevesidir** *(coroutine frame)*; çağrı yığınındaki çerçeveyle (Kısım 9.1)
aynı şey değildir.

Standart, gerçeklemenin eşyordam durumu için ek bellek ayırması gerekebileceğini söyler.
Gerekirse bellek bir ayırma fonksiyonuyla alınır: önce `promise_type`'ın kapsamında
`operator new` aranır, bulunmazsa global `operator new` kullanılır (bkz. Kısım 17.1).
Böylece `promise_type` içinde kendi `operator new`'ünüzü tanımlayarak ayırmayı
değiştirebilirsiniz; belleği geri veren `operator delete` de önce `promise_type`'ın
kapsamında aranır, bulunmazsa global olanı kullanılır.

Belleğin ne zaman gerekmediğini standart belirtmez; gerçekleme ayırmayı kimi durumlarda
yapmayabilir, ama buna güvenilemez.

`std::coroutine_handle`, çerçeveye erişim sağlayan tutamaktır. `resume()` ile devam
ettirilir, `done()` ile bitip bitmediği sorulur, `destroy()` ile çerçeve yok edilir.

**Tutamak bir akıllı gösterici değildir.** Eşyordam durumu iki yoldan yok edilir:
`final_suspend` askıya almıyorsa akış eşyordamın sonuna ulaşınca kendiliğinden, ya da
tutamağın `destroy()` fonksiyonu çağrıldığında. `destroy()` yalnızca askıdaki bir eşyordam
için çağrılabilir; durumu zaten yok edilmiş ya da o anda çalışan bir eşyordam için
çağırmak tanımsız davranıştır. Eşyordam sonuna ulaşmadan bırakılırsa ya da `final_suspend`
askıya aldığı (ör. `std::suspend_always` döndürdüğü) için **son askıya alma noktasında**
*(final suspend point)* durursa durumu yok etmek sizin sorumluluğunuzdadır; bu genellikle
eşyordamın dönüş türünün sonlandırıcı işlevinde yapılır:

<!-- kod: atla -->
```cpp
~Generator() { if (tutamac) tutamac.destroy(); }
```
