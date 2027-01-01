---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.8 Stateless lambda ve positive lambda"
kaynak: "ders notları"
kutular: ["Standart Notu — C++20"]
son_kontrol: "2027-01 (C++23)"
---

## 12.8 *Stateless lambda* ve *positive lambda*

Yakalama listesi boş (`[]`) olan lambdaya **stateless lambda** denir. Belirleyici olan
listenin boş olmasıdır: gövdesi hiçbir şey yakalamasa da `[=]` ya da `[&]` ile yazılan
lambda bu gruba girmez. *Stateless lambda*, öbür lambdalarda bulunmayan üç özellik taşır:
fonksiyon göstericisine dönüşür (`this` ile bildirilen parametresi yoksa; Kısım 12.1),
varsayılan olarak kurulabilir ve atanabilir.

### *Positive lambda*

Fonksiyon göstericisine dönüşüm, hedef tür yazıldığında kendiliğinden yapılır. Hedef türün
yazılmadığı yerde lambda kapanış türünden bir nesne olarak kalır. Göstericiye dönüşebilen
ve genelleştirilmemiş bir lambdanın önüne tekli `+` operatörü konursa dönüşüm orada da
yapılır; bu yazıma **positive lambda** denir:

```cpp
auto f = [](int x) { return x * 2; };      // f: kapanış türünden
auto p = +[](int x) { return x * 2; };     // p: int (*)(int)
```

Tekli `+` operatörünün operandı aritmetik, kapsamlandırılmamış `enum` ya da gösterici
türünden olabilir. Kapanış türü bunlardan biri değildir; ifade ancak lambda fonksiyon
göstericisine dönüştürülürse geçerli olur, `+` da göstericinin değerini olduğu gibi verir.

En çok şablonlarda işe yarar. Parametrenin türü argümandan çıkarılacaksa lambdanın
göstericiye dönüşümü denenmez:

```cpp
template<typename T>
void func(T fonk) { std::cout << fonk(4) << '\n'; }

void cagir()
{
    func([](int x) { return x * 5; });     // T: kapanış türü
    func(+[](int x) { return x * 5; });    // T: int (*)(int)
}
```

`+` olmadan her lambda ayrı bir özelleştirme üretir; `+` ile, aynı türden göstericiye
dönüşen lambdalar tek özelleştirmeyi paylaşır. Parametre `R (*)(P)` biçimindeyse ve `R`
ile `P` argümandan çıkarılacaksa dönüşüm çağrıdan önce açıkça yapılmalıdır; en kısa
yolu `+` yazmaktır:

```cpp
template<typename R, typename P>
R uygula(R (*fonk)(P), P x) { return fonk(x); }

int a = uygula(+[](int i) { return i * 2; }, 21);    // 42; R ve P: int
int b = uygula([](int i) { return i * 2; }, 21);     // sentaks hatası: R çıkarılamaz
```

İkinci kullanımı, farklı lambdaları aynı türden bir değişkende tutmaktır. Kapanış türleri
ayrı olduğu için bir lambda, başka bir lambdayla oluşturulmuş değişkene atanamaz;
fonksiyon göstericisine atanabilir:

```cpp
auto islem = +[](int x) { return x * 2; };

void degistir()
{
    islem = [](int x) { return x + 1; };       // işlem artık bir ekliyor
}
```

Yakalama listesi boş olmayan lambdada bu dönüşüm olmadığından `+` sentaks hatasıdır.
Genelleştirilmiş lambdada da öyledir: hangi parametre türünün istendiği belli değildir.
Orada hedef türü yazın: `int (*q)(int) = [](auto x) { return x; };`.

### Varsayılan olarak kurma ve atama

C++20'den itibaren *stateless lambda*'nın kapanış türü varsayılan olarak kurulabilir,
aynı kapanış türünden nesneler de birbirine atanabilir. Asıl yararı, ölçütünün (Cilt I,
Kısım 23.13) ya da silicisinin (Kısım 17.9) türünü şablon argümanı olarak alan
sınıflardadır; ölçüt ya da silici nesnesini sınıf kendisi kurabilir:

```cpp
auto buyuk = [](int a, int b) { return a > b; };

decltype(buyuk) k;                             // varsayılan olarak kurulur
std::set<int, decltype(buyuk)> s{3, 1, 2};     // sırası: 3 2 1
```

Atama ise bu sınıfların nesneleri birbirine atanırken işe yarar; örneğin silicisi lambda
türünden olan `std::unique_ptr` nesnelerinin taşıyarak atanması, silicinin de atanabilir
olmasını gerektirir.

Yakalama listesi boş olmayan lambdanın nesneleri birbirine atanamaz, kapanış türü
varsayılan olarak da kurulamaz; orada nesne verilmelidir:

```cpp
void dene(int m)
{
    auto kalan = [m](int a, int b) { return a % m < b % m; };

    std::set<int, decltype(kalan)> t(kalan);   // geçerli: ölçüt nesnesi verildi
    decltype(kalan) z;                         // sentaks hatası: varsayılan kurulamaz
}
```

### `decltype` içinde lambda

C++20'den itibaren lambda ifadesi, `decltype` ve `sizeof` gibi değerlendirilmeyen
bağlamlarda (Kısım 5.5) ve şablon argümanlarında da yazılabilir. Varsayılan olarak
kurulabilmeyle birleşince lambda, kullanılacağı türün içine yazılabilir:

```cpp
using MutlakSira = decltype([](int a, int b) { return std::abs(a) < std::abs(b); });
std::set<int, MutlakSira> s{9, -3, 12, -5};    // sırası: -3 -5 9 12

using Kapat = decltype([](std::FILE* f) { std::fclose(f); });
std::unique_ptr<std::FILE, Kapat> dosya{std::fopen("a.txt", "r")};
```

`using` ile ad vermek yalnızca okunurluk için değildir. Her lambda ifadesinin türü ayrı
olduğundan (Kısım 12.1) aynı lambda iki yerde yazılırsa iki ayrı tür oluşur:

```cpp
std::set<int, decltype([](int a, int b) { return a > b; })> x;
std::set<int, decltype([](int a, int b) { return a > b; })> y;

static_assert(!std::is_same_v<decltype(x), decltype(y)>);
```

Bu ayrımı bilerek kullanan bir örnek ve başlık dosyalarındaki sonucu Kısım 14.10'dadır.

> **Standart Notu — C++20**
> **C++20 öncesi:** Kapanış türünün varsayılan kurucu işlevi yoktu, kopyalayan atama
> fonksiyonu da silinmişti. Ölçüt nesnesi elle verilirdi:
> `std::set<int, decltype(buyuk)> s(buyuk);`. Lambda ifadesi değerlendirilmeyen bağlamda,
> şablon argümanında, `using` ile yapılan tür eş ismi bildiriminde ve `typedef`
> bildiriminde yazılamazdı.
> **C++20 ile:** *Stateless lambda* varsayılan olarak kurulur ve atanır; lambda ifadesi bu
> yerlerde de yazılabilir (P0315R4).
> **Neden değişti:** Varsayılan olarak kurma ve atama, lambda aynı işi yapan bir fonksiyon
> nesnesinin kullanıldığı yerlerde kullanılabilsin diye eklendi (P0624R2).
