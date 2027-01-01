---
cilt: "II — İleri"
kisim: "1 — Değer Kategorileri ve Referans Semantiği"
baslik: "1.2.8 `decltype(auto)` ve perfect returning"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2027-01 (C++23)"
---

### 1.2.8 `decltype(auto)` ve *perfect returning*

C++14'ten itibaren kullanılabilen `decltype(auto)`, `auto` gibi türü ilk değer veren
ifadeden çıkarır; ama bunu `auto`'nun değil **`decltype`'ın kurallarıyla** yapar: tür
çıkarımında ifade `decltype`'ın operandıymış gibi ele alınır (Kısım 1.1.4). `auto`
referanslığı ve üst düzey `const`luğu düşürür (Cilt I, Kısım 4.2), `decltype(auto)`
ikisini de korur:

```cpp
int&& foo();
int& baz();
int x = 4;
const int cx = 5;
int& rx = x;

decltype(auto) a = x;        // int
decltype(auto) b = cx;       // const int — auto olsaydı int
decltype(auto) c = rx;       // int&      — auto olsaydı int
decltype(auto) d = foo();    // int&&     — auto olsaydı int
decltype(auto) e = baz();    // int&      — auto olsaydı int
decltype(auto) f = 12;       // int       — PR-Value
decltype(auto) g = (x);      // int&      — parantez: isim kuralı uygulanmaz, L-Value
```

`decltype(auto)` tek başına yazılır; `const`, `&` ya da `*` ile birleştirilemez. İlk
değeri de bir ifade olmalıdır, `=` ardına küme parantezli liste yazılamaz:

<!-- kod-baglam
int x = 4;
-->
```cpp
decltype(auto)& h = x;         // sentaks hatası
const decltype(auto) i = x;    // sentaks hatası
decltype(auto) j = {x};        // sentaks hatası: {x} bir ifade değildir
```

Bir fonksiyonun geri dönüş türü olarak yazıldığında aynı kural `return` deyimindeki
ifadeye uygulanır. Çıkarılan tür referanssa ve ifade otomatik ömürlü bir yerel nesneyi,
değerle alınan bir parametreyi, `return` deyiminde oluşan ya da otomatik ömürlü yerel bir
referansa bağlanarak ömrü uzatılmış geçici bir nesneyi ya da bunların bir parçasını
(örneğin bir veri elemanını ya da dizi elemanını) gösteriyorsa fonksiyon **dangling
reference** döndürür. (Değerle alınan parametrede referans, gerçeklemeye bağlı olarak
fonksiyon dönünce ya da en geç çağrıyı içeren tam ifadenin sonunda geçersizleşir; iki
durumda da dönen referansa güvenilemez.)

```cpp
struct Myclass { int i = 0; };

decltype(auto) f1() { return Myclass{}; }        // Myclass — PR-Value
decltype(auto) f2(Myclass m) { return m; }       // Myclass — parantezsiz isim
decltype(auto) f3(int i) { return i + 1; }       // int     — PR-Value
decltype(auto) f4(int i) { return i++; }         // int     — PR-Value

decltype(auto) f5(int i) { return ++i; }         // int&: dangling reference
decltype(auto) f6(int i, int j) { return i >= j ? i : j; }   // int&: dangling reference
decltype(auto) f7() { return (Myclass{}.i); }    // int&&: dangling reference
decltype(auto) f8(Myclass m) { return (m); }     // Myclass&& (C++23): dangling reference
```

`f2` ile `f8` arasındaki tek fark parantezdir. `return m;` nesneyi değerle döndürür;
`return (m);` içindeki `(m)` ise isim kuralının dışında kalır ve parantez `m`'nin
taşınmaya uygunluğunu (Kısım 1.1.2) etkilemediği için C++23'ten itibaren X-Value'dur.
`f7`'de de belirleyici olan parantezdir: `return Myclass{}.i;` parantezsiz üye erişimi
olduğu için `int` döndürürdü; parantezli biçim ise X-Value olduğu için `int&&` verir ve
`return` deyimindeki tam ifadenin sonunda yok edilen geçici nesnenin üyesine referans
döndürür. Geri dönüş türü `auto` olsaydı parantezin bir etkisi olmazdı.

