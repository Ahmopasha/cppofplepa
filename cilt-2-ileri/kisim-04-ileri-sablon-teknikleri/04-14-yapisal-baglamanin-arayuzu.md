---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.14 Yapısal bağlamanın arayüzü"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 4.14 Yapısal bağlamanın arayüzü

Cilt I, Kısım 4.7'de dizileri ve veri elemanlarına erişilebilen sınıfları ayrıştırdık.
`std::pair` ve `std::tuple` nesneleri ise veri elemanlarıyla değil, bir arayüzle
ayrıştırılır. C++23 standardı, bu arayüzü sağlayan `std::pair`, `std::tuple`, `std::array`
ve `std::ranges::subrange` türlerini **tuple-like** diye anar. Arayüzü kendi sınıfınız
için yazarsanız veri elemanları `private` olan bir nesneyi de ayrıştırabilirsiniz; ama
sınıfınız bu dörtlüye katılmaz, örneğin `std::apply`'a (Kısım 4.13) verilemez.

Yapısal bağlama, ilk değeri gizli bir değişkene verir ve isimleri onun öğelerine bağlar.
Öğelerin nasıl bulunacağını gizli değişkenin türü belirler. Bu türe, referanslığı
atılarak, `E` diyelim; derleyici şu sırayı izler:

1. `E` bir dizi türüyse isimler dizinin elemanlarına bağlanır.
2. `std::tuple_size<E>` tamamlanmış bir sınıf türüyse ve `value` adlı bir üyesi varsa
   arayüz kullanılır.
3. Öteki sınıflarda isimler veri elemanlarına bağlanır.

İkinci yol seçildikten sonra üçüncüye dönülmez: `std::tuple_size` özelleştirilmiş ama
arayüzün kalanı yazılmamışsa, veri elemanlarının hepsi `public` olsa da bildirim sentaks
hatasıdır.

### Arayüzün parçaları

| Parça | Ne verir |
|---|---|
| `std::tuple_size<E>::value` | Öğe sayısı; isim sayısı buna eşit olmalıdır |
| `std::tuple_element<I, E>::type` | `I` numaralı öğenin türü; numara 0'dan başlar |
| `get<I>` | `I` numaralı öğe |

Derleyici her isim için gizli bir referans tanımlar ve onu `get<I>`'nin sonucuna bağlar:

```cpp
std::tuple<int, std::string> t{456, "ulya"};

/*
 * Aşağıdaki bildirimin yaptığı kabaca şudur:
 *     auto& e = t;
 *     int& r0 = get<0>(e);             id, r0'ın bağlandığı nesnedir
 *     std::string& r1 = get<1>(e);     ad, r1'in bağlandığı nesnedir
 */
auto& [id, ad] = t;
id = 31;                                // std::get<0>(t) artık 31
```

`get` her öğe için bir kez çağrılır; isim sonradan kullanıldıkça yeniden çağrılmaz.
`auto` ile yazılan bildirimde gizli değişken `t`'nin kopyasıdır, `r0` ile `r1` yine
referanstır. Gizli değişken `get`'e, türü L-Value referansıysa L-Value, değilse (ör.
`auto` ile yazılan bildirimde) R-Value olarak verilir. `get` bir L-Value veriyorsa gizli
referans L-Value referansı, öteki durumlarda R-Value referansıdır; `get` değer
döndürüyorsa geçici nesnenin ömrü bu referansın ömrü kadar uzar. `decltype(id)` gizli
referansın türünü değil, `std::tuple_element`'in verdiği türü gösterir; burada `int`'tir.

### Kendi sınıfınız için

```cpp
class Kisi {
public:
    Kisi(int no, std::string ad) : no_{no}, ad_{std::move(ad)} { }
    int no() const { return no_; }
    const std::string& ad() const { return ad_; }

private:
    int no_;
    std::string ad_;
};

template<>
struct std::tuple_size<Kisi> : std::integral_constant<std::size_t, 2> { };

template<>
struct std::tuple_element<0, Kisi> { using type = int; };

template<>
struct std::tuple_element<1, Kisi> { using type = std::string; };

template<std::size_t I>
auto get(const Kisi& k)
{
    if constexpr (I == 0)
        return k.no();
    else
        return k.ad();
}

Kisi k{42, "ayşe"};
auto [no, ad] = k;         // no: 42, ad: "ayşe"
```

`Kisi` program tanımlı bir tür olduğu için bu iki standart şablonu özelleştirebiliriz
(Kısım 14.7). Özelleştirmeler, sınıfın ilk ayrıştırıldığı yerden önce yazılmalıdır.
`std::integral_constant` Kısım 5.2'de, `if constexpr` Kısım 5.4'te anlatılıyor. Standart,
`std::tuple_size` özelleştirmelerinin `std::integral_constant<std::size_t, N>` tabanlı
olmasını ister; yalnızca `value` üyesi yazmak bu koşulu karşılamaz.

