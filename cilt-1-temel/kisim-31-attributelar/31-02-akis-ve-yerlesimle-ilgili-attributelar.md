---
cilt: "I — Temel"
kisim: "31 — Attribute'lar"
baslik: "31.2 Akış ve Yerleşimle İlgili Attribute'lar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 31.2 Akış ve Yerleşimle İlgili *Attribute*'lar

Bu alt bölümdeki *attribute*'lar uyarılardan çok üretilen kodu ve nesnelerin yerleşimini
ilgilendirir: `noreturn`, `likely` ve `unlikely` programın akışı, `no_unique_address`
nesnelerin bellekteki yerleşimi, `carries_dependency` *concurrent* programlama için bilgi
verir.

**`[[noreturn]]`, fonksiyonun kendisini çağırana geri dönmeyeceğini söyler.** Bir
fonksiyon bildirimine yazılır. Geri dönüş türünün `void` olmasıyla karıştırılmamalıdır:
`void` döndüren sıradan bir fonksiyon değer vermez, ama işi bitince çağırana döner.
`[[noreturn]]` yazılmış fonksiyonda ise çağrının ardındaki koda geçilmez; fonksiyon
örneğin bir hata gönderir ya da programı sonlandırır. Standart kütüphanenin programı
sonlandıran `std::terminate`, `std::abort` (Kısım 18.10) ve `std::exit` fonksiyonları
böyle bildirilmiştir:

```cpp
[[noreturn]] void hata_bildir(const std::string& ileti)
{
    throw std::runtime_error{ileti};
}

int bol(int a, int b)
{
    if (b != 0)
        return a / b;
    hata_bildir("sıfıra bölme");   // geri dönülmez: akış fonksiyonun sonuna ulaşmaz
}
```

`hata_bildir`'in geri dönmediği, gövdesine bakmadan, bildirimindeki `[[noreturn]]`'den
anlaşılır. Gönderilen hata çağıranda yakalanabilir; hata göndererek çıkmak geri dönüş
sayılmaz. `[[noreturn]]` fonksiyonun geri dönmesini engellemez; programcının verdiği bir
sözdür. Bu *attribute* ile bildirilmiş bir fonksiyon çağrılır ve geri dönerse tanımsız
davranış oluşur. Derleyicinin, geri dönebilecek böyle bir fonksiyon için uyarı vermesi
önerilir:

```cpp
[[noreturn]] void dur(int kod)
{
    if (kod > 0)
        throw std::runtime_error{"durduruldu"};
}                              // kod 0 ya da negatifse geri döner: tanımsız davranış
```

Bir çeviri biriminde bir fonksiyonun herhangi bir bildirimine `[[noreturn]]` yazılıyorsa,
o birimdeki ilk bildirimine de yazılmalıdır; yazılmazsa sentaks hatasıdır:

```cpp
void kapat();
[[noreturn]] void kapat();     // sentaks hatası: ilk bildirimde [[noreturn]] yok
```

Fonksiyon bir çeviri biriminde `[[noreturn]]` ile, bir başkasında onsuz bildirilirse bu,
**derleyicinin bildirmek zorunda olmadığı bir hatadır**
*(ill-formed, no diagnostic required)*: program geçersizdir, ama derleyici bunu
bildirmeyebilir.

**`[[likely]]` ve `[[unlikely]]`, programın akışının bir yoldan geçmesinin öteki yollara
göre daha olası ya da daha az olası olduğunu söyler (C++20'den itibaren).** Bildirim
deyimi dışındaki bir deyime ya da bir etikete (örneğin `case`, `default`) yazılır; bir
bildirimin başına yazılırsa bildirilen adı niteler (Kısım 31.1), bu da sentaks hatasıdır.
Derleyici bu bilgiyle olası yolu hızlandırabilir, ama bunu yapmak zorunda değildir;
programın sonucu değişmez:

```cpp
enum class Durum { hazir, mesgul, bozuk };
void isle();
void bekle();
void onar();

int iki_kati(int deger)
{
    if (deger < 0) [[unlikely]]        // koşulun ardına, deyimin önüne yazılır
        return -1;
    return deger * 2;
}

void sec(Durum durum)
{
    switch (durum) {
    [[likely]] case Durum::hazir:      // hazir olması ötekilerden daha olası
        isle();
        break;
    case Durum::mesgul:
        bekle();
        break;
    [[unlikely]] case Durum::bozuk:    // bozuk olması ötekilerden daha az olası
        onar();
        break;
    }
}
```

`else`'in ardındaki deyime ve bir döngünün gövdesine de aynı biçimde yazılabilir. Etikete
yazıldığında yalnızca o etikete atlanması hesaba katılır; akışın önceki `case`'ten geçerek
gelmesi sayılmaz. İkisi aynı deyime ya da aynı etikete birlikte yazılamaz; yazılırsa
sentaks hatasıdır.

> `[[likely]]` ve `[[unlikely]]` yalnızca bir yolun olasılığı gerçekten biliniyorsa
> yazılmalı. Standart bir notta, bunların aşırı kullanılmasının programı
> yavaşlatabileceğini söyler.

**`[[no_unique_address]]`, bir veri elemanının kendine ait bir adrese gereksinimi
olmadığını söyler (C++20'den itibaren).** Bit alanı (Kısım 12.11) dışındaki statik olmayan
bir veri elemanına yazılır. Boş bir sınıf türünden (örneğin statik olmayan veri elemanı,
sanal fonksiyonu ve taban sınıfı olmayan bir sınıftan) veri elemanı da olağan durumda en
az bir bayt yer kaplar; çünkü sınıfın öteki elemanlarından ayrı bir adresi olmalıdır.
`[[no_unique_address]]` bu zorunluluğu kaldırır:

```cpp
struct Bos { };
struct Sade { int x; Bos b; };                          // b en az bir bayt yer kaplar
struct Sikisik { int x; [[no_unique_address]] Bos b; }; // b yer kaplamayabilir
```

`Sade`'nin boyutu `int`'in boyutundan büyüktür; `Sikisik`'in boyutu ise `int`'inkine eşit
olabilir. `Sikisik`'teki boş elemanın yer kaplayıp kaplamadığı gerçeklemeye bağlıdır
(Kısım 2.5). Yer kaplamayan eleman, türü farklı başka bir elemanla aynı adreste
bulunabilir. Aynı türden iki eleman, ikisine de `[[no_unique_address]]` yazılsa bile aynı
adreste bulunamaz. Aynı işi kalıtımla yapan eski yol ve ikisinin farkı Cilt II'de
anlatılıyor (Cilt II, Kısım 6.8).

**`[[carries_dependency]]`, *concurrent* programlamada alt düzey kod içindir ve ender
kullanılır.** Bir fonksiyona ya da fonksiyon parametresine yazılır; atomik işlemlerin
`std::memory_order::consume` sıralamasıyla (Cilt II, Kısım 15.8) birlikte kullanılır.
Programın anlamını değiştirmez, derleyicinin daha verimli kod üretmesini sağlayabilir.
