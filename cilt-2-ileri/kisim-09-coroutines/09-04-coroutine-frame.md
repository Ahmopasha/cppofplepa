---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.4 Coroutine frame"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 9.4 *Coroutine frame*

*Coroutine*'in otomatik ömürlü yerel değişkenleri ve çalışma noktası, sıradan bir
fonksiyonunkilerden farklı olarak, askıya alındığında da korunmalıdır. Bunun için
*coroutine* çağrıldığında bir ***coroutine state*** oluşturulur; yaygın gerçeklemede
değişkenler de çalışma noktası da onun içinde durur, standart bunu belirtmez. Yaygın adı
***coroutine frame***'dir; çağrı yığınındaki çerçeveyle (Kısım 9.1) aynı şey değildir.

Standart, gerçeklemenin *coroutine state* için ek bellek ayırması gerekebileceğini söyler.
Gerekirse bellek bir ayırma fonksiyonuyla alınır: önce `promise_type`'ın kapsamında
`operator new` aranır, bulunmazsa global `operator new` kullanılır (bkz. Kısım 17.1).
Böylece `promise_type` içinde kendi `operator new`'ünüzü tanımlayarak ayırmayı
değiştirebilirsiniz; belleği geri veren `operator delete` de önce `promise_type`'ın
kapsamında aranır, bulunmazsa global olanı kullanılır.

Belleğin ne zaman gerekmediğini standart belirtmez; gerçekleme ayırmayı kimi durumlarda
yapmayabilir, ama buna güvenilemez.

`std::coroutine_handle`, *coroutine frame*'e erişim sağlayan **tutamaçtır** *(handle)*.
`resume()` *coroutine*'i devam ettirir, `destroy()` *coroutine frame*'i yok eder. `done()`
ise askıdaki bir *coroutine*'in gövdesini bitirip aşağıda anlatılan son askıya alma
noktasında durup durmadığını söyler; durumu yok edilmiş ya da o anda çalışan bir
*coroutine* için çağırmak tanımsız davranıştır.

**Tutamaç bir akıllı gösterici değildir.** *Coroutine state* iki yoldan yok edilir:
`final_suspend` askıya almıyorsa akış *coroutine*'in sonuna ulaşınca kendiliğinden, ya da
tutamacın `destroy()` fonksiyonu çağrıldığında. `destroy()` yalnızca askıdaki bir
*coroutine* için çağrılabilir; durumu zaten yok edilmiş ya da o anda çalışan bir
*coroutine* için çağırmak tanımsız davranıştır. *Coroutine* sonuna ulaşmadan bırakılırsa
ya da `final_suspend` askıya aldığı (ör. `std::suspend_always` döndürdüğü) için **son
askıya alma noktasında** *(final suspend point)* durursa durumu yok etmek sizin
sorumluluğunuzdadır; bu genellikle *coroutine*'in dönüş türünün sonlandırıcı işlevinde
yapılır. Kopyalama da kapatılır, yoksa iki kopya aynı durumu iki kez yok etmeye çalışır;
kopyalamayı kapatmak bile bir kurucu işlev bildirmek sayıldığından `get_return_object`'in
nesneyi kuracağı, tutamaç alan bir kurucu işlev de gerekir:

<!-- kod-baglam
class Generator {
public:
    struct promise_type;
private:
    std::coroutine_handle<promise_type> tutamac;
public:
@kod@
};
-->
```cpp
explicit Generator(std::coroutine_handle<promise_type> h) : tutamac{h} { }
Generator(const Generator&) = delete;
Generator& operator=(const Generator&) = delete;
~Generator() { if (tutamac) tutamac.destroy(); }
```
