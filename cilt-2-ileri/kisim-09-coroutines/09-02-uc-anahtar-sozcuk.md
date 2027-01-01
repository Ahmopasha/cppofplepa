---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.2 Üç anahtar sözcük"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 9.2 Üç anahtar sözcük

Bir fonksiyonu *coroutine* yapan şey, bildiriminde değil **gövdesindedir**. Gövdede şu üç
anahtar sözcükten biri geçiyorsa, derleyici o fonksiyonu *coroutine* olarak ele alır.

| Anahtar sözcük | Ne yapar |
|--------------------|-------------------------------------------------------------------|
| `co_await` | Bir sonucu bekler; sonuç hazır değilse akışı askıya alır |
| `co_yield` | Bir değer üretir; genellikle akışı da askıya alır |
| `co_return` | Gövdeyi bitirir; ardından `final_suspend` (Kısım 9.3) çalışır |

`co_yield ifade`, `co_await p.yield_value(ifade)` ifadesine eşdeğerdir; `p`,
*coroutine*'in `promise_type` nesnesidir (Kısım 9.3). Değerin nerede saklanacağına
`yield_value`, akışın askıya alınıp alınmayacağına onun döndürdüğü nesne karar verir
(Kısım 9.5).

Bunun bir sonucu, *coroutine* olup olmamanın **arayüzden görünmemesidir.** Fonksiyonun
bildirimine bakarak anlayamazsınız; tanımını görmeniz gerekir. Notlarda bu durum
*opaque* olarak nitelendirilmiş.

Ayrıca bazı fonksiyonlar *coroutine* olamaz: `main`, kurucu ve sonlandırıcı işlevler,
dönüş türü `auto` ya da `decltype(auto)` (Kısım 1.2.8) ile çıkarılan fonksiyonlar ve C
tarzı değişken sayıda argüman alan (`...`) fonksiyonlar. Şablonlu olmayan (bkz. Kısım 7.2)
bir `constexpr` ya da `consteval` fonksiyon da *coroutine* olamaz. *Coroutine*'in
gövdesinde `return` deyimi bulunamaz; dönüş `co_return` ile yapılır.
