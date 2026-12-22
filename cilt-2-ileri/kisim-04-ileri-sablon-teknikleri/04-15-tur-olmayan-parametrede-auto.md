---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.15 Tür olmayan parametrede `auto`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 4.15 Tür olmayan parametrede `auto`

Tür olmayan parametrenin (Kısım 4.1) türü şablonda yazılıysa, şablon verilen argümanı o
türe dönüştürür. Her türden değer alabilsin diye tür de parametre yapılırsa, onu her
kullanımda ayrıca yazmak gerekir. C++17'den itibaren tür yerine `auto` yazılabilir;
parametrenin türü argümandan çıkarılır:

```cpp
template<typename T, T v>
struct Eski { static constexpr T deger = v; };

template<auto v>
struct Sabit {
    using tur = decltype(v);
    static constexpr tur deger = v;
};

int g = 30;

Eski<int, 5> a;     // tür ayrıca yazılır
Sabit<5> b;         // v: int
Sabit<'a'> c;       // v: char
Sabit<&g> d;        // v: int*
Sabit<g> e;         // sentaks hatası: g'nin değeri sabit ifade değil
```

`std::integral_constant` (Kısım 5.2) birinci biçimdedir. İkinci biçimde de `v` bir tür
değil, değerdir; `auto` yalnızca türünün yazılmadığını gösterir. Tür, `auto x = argüman;`
bildirimindeki gibi çıkarılır ve yapısal tür olmalıdır. Argüman yine sabit ifade
olmalıdır: `g`, `const` ya da `constexpr` olmadığı için değeri sabit ifade değildir ve
argüman olamaz, ama statik ömürlü olduğu için adresi olabilir. Otomatik ömürlü bir yerel
değişkenin adresi sabit ifade değildir, bu yüzden argüman olamaz.

**Değerler eşit, türler farklıysa özelleştirmeler de farklıdır.** `Sabit<5>` ile
`Sabit<2 + 3>` aynı türdür; `Sabit<5>` ile `Sabit<5u>` ise ayrı türlerdir, çünkü
birincide `v` `int`, ikincide `unsigned int` olur. Parametre `template<int v>` diye
bildirilseydi `5u` da `int`'e dönüştürülür, ikisi aynı tür olurdu.

`auto`, fonksiyon ve değişken şablonlarında da kullanılır:

```cpp
template<auto v>
constexpr auto iki_kati = v * 2;

template<auto v>
constexpr auto ekle(int x) { return x + v; }

static_assert(iki_kati<21> == 42);
static_assert(ekle<3>(4) == 7);
```

**`decltype(auto)` referans da çıkarabilir.** `auto` referans çıkarmaz; `decltype(auto)`
ise argümana `decltype` kurallarını uygular (Kısım 1.2.8), bu yüzden parantez sonucu
değiştirir:

```cpp
template<decltype(auto) r>
void artir() { ++r; }

int sayi = 30;

int main()
{
    artir<(sayi)>();    // r: int&; sayi 31 olur
    artir<sayi>();      // sentaks hatası: r int olur, sayi'nin değeri sabit ifade değil
}
```

**Parametre paketinde her değerin türü ayrı çıkarılır.** `template<int... Vs>` her
argümanı `int`'e dönüştürür, dönüştürülemeyeni de daraltıcı dönüşüm gerektireni de kabul
etmez (`nullptr` ve `2.5` verilemez); `template<auto... Vs>` her değerin kendi türünü
korur:

```cpp
template<auto... Vs>
constexpr auto toplam = (... + Vs);                 // katlama ifadesi: Kısım 4.6

template<auto... Vs>
struct Degerler {
    static constexpr std::size_t boyut = sizeof...(Vs);
};

static_assert(toplam<1, 2, 3> == 6);
static_assert(Degerler<1, 'a', nullptr>::boyut == 3);
```

### C++20 ile gelen argüman türleri

C++20'den itibaren yapısal tür olan sınıfların nesneleri de argüman olabilir. `auto` ile
bunun en kısa örneği lambdadır; C++20'den önce şablon argümanında lambda ifadesi de
yazılamazdı:

```cpp
template<auto f>
struct Uygula {
    template<typename T>
    auto operator()(T x) const { return f(x); }
};

Uygula<[](int x) { return x * x; }> kare;           // kare(5): 25
```

Çağrılacak fonksiyon nesnede saklanmaz, türün parçasıdır. Her lambda ifadesinin kapanış
türü ayrı olduğundan (Kısım 12.1), aynı lambda iki yerde yazılırsa iki ayrı `Uygula` türü
oluşur. Yakalama yapan lambda bu yolla verilemez; kapanış türü, yalnızca köşeli ayracı
boş olan (`[]`) lambdalarda yapısal türdür.

`std::pair` ve `std::array`, elemanlarının türü yapısalsa yapısal türdür:
`Sabit<std::pair{3, 4}>` ve `Sabit<std::array{7, 8}>` geçerlidir. Statik olmayan bir
`private` veri elemanı bulunan sınıf ise yapısal tür değildir (tam koşullar: Kısım 4.1);
parametre bu türden olamaz.

**Bir yazı, sınıf türünden parametreyle şablon argümanı yapılabilir.** Gösterici türünden
parametre yazı sabitini gösteremez; `template<const char* p>` ile bildirilen bir
şablona `"boy"` verilemez. Karakterleri kendi içine kopyalayan bir sınıf bu engeli
kaldırır:

```cpp
template<std::size_t N>
struct Yazi {
    char s[N];
    constexpr Yazi(const char (&a)[N]) { std::copy(a, a + N, s); }
};

template<Yazi ad>
struct Alan {
    static constexpr std::string_view isim{ad.s};
};

static_assert(Alan<"boy">::isim == "boy");
```

`Yazi` bir sınıf şablonunun adıdır; parametrenin türü argümandan CTAD ile (Kısım 4.7)
çıkarılır, burada `Yazi<4>` olur. `"boy"`, `Yazi`'nin kurucu işlevine giden argümandır;
şablon argümanının kendisi, karakterleri taşıyan `Yazi<4>` nesnesidir. Aynı türden iki
argüman, taban sınıfları ve veri elemanları tek tek eşitse eşit sayılır (sınıfın
`operator==` fonksiyonu kullanılmaz); bu yüzden programın neresinde yazılırsa yazılsın
`Alan<"boy">` aynı türdür.

Sınıf türünden bir parametrenin adı, `const` ve statik ömürlü bir nesneyi gösterir; `isim`
bu sayede `ad.s`'nin karakterlerini gösterebilir. Parametre sınıf türünden ya da referans
değilse adı bir PR-Value'dur: `Sabit<5>` içinde `v`'nin adresi alınamaz ve değeri
değiştirilemez.

Kayan noktalı türler de C++20 ile eklendi. Karşılaştırma yuvarlanmış değerler üzerinden
yapılır: `0.7 - 0.4` işleminin sonucu `0.3` sabitinin değerinden farklı çıkarsa
`Sabit<0.3>` ile `Sabit<0.7 - 0.4>` ayrı türlerdir.
