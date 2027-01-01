---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.3 `placement new`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.3 `placement new`

Bellek **ayırmadan**, verilen adreste nesne oluşturur. (Standart `placement new` adını,
`new`'dan sonra parantez içinde argüman yazılan bütün biçimler için kullanır; bellek
ayıran `new (std::nothrow) T` de (Cilt I, Kısım 15.4) bunlardandır. Yaygın kullanımda ad,
burada anlatılan, adres alan biçimi belirtir.)

```cpp
#include <new>

alignas(Myclass) unsigned char tampon[sizeof(Myclass)];

Myclass* p = new (tampon) Myclass{10};     // tampon üzerinde oluştur
```

Buradaki `Myclass`, Kısım 17.2'dekinden farklı bir sınıftır; kendi `operator new`'unu
bildirmez. `new` anahtar sözcüğünden sonra parantez içinde adres verilir. `new` ifadesi bu
adresi, `<new>` başlığındaki `void* operator new(std::size_t, void*)` fonksiyonuna
geçirir. Bu fonksiyon bellek ayırmaz, aldığı adresi geri döndürür; kurucu işlev de o
adreste çağrılır.

**Sonlandırıcı işlevi elle çağırın.** Çağırmazsanız nesnenin tuttuğu kaynaklar geri
verilmez. `delete p` derlenir, ama tanımsız davranıştır: tampon, bellek ayıran bir
`operator new` çağrısından gelmemiştir.

```cpp
p->~Myclass();      // yıkımı elle yapın
```

Tipik kullanım alanları: kapların ayırdıkları ham bellekte eleman oluşturması, değeri
kendi içinde tutan `std::optional` ve `std::variant` gibi türlerin gerçeklenmesi, gömülü
sistemlerde sabit adreslere nesne yerleştirmek.

`alignas` belirteci, tamponun hizalamasının nesne için uygun olmasını sağlar; uygun hizalı
olmayan bir adreste nesne oluşturmak tanımsız davranıştır (Kısım 17.8).

Uygulama kodunda doğrudan yazmanız nadiren gerekir. Kütüphane yazarken ve standart
kütüphanenin kaynak kodunu okurken karşınıza çıkar.