**Asıl kullanım yeri, başka bir fonksiyonu çağırıp sonucunu olduğu gibi geri veren
fonksiyonlardır.** Mükemmel gönderim argümanların türünü, `const`luğunu ve L-Value mu
R-Value mu olduğunu koruyarak iletir (Kısım 1.2.5); sonucun türünü ve değer kategorisini
bozmadan döndürmeye de **perfect returning** denir. (`Args&&... args` bir parametre
paketidir; bkz. Kısım 4.5.)

```cpp
template<typename F, typename... Args>
decltype(auto) cagir(F&& f, Args&&... args)
{
    return std::forward<F>(f)(std::forward<Args>(args)...);
}
```

`f` `int&` döndürüyorsa `cagir` da `int&`, `int` döndürüyorsa `int`, `int&&` döndürüyorsa
`int&&` döndürür; `f`'nin geri dönüş türü `void` ise `cagir`'ınki de `void` olur. Geri
dönüş türü `auto` olsaydı referanslar düşer, sonuç değerle döndürülürdü; `auto&&` olsaydı,
değer döndüren bir `f` için *dangling reference* oluşurdu; çağrının ürettiği geçici
nesnenin ömrü `return` ile uzamaz.

Geri dönüş türü yazılmayan bir lambda da türü `auto` kurallarıyla çıkarır; sonucu olduğu
gibi döndürmek için türü sondan yazmak gerekir:

```cpp
int& bar(int& r);

auto l1 = [](auto&& r) { return bar(std::forward<decltype(r)>(r)); };   // int döndürür
auto l2 = [](auto&& r) -> decltype(auto) {                             // int& döndürür
    return bar(std::forward<decltype(r)>(r));
};
```

Çağrıyla `return` arasında bir iş yapılacaksa sonuç `decltype(auto)` ile bildirilen bir
değişkende tutulur ve **parantezsiz** döndürülür:

```cpp
template<typename F, typename... Args>
decltype(auto) cagir_ve_kaydet(F&& f, Args&&... args)
{
    decltype(auto) sonuc = std::forward<F>(f)(std::forward<Args>(args)...);
    // ... örneğin çağrının bittiği kaydedilir
    return sonuc;
}
```

`f` `int&`, `int` ya da `int&&` döndürdüğünde `return sonuc;` aynı türü verir; `int&&`
durumunda deyimi geçerli kılan, `sonuc`'un C++23'ten itibaren `return`'de X-Value
olmasıdır. `return (sonuc);` yazılsaydı, `f` değer döndürdüğünde *dangling reference*
oluşurdu. Bu biçim `void` döndüren bir `f` için kullanılamaz: `sonuc` `void` türünden
olamaz, böyle bir çağrı sentaks hatasıdır.

**`decltype(auto)` geri dönüş türü, sonucu olduğu gibi iletmek için yazılmalı.** Yerel bir
nesneyi ya da hesaplanan bir değeri döndüren fonksiyonda `auto` ya da açıkça yazılan tür
yeterlidir.

> **Standart Notu — C++23**
> **C++23 öncesi:** `return` deyimindeki `(m)` ve `sonuc` L-Value'dur. Bu yüzden `f8`'in
> geri dönüş türü `Myclass&` olur; `cagir_ve_kaydet`'te `f` R-Value referans
> döndürüyorsa `return sonuc;` sentaks hatasıdır. C++17'den itibaren bu durum
> `if constexpr` (Kısım 5.4) ve `std::is_rvalue_reference_v<decltype(sonuc)>`
> (Kısım 5.3) ile ayrılır, yalnızca o dalda `return std::move(sonuc);`, diğer dalda
> `return sonuc;` yazılırdı.
> **C++23 ile:** Taşınmaya uygun isim `return`'de X-Value'dur (Kısım 1.1.2). `f8`
> `Myclass&&` döndürür, `return sonuc;` bu üç durumda da (`int&`, `int`, `int&&`)
> geçerlidir.
> **Neden değişti:** Örtülü taşıma kuralı değer kategorisiyle ifade edilerek
> sadeleştirildi (Kısım 1.1.2).
