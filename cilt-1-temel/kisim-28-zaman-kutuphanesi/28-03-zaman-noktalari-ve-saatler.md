---
cilt: "I — Temel"
kisim: "28 — Zaman Kütüphanesi"
baslik: "28.3 Zaman Noktaları ve Saatler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 28.3 Zaman Noktaları ve Saatler

**Zaman noktası** *(time point)*, zaman çizgisi üzerindeki bir andır; bir **başlangıç
noktası** *(epoch)* ile o an arasındaki süreyle temsil edilir.
`std::chrono::time_point<Clock, Duration>` sınıf şablonu bir zaman noktasını, `Clock`
saatinin başlangıç noktasından geçen ve `Duration` türünde tutulan bir süre olarak saklar.
`Duration`'ın varsayılan şablon argümanı saatin kendi süre türüdür. Saklanan süreyi
`time_since_epoch` üye fonksiyonu verir. Varsayılan kurucu işlev başlangıç noktasını, süre
alan kurucu işlev başlangıç noktasından o süre sonrasını gösteren zaman noktasını kurar.
Süre alan kurucu işlev `explicit`'tir:

```cpp
using namespace std::chrono;

time_point<system_clock, seconds> t0;        // başlangıç noktası
time_point<system_clock, seconds> t{90s};    // başlangıç noktasından 90 saniye sonra
time_point<system_clock, seconds> t2 = 90s;  // sentaks hatası
seconds gecen = t.time_since_epoch();        // 90 s
```

**Saat, bir süre türünü, bir zaman noktası türünü ve şimdiki zamanı veren bir fonksiyonu
bir araya getirir.** Zaman noktalarının başlangıç noktası, saatin başlangıç noktasıdır.
Standart kütüphanenin saatleri şu üyeleri bildirir:

| Üye | Anlamı |
|---|---|
| `rep`, `period` | Saatin tik türü ve bir tikin uzunluğu |
| `duration` | `std::chrono::duration<rep, period>` |
| `time_point` | Saatin zaman noktası türü |
| `is_steady` | Saat geri gitmiyor, tikleri eşit aralıklıysa `true` olan statik sabit |
| `now` | Şimdiki zamanı gösteren zaman noktasını döndüren statik üye fonksiyon |

**Bu bölüm standart kütüphanenin saatlerinden üçünü anlatır.** `std::chrono::system_clock`
sistem genelindeki gerçek zaman saatinin gösterdiği zamanı verir. Standart
`std::chrono::system_clock::is_steady`'nin değerini belirtmez; yani `now`'ın ardışık iki
çağrısında ikincisinin ilkinden küçük olmayacağı güvence altında değildir. C++20 öncesinde
standart `std::chrono::system_clock`'un başlangıç noktasını belirtmiyordu; C++20'den
itibaren `std::chrono::system_clock`'un başlangıç noktası 1970-01-01 00:00:00 UTC'dir ve
UTC'nin ayarlama için araya soktuğu artık saniyeler sayılmaz; bu ölçüye Unix zamanı denir.
`std::chrono::steady_clock`'un zaman noktaları fiziksel zaman ilerledikçe hiç azalmaz ve
gerçek zamana göre sabit hızla ilerler; bu saat ayarlanamaz ve `is_steady` değeri
`true`'dur. Başlangıç noktası belirtilmemiştir; standart bu saatin zaman noktalarının
hangi tarihe karşılık geldiğini söylemez, bu yüzden bunlar ölçümde birbirinden çıkarılarak
kullanılır. `std::chrono::high_resolution_clock` tik uzunluğu en kısa olan saattir; öteki
iki saatten birinin tür eş ismi olabilir ve `is_steady` değeri belirtilmemiştir.

**Aynı saatin iki zaman noktasının farkı bir süredir.** Burada "aynı saat", iki
`std::chrono::time_point` türünün `Clock` şablon argümanının aynı olması demektir. Bir
zaman noktasına süre eklenir ya da ondan süre çıkarılır; sonuç aynı saatin bir zaman
noktasıdır ve onun süre türü de, iki zaman noktasının farkının türü de iki sürenin
toplamındaki kurala göre belirlenir (Kısım 28.2). `+=` ve `-=`, C++20'den itibaren de `++`
ve `--` (bir tik) saklanan süreyi değiştirir; zaman noktasının süre türü değişmez, bu
yüzden eklenen ya da çıkarılan süre bu türe örtülü dönüşebilmelidir. Aynı saatin iki zaman
noktası birbirinden çıkarılabilir ve karşılaştırılabilir; farklı saatlerin zaman noktaları
için bu işlemler yoktur. İki zaman noktasını toplayan bir operatör de yoktur:

```cpp
time_point<system_clock, seconds> u = t + 30min;  // 30 dakika sonrası
auto v = t + 500ms;                               // tiki bir milisaniye
seconds fark = u - t;                             // 1800 s
auto w = v - t;                                   // 500 ms, tiki bir milisaniye
bool once = t < u;                                // true

time_point<steady_clock, seconds> a{5s};
auto x = u - a;                                   // sentaks hatası: saatler farklı
auto y = t + u;                                   // sentaks hatası
```

