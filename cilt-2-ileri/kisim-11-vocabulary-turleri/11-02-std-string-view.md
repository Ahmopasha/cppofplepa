---
cilt: "II — İleri"
kisim: "11 — Vocabulary Türleri"
baslik: "11.2 `std::string_view`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 11.2 `std::string_view`

Bir karakter dizisine **sahiplenmeyen görünümdür.** İçinde yalnızca bir gösterici ve bir
uzunluk tutar; bellek ayırmaz, kopyalamaz.

```cpp
#include <string_view>

void yazdir(std::string_view sv);

std::string s{"merhaba"};
yazdir(s);              // kopyalama yok
yazdir("merhaba");      // geçici std::string oluşmuyor
yazdir(s.substr(0, 3)); // dikkat — substr yeni bir std::string döndürür
```

Cilt I Kısım 20.6'da yalnızca adı geçmişti. Kazancı şudur: `const std::string&`
parametreli bir fonksiyona `const char*` geçirirseniz geçici bir `std::string` oluşur ve
yazı ona kopyalanır; bunun için dinamik bellek ayrılıp ayrılmadığını standart belirtmez
(yaygın gerçeklemelerde kısa yazılar için küçük yazı optimizasyonu, Cilt I Kısım 20.6).
`std::string_view` ile geçici `std::string` oluşmaz.

**Tehlikesi sahiplenmemesidir.** Gösterdiği yazı yok olursa elinizde *dangling* bir
görünüm kalır:

```cpp
std::string_view bozuk()
{
    std::string s{"gecici"};
    return s;              // s yok olacak, görünüm dangling olacak
}
```

Kural şudur: **`std::string_view`'ü parametre olarak alın, veri elemanı olarak
saklamayın.** Argüman ifadesinde oluşturulan geçici bir `std::string`, çağrıyı içeren tam
ifadenin sonuna kadar yaşar; bu yüzden ona bakan görünüm çağrı süresince geçerli kalır.
Veri elemanında saklanan bir görünüm için böyle bir güvence yoktur; kaynağın ömrünü sizin
izlemeniz gerekir.

İkinci bir incelik: `std::string_view`'ün gösterdiği dizi **sonlandırıcı boş karakter
içermek zorunda değildir.** `data()`'nın döndürdüğü göstericiyi, boş karakterle biten yazı
bekleyen C arayüzlerine vermeyin; görünümün kendisinden bir `std::string` oluşturup
(`std::string{sv}`) onun `c_str()` sonucunu verin.

### Komut satırı argümanları

`main`, `int main(int argc, char* argv[])` biçiminde tanımlanırsa `argc` argümanların
sayısını, `argv[0]`'dan `argv[argc - 1]`'e kadar olan göstericiler de argümanların
yazılarını verir. `argc` sıfırdan büyükse `argv[0]` programın çağrıldığı addır ya da
boş yazıdır. `argv[argc]` her zaman boş göstericidir. Bütün argümanlar tek satırda bir
`std::vector`'e alınabilir:

```cpp
int main(int argc, char* argv[])
{
    std::vector<std::string_view> args{argv, argv + argc};

    for (auto a : args)
        std::cout << a << '\n';

    if (args.size() > 1 && args[1] == "--yardim")
        std::cout << "kullanım: ...\n";
}
```

`argv` ve `argv + argc` bir iteratör aralığıdır; her `char*`'dan bir `std::string_view`
oluşturulur, yazılar kopyalanmaz. Görünümler *dangling* hâle gelmez: argüman yazıları
`main` çalıştığı sürece geçerlidir, `args` da `main`'in yerel nesnesidir. Karşılaştırma da
kolaylaşır: `args[1] == "--yardim"` yazıların içeriğini, `argv[1] == "--yardim"` ise iki
göstericiyi karşılaştırır.
