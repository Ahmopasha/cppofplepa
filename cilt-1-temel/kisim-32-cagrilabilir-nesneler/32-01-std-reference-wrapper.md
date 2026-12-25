---
cilt: "I — Temel"
kisim: "32 — Çağrılabilir Nesneler"
baslik: "32.1 `std::reference_wrapper`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 32.1 `std::reference_wrapper`

Bir referans hayata geldikten sonra başka bir nesneye bağlanamaz ve kaplarda öğe olamaz:
`std::vector<int&>` sentaks hatasıdır. **`std::reference_wrapper<T>`, bir nesneye ya da
fonksiyona referans tutan, ama kendisi kopyalanabilen ve atanabilen bir sınıftır**
(`<functional>`):

```cpp
int x = 10, y = 20;

std::reference_wrapper<int> r{x};
++r;                       // x: 11
r = y;                     // r artık y'yi gösterir, x değişmez
++r;                       // y: 21
r.get() = 5;               // y: 5
r = 7;                     // sentaks hatası: geçici nesneye bağlanamaz
```

Atama, gösterilen nesneyi değiştirmez; `r`'yi başka bir nesneye bağlar. Nesnenin kendisine
`get()` ile erişilir. `T&` beklenen yerde dönüşüm örtülüdür, `++r` bu sayede çalışır. `.`
operatörü ise dönüşüm yapmaz: gösterilen nesnenin üyelerine `r.get().size()` biçiminde
erişilir.

`std::reference_wrapper` boş olamaz: varsayılan kurucu işlevi yoktur ve geçici bir nesneye
bağlanamaz. Gösterdiği nesnenin ömrünü uzatmaz; nesne yok edilmişse geriye bir
*dangling reference* (Kısım 8.2) kalır.

### `std::ref` ve `std::cref`

`std::ref(x)` bir `std::reference_wrapper<int>`, `std::cref(x)` ise yalnızca okumaya izin
veren bir `std::reference_wrapper<const int>` döndürür. Değerle parametre alan bir
fonksiyon şablonuna nesnenin kendisini vermek için kullanılırlar:

```cpp
template <typename T>
void artir(T t) { ++t; }

int a = 10;
artir(a);                  // T: int, kopya artar; a: 10
artir(std::ref(a));        // T: std::reference_wrapper<int>; a: 11
```

`std::make_pair` ve `std::make_tuple` bu sarmalayıcıyı tanır ve öğeyi gerçek bir referans
yapar (Kısım 23.26). Algoritmalar, koşul ya da işlem olarak verilen çağrılabilirleri
değerle alır; `std::ref`, büyük bir fonksiyon nesnesinin kopyalanmasını önler:

```cpp
struct Yasak_degil {
    std::set<int> yasaklar;
    bool operator()(int n) const { return !yasaklar.contains(n); }
};

const Yasak_degil olcut{{3, 5, 8}};
std::vector<int> v{1, 3, 4, 5, 9}, sonuc;

/*
 * sonuc: 1 4 9; olcut kopyalanmadı
 */
std::copy_if(v.begin(), v.end(), std::back_inserter(sonuc), std::ref(olcut));
```

Bu çalışır, çünkü `std::reference_wrapper` nesnesi çağrıldığında çağrıyı gösterdiği
nesneye iletir.

### Kaplarda referans tutmak

`std::list`'in iteratörleri rastgele erişimli olmadığı için liste `std::sort` ile
sıralanamaz. Öğelere referans tutan bir `std::vector` ise sıralanabilir; öğeler
kopyalanmaz, listenin sırası da değişmez:

```cpp
std::list<std::string> isimler{"derya", "ali", "can"};
std::vector<std::reference_wrapper<std::string>> sirali(isimler.begin(), isimler.end());

std::sort(sirali.begin(), sirali.end(),
          [](const std::string& a, const std::string& b) { return a < b; });

/*
 * sirali: alican cancan deryacan
 * isimler: deryacan alican cancan
 */
for (std::string& s : sirali)
    s += "can";
```

Karşılaştırma ölçütü gereklidir: `std::reference_wrapper<std::string>` nesneleri `<` ile
doğrudan karşılaştırılamaz, lambdanın `const std::string&` parametreleri ise örtülü
dönüşümü sağlar.
