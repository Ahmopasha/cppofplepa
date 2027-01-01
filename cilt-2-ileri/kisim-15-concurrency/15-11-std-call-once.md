---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.11 `std::call_once`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.11 `std::call_once`

Bazı işler, kaç iş parçacığı isterse istesin **yalnızca bir kez** yapılmalıdır: ilk
kullanımda kurulan bir nesne, bir kez okunan bir ayar dosyası. `<mutex>` başlığındaki
`std::call_once` bunu sağlar. İşin yapılıp yapılmadığını `std::once_flag` türünden bir
bayrak tutar.

```cpp
#include <mutex>

std::once_flag bayrak;
std::unique_ptr<int> deger;

void kur() { deger = std::make_unique<int>(656); }

int oku()
{
    std::call_once(bayrak, kur);      // kur yalnızca bir kez çalışır
    return *deger;
}
```

İlk argüman bayrak, ikincisi çağrılacak fonksiyon ya da başka bir çağrılabilir nesnedir;
varsa sonraki argümanlar ona geçirilir.

`oku`'yu birçok iş parçacığı aynı anda çağırabilir. Biri `kur`'u çalıştırırken ötekiler
`std::call_once` içinde onun bitmesini bekler; iş yapıldıktan sonraki çağrılar `kur`'u
çalıştırmadan döner. Hepsi `kur`'un yazdığını görür; bu yazma ile `*deger`'i okumak
arasında *data race* yoktur.

**"Bir kez" bayrağa bağlıdır, fonksiyona değil.** Aynı bayrakla farklı fonksiyonlar
verilirse, hata gönderilmedikçe yalnızca biri çalışır:

```cpp
std::once_flag kayit;

void foo() { std::call_once(kayit, [] { std::cout << "foo kaydetti\n"; }); }
void bar() { std::call_once(kayit, [] { std::cout << "bar kaydetti\n"; }); }

int main()
{
    std::jthread t1{foo};
    std::jthread t2{bar};
}       // iki satırdan yalnızca biri yazılır; hangisi olacağı belli değildir
```

**Fonksiyon hata gönderirse iş yapılmış sayılmaz.** Hata, fonksiyonu çalıştıran
`std::call_once` çağrısından dışarı çıkar; aynı bayrağı bekleyen ya da sonradan gelen bir
çağrı işi kendi verdiği fonksiyonla yeniden dener.

### Yerel `static` nesneyle karşılaştırma

Kısım 17.5'te anlatılan yerel `static` nesne de iş parçacığı güvenli biçimde, bir kez ilk
değer alır; ilk değer verme sırasında hata gönderilirse bir sonraki geçişte yeniden
denenir. Program boyunca tek olan bir nesne için, örneğin *Singleton*'da (Kısım 14.9), bu
yeter; `std::call_once` gerekmez. Aynı garanti bir fonksiyonu bir kez çağırmak için de
kullanılabilir (hemen çağrılan lambda: Kısım 12.5):

```cpp
void ayarlari_oku() { std::cout << "ayarlar okundu\n"; }

void ayarlari_bir_kez_oku()
{
    [[maybe_unused]] static const bool tamam = [] { ayarlari_oku(); return true; }();
}
```

Bir üye fonksiyondaki yerel `static` nesne, sınıfın bütün nesneleri için ortaktır. İş
**her nesne için ayrı ayrı** bir kez yapılacaksa bayrak veri elemanı olur:

```cpp
class Rapor {
public:
    const std::string& metin() const
    {
        std::call_once(bayrak_, [this] { metin_ = hazirla(); });
        return metin_;
    }

private:
    std::string hazirla() const { return "uzun süren bir hesabın sonucu"; }

    mutable std::once_flag bayrak_;      // her Rapor nesnesinin kendi bayrağı
    mutable std::string metin_;
};
```

`std::once_flag` kopyalanamaz ve taşınamaz; bu yüzden `Rapor` da kopyalanamaz ve
taşınamaz. Bayrağı "yapılmadı" durumuna geri döndüren bir üye fonksiyon da yoktur.
