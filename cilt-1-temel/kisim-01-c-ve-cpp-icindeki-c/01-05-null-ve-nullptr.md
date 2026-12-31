---
cilt: "I — Temel"
kisim: "1 — C ve C++ İçindeki C"
baslik: "1.5 `NULL` ve `nullptr`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 1.5 `NULL` ve `nullptr`

C'de `NULL`, gerçeklemeye bağlı (bkz. Kısım 2.5) bir **boş gösterici sabitine**
*(null pointer constant)* genişleyen bir makrodur; `0` ya da `(void*)0` gibi bir sabit
olabilir. C++'ta da gerçeklemeye bağlıdır, ama `(void*)0` olamaz (bkz. Kısım 1.4); `0` ya
da `0L` gibi bir tanım alır.

Bu, *function overloading*'de (bkz. Kısım 9) sorun yaratır; sonuç `NULL`'ın tanımına
bağlıdır ve niyet edilen `func(char*)` seçilmeyebilir. `NULL` `0` ise `func(NULL)` çağrısı
`func(0)` gibi, `0L` ise `func(0L)` gibi davranır; ikincisi **çift anlamlıdır**
*(ambiguous)*, yani iki aday arasında seçim yapılamaz (Kısım 9.4):

```cpp
void func(int);
void func(char*);

func(0);           // func(int), gösterici overload'u değil
func(0L);          // sentaks hatası: çağrı çift anlamlı
```

C++11 bu sorunu çözmek için `nullptr` anahtar sözcüğünü ekledi. Türü `std::nullptr_t`'dir;
göstericilere örtülü dönüşümü vardır, tamsayılara yoktur.

```cpp
func(nullptr);     // func(char*) — çift anlamlılık yok
```

> Yeni kodda `NULL` kullanmayın. `nullptr`, hem bu çift anlamlılığı ortadan kaldırır hem
> niyeti açıkça yazar.
