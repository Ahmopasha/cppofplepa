---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.4 Üç yollu karşılaştırma"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 16.4 Üç yollu karşılaştırma

Cilt I Kısım 14.5'te, karşılaştırma operatörlerinin altısını yazmak yerine `==` ve `<`
yazıp kalanını türetmenin yaygın olduğu söylenmişti. C++20 bu tekrarı tamamen ortadan
kaldırdı.

```cpp
class Surum {
    int ana, alt;
public:
    auto operator<=>(const Surum&) const = default;
};
```

Bu tek satır, altı karşılaştırma operatörünü birden sağlar. Derleyici önce doğrudan taban
sınıf alt nesnelerini, sonra `static` olmayan veri elemanlarını bildirim sırasına göre
sırayla karşılaştırır.

`<=>` operatörü `bool` değil, bir **sıralama kategorisi** *(comparison category)*
döndürür:

| Kategori | Anlamı |
|---|---|
| `std::strong_ordering` | Eşit olanlar birbirinin yerine geçebilir |
| `std::weak_ordering` | Eşdeğer ama ayırt edilebilir (büyük/küçük harf duyarsız yazı gibi) |
| `std::partial_ordering` | Bazı çiftler karşılaştırılamaz (`double` ve `NaN` gibi) |

Derleyici, `a < b` gibi ifadeleri `(a <=> b) < 0` biçimine yeniden yazar; argümanların
yeri değiştirilerek `0 < (b <=> a)` biçimi de aday olur. `operator<=>` burada bir
**yeniden yazılmış aday** *(rewritten candidate)* olarak değerlendirilir. Aynı biçimde
`a == b` için `b == a`, `a <=> b` için de `0 <=> (b <=> a)` ters çevrilmiş aday olur.
Böylece `<=>` dört ilişkisel operatörü karşılar; `!=` ise `!(a == b)` ya da `!(b == a)`
biçiminde `==` ile yeniden yazılır. Bir istisnası vardır: `operator==` üyeyse üzerinde
çağrılacağı nesnenin sınıfında (taban sınıfları dahil), değilse ait olduğu isim alanında
`operator!=` adı da aranır. Arama, üye `operator==`'de `a == b` ve `b == a` sıralarının
her biri için ilk operandın sınıfında ayrı yapılır; üye olmayanda aranan isim alanı iki
sıra için de aynıdır. Arama ona karşılık gelen bir `operator!=` bulursa o `operator==`'den
o sıra için yeniden yazılmış aday üretilmez. İki sırada da bulursa (üye olmayan
`operator==`'de ya da iki operand aynı sınıftansa iki sıranın sonucu aynıdır) o
`operator==`'den ne `a == b` için `b == a` ne de `!=` için `!(a == b)` ve `!(b == a)`
adayları üretilir (Cilt I, Kısım 14.3). Sınıf içinde `friend` olarak bildirilmiş, isim
alanında ayrıca bildirilmemiş bir `operator!=` bu aramada bulunmaz.

`==` operatörü ayrıdır ve `<=>`'den türetilmez; eşitlik denetimi çoğu zaman sıralamadan
ucuzdur. **Ancak `<=>` operatörü `= default` ile bildirilmişse ve sınıf üye ya da friend
olarak hiçbir `operator==` bildirmemişse, derleyici `==` operatörünü de örtülü olarak
bildirir.**

Üye üye karşılaştırma her türe uymaz: `1/2` ile `2/4` eşdeğer kesirlerdir, ama elemanları
farklıdır. Böyle bir türde, örneğin elemanları `int pay, payda;` olan bir `Kesir`
sınıfında, `<=>` elle yazılır; aşağıda üye fonksiyon olarak verilmiştir. Eşdeğer kesirler
elemanlarına bakılarak ayırt edilebildiği için dönüş türü `std::weak_ordering`'dir:

<!-- kod-baglam
struct Kesir {
    int pay, payda;
@kod@
};
-->
```cpp
/*
* paydalar pozitif olmalı, iki çarpım da int'e sığmalı
*/
std::weak_ordering operator<=>(const Kesir& d) const
{
    return pay * d.payda <=> d.pay * payda;
}
```

**Elle yazılan `<=>` yalnızca dört ilişkisel operatörü sağlar; `==` örtülü olarak
bildirilmez, gerekiyorsa `<=>` ile aynı ölçütle ayrıca yazılır.**

> **Standart Notu — C++20**
> **C++20 öncesi:** Bir sınıfı tam karşılaştırılabilir yapmak için altı operatörü elle
> yazmak veya `boost::operators` gibi yardımcı kütüphanelere başvurmak gerekirdi.
> Operatörlerin birbiriyle tutarlı olması programcının sorumluluğundaydı.
> **C++20 ile:** Derleyici `<`, `>`, `<=` ve `>=` ifadelerini `<=>` ile, `!=` ifadesini
> `==` ile yeniden yazar; `<=>`'den türetilen dört işlem kendi aralarında, `!=` de `==`
> ile tutarlıdır; `==` ile `<=>`'nin tutarlılığı programcıya kalır. `<=>` `= default`
> ile bildirilirse ve sınıf hiçbir `operator==` bildirmemişse `==` operatörü de örtülü
> olarak bildirilir ve tek satır altısını birden sağlar.
> **Neden değişti:** Önergenin (P0515R0) amacı, tür yazarının tek bir fonksiyon yazarak
> bütün karşılaştırmaları elde etmesi; varsayılanların doğru, sonucun da elle yazılmış
> kadar verimli olmasıydı.
