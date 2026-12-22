---
cilt: "II — İleri"
kisim: "10 — `std::format`"
baslik: "10.6 `std::print`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-11 (C++23)"
---

## 10.6 `std::print`

C++23, doğrudan yazdırmak için iki fonksiyon ekledi:

```cpp
#include <print>

std::print("{} yaşında\n", 30);
std::println("{} yaşında", 30);      // sonuna satır sonu ekler
```

Standart, `std::print`'in hızını belirtmez; davranışını, sonucu `std::vformat` ile bir ara
yazıda toplayıp yazmak olarak tanımlar. Programın **sıradan yazı sabiti kodlaması**
*(ordinary literal encoding)* (gerçeklemeye bağlıdır) UTF-8 ise ve çıktı Unicode
gösterebilen bir terminale gidiyorsa, yazı terminale işletim sisteminin Unicode arayüzüyle
yazılır; bu durumda yazı geçerli UTF-8 değilse davranış tanımsızdır. Öteki durumlarda yazı
akıma olduğu gibi yazılır.

> **Standart Notu — C++23**
> **C++23 öncesi:** `<print>` yoktur; C++20'de biçimlendirilmiş çıktı
> `std::cout << std::format(...)` ile yazılabilir.
> **C++23 ile:** `std::print` ve `std::println` eklendi; akım alan biçimleri de
> (Kısım 10.7) bunlara dahildir.
