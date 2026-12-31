---
cilt: "I — Temel"
kisim: "18 — Exception Handling"
baslik: "18.4 Standart hata sınıfları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 18.4 Standart hata sınıfları

Standardın kütüphane fonksiyonları için yazdığı hatalar `std::exception` sınıfından
türeyen sınıflardandır. Bu sayede `std::exception` türüne referans alan tek bir `catch`
bloğu bunların hepsini yakalayabilir; standartta hangi hataları gönderebileceği yazılmamış
fonksiyonların hatalarının türü ise gerçeklemeye bağlıdır. (Sizin türlerinizin
işlemlerinden çıkan hatalar ise `std::exception`'dan türemek zorunda değildir.) Aşağıda bu
hiyerarşinin bir kısmı var:

```
std::exception
├── std::logic_error          — programcı hatası, önceden önlenebilirdi
│   ├── std::invalid_argument
│   ├── std::domain_error
│   ├── std::length_error
│   ├── std::out_of_range
│   └── std::future_error
├── std::runtime_error        — programın dışından gelen, kolayca kestirilemeyen durum
│   ├── std::range_error
│   ├── std::overflow_error
│   ├── std::underflow_error
│   └── std::system_error
│       └── std::ios_base::failure
├── std::bad_alloc
├── std::bad_cast
├── std::bad_typeid
├── std::bad_function_call
├── std::bad_weak_ptr
└── std::bad_exception
```

Ağaçtaki bazı sınıflar dilin ya da kütüphanenin belirli bir olanağına bağlıdır.
`std::bad_alloc`, örneğin bir `new` ifadesi bellek ayıramadığında gönderilir
(`new (std::nothrow)` ise `nullptr` döndürür; Kısım 15.4). `std::bad_cast`, referans
türüne yapılan bir `dynamic_cast` başarısız olduğunda (Kısım 19.2); `std::bad_typeid`,
`typeid` operandı çok biçimli bir sınıf türünü (Kısım 17.6) gösteren boş bir göstericiye
`*` uygulanarak elde edildiğinde (Kısım 19.3) gönderilir. `std::system_error`, bir hata
koduyla ilişkili hata durumlarını bildirir. Giriş çıkış akımları, işlemlerde saptadıkları
hataları varsayılan olarak hata göndererek bildirmez; bu biçimde ayarlandıklarında
gönderdikleri hataların tabanı `std::ios_base::failure`'dır ve bu sınıf
`std::system_error`'dan türer. `std::bad_weak_ptr`, süresi dolmuş bir `std::weak_ptr`
(Kısım 25.4) `std::shared_ptr`'ın kurucu işlevine verildiğinde gönderilir;
`std::weak_ptr`'ın `lock()` fonksiyonu ise hata göndermez. `std::bad_function_call`,
hedefi olmayan bir `std::function` nesnesi çağrıldığında gönderilir (Kısım 32.2).
`std::future_error` ve `std::bad_exception` Cilt II'deki olanaklara bağlıdır:
`std::future_error`, `std::future` ve `std::promise` ile ilgili hataları bildirir
(Cilt II, Kısım 15.5); `std::bad_exception`, `std::current_exception` işlenen hata
nesnesini kopyalarken hata çıkar ve bu hata da döndürülemezse kullanılır (Cilt II,
Kısım 13.4).

`std::exception` sınıfının `what()` üye fonksiyonu, hatayı açıklamak için bir yazı
döndürür. `std::runtime_error{"sıfıra bölme"}` nesnesinde bu, verdiğiniz yazıdır;
`std::bad_alloc` gibi sınıflarda ise yazının içeriği gerçeklemeye bağlıdır. `what()`,
`noexcept` (Kısım 18.8) olarak bildirilmiş sanal bir fonksiyondur; kendi hata
sınıflarınızda geçersiz kılabilirsiniz, ama sizinki de `noexcept` olmak zorundadır:
`const char* what() const noexcept override`.

Kendi hata sınıfınızı yazarken bu hiyerarşiden türetin:

```cpp
class VeritabaniHatasi : public std::runtime_error {
public:
    using std::runtime_error::runtime_error;    // kalıtımla alınan kurucu işlevler
};
```

`using` bildirimi taban sınıfın kurucu işlevlerini kullanılabilir yapar (Kısım 17.12).
Türetme sayesinde sizin hatanız da `catch (const std::exception&)` ile yakalanabilir hâle
gelir.

Yerleşik türden değerleri (`int`, `const char*`) göndermek mümkündür ama yapılmamalıdır;
bunlar `std::exception`'dan türemediği için `catch (const std::exception&)` bloğu onları
yakalamaz ve `what()` ile açıklama alınamaz.