**`get` önce sınıfta aranır.** Sınıfın, ilk şablon parametresi tür olmayan bir `get` üye
fonksiyon şablonu varsa `e.get<I>()` çağrılır. Yoksa `get<I>(e)` çağrılır ve `get`
yalnızca argümana bağlı isim aramayla (Cilt I, Kısım 16.5) bulunur; bu yüzden serbest
`get`, sınıfla aynı isim alanına yazılır; `std::tuple_size` ve `std::tuple_element`
özelleştirmeleri ise global kapsamda ya da `std` isim alanında yazılır.

Yukarıdaki `get` değer döndürür, yani isimler kopyalara bağlanır. `auto& [no, ad] = k;`
yazılsa da `no`'ya atama `k`'yi değiştirmez. Öğelerin değiştirilebilmesi için `get`
referans döndürmelidir. Aşağıdaki sınıfta `get`, `const` olan ve olmayan nesneler için
ayrı yazılmış bir üye fonksiyon şablonudur:

```cpp
class Olcum {
public:
    template<std::size_t I>
    auto& get()
    {
        if constexpr (I == 0)
            return x_;
        else
            return y_;
    }

    template<std::size_t I>
    const auto& get() const
    {
        if constexpr (I == 0)
            return x_;
        else
            return y_;
    }

private:
    int x_{1};
    double y_{2.5};
};

template<>
struct std::tuple_size<Olcum> : std::integral_constant<std::size_t, 2> { };

template<>
struct std::tuple_element<0, Olcum> { using type = int; };

template<>
struct std::tuple_element<1, Olcum> { using type = double; };

Olcum o;
auto& [x, y] = o;
x = 9;                          // o'nun ilk öğesi artık 9
const auto& [cx, cy] = o;       // cx: const int
```

Üye `get`'lerin referans niteleyicisi (Kısım 16.2) olmadığı için `auto [x, y] = o;`
bildirimi de çalışır; aynı iş referans döndüren serbest `get`'lerle yapılırsa `&&`
*overload*'u da gerekir. Bu *overload* yoksa R-Value olarak verilen gizli değişken için
`const &` *overload*'u seçilir ve `const` olmayan öğe türünün gizli referansı dönen
`const` referansa bağlanamaz.

**`get`'in döndürdüğü tür, `std::tuple_element`'in verdiği türle uyuşmalıdır.** `Kisi`
için yazılan `get`, `const std::string&` döndürseydi `auto [no, ad] = k;` sentaks hatası
olurdu: ikinci öğenin gizli referansı `std::string&` türünden olur ve `const` bir nesneye
bağlanamaz. `const auto` ile yazılan bildirimde sorun çıkmaz, çünkü öğe türü o zaman
`const std::string`'dir; `const` türler için `std::tuple_size` ve `std::tuple_element`'i
standart kütüphane kendisi sağlar. `get` değer döndürüyorsa uyuşmazlık sessiz de
kalabilir: `int` döndüren bir `get` ile `long` veren bir `std::tuple_element` derlenir ve
isim, dönüştürülmüş geçici bir `long` nesnesine bağlanır.

Standart kütüphanede `std::array` ve `std::ranges::subrange` (Kısım 8.8) da bu arayüzü
sağlar. `std::ranges::subrange` için `get` değer döndürür; isimler, aralığın başının ve
sonunun kopyalarına bağlanır:

```cpp
std::vector<int> v{1, 3, 3, 5};
auto [ilk, son] = std::ranges::equal_range(v, 3);     // son - ilk: 2
```

### Bildirimde yazılabilenler ve yakalama

Yapısal bağlama bildirimine `const`, `static` ve `thread_local` yazılabilir, `constexpr`
yazılamaz. İsimler, gizli değişken `static` ya da `thread_local` olmayan yerel bir
değişkense, lambdalarla yakalanabilir (Cilt I, Kısım 24.3); yakalanan, gizli değişkenin
bütünü değil, ismin bağlandığı öğedir. Öteki bildirimlerin (`static`, `thread_local` ya
da global) isimleri ise yakalanmadan kullanılır.

```cpp
constexpr std::pair p{3, 6};

constexpr auto [a, b] = p;                      // sentaks hatası
static auto [c, d] = p;                         // geçerli

auto [en, boy] = std::make_pair(10, 1.5);
auto topla = [en, boy] { return en + boy; };    // topla(): 11.5
```

> **Standart Notu — C++20**
> **C++20 öncesi:** Yapısal bağlama bildirimine `static` ve `thread_local` yazılamazdı.
> İsimler doğrudan yakalanamazdı; ilk değerli yakalama (`[en = en]`, Kısım 12.3)
> gerekirdi.
> **C++20 ile:** İkisi de yazılabilir; isimler kopyalanarak ya da referansla (P1381R1)
> yakalanabilir.
> **Neden değişti:** Yapısal bağlama bildirimlerinin değişken bildirimlerine göre çok
> sayıda kısıtı vardı; amaç bunları azaltmaktı (P1091R3).
