---
cilt: "I — Temel"
kisim: "29 — Rastgele Sayı Üretimi"
baslik: "29.1 Rastgele Sayı Motorları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 29.1 Rastgele Sayı Motorları

**`<random>` kütüphanesinde rastgele sayıları iki ayrı bileşen üretir: motor ve dağılım.**
Bu kütüphane C++11'den itibaren vardır. Bir **rastgele sayı motoru** *(random number
engine)* her çağrıldığında belirli bir aralıkta işaretsiz bir tamsayı verir; aralıktaki
her değerin gelme olasılığı (ideal olarak) eşittir. Bir **dağılım** *(distribution)* ise
motorun verdiği sayıları istenen aralığa ve olasılıklara göre dönüştürür (örneğin 1 ile 6
arasında bir zar değeri). Bu bölüm önce motorları, ardından dağılımları anlatıyor.

**`std::mt19937` gibi sınıf şablonunu ve parametrelerini standardın belirlediği motorların
algoritması standartta yazılıdır; böyle bir motor aynı başlangıçtan her gerçeklemede aynı
sayıları üretir.** Motor bir **durum** *(state)* tutar: her çağrıda durumunu bir sonrakine
ilerletir ve durumundan bir sayı hesaplar. Böyle bir motorda ikisinin de nasıl yapılacağı
standartta yazılıdır. Dağılımlarda böyle bir zorunluluk yoktur: dağılımların algoritması
gerçeklemeye bağlıdır; bu yüzden böyle bir motor aynı başlangıçtan çalışsa bile bir
dağılımın verdiği değerler gerçeklemeden gerçeklemeye değişebilir (dağılımlar bölümün
devamında anlatılıyor). Bu bölümün örnekleri `std::mt19937` motorunu kullanır (Mersenne
Twister algoritması). `std::mt19937`, `std::mersenne_twister_engine` sınıf şablonunun
belirli parametrelerle tür eş ismidir ve 0 ile 2³² − 1 arasında (ikisi dahil) sayı üretir.
Varsayılan kurucu işlevle kurulan bir `std::mt19937`'nin 10000. çağrısının 4123659995
değerini vermesi standartta yazılı bir koşuldur:

```cpp
std::mt19937 eng;                    // varsayılan kurucu işlevle
auto ilk = eng();                    // 3499211612
auto en_kucuk = std::mt19937::min(); // 0
auto en_buyuk = std::mt19937::max(); // 4294967295
eng.discard(9998);                   // 9998 çağrıyı atlar
auto onbininci = eng();              // 4123659995
```

Motor bir fonksiyon nesnesidir: sayıyı çağrı operatörü (`eng()`) verir. `discard(z)`
motorun durumunu `z` kez çağrılmış gibi ilerletir. Statik üye fonksiyonlar `min` ve `max`
üretilebilecek en küçük ve en büyük değeri verir. Motorun ürettiği işaretsiz tamsayı türü,
sınıfın `result_type` tür eş ismiyle verilir (örneğin `std::mt19937::result_type`).
`<random>` başka motorlar da tanımlar; 64 bitlik sayılar için `std::mt19937_64` vardır.
`std::default_random_engine` de bir tür eş ismidir, ama hangi motoru gösterdiği
gerçeklemeye bağlıdır; bu yüzden ürettiği sayılar gerçeklemeden gerçeklemeye değişebilir.

**Motorun ilk durumunu tohum değeri belirler.** Bir **tohum** *(seed)* değeri motorun
kurucu işlevine ya da `seed` üye fonksiyonuna verilir. Tohum verilmezse motor, o türün
varsayılan ilk durumuyla kurulur (`std::mt19937` için bu, `std::mt19937::default_seed`,
yani 5489 tohumuyla kurulmak demektir). Aynı türden ve aynı tohumla kurulan iki motor aynı
sayı dizisini üretir; program her çalıştığında aynı diziyi üretmek (örneğin bir testi
tekrarlanabilir kılmak) için tohum sabit tutulur. Her çalışmada başka bir dizi isteniyorsa
tohum değişen bir kaynaktan alınır:

