---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.2 Kapsülleme deyimleri"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 14.2 Kapsülleme deyimleri

### Pimpl

Sınıfın gerçeklemesini, başlık dosyasında görünmeyen bir içsel sınıfa taşır. Başlıkta
yalnızca bir gösterici kalır.

```cpp
// myclass.h
class Myclass {
    class Impl;                          // tamamlanmamış tür
    std::unique_ptr<Impl> pimpl;
public:
    Myclass();                           // tanımı kaynak dosyada olmalı
    ~Myclass();                          // tanımı kaynak dosyada olmalı
    void func();
};
```

İki kazancı vardır. **Derleme bağımlılığı kırılır**: gerçeklemede yapılan değişiklik,
başlığı dahil eden dosyaların yeniden derlenmesini gerektirmez. Ayrıca sınıfın veri
elemanları gerçeklemeden bağımsız kalır: `Impl`'e veri elemanı eklense de `Myclass`'ın
tanımı değişmez. Kütüphaneler bunu, güncellenen kütüphanenin yeniden derlenmemiş kullanıcı
koduyla çalışabilmesi, yani **ikili uyumluluk** *(binary compatibility)* için kullanır;
ama ikili uyumluluk standardın konusu değildir, ne zaman sağlandığını standart belirtmez.

Sonlandırıcı işlevin tanımı kaynak dosyada, `Impl`'in tanımından sonra olmalıdır; başlıkta
`= default` yazarsanız, sınıfı kullanan ve `Impl`'in tamamlanmamış olduğu kodda
`std::unique_ptr` tamamlanmamış türü yok etmeye çalışır; bu bir sentaks hatasıdır. Aynısı
kurucu işlev için de geçerlidir: kurucu işlev, bir hata durumunda hayata gelmiş veri
elemanlarını yok edebilmek için onların sonlandırıcı işlevlerini de kullanır. Bu, Cilt I
Kısım 2.6'daki tamamlanmamış tür kısıtının en sık karşılaşılan sonucudur.

Bedeli, her erişimde bir dolaylılık ve her nesne için bir dinamik bellek ayırmadır.
**Fast Pimpl**, bu ayırmayı ortadan kaldırmak için gerçeklemeyi sınıfın içindeki
hizalanmış bir tamponda tutar; `placement new` ile oluşturulur (bkz. Kısım 17.3).
Karşılığında gerçeklemenin boyutunu ve hizalamasını başlıkta bildirmek zorunda kalırsınız.

### Attorney-Client

`friend` bildirimi, Cilt I Kısım 12.16'da belirtildiği gibi sınıfın **bütün** `private` ve
`protected` üyelerini açar. Attorney-Client, bu erişimi daraltır.

Araya bir vekil sınıf konur; asıl sınıf yalnızca ona `friend` verir, vekil sınıf da
yalnızca gerekli üyeleri kendi `private` bölümünden seçilmiş taraflara açar.

```cpp
class Myclass {
    void gizli_a();
    void gizli_b();
    friend class Vekil;
};

class Vekil {
    static void gizli_a(Myclass& m) { m.gizli_a(); }    // yalnızca a açılıyor
    friend class Musteri;
};
```

### Hidden Friend

Sınıf içinde `friend` olarak **tanımlanan** ve başka hiçbir yerde bildirilmeyen bir
fonksiyon, sıradan isim aramada bulunmaz; yalnızca ADL yoluyla, argümanlarından biri o
sınıfla ilişkili olduğunda bulunur (bkz. Cilt I Kısım 14.4).

Kazancı, fonksiyonun yalnızca gerektiği yerde aday olmasıdır. Çağrıdaki argümanlardan
hiçbiri o sınıfla ilişkili değilse fonksiyon aday listesine girmez; başka türden
argümanlarla, örtülü bir dönüşüm üzerinden seçilme ihtimali de böylece ortadan kalkar.

### Thread-Safe Interface

Sınıfın `public` fonksiyonları kilidi alır (bkz. Kısım 15.3), `private` fonksiyonları
almaz. `public` fonksiyonlar işi birbirini değil `private` fonksiyonları çağırarak
yaptırır; böylece aynı kilit iki kez alınmaya çalışılmaz. Bir `std::mutex`'i zaten
kilitlemiş bir iş parçacığının onu yeniden kilitlemesi tanımsız davranıştır.

```cpp
class Guvenli {
    mutable std::mutex m;
    void ekle_impl(int);                    // kilit almaz
public:
    void ekle(int x)
    {
        std::lock_guard kilit{m};
        ekle_impl(x);                       // impl'ler birbirini çağırabilir
    }
};
```

`std::lock_guard` kilidi oluşturulurken alır, kapsam bitince bırakır. `std::mutex`
nesnesinin `mutable` olması gerekir; `const` üye fonksiyonlarda da kilitlenebilmesi için
(bkz. Cilt I Kısım 12.15).
