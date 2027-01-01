---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.1 `new` ifadesi ile `operator new` farkı"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.1 `new` ifadesi ile `operator new` farkı

Cilt I Kısım 15.2'de `new` ifadesinin iki iş yaptığı söylenmişti: bellek ayırmak ve
nesneyi hayata getirmek. Bu iki işin **ayrı ayrı** özelleştirilebilir olması, bölümün
konusudur.

| Yazım | Ne yapar |
|---|---|
| `new T` | *new ifadesi* — bellek ayırır **ve** kurucu işlevi çağırır |
| `operator new` | Yalnızca ham bellek ayırır; kurucu işlev çağırmaz |

`operator new` sıradan bir fonksiyondur. En sık kullanılan biçiminin imzası
`void* operator new(std::size_t)`'dir ve `new T` ifadesi arka planda kural olarak onu
çağırır. `new T[n]` ise yine kural olarak `operator new[]`'i çağırır; hizalaması
varsayılandan, yani `operator new`'un ek argüman olmadan garanti ettiği hizalamadan katı
olan türlerde (Kısım 17.8) de C++17'den itibaren, hizalamayı `std::align_val_t` türünden
ikinci bir argümanla alan biçimler yeğlenir. Uygun bir hizalamalı biçim yoksa (ör. sınıf
yalnızca boyut alan biçimi bildirmişse) boyut alan biçim çağrılır; gereken hizalamayı o
biçim kendisi sağlamalıdır. `operator new`'un en sık kullanılan biçimi `std::malloc`'a
benzer, ama ondan başlıca üç farkı vardır: ayırma başarısız olursa, kurulu bir *new
handler* varsa onu çağırıp yeniden dener; *new handler* yoksa boş gösterici döndürmez,
`std::bad_alloc` gönderir (bkz. Kısım 17.4); program da kendi tanımıyla onun yerini
alabilir.

Aynı şekilde `delete` ifadesi kural olarak önce (sınıf türlerinde) sonlandırıcı işlevi
çağırır, sonra bir `operator delete` fonksiyonunu çağırır: `void operator delete(void*)`
ya da boyutu da alan `void operator delete(void*, std::size_t)`. Hizalaması varsayılandan
katı türlerde C++17'den itibaren bunların `std::align_val_t` de alan biçimleri yeğlenir.
Global boyutlu biçim C++14'ten itibaren vardır. Global fonksiyonlarda, tür tamamlanmışsa
tek nesne silinirken boyutlu biçim seçilir; dizi silmede (`operator delete[]` biçimleri
arasında) bu, elemanlar *trivial* olmayan sonlandırıcı işlevli bir sınıf türündense
geçerlidir. Diğer durumlarda (ör. bir `int` dizisinin `delete[]` ile silinmesi) hangisinin
seçileceği belirtilmemiştir. Sınıf düzeyindeki biçimler için bkz. Kısım 17.2.
