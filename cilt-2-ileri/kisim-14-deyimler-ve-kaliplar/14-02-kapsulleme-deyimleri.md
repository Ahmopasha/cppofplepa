---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.2 Kapsülleme deyimleri"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

## 14.2 Kapsülleme deyimleri

### Pimpl

**Pimpl** *(pointer to implementation)*, sınıfın gerçeklemesini, başlık dosyasında
görünmeyen bir içsel sınıfa taşır. Başlıkta yalnızca bir gösterici kalır.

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

**`const` üye fonksiyonlarda `pimpl`'e doğrudan erişmeyin.** `const` bir üye fonksiyonda
`pimpl` göstericisi `const`'tur, gösterdiği `Impl` nesnesi değildir; `const` bir
fonksiyonun gerçeklemedeki veriyi değiştirmesi sentaks hatası olmaz. Erişimi, `const`'luğu
aktaran iki fonksiyona toplayın:

```cpp
class Myclass {
    class Impl;
    std::unique_ptr<Impl> pimpl;
    Impl& impl() { return *pimpl; }
    const Impl& impl() const { return *pimpl; }      // const fonksiyonlarda bu seçilir
public:
    Myclass();
    ~Myclass();
    void func();
    int oku() const;                                 // gövdesi impl().oku() çağırır
};
```

*Pimpl*'in bedeli, her erişimde bir dolaylılık ve her nesne için bir dinamik bellek
ayırmadır.

### Fast Pimpl

*Fast pimpl*, dinamik bellek ayırmayı ortadan kaldırmak için gerçeklemeyi sınıfın
içindeki hizalanmış bir tamponda tutar (Kısım 17.8); `pimpl` göstericisine de gerek
kalmaz. `Impl` nesnesi tamponda `placement new` ile oluşturulur (Kısım 17.3):

```cpp
// gunlukcu.h
class Gunlukcu {
public:
    Gunlukcu();
    ~Gunlukcu();
    Gunlukcu(const Gunlukcu&) = delete;
    Gunlukcu& operator=(const Gunlukcu&) = delete;
    void yaz(const std::string& s);
private:
    class Impl;
    Impl& impl();
    static constexpr std::size_t boyut = 128;
    alignas(std::max_align_t) std::byte tampon[boyut];
};

// gunlukcu.cpp
class Gunlukcu::Impl {
public:
    void yaz(const std::string& s) { satirlar.push_back(s); }
private:
    std::vector<std::string> satirlar;
};

Gunlukcu::Gunlukcu()
{
    static_assert(sizeof(Impl) <= boyut);
    static_assert(alignof(Impl) <= alignof(std::max_align_t));
    new (tampon) Impl;
}

Gunlukcu::~Gunlukcu() { impl().~Impl(); }

Gunlukcu::Impl& Gunlukcu::impl()
{
    return *std::launder(reinterpret_cast<Impl*>(tampon));
}

void Gunlukcu::yaz(const std::string& s) { impl().yaz(s); }
```

- **Tamponun boyutu ve hizalaması başlıkta yazılır.** Başlık `Impl`'in tanımını görmediği
  için hizalamasını da bilmez, bu yüzden `std::max_align_t` hizalaması seçilir; boyutun
  ve hizalamanın yeterli olup olmadığı kaynak dosyada `static_assert` ile denetlenir.
  Gerçekleme büyüyüp tampona sığmazsa başlık da değişir.
- **Ömrü siz yönetirsiniz.** Sonlandırıcı işlev `Impl`'inkini elle çağırır. Derleyicinin
  yazacağı kopyalama yalnızca baytları kopyalardı; bu yüzden kopyalama silindi. Kopyalama
  ya da taşıma gerekiyorsa `Impl`'inkileri çağıran fonksiyonlar kaynak dosyada yazılır.
- **`std::launder` gereklidir** (`<new>`, C++17'den itibaren). `reinterpret_cast` tek
  başına, tampondaki `Impl` nesnesini değil tamponun ilk baytını gösteren bir değer verir;
  onunla `Impl`'in üyelerine erişmek tanımsız davranıştır. `std::launder` aynı adresteki
  `Impl` nesnesini gösteren bir gösterici döndürür.

> **Standart Notu — C++23**
> **C++23 öncesi:** Tampon, `<type_traits>` içindeki `std::aligned_storage` ile de
> bildirilirdi: `std::aligned_storage_t<boyut, alignof(std::max_align_t)> tampon;`.
> **C++23 ile:** `std::aligned_storage` artık önerilmiyor; yerine yukarıdaki gibi
> `alignas` ile hizalanmış bir `std::byte` dizisi yazılır.
> **Neden değişti:** Arayüzü hataya açıktı: `::type` yazmayı unutmak ya da hizalamayı
> vermemek derlenen ama yanlış kod üretebiliyordu; sağlanan boyutun bir üst sınırı da
> yoktu (P1413R3).

### Attorney-Client

`friend` bildirimi, Cilt I Kısım 12.16'da belirtildiği gibi sınıfın **bütün** `private` ve
`protected` üyelerini açar. *Attorney-Client*, bu erişimi daraltır.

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
