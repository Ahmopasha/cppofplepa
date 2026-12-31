---
cilt: "I — Temel"
kisim: "8 — Referanslar"
baslik: "8.7 Referans mı gösterici mi"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 8.7 Referans mı gösterici mi

| | Gösterici | Referans |
|---|---|---|
| İlk değer verme | isteğe bağlı | **zorunlu** (istisnalar: Kısım 8.2) |
| Sonradan başkasına bağlama | mümkün | **mümkün değil** |
| Boş olma | `nullptr` | **mümkün değil** |
| Kendisine gösterici/referans | `T**` geçerli | `T& &` **geçersiz** |
| Dizisi | `T*[N]` geçerli | `T&[N]` **geçersiz** |
| Nesne midir | evet | hayır |

Seçim kuralı şudur:

> **Referans kullanabildiğiniz her yerde referans, zorunda kaldığınız yerde gösterici
> kullanın.**

Göstericiye en çok şu durumlarda gerek duyarsınız: bağlantının isteğe bağlı olması
gerekiyorsa (yokluğu `nullptr` ile ifade edilir), sonradan başka bir nesneye
yönlendirmeniz gerekiyorsa, ya da bir dizide tutmanız gerekiyorsa. Son ikisinde
göstericinin yerini `std::reference_wrapper` da tutabilir (Kısım 32.1).

### Değer mi, referans mı, gösterici mi

Fonksiyon parametresinde seçim, fonksiyonun argümanla ne yapacağına bağlıdır. Tabloda
`T` belirli bir türün yerini tutar, şablon parametresi değildir (Kısım 8.9):

| Fonksiyon ne yapacak | Parametre | Ayrıntısı |
|----------------------------------------------------|--------------------------|----------------------|
| Yerleşik türden ya da kopyalanması ucuz bir değeri okuyacak | `T` | Kısım 8.5 |
| Kopyalanması pahalı ya da kopyalanamayan bir nesneyi okuyacak | `const T&` | Kısım 8.5 |
| Çağıranın nesnesini değiştirecek | `T&` | Kısım 8.5 |
| Nesne olmayabilir (`nullptr` geçilebilir); varsa yalnızca okuyacak | `const T*` | Kısım 8.7 |
| Nesne olmayabilir (`nullptr` geçilebilir); varsa değiştirecek | `T*` | Kısım 8.7 |
| Nesnenin kaynağını devralacak | `T&&` | Kısım 2.4.6, 13.7 |
| Dinamik ömürlü nesnenin tek sahibi olacak | `std::unique_ptr<T>` | Kısım 25.2 |
| Dinamik ömürlü nesnenin sahipliğini paylaşacak | `std::shared_ptr<T>` | Kısım 25.3 |

Son iki satır yalnızca sahiplik el değiştirecekse ya da paylaşılacaksa geçerlidir.
Nesneyi yalnızca okuyan ya da değiştiren fonksiyon, nesne `std::unique_ptr` ya da
`std::shared_ptr` ile tutuluyor olsa da yukarıdaki okuma ve değiştirme satırlarına göre
yazılır.