Aynı saatin zaman noktaları arasındaki dönüşüm, süre türleri arasındaki dönüşümün kuralına
uyar (Kısım 28.2):
`std::chrono::time_point<std::chrono::system_clock, std::chrono::seconds>` örtülü olarak
`std::chrono::time_point<std::chrono::system_clock, std::chrono::milliseconds>` türüne
dönüşür, tersi örtülü yapılmaz. Ters yöndeki dönüşüm `std::chrono::time_point_cast` ile
yapılır; `std::chrono::floor`, `std::chrono::ceil` ve `std::chrono::round` zaman noktaları
için de vardır (C++17'den itibaren); bu fonksiyonların hepsi hedef süre türünü şablon
argümanı olarak alır.

```cpp
auto s = time_point_cast<seconds>(v);  // başlangıç noktasından 90 s sonra; kesir atılır
```

**Bir işin süresini ölçmek için `std::chrono::steady_clock` kullanılır.** Ölçüm sırasında
sistem saati ayarlansa da bu saat etkilenmez. İşin başında ve sonunda `now` çağrılır; iki
zaman noktasının farkı işin süresidir:

```cpp
long long fib(int n)
{
    return n < 2 ? n : fib(n - 1) + fib(n - 2);
}

void olc()
{
    auto bas = steady_clock::now();
    auto sonuc = fib(30);
    auto bit = steady_clock::now();

    duration<double> sn = bit - bas;                   // kesirli saniye
    auto ms = duration_cast<milliseconds>(bit - bas);  // tam milisaniye
    std::cout << sonuc << ": " << sn.count() << " s, " << ms.count() << " ms\n";
}
```

`std::chrono::steady_clock`'un tik türü ve tik uzunluğu belirtilmemiştir. Bu yüzden farkı
`std::chrono::milliseconds` gibi tik türü tamsayı olan bir türe örtülü dönüştüren
`std::chrono::milliseconds ms = bit - bas;` satırının derleneceği güvence altında
değildir. Hedefin tik türü bir gerçek sayı türüyse (`std::chrono::duration<double>`) ya da
dönüşüm `std::chrono::duration_cast` ile yapılırsa satır her gerçeklemede derlenir.

**`std::chrono::system_clock`'un zaman noktaları C'nin `std::time_t` türüne
çevrilebilir.** `std::time_t`, `<ctime>` başlık dosyasındaki C fonksiyonlarının (yerel
saati veren `std::localtime` gibi) kullandığı türdür.
`std::chrono::system_clock::to_time_t`, `std::chrono::system_clock::time_point` türündeki
bir zaman noktasını `std::time_t` türüne çevirir; `std::chrono::system_clock::from_time_t`
da bir `std::time_t` değerini bu türden bir zaman noktasına çevirir. Bu iki dönüşümde
`std::time_t` ile `std::chrono::system_clock::time_point`'un duyarlılığından kaba olanı
kullanılır; değerin yuvarlanması ya da kesrin atılması gerçeklemeye bağlıdır. Aşağıdaki
örnekte `simdi - 35min` bir zaman noktasıdır; süre türü toplam kuralına göre belirlenir ve
`std::chrono::system_clock::duration` türüne örtülü dönüşmeyebilir. Bu yüzden örnek bu
zaman noktasını önce `std::chrono::time_point_cast<std::chrono::system_clock::duration>`
ile `std::chrono::system_clock::time_point` türüne çevirir (gerekirse kesir atılır).
Örneğin son satırı `time_since_epoch` ile, C++20'den itibaren 1970-01-01'den bu yana geçen
tam gün sayısını verir:

```cpp
using Gun = duration<int, std::ratio<86400>>;

auto simdi = system_clock::now();
auto t35 = time_point_cast<system_clock::duration>(simdi - 35min);
std::time_t oncesi = system_clock::to_time_t(t35);  // 35 dakika öncesi
auto geri = system_clock::from_time_t(oncesi);      // t35'e eşit olmayabilir
int gun = duration_cast<Gun>(simdi.time_since_epoch()).count();  // 1970'ten bu yana
```

**C++20'den itibaren `std::chrono::system_clock`'un zaman noktaları, belli koşullar
altında, akıma tarih ve saat olarak yazdırılabilir.** `std::chrono::sys_seconds`
(C++20'den itibaren),
`std::chrono::time_point<std::chrono::system_clock, std::chrono::seconds>` için bir tür eş
ismidir. `std::cout << std::chrono::sys_seconds{0s}` `1970-01-01 00:00:00`,
`std::cout << std::chrono::floor<std::chrono::seconds>(std::chrono::system_clock::now())`
şimdiki zamanı UTC olarak yazar. Bunun için zaman noktasının tik türü gerçek sayı türü
sayılmamalı, bir tiki de bir günden kısa olmalıdır; `std::chrono::system_clock`'un tik
türü ve uzunluğu belirtilmediği için ikinci örnek,
`std::chrono::floor<std::chrono::seconds>` ile zaman noktasını bu koşulları sağlayan
`std::chrono::sys_seconds` türüne çevirir (aşağı yuvarlanır). C++20'de eklenen takvim
türleri (`std::chrono::year_month_day` gibi), saat dilimleri ve öteki saatler
(`std::chrono::utc_clock` gibi) bu bölümde anlatılmıyor.