```cpp
std::mt19937 e1{76324u};             // sabit tohum: her çalışmada aynı dizi

auto t = std::chrono::steady_clock::now().time_since_epoch().count();
std::mt19937 e2(static_cast<std::mt19937::result_type>(t));  // saate bağlı tohum

std::mt19937 e3(std::random_device{}());  // std::random_device'tan alınan tohum
e1.seed(12345u);                     // durumu yeni tohumla baştan kurar
```

Saat tohumlu satır, `std::chrono::steady_clock`'un tik türünün (Kısım 28.3'e göre
belirtilmemiştir) bir tamsayı türü olduğunu varsayar; tamsayıdan işaretsiz bir türe
dönüşüm her değer için tanımlıdır.

`std::random_device`, **belirlenimci olmayan** *(nondeterministic)*, yani başlangıç
durumundan hesaplanamayan rastgele sayılar üretmek için tasarlanmış bir sınıftır; her
çağrısı `unsigned int` türünden bir değer verir. Ancak standart, değerlerin belirlenimci
olmayan biçimde üretileceğine güvence vermez; değerlerin nasıl üretildiği gerçeklemeye
bağlıdır: gerçeklemenin olanakları yetmiyorsa `std::random_device` de bir motorla
gerçeklenebilir ve o zaman her çalışmada aynı değerleri verebilir. `std::random_device` de
bir motor gibi işaretsiz tamsayılar verir, ama bir motor değildir: tohum almaz, `discard`
gibi motor üye fonksiyonları yoktur; bu bölümde motorlara tohum vermek için kullanılır.
`std::random_device` kopyalanamaz; örnekteki `std::random_device{}()` geçici bir nesne
kurar ve onun çağrı operatörünü çağırır. `std::random_device` kurulamazsa ya da bir sayı
alamazsa `std::exception`'dan türemiş, gerçeklemeye bağlı türde bir hata gönderir
(Kısım 18.4).

**Aynı türden iki motor, gelecekte üretecekleri sayılar aynıysa eşittir.** `==` bunu
karşılaştırır. Motorun durumu `<<` ile bir akıma yazılıp `>>` ile geri okunabilir; okunan
durum, yazıldığı andaki sayı dizisini sürdürür:

```cpp
std::mt19937 m1, m2;
bool esit = m1 == m2;                // true: ikisi de varsayılan tohumla kuruldu
m1();
esit = m1 == m2;                     // false: m1 bir adım ilerde
m2();
esit = m1 == m2;                     // true

std::stringstream ss;
ss << m1;                            // m1'in durumunu yazıya döker
auto a = m1();
ss >> m1;                            // kaydedilen durumu geri yükler
auto b = m1();                       // a ile aynı değer
```

**Motor kopyalandığında durumu da kopyalanır.** Kopya, aslının üreteceği sayıların
aynısını üretir. Bu yüzden bir motoru değerle alan bir fonksiyona vermek, motorun
kendisini ilerletmez. `std::generate` ve `std::generate_n` (Kısım 23.19) çağrılabiliri
değerle alır:

```cpp
std::mt19937 m3;
std::mt19937 yedek = m3;
std::vector<std::mt19937::result_type> v1, v2, v3;
std::generate_n(std::back_inserter(v1), 3, m3);  // m3'ün kopyası kullanılır
std::generate_n(std::back_inserter(v2), 3, m3);  // v2, v1 ile aynı
bool ayni = m3 == yedek;             // true: m3 ilerlemedi
std::generate_n(std::back_inserter(v3), 3, [&m3] { return m3(); });  // m3 ilerler
ayni = m3 == yedek;                  // false: m3 üç adım ilerledi
```

Lambda ifadesi motoru referansla yakaladığı için (Kısım 24.3) `v3`'ü dolduran satırda
`m3`'ün kendisi ilerler. `v3` de `v1` ile aynı üç değeri alır: kopyalar, `m3`'ün
kendisinin üreteceği sayıları üretmişti. Motor değerle aktarılırsa her kopya, kopyalandığı
andaki durumdan başlayarak aynı diziyi üretir; programın farklı yerlerinden tek bir
dizinin devamını almak için tek bir motor paylaşılabilir. Bunun bir yolu, `static` ömürlü
bir motoru referansla döndüren bir fonksiyondur (Kısım 8.6):

```cpp
std::mt19937& motor()
{
    static std::mt19937 m(std::random_device{}());
    return m;
}

auto sayi = motor()();               // motor() referans döndürür, () sayıyı üretir
```
