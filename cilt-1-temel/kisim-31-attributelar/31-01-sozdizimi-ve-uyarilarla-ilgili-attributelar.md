---
cilt: "I — Temel"
kisim: "31 — Attribute'lar"
baslik: "31.1 Sözdizimi ve Uyarılarla İlgili Attribute'lar"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 31.1 Sözdizimi ve Uyarılarla İlgili *Attribute*'lar

**Bir *attribute*, bir bildirime ya da deyime derleyici ve okur için ek bilgi ekler;
`[[...]]` biçiminde yazılır.** Terim çevrilmeden kullanılıyor. `[[` ile `]]` arasına bir
*attribute* ya da virgülle ayrılmış birden çok *attribute* yazılır; bazıları parantez
içinde bir yazı alır (`[[deprecated("gerekçe")]]`). *Attribute* nitelediği şeyin yanına
yazılır: bir bildirimin başına, `class`, `struct`, `union`, `enum` ya da `namespace`
(C++17'den itibaren) sözcüğü ile adın arasına (`enum class`'ta `class`'tan sonra), bazı
bildirimlerde adın ardına, ya da bir deyimin önüne:

```cpp
[[nodiscard]] int hesapla();                         // fonksiyon bildiriminin başında
struct [[nodiscard]] Sonuc { int kod; };             // sınıf adının önünde
using Bayt [[deprecated]] = unsigned char;           // tür eş isminin ardında
```

Bir sınıfı, `enum`'u ya da isim alanını nitelemek için *attribute* anahtar sözcükten
sonra; `using` ile yazılan tür eş isminde ve C++17'den itibaren numaralandırıcıda adın
ardına yazılır. Bildirimin başına yazılan *attribute* türü değil, o bildirimle tanıtılan
adları (değişken, fonksiyon, veri elemanı …) niteler.

*Attribute* adları anahtar sözcük değildir; `nodiscard` adlı bir değişken tanımlanabilir.
Her standart *attribute*'un hangi bildirime ya da deyime uygulanabileceği bellidir; başka
bir yere yazılması sentaks hatasıdır:

```cpp
[[fallthrough]] int sayac = 0;                       // sentaks hatası
```

Standardın tanımlamadığı *attribute*'ların davranışı gerçeklemeye bağlıdır (Kısım 2.5).
C++17'den itibaren, bunlardan gerçeklemenin tanımadığı yok sayılır; standart bir
*attribute*'un ise yeri ve yazılışı her zaman denetlenir.

C++20'nin standart *attribute*'ları şunlardır:

| *Attribute* | Sürüm | Ne söyler |
|------------------------|---------|-----------------------------------------------------|
| `noreturn` | C++11 | Fonksiyon çağırana geri dönmez |
| `carries_dependency` | C++11 | *Concurrent* programlamada, `std::memory_order::consume` ile okunan bir değere bağımlılık parametre ya da geri dönüş değeri üzerinden fonksiyona girer ya da fonksiyondan çıkar (Kısım 31.2) |
| `deprecated` | C++14 | Adın kullanılması artık önerilmiyor |
| `fallthrough` | C++17 | `case`/`default` bilerek sonrakine geçiyor |
| `maybe_unused` | C++17 | Ad bilerek kullanılmamış olabilir |
| `nodiscard` | C++17 | Geri dönüş değeri göz ardı edilmemeli |
| `likely`, `unlikely` | C++20 | Bu yol daha olası ya da daha az olası |
| `no_unique_address` | C++20 | Veri elemanı ayrı bir adres gerektirmeyebilir |

Bu alt bölüm uyarılarla ilgili dört *attribute*'u anlatıyor; ötekiler Kısım 31.2'de.

**Uyarılarla ilgili *attribute*'lar derleyiciye bir uyarı vermesini ya da vermemesini
önerir; uyarı zorunlu değildir.** Standart bu dört *attribute* için derleyiciye bir uyarı
zorunluluğu getirmez; yazılış kurallarının dışında yalnızca önerilen bir uygulama tarif
eder.

**`[[nodiscard]]`, geri dönüş değerinin göz ardı edilmemesi gerektiğini söyler.** Bir
fonksiyon bildirimine, bir sınıf ya da `enum` bildirimine yazılabilir. Böyle bir
fonksiyonun, ya da geri dönüş türü böyle bir sınıf veya `enum` olan bir fonksiyonun
çağrısı, değeri kullanılmadan atılırsa (örneğin tek başına bir deyim olarak yazılırsa)
derleyicinin uyarması önerilir. Değer bilerek atılıyorsa çağrının sonucu `static_cast` ile
`void`'e dönüştürülür (Kısım 10.2; `void`'e dönüştürme değeri yalnızca atar); bu durumda
uyarı önerilmez. C++20'den itibaren parantez içinde bir gerekçe yazılabilir; gerekçenin
uyarı iletisinde geçmesi önerilir. `[[nodiscard]]` bir sınıfa ya da `enum`'a yazıldığında,
o türe referans ya da gösterici döndüren fonksiyon için, geri dönüş türü `[[nodiscard]]`
yazılmış türün kendisi olmadığından uyarı önerilmez; uyarı isteniyorsa fonksiyonun
kendisine de `[[nodiscard]]` yazılır. Ayrıca `[[nodiscard]]` yazılmış bir türden ya da
`[[nodiscard]]` yazılmış bir kurucu işlevle açıkça kurulup hemen atılan nesne için de
uyarı önerilir:

