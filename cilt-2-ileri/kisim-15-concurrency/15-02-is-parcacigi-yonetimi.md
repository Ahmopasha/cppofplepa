---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.2 İş parçacığı yönetimi"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.2 İş parçacığı yönetimi

Cilt I, Kısım 27.1'de `std::thread` tanıtılmıştı. Bir iş parçacığını temsil eden
(`joinable()`) bir `std::thread` nesnesinin hayatı `join` veya `detach` çağrılmadan
biterse `std::terminate` çağrılır. Bu kural pratikte sık ihlal edilir; araya bir hata
girdiğinde `join` çağrısına hiç gelinmez.

C++20 bunu çözen bir tür ekledi:

```cpp
#include <stop_token>
#include <thread>

void is(std::stop_token st)
{
    while (!st.stop_requested()) { /* ... */ }
}

int main()
{
    std::jthread t{is};
    // sonlandırıcı işlev önce stop ister, sonra join eder
}
```

`std::jthread`, sonlandırıcı işlevinde otomatik olarak `join` eder; RAII'yi iş parçacığı
yönetimine uygular. Ayrıca **iptal desteği** getirir: `std::stop_token` üzerinden iş
parçacığına **durma isteği** *(stop request)* iletilir. İstek, sonlandırıcı işlevi
beklemeden `t.request_stop()` ile de gönderilebilir.

> Yeni kodda `std::jthread` kullanın. `std::thread`, ancak iptal ve otomatik `join`
> istemediğiniz özel durumlarda gerekir.

### Argüman geçirmek

Kurucu işlevde çağrılabilir nesneden sonra yazılan argümanlar, yeni iş parçacığında ona
geçirilir:

```cpp
void tekrarla(const std::string& ad, int kez);

std::jthread t{tekrarla, "Ulya", 3};
```

Çağrılabilir nesne ilk argüman olarak `std::stop_token` alabiliyorsa `std::jthread` onu
kendisi geçirir; yazılan argümanlar ondan sonra gelir.

Çağrılabilir nesne ve argümanlar, **kurucu işlevi çağıran iş parçacığında kopyalanır**
(R-Value ise taşınır); çağrılan fonksiyon bu kopyaları alır. Dizi argümanında yalnızca
gösterici kopyalanır; örnekteki `std::string` yeni iş parçacığında oluşturulur. Nesnenin
kendisi `std::ref` ile geçirilir (Cilt I, Kısım 32.1):

```cpp
void doldur(std::vector<int>& v) { v.push_back(31); }

std::vector<int> v;
std::jthread t{doldur, std::ref(v)};      // v'nin kendisini değiştirir
```

Burada `std::ref` yazılmazsa sentaks hatası oluşur: kopya R-Value olarak geçirilir,
`doldur`'un `const` olmayan L-Value referans parametresi ona bağlanamaz.

**Referansla ya da göstericiyle geçirilen nesne, onu kullanan iş parçacığından uzun
yaşamalıdır.** `detach` bu koşulu kolayca bozar:

```cpp
void baslat()
{
    std::vector<int> yerel{1, 2, 3};
    std::thread t{doldur, std::ref(yerel)};
    t.detach();
}       // yerel yok edildi; iş parçacığı onu kullanırsa tanımsız davranış
```

`yerel`'den sonra tanımlanan ve `detach` edilmeyen bir `std::jthread`, `yerel` yok
edilmeden önce `join` eder; bu hata oluşmaz.

### `std::this_thread`

`std::this_thread` isim alanındaki fonksiyonlar, onları çağıran iş parçacığıyla
ilgilidir (süreler ve zaman noktaları: Cilt I, Kısım 28):

| Fonksiyon | Ne yapar |
|------------------------|---------------------------------------------------------------|
| `get_id()` | İş parçacığının kimliğini döndürür |
| `sleep_for(süre)` | İş parçacığını en az bu süre kadar bekletir |
| `sleep_until(an)` | İş parçacığını bu zaman noktasına kadar bekletir |
| `yield()` | Başka bir iş parçacığının çalıştırılması için fırsat verir |

Kimliğin türü `std::thread::id`'dir. Kimlikler karşılaştırılabilir ve akıma yazılabilir;
çıktının biçimi belirtilmemiştir. `t.get_id()` ise `t`'nin temsil ettiği iş parçacığının
kimliğini verir.

```cpp
std::thread::id ana;

void kim()
{
    if (std::this_thread::get_id() == ana)
        std::cout << "ana iş parçacığı\n";
    else
        std::cout << "başka bir iş parçacığı\n";
}

int main()
{
    ana = std::this_thread::get_id();
    kim();                                // ana iş parçacığı
    std::jthread t{kim};                  // başka bir iş parçacığı
}
```

Bekleme, istenenden uzun sürebilir. Bir koşulun sağlanmasını uyuyarak beklemeyin;
bunun için `std::condition_variable` (Kısım 15.4) ya da semafor (Kısım 15.12) vardır.

`std::thread::hardware_concurrency()`, donanımın aynı anda yürütebileceği iş parçacığı
sayısını döndürür. Değer yalnızca bir ipucudur ve belirlenemiyorsa 0 olabilir.

### Karışmayan çıktı

Birden çok iş parçacığının aynı anda `std::cout`'a yazması varsayılan durumda *data race*
oluşturmaz, ama yazılan karakterler birbirine karışabilir. *Data race* güvencesi,
`std::ios_base::sync_with_stdio(false)` çağrıldıktan sonra geçerli değildir. C++20'de
gelen `std::osyncstream` (`<syncstream>`) kendisine yazılanları biriktirir ve yok
edilirken hedef akıma tek parça hâlinde aktarır:

```cpp
#include <syncstream>

void yaz(int no)
{
    std::osyncstream{std::cout} << "iş parçacığı " << no << " çalıştı\n";
}
```

Satırların bölünmemesi için o akıma yazan bütün iş parçacıkları `std::osyncstream`
kullanmalıdır.
