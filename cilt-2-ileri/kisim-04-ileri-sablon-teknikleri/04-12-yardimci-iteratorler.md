---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.12 Yardımcı iteratörler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.12 Yardımcı iteratörler

Standart kütüphane, kap dışındaki şeyleri iteratör arayüzüne uyduran sınıflar sunar.

**Akım iteratörleri** *(stream iterators)*. Bir akımı kap gibi gösterir.

```cpp
std::vector<int> v{1, 2, 3};

std::copy(v.begin(), v.end(),
          std::ostream_iterator<int>{std::cout, " "});

std::vector<int> okunan{std::istream_iterator<int>{std::cin},
                        std::istream_iterator<int>{}};
```

**Ekleme iteratörleri** *(insert iterators)*. Algoritmalar kabın boyutunu değiştirmez
(Cilt I Kısım 23.7); ekleme iteratörü yazmayı kaba ekleme çağrısına çevirerek bu sınırı
aşar.

```cpp
std::vector<int> hedef;
std::copy(v.begin(), v.end(), std::back_inserter(hedef));
```

`std::back_inserter`, `std::front_inserter` ve `std::inserter` biçimleri vardır.

**`std::move_iterator`.** `*` işlemi elemanı R-Value olarak verir; bu sonuçtan nesne kuran
ya da atayan kod, taşınabilen elemanı kopyalamak yerine taşır.

```cpp
std::vector<std::string> kaynak{"a", "b", "c"};
std::vector<std::string> hedef{
    std::make_move_iterator(kaynak.begin()),
    std::make_move_iterator(kaynak.end())
};
```

Kaynak kaptaki elemanlar artık kaynağı devralınmış durumdadır (bkz. Kısım 2.5).

### Bir çıktı iteratörü yazmak

`std::copy` gibi klasik algoritmaların bir çıktı iteratöründen istediği azdır:
kopyalanabilmeli, atanabilmeli, `*it = deger`, `++it`, `it++` ve `*it++ = deger`
işlemlerini sunmalıdır. Bu işlemlerin gerçekten bir kabın elemanına erişmesi gerekmez.
`std::ostream_iterator`'ın sadeleştirilmiş bir benzeri şöyle yazılır:

```cpp
template<typename T>
class AkimYazici {
public:
    using iterator_category = std::output_iterator_tag;
    using value_type        = void;
    using difference_type   = std::ptrdiff_t;
    using pointer           = void;
    using reference         = void;

    explicit AkimYazici(std::ostream& os, const char* ayirici = "")
        : os_{&os}, ayirici_{ayirici} { }

    AkimYazici& operator=(const T& deger)
    {
        *os_ << deger << ayirici_;
        return *this;
    }
    AkimYazici& operator*() { return *this; }
    AkimYazici& operator++() { return *this; }
    AkimYazici& operator++(int) { return *this; }

private:
    std::ostream* os_;
    const char* ayirici_;
};

std::vector<int> v{3, 1, 2};
std::copy(v.begin(), v.end(), AkimYazici<int>{std::cout, " | "});  // yazılan: 3 | 1 | 2 |
```

Bütün iş atama operatöründedir. `*` ve `++` nesnenin kendisini döndürür; `*it = 3`
ifadesi bu yüzden `it = 3` ile aynıdır ve akıma yazar. Ayırıcı, sonuncusu dahil her
değerden sonra yazılır; ayırıcı verilmiş bir `std::ostream_iterator` da böyle davranır.

Akım, referans değil gösterici olarak saklanır: iteratörler atanabilir olmalıdır, referans
türünden bir veri elemanı ise sınıfın örtülü bildirilen kopyalayan atama fonksiyonunun
silinmesine yol açar. `os` bir dosya akımı da olabilir (Cilt I, Kısım 26.5); algoritma
aradaki farkı görmez.
