---
cilt: "I — Temel"
kisim: "0 — C++'a Giriş"
baslik: "0.6 Koşullu derleme"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 0.6 Koşullu derleme

Önişlemci (Kısım 0.3), kaynak dosyanın bazı satırlarını bir koşula göre atlayabilir. Buna
**koşullu derleme** *(conditional compilation)* denir; Kısım 0.4'teki başlık koruması da
bir koşullu derlemedir. Koşul `#if`, `#elif` ve `#else` ile yazılır, `#endif` ile biter:

```cpp
#define SURUM 2

#if SURUM >= 2
int sinir() { return 1000; }
#elif SURUM == 1
int sinir() { return 100; }
#else
int sinir() { return 10; }
#endif
```

İlk satırdaki `#define`, `SURUM` adında bir **makro** *(macro)* tanımlar: önişlemci,
örneğin yukarıdaki `#if` koşulunda, bu adın yerine `2` koyar.

Koşullar sırayla sınanır; yalnızca ilk doğru koşulun altındaki satırlar işlenir, ötekiler
atlanır. Doğru koşul yoksa varsa `#else`'in altındakiler işlenir. Atlanan bildirimler
çeviri birimine girmez: yukarıda üç tanım yazılıdır, ama programda tek bir `sinir`
fonksiyonu vardır.

**`#ifdef` ve `#ifndef` yalnızca bir makronun tanımlı olup olmadığına bakar.**
`#ifdef AD`, `#if defined(AD)` demektir; `#ifndef AD` ise `#if !defined(AD)`. Makronun
değeri olması gerekmez; değeri `0` olan bir makro da tanımlıdır. Yalnızca geliştirirken
istenen kod böyle açılıp kapatılabilir:

```cpp
#define HATA_AYIKLAMA      // bu satır silinirse topla hiçbir şey yazmaz

int topla(int a, int b)
{
#ifdef HATA_AYIKLAMA
    std::cout << "topla(" << a << ", " << b << ")\n";
#endif
    return a + b;
}
```

**Koşulu derleyici değil önişlemci hesaplar.** Önişlemci makroları bilir; değişkenleri ve
türleri bilmez. Koşulda makro olmayan bir ad kalırsa, `true` ve `false` dışında, `0`
sayılır ve bu bir hata olarak bildirilmez:

```cpp
const int surum = 2;

#if surum == 2
int yeni_sinir();          // atlanır: surum bir makro değil, 0 sayılır
#endif
```

**C++ derlemesinde `__cplusplus` makrosu önceden tanımlıdır.** C derlemesinde tanımlı
değildir; bu yüzden iki dilin ortak kullandığı bir başlık dosyasında C++'a özgü satırlar
`#ifdef __cplusplus` ile ayrılır (örneği Kısım 9.9'da). Değeri kullanılan C++ sürümünü
bildirir: C++17'de `201703L`, C++20'de `202002L`; sonraki sürümlerde daha büyüktür.
`#if __cplusplus >= 202002L` altındaki satırlar C++20'den önceki sürümlerde atlanır.
