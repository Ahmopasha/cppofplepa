---
cilt: "I — Temel"
kisim: "15 — Dinamik Ömürlü Nesneler"
baslik: "15.2 `new` ve `delete`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 15.2 `new` ve `delete`

C dilinde dinamik bellek işlemleri kütüphane fonksiyonlarıyla yapılır. C++'ta bunlar
**operatör düzeyinde** işlemlerdir.

```cpp
Myclass* p = new Myclass{10};
delete p;

int* a = new int[100];
delete[] a;
```

`new` iki iş yapar: bellek ayırır ve nesneyi hayata getirir. `new Myclass{10}` örneğinde
bu, kurucu işlevin çağrılmasıdır; `new int[100]` gibi yerleşik türde ilk değer
belirtilmezse elemanlara değer verilmez ve bu değerleri okumak tanımsız davranıştır
(*default-initialization*, Kısım 3.2); `new int[100]{}` yazılırsa elemanlar sıfırla ilk
değer alır. `delete` de iki iş yapar: sınıf türünde sonlandırıcı işlevi çağırır ve belleği
geri verir. `std::malloc` ve `std::free` ise kurucu ve sonlandırıcı işlev çağırmaz,
nesneye ilk değer vermez; sınıf nesnesi oluşturup yok etmek için `new` ve `delete` yerine
kullanılmamalıdır.

Küme parantezi içinde ilk değerler verilirse eleman sayısı yazılmayabilir; dizi
bildiriminde olduğu gibi verilen değerlerden bulunur:

```cpp
int* b = new int[]{1, 2, 3};          // 3 eleman
char* s = new char[]{"merhaba"};      // 8 eleman: sondaki '\0' dahil

delete[] b;
delete[] s;
```

**Eşleştirme kuralı kesindir.** Tek nesne `delete` ile, dizi `delete[]` ile bırakılır.
Karıştırmak tanımsız davranıştır. Hangisinin yazılacağını `new` ifadesindeki köşeli
parantez değil, ayrılan nesnenin türü belirler: bir dizi türüne `Satir` diye eş isim
verilmişse (Kısım 16.1) `new Satir` de dizi ayırır ve `delete[]` ister.

Değeri `nullptr` olan bir göstericiye `delete` ya da `delete[]` uygulamak güvenlidir ve
hiçbir şey yapmaz; denetim yazmanıza gerek yoktur.
