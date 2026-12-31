---
cilt: "I — Temel"
kisim: "7 — Varsayılan Argümanlar"
baslik: "7.5 Çağrı yerinin bilgisi: `std::source_location`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2026-12 (C++20)"
---

## 7.5 Çağrı yerinin bilgisi: `std::source_location`

`std::source_location` (`<source_location>`, C++20) kaynak koddaki bir yeri tutan
sınıftır: `file_name()` dosyanın, `function_name()` fonksiyonun adını, `line()` satırın,
`column()` sütunun numarasını döndürür. Bulunulan yeri `static` üye fonksiyonu
(Kısım 12.14) `current()` verir.

**`current()` çağrısı varsayılan argüman olarak yazılırsa, fonksiyonun bildirildiği yeri
değil, fonksiyonu çağıran kodun yerini gösterir.** Bir günlük fonksiyonu, çağıran kod
hiçbir ek argüman yazmadan nereden çağrıldığını böyle öğrenir:

```cpp
#include <iostream>
#include <source_location>
#include <string>

void gunluk(const std::string& mesaj,
            std::source_location yer = std::source_location::current())
{
    std::cout << yer.file_name() << ':' << yer.line() << " ("
              << yer.function_name() << "): " << mesaj << '\n';
}

int main()
{
    gunluk("basladi");     // bu satırın numarası ve main'in adı yazılır
    gunluk("bitti");       // bu satırın numarası ve main'in adı yazılır
}
```

Bu değerlerin ayrıntısı gerçeklemeye bağlıdır: `function_name()` yalnızca `main` de,
`int main()` de döndürebilir; varsayılan argümanın çağıran kodun yerini göstermesi de
standardın gerçeklemelere önerisidir.

`std::source_location` nesnesi sıradan bir değerdir: kopyalanır, bir kapta saklanır,
varsayılan argümanın yerine açıkça verilir. `current()` bir fonksiyonun içinde çağrılırsa
o fonksiyonun içindeki yeri gösterir. Örneğin sonundaki döngü, `izler`'in elemanlarını
sırayla dolaşır (aralık tabanlı `for`; Kısım 23.3):


<!-- kod-baglam
#include <iostream>
#include <source_location>
#include <string>
#include <vector>
void gunluk(const std::string& mesaj,
            std::source_location yer = std::source_location::current())
{
    std::cout << yer.line() << mesaj << '\n';
}
-->
```cpp
std::vector<std::source_location> izler;

void oku()  { izler.push_back(std::source_location::current()); }     // oku'nun içi
void isle() { izler.push_back(std::source_location::current()); }     // isle'nin içi

void raporla()
{
    for (const auto& yer : izler)
        gunluk("gecildi", yer);        // raporla'nın değil, saklanan yerin bilgisi
}
```

> **Standart Notu — C++20**
> **C++20 öncesi:** Dosya, satır ve fonksiyon bilgisi için `__FILE__` ve `__LINE__`
> makroları ile `__func__` değişkeni kullanılırdı. Bunlar yazıldıkları yeri gösterir; bir
> fonksiyonun gövdesinde yazıldıklarında çağıran kodun yerini vermezler. Bu yüzden günlük
> fonksiyonu genellikle bu isimleri çağrı yerinde yazan bir makroyla sarılırdı.
> **C++20 ile:** `std::source_location::current()` varsayılan argüman olarak yazılır;
> makroya gerek kalmaz. Eski isimler hâlâ geçerlidir.
