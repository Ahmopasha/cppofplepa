---
cilt: "I — Temel"
kisim: "25 — Akıllı Göstericiler"
baslik: "25.3 `std::shared_ptr`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 25.3 `std::shared_ptr`

Gösterdiği nesnenin **birden fazla sahibi olabilir.** Kaç sahip olduğunu bir sayaçta
tutar; sayaç sıfıra düştüğünde nesne yok edilir.

```cpp
auto p = std::make_shared<Myclass>(10);
auto q = p;                  // iki sahip

std::cout << p.use_count();  // 2
```

Standart, sayacın ve benzeri yönetim bilgilerinin nerede tutulacağını belirtmez; bu
bilgilerin tutulduğu yapıya **kontrol bloğu** *(control block)* denir. Sayaç tutmak,
`std::unique_ptr`'da olmayan bir ek iştir. Standart, `std::make_shared`'in nesneyi ve
yönetim bilgilerini tek bir bellek ayırmayla kurmasını önerir; `new` ile oluşturulmuş bir
nesnenin adresinden kurulan `std::shared_ptr` ise ikinci bir ayırma gerektirebilir.

Aşağıdaki şekil, yukarıdaki `p` ve `q`'nun yaygın bir gerçeklemedeki durumudur. İki
sahip de aynı sayıyı görür; yaygın gerçekleme bunu sayacı `std::shared_ptr` nesnelerinin
içinde değil, ortak kontrol bloğunda tutarak sağlar:

![p ve q, aynı Myclass nesnesinin ve aynı kontrol bloğunun adresini tutar. Kontrol bloğundaki sahip sayısı 2'dir. std::make_shared nesneyi ve bloğu genellikle tek bir bellek ayırmasıyla kurar.](../../diyagramlar/shared-ptr-kontrol-blogu.svg)
