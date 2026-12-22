---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.2 `noexcept` belirteci ve operatörü"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 13.2 `noexcept` belirteci ve operatörü

İkisi ayrı şeylerdir ve aynı anahtar sözcükle yazılırlar.

**Belirteç**, fonksiyonun dışına hata ile çıkılmayacağını bildirir. Fonksiyonun içinde
gönderilip yine içinde yakalanan hata bu taahhüdü bozmaz.

```cpp
void f() noexcept;
```

Koşullu biçimi, `bool` türüne dönüşen bir sabit ifade alır; ifade `true` ise fonksiyon
`noexcept`'tir. Koşul çoğu zaman aşağıdaki operatörle yazılır; operanda gövdedeki ifade
elle konur: bu ifade bir **hata gönderebilen ifade** *(potentially-throwing expression)*
değilse fonksiyon da `noexcept` olur. Koşulun gövdeyle uyumu denetlenmez.

```cpp
template<typename T>
void takas(T& a, T& b) noexcept(noexcept(a.swap(b)))
{
    a.swap(b);
}
```

**Operatör**, bir ifadenin hata gönderebilen bir ifade olup olmadığını derleme zamanında
sorgular: ifade hata gönderebilen bir ifade değilse `true`, öyleyse `false` üretir. Cevap
gövdelere bakılarak değil bildirimlere göre verilir: `noexcept` bildirilmemiş sıradan bir
fonksiyonun çağrısı, fonksiyon gerçekte hiç hata göndermese de `false` verir. Operanddaki
bir `throw` ifadesi de sonucu `false` yapar.

<!-- kod-baglam
void f() noexcept;
-->
```cpp
void g();
static_assert(noexcept(f()));
static_assert(!noexcept(g()));     // g, noexcept bildirilmemiş
```

Operatör ifadeyi **çalıştırmaz**; operandı, `sizeof`'unki gibi, değerlendirilmeyen bir
bağlamdır (bkz. Kısım 5.5).

`noexcept` bildirilmiş bir fonksiyondan yine de hata ile çıkılmaya çalışılırsa, yani uygun
`catch` bloğu aranırken fonksiyonun en dış bloğuna ulaşılırsa, `std::terminate` çağrılır;
`std::terminate` çağrılmadan önce yığının tamamen mi, kısmen mi geri sarıldığı, yoksa hiç
mi geri sarılmadığı gerçeklemeye bağlıdır. Belirteç bir dilek değil, bir taahhüttür.
