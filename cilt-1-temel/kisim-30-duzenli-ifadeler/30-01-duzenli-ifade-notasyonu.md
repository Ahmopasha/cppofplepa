---
cilt: "I — Temel"
kisim: "30 — Düzenli İfadeler"
baslik: "30.1 Düzenli İfade Notasyonu"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 30.1 Düzenli İfade Notasyonu

**Bir düzenli ifade, metinler için bir kalıbı küçük bir notasyonla tarif eder.** Bir
**düzenli ifade** *(regular expression)* "dört rakam" gibi bir kuralı yazıya döker; bu
kuralla bir yazının kalıba uyup uymadığı sınanabilir, bir metinde kalıba uyan parçalar
bulunup değiştirilebilir ya da metin parçalara ayrılabilir. `<regex>` kütüphanesi
C++11'den itibaren vardır. Bu bölüm önce notasyonu, sonra kütüphaneyi anlatıyor.

Kalıp bir `std::regex` nesnesine yazı olarak verilir. Bir yazının **eşleşme** *(match)*
sağlayıp sağlamadığını iki fonksiyon sınar: `std::regex_match` yazının bütünü kalıba
uyuyorsa, `std::regex_search` bir parçası uyuyorsa `true` döndürür (ikisinin ayrıntıları
bölümün devamında):

```cpp
std::regex sayi{R"(\d+)"};                          // bir ya da daha çok rakam

bool b1 = std::regex_match("2024", sayi);           // true
bool b2 = std::regex_match("20a24", sayi);          // false: 'a' rakam değil
bool b3 = std::regex_search("Ocak 2024", sayi);     // true: "2024" parçası uyar
```

Bundan sonraki örneklerde bir yazının kalıba "uyması", yazının bütününün uyması
(`std::regex_match`'in `true` döndürmesi) demektir; yazının bir parçasının uyması "parça
bulur" diye anılır.

**Kalıplar en rahat ham yazı sabitiyle yazılır.** Notasyon ters bölüyü çok kullanır;
C++'ın sıradan yazı sabitlerinde de ters bölü kaçış dizisi başlatır. Kalıptaki her `\`
sıradan bir yazı sabitinde `\\` diye yazılmalıdır: `\d+` kalıbı `"\\d+"` olur. Sıradan
yazı sabitindeki `"\."` ise anlamını standardın belirlemediği bir kaçış dizisidir:
gerçekleme bunu hiç desteklemeyebilir, destekliyorsa anlamı gerçeklemeye bağlıdır. `"\b"`
gibi C++'ta anlamı olan bir kaçış dizisi ise kalıba ters bölüyü değil, o karakteri (burada
geri silme karakterini) verir. Ham yazı sabitinde (Kısım 2.8) ters bölü olduğu gibi kalır:
`R"(\d+)"` ile `"\\d+"` aynı yazıdır.

**Notasyonun bazı karakterleri kendi anlamlarının dışında bir anlam taşır.** Varsayılan
olarak `std::regex` ECMAScript'in düzenli ifade **dilbilgisini** *(grammar)* kullanır
(ECMAScript, JavaScript dilinin dayandığı standarttır; C++ standardı onun 1999 tarihli 3.
baskısındaki dilbilgisini, bazı ekleme ve değişikliklerle kullanır); başka dilbilgileri
kurulumda seçilebilir. Sık kullanılan öğeler şunlardır:

| Öğe | Anlamı |
|----------------------|-----------------------------------------------------------------|
| `.` | Satır sonu karakterleri (`\n`, `\r` gibi) dışında herhangi bir karakter |
| `[aei]` | Köşeli parantez içindeki karakterlerden biri |
| `[^aei]` | Köşeli parantez içindekilerin dışında bir karakter |
| `[d-m]` | `d` ile `m` arasındaki karakterlerden biri (`d` ve `m` dahil) |
| `[[:digit:]]` | Adı verilen **karakter sınıfından** *(character class)* bir karakter |
| `\d`, `\s`, `\w` | Sırasıyla: rakam; boşluk karakteri (boşluk, sekme, satır sonu gibi); harf, rakam ya da `_` |
| `\D`, `\S`, `\W` | Sırasıyla bunların dışında bir karakter |
| `*` | Önceki öğeden sıfır ya da daha çok |
| `+` | Önceki öğeden bir ya da daha çok |
| `?` | Önceki öğeden sıfır ya da bir |
| `{n}`, `{n,}`, `{n,m}` | Önceki öğeden tam `n`, en az `n`, `n` ile `m` arası (ikisi de dahil) |
| `x\|y` | `x` ya da `y` |
| `(...)` | Gruplama; eşleştiği parça ayrıca saklanır |
| `(?:...)` | Yalnızca gruplama |
| `\1`, `\2`, ... | 1., 2., ... `(...)` öğesinin eşleştiği parçanın aynısı |
| `\b`, `\B` | **Kelime sınırı** *(word boundary)*, kelime sınırı olmayan yer |
| `^`, `$` | Yazının başı, yazının sonu |

