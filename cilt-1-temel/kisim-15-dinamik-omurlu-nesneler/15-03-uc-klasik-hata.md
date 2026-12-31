---
cilt: "I — Temel"
kisim: "15 — Dinamik Ömürlü Nesneler"
baslik: "15.3 Üç klasik hata"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 15.3 Üç klasik hata

**Bellek sızıntısı** *(memory leak)*. `delete` çağrılmadan gösterici kaybedilir. Bellek,
program bitene kadar geri gelmez.

**Çift serbest bırakma.** Aynı adres iki kez `delete` edilir. Tanımsız davranıştır.

**Dangling pointer** (gösterdiği nesne yok edilmiş gösterici). `delete` edilmiş bir
adresin üzerinden erişim yapılır.

<!-- kod-baglam
Myclass* p = new Myclass;
-->
```cpp
delete p;
p->func();      // tanımsız davranış
p = nullptr;    // delete'ten sonra bunu yapmak alışkanlık hâline getirilmeli
```

Üçü de derleyicinin bildirmek zorunda olmadığı, çalışma zamanında ortaya çıkan ve bazen
hiç belirti vermeyen kusurlardır.