```cpp
[[nodiscard]] bool kaydet(int deger);
struct [[nodiscard("hata kodu denetlenmeli")]] Hata { int kod; };
Hata ac(const char* ad);
Hata& son_hata();
struct Kilit { [[nodiscard]] Kilit(int no); };

void dene()
{
    kaydet(42);                // uyarı önerilir
    static_cast<void>(kaydet(42)); // uyarı önerilmez: değer bilerek atıldı
    ac("veri.txt");            // uyarı önerilir; iletide gerekçe geçmesi önerilir
    son_hata();                // uyarı önerilmez: ne fonksiyon ne de Hata& nodiscard
    Hata{1};                   // uyarı önerilir: nodiscard türden nesne kurulup atıldı
    Kilit{3};                  // uyarı önerilir: nodiscard kurucu işlevle kurulup atıldı
}
```

> Değerin göz ardı edilmesi bir mantık hatası ya da ciddi bir risk demekse fonksiyona ya
> da türe `[[nodiscard]]` yazılmalı; C++20'den itibaren gerekçesi de parantez içinde
> verilebilir.

**`[[maybe_unused]]`, bir adın bilerek kullanılmamış olabileceğini söyler.** Bir sınıfa,
tür eş ismine, değişkene, yapısal bağlamaya (Kısım 4.7), veri elemanına, fonksiyona,
`enum`'a, numaralandırıcıya ya da `goto` ile atlanabilen adlı bir etikete (`case` ve
`default` değil) yazılabilir. Derleyicinin o adın kullanılıp kullanılmadığına ilişkin bir
uyarı vermemesi önerilir:

```cpp
struct Kisi { const char* ad; int yas; };

void bildir([[maybe_unused]] int kod)    // arayüz gereği var, kullanılmıyor
{
    Kisi k{"Ayşe", 30};
    [[maybe_unused]] auto [ad, yas] = k;  // kullanılmasalar da uyarı verilmemesi önerilir
}
```

`[[maybe_unused]]` yazılmamış bir yapısal bağlamada da, bağlanan adlardan en az biri
kullanıldıysa uyarı verilmemesi önerilir.

**`[[deprecated]]`, bir adın kullanılmasının artık önerilmediğini söyler.** Kısım 5.2'deki
"artık önerilmiyor" standardın kendi olanakları içindi; bu *attribute* ile programcı kendi
adlarını işaretler. Bir sınıfa, tür eş ismine, değişkene, veri elemanına, fonksiyona, isim
alanına (C++17'den itibaren), `enum`'a, numaralandırıcıya (C++17'den itibaren), bir şablon
özelleştirmesine (Cilt II, Kısım 4.3–4.4) ya da bir *concept*'e (C++20'den itibaren;
Cilt II, Kısım 7) yazılabilir. Ad, `[[deprecated]]` yazılmış bildiriminden sonra, yeniden
bildirilmek ya da tanımlanmak dışında bir amaçla kullanıldığında derleyicinin bir ileti
(örneğin bir uyarı) vermesi, parantez içinde bir gerekçe varsa onu iletiye katması
önerilir:

```cpp
[[deprecated("yerine yeni_topla kullanılmalı")]] int topla(int a, int b);
enum Renk { kirmizi, mavi, lacivert [[deprecated]] };
namespace [[deprecated]] eski { void yaz(); }

int toplam = topla(1, 2);      // ileti önerilir; iletide gerekçe geçmesi önerilir
Renk renk = lacivert;          // ileti önerilir
void dene2() { eski::yaz(); }  // ileti önerilir
```

**`[[fallthrough]];`, bir `case` ya da `default` bölümünün bilerek sonrakine geçtiğini
söyler.** `switch` deyiminde bir `case` ya da `default` bölümünün sonunda `break` yoksa
akış sonraki bölüme geçer; bu bir unutkanlık da olabilir, bilerek de yapılmış olabilir.
`[[fallthrough]]` boş bir deyime (`;`) yazılır; derleyicinin bu geçiş için uyarı vermemesi
önerilir:

```cpp
void hazirla();
void baslat();

void calistir(int seviye)
{
    switch (seviye) {
    case 2:
        hazirla();
        [[fallthrough]];       // 2 için hem hazırlık hem başlatma yapılır
    case 1:
        baslat();
        break;
    }
}
```

`[[fallthrough]];` yalnızca bir `switch` içinde yazılabilir ve ardından çalışacak deyim
aynı `switch`'in bir `case` ya da `default` etiketini taşıyan bir deyim olmalıdır; değilse
sentaks hatasıdır. Örneğin `switch`'in son deyimi olarak yazılamaz. `[[fallthrough]];`
`switch`'in içindeki bir döngünün gövdesindeyse ardından çalışacak deyim de aynı gövdenin
içinde olmalı ve ona gövdenin aynı yürütülüşünde gelinmelidir; bu kurala uyulmaması da
sentaks hatasıdır.