Hangi karakterlerin harf sayılacağını **yerel ayar** *(locale)*, yani dile ve bölgeye
bağlı ayarları taşıyan `std::locale` nesnesi belirler. Program bu ayarı değiştirmedikçe
yalnızca `a`–`z` ve `A`–`Z` harf sayılır; `ş`, `ğ`, `ı` gibi harfler `\w`'ye uymaz.
`std::regex` yazıyı tek tek `char` elemanları olarak eşler; bu harfler birden çok `char`
tutuyorsa (örneğin UTF-8'de) yerel ayar değiştirilse de tek bir `\w` harfin tamamına
uymaz; `\w+` kalıbının uyacağı da güvence altında değildir.

Özel bir karakteri kendi anlamıyla kullanmak için önüne `\` konur: `.zge` kalıbı `izge`,
`ezge` gibi yazılara uyar; yalnızca `.zge` yazısına uyan kalıp `\.zge`'dir.

**Köşeli parantez tek bir karakteri tarif eder.** `k[aei]r` kalıbı `kar`, `ker` ve `kir`'e
uyar; `k[^aei]r` bunlara değil `kor`'a uyar. Köşeli parantez içinde `-` bir aralık
bildirir: `k[d-m]r` kalıbı `kfr`'ye uyar, `kar`'a uymaz. Köşeli parantez içinde `.`, `*`,
`+`, `?`, `(` gibi karakterler kendi anlamını taşır; `-` başta ya da sonda yazılırsa
aralık değil kendisidir (`[-+]`). Aralıklar ve karakterler yan yana yazılabilir:
`[a-f0-9xy]`. `[:digit:]` gibi bir karakter sınıfı yalnızca köşeli parantezin içinde bu
anlamı taşır; bu yüzden tek başına `[[:digit:]]` diye yazılır ve başka karakterlerle
birleşebilir. `\d` ile `[[:digit:]]`, `\s` ile `[[:space:]]`, `\w` ile `[_[:alnum:]]` aynı
anlamdadır; `ar\dxy` kalıbı `ar7xy`'ye, `\d\s\d` kalıbı `9 9`'a uyar.

**Nicelik** *(quantifier)* **bildiren öğeler kendilerinden önceki öğeye uygulanır:**

```cpp
std::regex sifir_ya_da_cok{"ba*k"};   // "bk", "bak", "baaaak" uyar
std::regex en_az_bir{"ba+k"};         // "bak", "baaaak" uyar; "bk" uymaz
std::regex secimlik{"ba?k"};          // yalnızca "bk" ve "bak" uyar
std::regex tam_uc{"ba{3}k"};          // yalnızca "baaak" uyar
std::regex en_az_uc{"ba{3,}k"};       // "baaaaaak" uyar; "baak" uymaz
std::regex uc_ile_alti{"ba{3,6}k"};   // "baaak" ile "baaaaaak" arası uyar
```

`{n,m}` içine boşluk yazılmaz: `ba{3, 6}k` gibi geçersiz bir kalıpla kurulan `std::regex`
hata gönderir (ayrıntısı bölümün devamında).

**Parantez öğeleri gruplar; `|` seçeneklerden birini seçer.** `(ar){2,4}` kalıbında
nicelik parantezin içindeki kalıbın tamamına uygulanır: `arar` ve `arararar` uyar. `|` en
düşük öncelikli öğedir: `ka|el` kalıbı `ka` ya da `el` yazısına uyar; `kal` ya da `kel`
için `k(a|e)l` yazılır. `(...)` biçimindeki parantezin içindeki kalıba **alt ifade**
*(sub-expression)* denir. Bir alt ifadenin eşleştiği parça ayrıca saklanır ve sonradan
kullanılabilir; yalnızca gruplamak için `(?:...)` yazılır. `(?:...)` bir alt ifade
değildir; eşleştiği parça saklanmaz, numaralamada da sayılmaz.

**`\1`, `\2` gibi bir geri başvuru, o numaralı alt ifadenin eşleştiği parçanın aynısını
ister.** Bir **geri başvuru** *(back reference)* ters bölü ve bir alt ifade numarasından
oluşur; alt ifadeler açılan parantezlerine göre soldan sağa 1'den başlayarak numaralanır.
Aşağıdaki tarih kalıbında 2. alt ifadenin eşleştiği parça gün ile ay arasındaki ayıraçtır;
`\2` ay ile yıl arasında aynı ayıracın gelmesini ister:

```cpp
std::regex tarih{R"((0[1-9]|[12][0-9]|3[01])([-./])(0[1-9]|1[012])\2(19|20)\d\d)"};

bool t1 = std::regex_match("05.12.1998", tarih);   // true
bool t2 = std::regex_match("31/01/2024", tarih);   // true
bool t3 = std::regex_match("05.12-1998", tarih);   // false: ayıraçlar farklı
bool t4 = std::regex_match("05.13.1998", tarih);   // false: ay 01–12 olmalı
bool t5 = std::regex_match("31.02.2024", tarih);   // true: ayın gün sayısına bakılmaz
```

**`\b`, `^` ve `$` bir karakter değil, bir konum tarif eder.** `\b` bir kelime
karakterinin (`a`–`z`, `A`–`Z`, `0`–`9` ya da `_`) kelime karakteri olmayan bir karaktere
ya da yazının başına veya sonuna komşu olduğu konuma uyar. `\bpr[aoei]` kalıbı `proje`
içinde parça bulur, `apron` ve `alpro` içinde bulmaz; `pr[aoei]\b` yalnızca `alpro` içinde
bulur. `^` yazının başına, `$` yazının sonuna uyar. C++17'den itibaren
`std::regex::multiline` **bayrağıyla** *(flag)* (`std::regex_constants::multiline` ile
aynı sabit) kurulan bir `std::regex`'te `^` ve `$` her satırın başına ve sonuna da uyar.
Bayraklar C++'ın `|` operatörüyle birleştirilir; `std::regex::ECMAScript` varsayılan
dilbilgisini seçer ve `multiline` yalnızca bu dilbilgisinde etkilidir:

```cpp
std::regex bas{"^pr[aoei]"};
bool s1 = std::regex_search("proje bitti", bas);    // true
bool s2 = std::regex_search("bitti\nproje", bas);   // false: "pro" yazının başında değil

std::regex satir_basi{"^pr[aoei]", std::regex::ECMAScript | std::regex::multiline};
bool s3 = std::regex_search("bitti\nproje", satir_basi);  // true
```

Aşağıdaki kalıp, isteğe bağlı bir işaretten sonra yalnızca rakamlardan ve en çok bir
noktadan oluşan, rakamla biten bir sayıyı; ikincisi ise iki yanı kelime sınırı (`\b`)
olan, 0 ile 255 arasındaki bir rakam dizisini tarif eder:

```cpp
std::regex gercek{R"([-+]?[0-9]*\.?[0-9]+)"};       // "-78.5", ".7" uyar; "5." uymaz
std::regex bayt{R"(\b([0-9]|[1-9][0-9]|1[0-9][0-9]|2[0-4][0-9]|25[0-5])\b)"};
bool k1 = std::regex_search("x = 255", bayt);       // true
bool k2 = std::regex_search("256", bayt);           // false: \b'ler her parçayı engeller
bool k3 = std::regex_search("012", bayt);           // false: başta sıfır
```
