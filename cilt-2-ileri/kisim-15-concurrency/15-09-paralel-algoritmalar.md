---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.9 Paralel algoritmalar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.9 Paralel algoritmalar

C++17, STL algoritmalarının çoğuna **çalıştırma ilkesi** *(execution policy)* parametresi
ekledi. İş parçacığı ve bölme işini kütüphane üstlenir.

```cpp
#include <algorithm>
#include <execution>

std::sort(std::execution::par, v.begin(), v.end());
```

Standart dört ilke tanımlar: `std::execution::seq` (sıralı), `std::execution::par`
(paralel), `std::execution::par_unseq` (paralel ve vektörleşmiş), `std::execution::unseq`
(yalnızca vektörleşmiş, C++20). **Vektörleşme** *(vectorization)*, tek iş parçacığının
birden çok veri öğesi üzerinde birlikte çalışan komutlar kullanmasıdır.
`std::execution::seq` dışındaki ilkeler birer izindir, zorunluluk değildir:
`std::execution::par` paralel yürütmeye izin verir, ama gerçekleme işi çağıran iş
parçacığında da yapabilir.

Kullanım koşulları katıdır. Geçirdiğiniz çağrılabilir nesneler **data race üretmemeli**.
`std::execution::par_unseq` ve `std::execution::unseq` durumunda kilit almak gibi
**vektörleşmeye uygun olmayan** *(vectorization-unsafe)* kütüphane fonksiyonları da
çağrılmamalıdır; çağrılırsa davranış tanımsızdır, çünkü vektörleşme işlemlerin birbirine
geçmesine yol açar. Standart ilkelerin dördünde de algoritmanın çağırdığı bir **öğe erişim
fonksiyonundan** *(element access function)*, örneğin geçirdiğiniz karşılaştırıcıdan, hata
kaçarsa `std::terminate` çağrılır; bu hata, ilkesiz çağrıdaki gibi çağırana ulaşmaz.

Kazanç her zaman oluşmaz. Standart bir iş parçacığı kurulmasını bile garanti etmez; küçük
kaplarda paralel yürütmenin ek maliyeti kazancı aşabilir. Ölçmeden kullanmayın.
