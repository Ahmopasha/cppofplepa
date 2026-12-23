---
cilt: "I — Temel"
kisim: "0 — C++'a Giriş"
baslik: "0.5 İlk program"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++20)"
---

## 0.5 İlk program

```cpp
#include <iostream>

int main()
{
    std::cout << "Merhaba\n";
}
```

`main` fonksiyonunun geri dönüş türü `int` olmak zorundadır ve `void` olamaz. `main`'in
sonuna `return`'e rastlamadan ulaşılması `return 0;` ile aynı etkiyi yapar; değer döndüren
sıradan fonksiyonlar arasında bu ayrıcalık yalnızca `main`'indir.

`main` iki parametreyle de tanımlanabilir: `int main(int argc, char* argv[])`. Bu biçimde
program, başlatılırken verilen komut satırı argümanlarını alır (Cilt II, Kısım 11.2).

`std::cout` ve akım mekanizması Kısım 26'nın konusudur; buradaki kullanım yeterlidir.
