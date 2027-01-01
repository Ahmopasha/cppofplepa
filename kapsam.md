# Kapsam tablosu

Bu tablo, Necati Ergin'in kurs programlarındaki ve ders notlarındaki konuların kitapta
nerede anlatıldığını gösterir. Yön notlardan kitaba doğrudur: notlarda işlenen bir konu
kitapta var mı, ne kadar var? Kitabın notlarda olmayan içeriği bu tablonun konusu değildir
(onlar README'deki provenans tablosunda izlenir).

Tablo iki kısımdan oluşur: C++ kursu (Cilt I'in kaynağı) ve İleri C++ kursu (Cilt II'nin
kaynağı). Bir konunun kitaptaki yeri ciltten bağımsız yazılır; C++ kursundaki bir konu
Cilt II'de anlatılıyor olabilir.

## Kaynaklar

| Kaynak | Adres | Sürüm |
|---|---|---|
| C++ kurs programı | [`necatiergin/kurs_programlari`](https://github.com/necatiergin/kurs_programlari) · `cplusplus_kurs_icerigi.md` | `b77c888` (2025-07-09) |
| İleri C++ kurs programı | aynı depo · `ileri_cplusplus.md` | `093000c` (2026-09-08) |
| C++ ders notları | [`Ahmopasha/TheCodes`](https://github.com/Ahmopasha/TheCodes) · `src/lecture_notes/cpp/10. bütün kitap.txt` | `b588430` (2025-08-25) |
| İleri C++ ders notları | aynı depo · `src/lecture_notes/advanced_cpp/14. bütün kitap.txt` | `d47ef0b` (2025-08-25) |

Sürüm sütunu, dosyayı son değiştiren commit'tir. Satır numaraları bu sürümlere göredir.

## Sütunlar ve durumlar

- **Kurs programı.** Programdaki madde, programdaki sırasıyla. `↳` ile başlayan satırlar
  programdaki alt maddelerdir; üçüncü düzey maddeler üst maddeye katılmıştır.
- **Ders notları.** Konunun notlardaki yeri: dosya, satır, ders numarası (`d.`). Ders
  numarası, satırdan önceki ilk ders işaretinden (`(37_...)`) okunur. `(metin)` yazan
  yerlerde konunun başlığı yoktur; terim yalnızca metin içinde geçer. `—`, notlarda
  eşleşme bulunamadı demektir.
- **Kitapta.** Konuyu anlatan alt başlık (`I 12.13` = Cilt I, Kısım 12.13). Birden çok
  yer varsa asıl anlatan önce yazılır. "(geçiyor)", konunun orada yalnızca anıldığını
  söyler.
- **Durum.**
  - `anlatılıyor`: Konunun kitapta kendi alt başlığı ya da paragrafları var.
  - `kısmen`: Konu kitapta geçiyor ama notlardaki derinlikte değil; eksik olan **Not**
    sütununda.
  - `yok`: Konu kitapta anlatılmıyor.
  - `bilinçli olarak dışarıda`: Kullanıcı kararıyla kitaba alınmayan konu; bu durumu
    yalnızca kullanıcı verir.

## Yöntem

1. İki kurs programı maddelere ayrıldı (C++ programı 389, İleri C++ programı 253 madde ve
   alt madde).
2. Her madde için notlarda ve kitapta terim araması yapıldı. Aramalar İngilizce ve Türkçe
   terimi ve notlardaki yazım varyantlarını kapsar (ör. `inheritence`, `Structural
   Binding`, `Copy Ellision`). Notlar ders sırasıyla ilerlediği için önce başlık
   satırları (`>`, `>>`, `>>>`) arandı; başlık yoksa metin içi ilk geçiş yazıldı.
3. Kitaptaki yer, alt başlık adlarına ve arama sonuçlarına bakılarak belirlendi.
   `kısmen` ve `yok` satırlarının hepsi kitapta bağlamıyla okunarak doğrulandı.
4. Notlardaki konu başlıklarının hepsi tarandı; programda karşılığı olmayanlar ayrı bir
   tabloya alındı.

**Sınır.** `anlatılıyor` satırlarındaki not yeri, terimin geçtiği ilk başlıktır.
Konunun asıl işlendiği ders başka olabilir. Terim sayıları kanıt sayılmaz; her `kısmen`
ve `yok` kararı bağlamıyla verildi.

---

## Büyük resim

İki programın 642 maddesi (bazı konular iki programda da geçiyor):

| Program | Madde | anlatılıyor | kısmen | yok | bilinçli olarak dışarıda |
|---|---|---|---|---|---|
| C++ | 389 | 383 | 5 | 1 | 0 |
| İleri C++ | 253 | 245 | 6 | 1 | 1 |

`kısmen` ve `yok` satırları, kaynağı açısından üç gruba ayrılır:

**A. Notlarda var, kitapta yok ya da eksik.** Aşama 3'ün ana işi (kaynak: ders notları);
2026-12'de tamamlandı; notlarda olup hâlâ `kısmen` olan üç satır `std::system_error`, *slide
algorithm* ve *range access*'tir. Konu konu:

- **Kütüphane:** tamamlandı. `std::pair`, `std::tuple` ve `std::initializer_list`
  I 23.25–23.27'de, `std::bitset` I 23.28'de, `std::ratio` I 28.1'de, `std::chrono`
  I 28.2–28.3'te, `<random>` I 29.1–29.2'de, `std::regex` I 30.1–30.3'te,
  `std::reference_wrapper`, `std::function`, `std::bind`, `std::mem_fn` ve `std::not_fn`
  I 32.1–32.4'te, `std::exchange` II 2.9'da, `std::nested_exception` II 13.6'da eklendi.
- **STL derinliği:** tamamlandı. Kapların arayüzleri, uyumlandırıcıları ve tür üyeleri
  I 23.8–23.17'de, algoritma grupları I 23.18–23.23'te, `std::string`'in kap arayüzü
  I 23.24'te, notlardaki eksik görünümler (`drop_while`, `slide`, `adjacent`, `pairwise`,
  `chunk_by`, `join_with`, `repeat`) II 8.6'da eklendi.
- **Dil:** tamamlandı. Yapısal bağlamanın temel kullanımı I 4.7'de, arayüzü II 4.14'te,
  C++20'nin küçük değişiklikleri konularına dağıtılarak (`<bit>` I 23.29'da,
  `std::source_location` I 7.5'te, `std::bit_cast` II 11.8'de), koşullu `explicit`
  II 16.7'de, diziye gösterici I 8.8'de, boyutu belirtilmemiş diziler
  ve dizilerin şablonlarla kullanımı II 4.4 ve II 4.7'de, attribute'lar I 31.1–31.2'de,
  üye göstericileri I 32.3'te, `decltype(auto)` ve *perfect returning* II 1.2.8'de
  eklendi.
- **Şablonlar:** tamamlandı. `template<auto>` ve sınıf türünden argümanlar II 4.15'te,
  şablonlarda `friend` bildirimi II 4.16'da, paket açma desenleri II 4.5'te,
  `std::index_sequence` II 4.17'de eklendi.
- **Lambda ve `constexpr`:** tamamlandı. `constexpr` lambda II 12.7'de, *positive lambda*,
  *stateless lambda*'nın varsayılan kurulması ve değerlendirilmeyen operandda lambda
  II 12.8'de, lambdada paket açma II 12.9'da, sabit ifadede tanımsız davranış II 18.5'te
  eklendi. `std::is_constant_evaluated`, B grubundaki `if consteval` ile II 18.6'da yazıldı.
- **Temel konular ve hata yönetimi:** tamamlandı. Koşullu derleme I 0.6'da, birden çok
  `return` deyiminde tür çıkarımı I 4.6'da, `assert` I 18.11'de, dinamik hata belirtimi
  II 13.2'de, çıkış iteratörü yazmak II 4.12'de, komut satırı argümanları II 11.2'de
  eklendi.
- **Sınıflar:** tamamlandı. Türemiş sınıfta kopyalama ve taşıma I 17.11'de, kalıtımla
  alınan kurucu işlevler I 17.12'de, ikisinin çoklu kalıtımdaki durumu II 6.10'da,
  *fast pimpl* ve `const` erişim II 14.2'de, *named constructor* ve fabrika fonksiyonları
  II 14.9'da, *Singleton* II 14.9'da, *strong type* II 14.10'da, SOLID ilkeleri
  II 14.11'de, *move-only* sınıflar II 2.3'te eklendi.
- ***Concurrency*:** kalan konu yok; *happens-before* II 15.1'de, deadlock,
  `std::recursive_mutex` ve `std::timed_mutex` II 15.3'te, `std::this_thread` II 15.2'de,
  `std::atomic<std::shared_ptr>` II 15.8'de, `std::call_once` II 15.11'de, semaforlar
  II 15.12'de, `thread_local` II 15.13'te, iş parçacığı havuzu II 15.14'te eklendi.

**B. Programda var, notlarda yok.** Kaynağı ders notları olamaz; yazılırsa
`derleyen (ders notlarında yok)` olur ve README provenans tablosuna girer. İçinde
YOL_HARITASI'nın ikinci adımı var: `std::expected` (II 11.9'da eklendi), `std::stacktrace`
(II 13.7'de eklendi), `if consteval` (II 18.6'da eklendi), `std::mdspan` (II 11.10'da
eklendi), `std::flat_map`/`std::flat_set` (II Kısım 19'da eklendi), çok boyutlu
`operator[]` (II 16.8'de eklendi).
Ayrıca İleri C++ programındaki deyimlerden *container idioms*, *gather*, *named
parameter*, *proxy* ve *virtual friend* (II 14.12–14.16'da eklendi), *guarded suspension*
(II 15.4), livelock (II 15.3), *coroutine* tabanlı *task* türü ve *cooperative
multitasking* (II 9.8); `std::sub_match` (`std::ssub_match` ve
`std::csub_match` adlarıyla) ve `std::regex_error` I 30.2'de eklendi.
*Construction tracker* ile *lambda call once* notlarda başka adla var (II 14.6, II 15.11).
*Implementation class* kullanıcı kararıyla dışarıda.

**C. Kapsam kararı verilen konular.** Kullanıcı kararı (2026-12-23): SOLID ilkeleri, komut
satırı argümanları ve koşullu derleme kitaba girdi; `<cstdarg>` ile `printf` benzeri
fonksiyon girmez (aynı işi `std::format` yapıyor). C++17'de kaldırılan dinamik hata
belirtimi ve `std::unexpected` Cilt II 13.2'ye Standart Notu olarak girdi (2026-12-07).

---

## 1. C++ kursu

**Özet (389 madde):** 383 anlatılıyor · 5 kısmen · 1 yok.

### Doğrulanan adaylar

YOL_HARITASI'ndaki ilk aday tablosu terim aramasıyla çıkarılmıştı. Bağlamıyla yeniden
doğrulandı:

| Konu | C++ notları | İleri C++ notları | Kitapta | Sonuç |
|---|---|---|---|---|
| `std::chrono` | Kendi başlığı: C++ 45569 (d. 38–39) | Ayrı başlık yok; 91 satırın 66'sı *concurrency* örneklerinde süre olarak (d. 44) | II 16.5'te bir kez geçiyor | Doğrulandı: yok |
| `std::regex` | Kendi başlığı: C++ 47082, 47550 (d. 39–40) | Kendi başlığı: İleri 36293 (d. 34) | Hiç geçmiyor | Doğrulandı: yok |
| `<random>` | Kendi başlığı: C++ 46224, 46445 (d. 38–39) | Ayrı başlık yok | Hiç geçmiyor | Doğrulandı: yok |
| Attribute'lar | Kendi başlığı: C++ 51654 (d. 42) | Ayrı başlık yok; `[[nodiscard]]` örnekleri d. 12–20 | Yalnızca `[[no_unique_address]]` (II 6.8, II 14.8) | Doğrulandı: yok |
| `decltype(auto)` | Geçmiyor | İleri 4251 (d. 5), 41 satır | I 0.2 tablosunda, II 9.2'de geçiyor | Doğrulandı: yok |
| Semaforlar, `std::call_once` | Geçmiyor | İleri 43784 vb. (d. 44) | — | İleri C++ tablosunda ele alınacak |
| Koşullu derleme | Ayrı ders yok; yalnızca örneklerde | — | I 0.3, I 0.4 (başlık koruması) | Notlarda konu olarak işlenmiyor; programda da yok (ek tablo); I 0.6'da eklendi (2026-12) |

### Kitapta olmayan konular

`yok` satırları konu konu:

- **Diğer:** derleyici eklentileri.

### Programa göre tablo

| Kurs programı | Ders notları | Kitapta | Durum | Not |
|---|---|---|---|---|
| **C++ Dilinin Genel Tanıtımı** | | | | |
| C++ dilinin tarihçesi | — | I 0.1 | kısmen | Tarihçe anlatılmıyor; 0.1 tasarım ilkelerini veriyor. Notlarda bulunamadı (yalnızca örnek bir dizgide Stroustrup adı geçiyor) |
| C++ dili ve programlama paradigmaları | İleri 21443 (d. 21) | I 0.1 | anlatılıyor |  |
| C++ dili standartları | — | I 0.2 | anlatılıyor |  |
| C++98 – 03 | İleri 27356 (d. 25) (metin) | I 0.2 | anlatılıyor |  |
| C++11 | C++ 835 (d. 3); İleri 16260 (d. 16) | I 0.2 | anlatılıyor |  |
| C++14 | İleri 34765 (d. 32) | I 0.2 | anlatılıyor |  |
| C++17 | C++ 5624 (d. 10); İleri 1109 (d. 3) | I 0.2 | anlatılıyor |  |
| C++20 | C++ 27648 (d. 26); İleri 9530 (d. 9) | I 0.2 | anlatılıyor |  |
| eski C++ ve modern C++ | C++ 473 (d. 2); İleri 2571 (d. 3) | I 0.2 | anlatılıyor |  |
| **C Dili ve C++ İçindeki C Dili (C in C++)** | | | | |
| C dilinden C++ diline geçiş | C++ 33 (d. 1) | I 1.1 | anlatılıyor |  |
| işlev bildirimleri ve tanımlamalarına ilişkin farklılıklar | C++ 207 (d. 2); İleri 2571 (d. 3) | I 1.6 | anlatılıyor |  |
| türlere ve tür dönüşümlerine ilişkin farklılıklar | C++ 34 (d. 1) | I 1.2, I 1.4, I 1.5 | anlatılıyor |  |
| C’de geçerli C++’da geçersiz durumlar | C++ 93 (d. 2) (metin) | I 1.1–1.9 | anlatılıyor |  |
| C99 ve C++ | C++ 34 (d. 1); İleri 15505 (d. 15) | I 1.1, I 1.2, I 1.6; II 16.6 | anlatılıyor | Kitap C17'yi esas alıyor (I 1.1); notlardaki C99 konuları (`_Bool`, *designated initializer*) I 1.2 ve II 16.6'da |
| **Temel Kavramlar (Basic Concepts)** | | | | |
| tamamlanmış ve eksik türler (complete & incomplete types) | C++ 2452 (d. 5) | I 2.6 | anlatılıyor |  |
| tek tanımlama kuralı (one definition rule) | C++ 1128 (d. 3) | I 2.7 | anlatılıyor |  |
| ifadelerin değer kategorileri (value categories) | C++ 551 (d. 2); İleri 26 (d. 1) | I 2.4; II 1.1 | anlatılıyor |  |
| tanımsız davranış (undefined behavior) | C++ 314 (d. 2); İleri 16324 (d. 16) | I 2.5 | anlatılıyor |  |
| derleyiciye bağlı davranışlar. (implementation defined & implementaion specified) | C++ 4 (d. 1); İleri 19973 (d. 19) | I 2.5 | anlatılıyor |  |
| derleyici eklentileri (compiler extensions) | — | — | yok | Notlarda bulunamadı |
| kapsam (scope) ve isim arama (name lookup) | C++ 566 (d. 3); İleri 25053 (d. 25) | I 2.2, I 2.3 | anlatılıyor |  |
| erişim kontrolü (access control) | C++ 2618 (d. 6) | I 12.3 | anlatılıyor |  |
| çift anlamlılık hatası (ambiguity) | C++ 1769 (d. 4); İleri 9382 (d. 9) | I 7.3, I 9.8 | anlatılıyor |  |
| **İlk Değer Verme (Initialization)** | | | | |
| eş biçimli ilk değer verme (uniform initialization) | C++ 3453 (d. 7) | I 3.6, I 3.9 | anlatılıyor |  |
| daraltıcı dönüşümler (narrowing conversions) | İleri 19755 (d. 19) | I 3.7 | anlatılıyor |  |
| most vexing parse | C++ 435 (d. 2) (metin) | I 3.8 | anlatılıyor |  |
| doğrudan ilk değer verme (direct intialization) | C++ 389 (d. 2); İleri 15887 (d. 15) | I 3.4 | anlatılıyor |  |
| değerle başlatma value initialization | C++ 370 (d. 2) | I 3.3 | anlatılıyor |  |
| kopyalama ile ilk değer verme (copy initialization) | C++ 3450 (d. 7) | I 3.5 | anlatılıyor |  |
| varsayılan ilk değer verme (default initialization) | C++ 374 (d. 2); İleri 8972 (d. 9) | I 3.2 | anlatılıyor |  |
| bileşiklere ilk değer verme (aggregate initialization) | İleri 9507 (d. 9) | I 3.10 | anlatılıyor |  |
| **Tür Çıkarımı (Type Deduction)** | | | | |
| auto belirteci ile tür çıkarımı (auto type deduction) | C++ 837 (d. 3); İleri 3687 (d. 5) | I 4.1–4.5 | anlatılıyor |  |
| decltype belirteci ile tür çıkarımı (decltype type deduction) | C++ 834 (d. 3); İleri 4247 (d. 5) | II 1.1.4 | anlatılıyor |  |
| sonradan gelen geri dönüş türü (trailing  return type) | C++ 1341 (d. 4); İleri 7156 (d. 7) | I 4.6 | anlatılıyor |  |
| auto geri dönüş değeri türü (auto return type) | C++ 23277 (d. 23); İleri 7156 (d. 7) | I 4.6 | anlatılıyor |  |
| decltype auto tür çıkarımı (decltype auto) | İleri 4251 (d. 5) | II 1.2.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| **kapsamlandırılmış enum türleri (scoped enums)** | | | | |
| geleneksel enum türleri (conventional enum types) | C++ 156 (d. 2); İleri 19940 (d. 19) | I 5.1, I 5.2 | anlatılıyor |  |
| baz tür seçimi (underlying type) | C++ 2330 (d. 5) | I 1.8, I 5.3 | anlatılıyor |  |
| tür dönüşümleri (type conversions) | C++ 2336 (d. 5) | I 1.8, I 5.2 | anlatılıyor |  |
| enum türleri kapsam (enum classes & scope) | C++ 2327 (d. 5) | I 5.3 | anlatılıyor |  |
| using enum declarations (C++20) | İleri 19940 (d. 19) | I 5.4 | anlatılıyor |  |
| **Sabit İfadeleri (Constant Expressions)** | | | | |
| const anahtar sözcüğü ve const semantiği (const keyword & const semantics) | C++ 96 (d. 2) | I 6.1–6.4 | anlatılıyor |  |
| const nesneler (const objects) | C++ 27691 (d. 26) | I 6.1 | anlatılıyor |  |
| constexpr anahtar sözcüğü (constexpr keyword) | C++ 1137 (d. 4); İleri 16260 (d. 16) | I 6.5 | anlatılıyor |  |
| constexpr işlevler (constexpr functions) | C++ 1204 (d. 4); İleri 16260 (d. 16) | I 6.6; II 18.1 | anlatılıyor |  |
| consteval işlevler - C++20 (consteval functions - C++20) | İleri 16575 (d. 16) | II 18.3 | anlatılıyor |  |
| constinit anahtar sözcüğü - C++20 | İleri 16592 (d. 16) | II 18.4 | anlatılıyor |  |
| **Referans Semantiği (Reference Semantics)** | | | | |
| sol taraf referansları (L value references) | C++ 475 (d. 2); İleri 301 (d. 1) | I 8.1–8.4 | anlatılıyor |  |
| sağ taraf referansları (R value references) | C++ 549 (d. 2); İleri 309 (d. 1) | I 2.4.5, I 13.7; II 1.1 | anlatılıyor |  |
| referanslar ve const semantiği (references & const semantics) | C++ 561 (d. 2); İleri 301 (d. 1) | I 8.3 | anlatılıyor |  |
| referanslar ile göstericilerin (pointer) karşılaştırılması | C++ 613 (d. 3) | I 8.7 | anlatılıyor |  |
| parametresi referans olan işlevler | C++ 475 (d. 2) | I 8.5 | anlatılıyor |  |
| referans döndüren işlevler | C++ 805 (d. 3) | I 8.6 | anlatılıyor |  |
| referanslar ve life extension | C++ 5372 (d. 9) (metin) | I 8.3; II 17.6 | anlatılıyor |  |
| **İşlev Yüklemesi (Function Overloading)** | | | | |
| genel kurallar | C++ 1650 (d. 4); İleri 9 (d. 1) | I 9.1, I 9.2 | anlatılıyor |  |
| yüklenmiş işlev çözümlenmesi (function overload resolution) | C++ 1761 (d. 4); İleri 313 (d. 1) | I 9.3–9.7 | anlatılıyor |  |
| const yüklemesi (const overloading) | C++ 1704 (d. 4) | I 9.2 | anlatılıyor |  |
| extern "C" bildirimi (extern C declarations) | C++ 2231 (d. 5) | I 9.9 | anlatılıyor |  |
| işlev yüklemesinde dikkat edilmesi gereken durumlar | C++ 2053 (d. 5) | I 9.8 | anlatılıyor |  |
| **Tür Dönüştürme Operatörleri (Type-cast Operators)** | | | | |
| static_cast<> operatörü | C++ 2289 (d. 5) | I 10.2 | anlatılıyor |  |
| const_cast<> operatörü | C++ 2300 (d. 5) | I 10.3 | anlatılıyor |  |
| reinterpret_cast<> operatörü | C++ 2313 (d. 5) | I 10.4 | anlatılıyor |  |
| dynamic_cast<> operatörü (kalıtım başlığı altında) | C++ 2323 (d. 5) | I 10.5; I 19.2 | anlatılıyor |  |
| **inline işlevler ve inline değişkenler** | | | | |
| ODR (one definition rule) | C++ 1128 (d. 3) | I 2.7; I 11.1 | anlatılıyor |  |
| inline işlevler (inline functions) | C++ 3486 (d. 7) | I 11.1–11.3 | anlatılıyor |  |
| inline değişkenler (C++17) (inline variables) | C++ 5624 (d. 10) | I 11.4 | anlatılıyor |  |
| **Sınıflara giriş (Introduction to Classes)** | | | | |
| sınıf kapsamı (class scope) | C++ 2407 (d. 5) | I 12.4 | anlatılıyor |  |
| sınıflar ve isim arama (name lookup) | C++ 2407 (d. 5) | I 12.4 | anlatılıyor |  |
| erişim kontrolü (access control) ve veri gizleme (data hiding) | C++ 2448 (d. 5) | I 12.3 | anlatılıyor |  |
| ↳ public öğeler (public members) | C++ 5672 (d. 10); İleri 10484 (d. 10) | I 12.3 | anlatılıyor |  |
| ↳ private öğeler (private members) | C++ 2448 (d. 5); İleri 25334 (d. 25) | I 12.3 | anlatılıyor |  |
| ↳ protected öğeler (protected members) | C++ 2448 (d. 5); İleri 25334 (d. 25) | I 12.3; II 6.9 | anlatılıyor |  |
| sınıfların öğeleri (class members) | C++ 2417 (d. 5) | I 12.2 | anlatılıyor |  |
| ↳ sınıfların veri öğeleri (data members) | C++ 2417 (d. 5); İleri 5746 (d. 6) | I 12.2, I 12.11, I 12.14 | anlatılıyor |  |
| ↳ sınıfların üye işlevleri | C++ 2431 (d. 5); İleri 822 (d. 2) | I 12.5, I 12.7, I 12.14 | anlatılıyor |  |
| ↳ this göstericisi ve *this | C++ 2786 (d. 6) | I 12.6 | anlatılıyor |  |
| ↳ sınıfların tür öğeleri (type members) | C++ 2446 (d. 5) | I 12.18 | anlatılıyor |  |
| sınıfların kurucu işlevleri (constructors) | C++ 3076 (d. 6); İleri 2567 (d. 3) | I 12.8 | anlatılıyor |  |
| ↳ kurucu işlev ilk değer verme listesi (constructor initializer list) | C++ 3597 (d. 7) | I 12.10 | anlatılıyor |  |
| ↳ delege eden kurucu işlevler (delegating constructors) | İleri 44217 (d. 44) (metin) | I 12.12 | anlatılıyor |  |
| ↳ explicit kurucu işlevler (explicit constructors) | C++ 4920 (d. 9); İleri 27132 (d. 25) | I 12.13 | anlatılıyor |  |
| sınıfların sonlandırıcı işlevleri (destructors) | C++ 3076 (d. 6); İleri 2674 (d. 4) | I 12.9 | anlatılıyor |  |
| üye işlevlerin çağrılması | C++ 2996 (d. 6) (metin) | I 12.4, I 12.6, I 12.7, I 12.14 | anlatılıyor |  |
| sınıflar ve const doğruluğu (classes & const correctness) | C++ 2815 (d. 6) | I 12.7 | anlatılıyor |  |
| ↳ const sınıf nesneleri (const objects) | C++ 2815 (d. 6) | I 12.7 | anlatılıyor |  |
| ↳ const üye fonksiyonlar (const member fuctions) | C++ 2815 (d. 6) | I 12.7 | anlatılıyor |  |
| geçici sınıf nesneleri (temporary objects) | C++ 4356 (d. 8) | I 12.17 | anlatılıyor |  |
| otomatik tür dönüşümleri (implicit type conversions) | C++ 4728 (d. 9) | I 12.13 | anlatılıyor |  |
| mutable anahtar sözcüğü | C++ 2981 (d. 6) | I 12.15 | anlatılıyor |  |
| friend bildirimi (friend declarations) | C++ 6237 (d. 10); İleri 24835 (d. 25) | I 12.16 | anlatılıyor |  |
| ↳ friend bildirimi ve veri gizleme | C++ 6237 (d. 10); İleri 24835 (d. 25) | I 12.16 | anlatılıyor |  |
| ↳ global işlevlere friend bildirimi | C++ 6237 (d. 10); İleri 24835 (d. 25) | I 12.16 | anlatılıyor |  |
| ↳ sınıfların üye işlevlerine friend bildirimi | C++ 6408 (d. 11) (metin) | I 12.16 | anlatılıyor |  |
| ↳ sınıflara friend bildirimi | C++ 6320 (d. 10) (metin) | I 12.16 | anlatılıyor |  |
| ↳ attorney client idiyomu | İleri 36208 (d. 32) | II 14.2 | anlatılıyor |  |
| **Sınıfların Özel Üye İşlevleri ve Kopyalama İşlemleri (Special Member Functions & Copy Control)** | | | | |
| sınıfların özel işlevleri (special member functions) | C++ 3080 (d. 6); İleri 822 (d. 2) | I 13.1, I 13.2 | anlatılıyor |  |
| ↳ default constructor (varsayılan kurucu işlev) | C++ 3080 (d. 6); İleri 23458 (d. 23) | I 12.8, I 13.1 | anlatılıyor |  |
| ↳ destructor (sonlandırıcı işlev) | C++ 3076 (d. 6); İleri 2674 (d. 4) | I 12.9, I 13.1 | anlatılıyor |  |
| ↳ copy constructor (kopyalayan kurucu işlev) | C++ 3855 (d. 8); İleri 23458 (d. 23) | I 13.3 | anlatılıyor |  |
| ↳ move constructor (taşıyan kurucu işlev) | C++ 4327 (d. 8); İleri 2567 (d. 3) | I 13.7; II 2 | anlatılıyor |  |
| ↳ copy assignment (kopyalayan atama işlevi) | C++ 4040 (d. 8) | I 13.4 | anlatılıyor |  |
| ↳ move assignment (taşıyan atama işlevi) | C++ 4327 (d. 8); İleri 2567 (d. 3) | I 13.7; II 2 | anlatılıyor |  |
| sınıfların özel üye fonksiyonları için default bildirimi | C++ 3093 (d. 6) (metin) | I 13.10; II 2.4 | anlatılıyor |  |
| sınıfların özel üye fonksiyonları için delete bildirimi | C++ 3167 (d. 7) (metin) | I 13.10 | anlatılıyor |  |
| sınıflar ve taşıma semantiği (move semantics) | C++ 549 (d. 2); İleri 1914 (d. 3) | I 13.7; II 2 | anlatılıyor |  |
| rule of zero | C++ 6837 (d. 11) (metin) | I 13.9 | anlatılıyor |  |
| rule of five | C++ 4327 (d. 8) | I 13.8 | anlatılıyor |  |
| kopyala takas et idiyomu (copy & swap idiom) | C++ 4181 (d. 8) | II 2.8 | anlatılıyor |  |
| kopyalamanın eliminasyonu (copy elision) | C++ 6091 (d. 10); İleri 767 (d. 2) | II 3 | anlatılıyor |  |
| ↳ geçici nesneler yoluyla kopyalama eliminasyonu (copy elision by temporaries) | C++ 4912 (d. 9) (metin) | II 3.3 | anlatılıyor |  |
| ↳ RVO (return value optimization) | İleri 766 (d. 2) | II 3.3 | anlatılıyor |  |
| ↳ NRVO (names return value optimization) | İleri 1643 (d. 3) (metin) | II 3.4 | anlatılıyor |  |
| ↳ zorunlu kopyalama eliminasyonu (mandatory copy elision) | C++ 204 (d. 2) | II 3.3 | anlatılıyor |  |
| **Operatör Yüklemesi (Operator Overloading)** | | | | |
| operatör yüklemesine ilişkin genel kurallar | C++ 6418 (d. 11); İleri 11871 (d. 12) | I 14.1, I 14.2 | anlatılıyor |  |
| üye operatör fonksiyonları (member operator functions) | C++ 6421 (d. 11) | I 14.3 | anlatılıyor |  |
| global operatör fonksiyonları (global operator functions) | C++ 6419 (d. 11) | I 14.3 | anlatılıyor |  |
| aritmetik operatörlerin yüklenmesi | C++ 6524 (d. 11) (metin) | I 14.4, I 14.5 | anlatılıyor |  |
| karşılaştırma operatörlerinin yüklenmesi | C++ 6490 (d. 11) (metin) | I 14.5 | anlatılıyor |  |
| 3 yollu karşılaştırma operatörü (3-way comparision operator) C++20 | İleri 11249 (d. 11) | II 16.4 | anlatılıyor |  |
| "++" ve "--" operatörlerinin yüklenmesi | C++ 6539 (d. 11) (metin) | I 14.6 | anlatılıyor |  |
| ok operatörü ve içerik operatörlerinin yüklenmesi (overloading of arrow and dereferencing operators) | C++ 6527 (d. 11) (metin) | I 14.5; I 25.1 | anlatılıyor |  |
| [] operatörünün yüklenmesi (overloading of subscript operator) | C++ 7591 (d. 12) (metin) | I 14.5 | anlatılıyor |  |
| fonksiyon çağrı operatörünün yüklenmesi  (overloading of function call operator) | C++ 26420 (d. 25) | I 14.5; I 24.1 | anlatılıyor |  |
| tür dönüştürme operatör fonksiyonları (type-cast operator functions) | C++ 8574 (d. 13) | II 16.1 | anlatılıyor |  |
| programcının tanımladığı sabitler ve literal operatör fonksiyonları (user-defined literals / literal operators) | C++ 44985 (d. 38) | II 16.5 | anlatılıyor |  |
| **Dinamik Ömürlü Nesneler (Dynamic Objects)** | | | | |
| new ve delete ifadeleri (new & delete expressions) | C++ 3337 (d. 7) (metin) | I 15.2 | anlatılıyor |  |
| new[] ve delete [] ifadeleri | C++ 7632 (d. 12) (metin) | I 15.2 | anlatılıyor |  |
| operator new işlevleri | C++ 7145 (d. 12) | II 17.1 | anlatılıyor |  |
| operator delete işlevleri | C++ 7181 (d. 12) | II 17.1 | anlatılıyor |  |
| operator new ve operator delete işlevlerinin yüklenmesi | C++ 7173 (d. 12) | II 17.2 | anlatılıyor |  |
| std::bad_alloc | C++ 7147 (d. 12) (metin) | I 15.4 | anlatılıyor |  |
| std::set_new_handler ve std::get_new_handler işlevleri | C++ 36899 (d. 33) | II 17.4 | anlatılıyor |  |
| placement new operatörleri | C++ 36524 (d. 33) | II 17.3 | anlatılıyor |  |
| nothrow new | C++ 36524 (d. 33) | I 15.4 | anlatılıyor |  |
| **Tür Eş İsim Bildirimleri (Type Alias Declarations)** | | | | |
| typedef bildirimleri | C++ 2446 (d. 5) | I 16.1 | anlatılıyor |  |
| using bildirimleri | C++ 14846 (d. 17) | I 16.1 | anlatılıyor |  |
| **İsim Alanları (Namespaces)** | | | | |
| isim alanlarının oluşturulması | C++ 10179 (d. 14) (metin) | I 16.2 | anlatılıyor |  |
| isim alanları ve isim arama (namespaces & name lookup) | — | I 16.2, I 16.3 | anlatılıyor |  |
| çözünürlük operatörü ve isim alanları (scope resoşution operator & namespaces) | — | I 16.2 | anlatılıyor |  |
| using bildirimi (using declaration) | C++ 443 (d. 2); İleri 34004 (d. 25) | I 16.3 | anlatılıyor |  |
| using namespace direktifi (using namespace directive) | C++ 458 (d. 2) | I 16.3 | anlatılıyor |  |
| argümana bağlı isim arama (argument dependent lookup) | C++ 471 (d. 2); İleri 24747 (d. 25) | I 16.5 | anlatılıyor |  |
| isimsiz isim alanı (unnamed namespace) | C++ 10188 (d. 14) (metin) | I 16.4 | anlatılıyor |  |
| içsel isim alanları (nested namespaces) | C++ 10380 (d. 15) | I 16.2 | anlatılıyor |  |
| inline isim alanları (inline namespaces) | C++ 10925 (d. 15) | I 16.6 | anlatılıyor |  |
| isim alanı eş ismi (namespace alias) | C++ 10971 (d. 15); İleri 20937 (d. 20) | I 16.2 | anlatılıyor |  |
| işlev yüklemesi ve isim alanları (function overloading & namespaces) | — | I 16.5; II 14.4; I 9.2 (geçiyor) | kısmen | ADL'nin aday listesini genişletmesi ve `using std::swap` ile nitelenmemiş çağrı; ayrı bir başlık yok |
| **Sınıflar ve Kalıtım (Classes & Inheritance)** | | | | |
| nesne yönelimli programlama ve kalıtım (OOP & inheritance) | C++ 2323 (d. 5); İleri 5052 (d. 6) | I 17.1 | anlatılıyor |  |
| public kalıtımı (public inheritance) | C++ 17601 (d. 19) (metin) | I 17.2 | anlatılıyor |  |
| çalışma zamanı çok biçimliliği (runtime polymorphism) | C++ 2323 (d. 5) | I 17.6 | anlatılıyor |  |
| ↳ dinamik ve statik tür bilgisi (static & dynamic type) | C++ 17086 (d. 18) | I 19.1; II 6.3 | anlatılıyor |  |
| ↳ sanal işlevler (virtual function) | C++ 14344 (d. 17); İleri 25334 (d. 25) | I 17.6 | anlatılıyor |  |
| ↳ saf sanal işlevler (pure virtual function) | C++ 14267 (d. 17) (metin) | I 17.8 | anlatılıyor |  |
| ↳ sanal sonlandırıcı işlev (virtual destructor) | C++ 15862 (d. 18) | I 17.7 | anlatılıyor |  |
| ↳ sanal kurucu işlev idiyomu (virtual constructor idiom) | C++ 15639 (d. 18) | II 6.5 | anlatılıyor |  |
| ↳ override bağlamsal anahtar sözcüğü | C++ 14344 (d. 17); İleri 34235 (d. 25) | I 17.6 | anlatılıyor |  |
| ↳ sanal gönderim mekanizmasının implementasyonu (implementation of virtual dispatch mechanism) | C++ 73 (d. 2) (metin) | II 6.1 | anlatılıyor |  |
| ↳ nesne dilimlenmesi (object slicing) | C++ 13216 (d. 17); İleri 34158 (d. 25) | I 17.9 | anlatılıyor |  |
| ↳ sanal olmayan arayüz idiyomu (non-virtual interface idiom) | C++ 17522 (d. 19); İleri 25334 (d. 25) | II 6.6 | anlatılıyor |  |
| final bağlamsal anahtar sözcüğü (final contextual keyword) | C++ 16835 (d. 18) | I 17.6 | anlatılıyor | Aşama 3'te eklendi (2026-12); özel anlamlı isim |
| ↳ final sınıflar (final classes) | C++ 16840 (d. 18) (metin) | I 17.6 | anlatılıyor |  |
| ↳ final override | C++ 16854 (d. 18) (metin) | I 17.6 | anlatılıyor |  |
| çoklu kalıtım multiple inheritance) | C++ 17865 (d. 19); İleri 9382 (d. 9) | II 6.10 | anlatılıyor |  |
| ↳ çoklu kalıtımda kapsam ve isim arama(multiple inheritance & name lookup) | C++ 18064 (d. 19); İleri 9382 (d. 9) | II 6.10 | anlatılıyor |  |
| ↳ çoklu kalıtımda sınıfın özel işlevleri | C++ 17865 (d. 19); İleri 9382 (d. 9) | II 6.10 | anlatılıyor |  |
| ↳ elmas formasyonu (diamond formation) | C++ 18128 (d. 19); İleri 27136 (d. 25) | II 6.11 | anlatılıyor |  |
| ↳ sanal kalıtım (virtual inheritance) | C++ 18235 (d. 19) | II 6.11 | anlatılıyor |  |
| ↳ çoklu kalıtım ve kalıtımla alınan kurucu işlevler | C++ 17433 (d. 19) | II 6.10 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| ↳ çoklu kalıtımda kopyalama ve taşıma işlemleri | C++ 17865 (d. 19); İleri 9382 (d. 9) | II 6.10; I 17.11 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| private kalıtımı (private inheritance) | C++ 13157 (d. 16) | II 6.7 | anlatılıyor |  |
| ↳ implementaion inheritance | — | II 6.7 | kısmen | Terim geçmiyor |
| ↳ empty base optimization | C++ 1130 (d. 3) | II 6.8 | anlatılıyor |  |
| protected kalıtımı (protected inheritance) | C++ 13160 (d. 16) | II 6.7 | anlatılıyor |  |
| sınıf içi using bildirimi | C++ 14842 (d. 17) | I 17.5 | anlatılıyor |  |
| kalıtımla alınan kurucu işlevler (inherited constructors) | C++ 17433 (d. 19) | I 17.12; II 6.10 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| mixin sınıflar (mixin classes) | İleri 15614 (d. 15) (metin) | II 14.8 | anlatılıyor |  |
| **Olağan Dışı Durumların İşlenmesi (Exception Handling)** | | | | |
| exception güvenliği (exception safety) | C++ 20771 (d. 21) | I 18.6; II 13.1 | anlatılıyor |  |
| hata nesnelerinin gönderilmesi (throwing exception objects) | C++ 18681 (d. 20); İleri 16372 (d. 16) | I 18.2, I 18.3 | anlatılıyor |  |
| ↳ throw deyimi (throw statement) | C++ 18763 (d. 20) | I 18.2 | anlatılıyor |  |
| ↳ rethrow deyimi (rethrow statement) | C++ 19539 (d. 20); İleri 35798 (d. 32) | I 18.7; II 13.4 | anlatılıyor |  |
| try blokları | C++ 18931 (d. 20); İleri 24627 (d. 24) | I 18.2 | anlatılıyor |  |
| catch blokları | C++ 18931 (d. 20); İleri 44987 (d. 49) | I 18.2, I 18.3 | anlatılıyor |  |
| ↳ catch all | C++ 19469 (d. 20) (metin) | I 18.2 | anlatılıyor |  |
| yakalanamayan hata nesnesi (uncaught exception) | C++ 19541 (d. 20) | I 18.5, I 18.8, I 18.10 | anlatılıyor | Aşama 3'te eklendi (2026-12): kaynakların bırakılmayabileceği |
| std::terminate ve std::set_terminate işlevleri | C++ 18686 (d. 20); İleri 2382 (d. 3) | I 18.10 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| hata nesnesinin yeniden gönderilmesi (rethrow statement) | C++ 19539 (d. 20); İleri 35798 (d. 32) | I 18.7 | anlatılıyor |  |
| yığının geri sarımı (stack unwinding) | C++ 19644 (d. 20) (metin) | I 18.5 | anlatılıyor |  |
| kurucu işlevlerden exception gönderimi (exceptions in constructors) | C++ 15639 (d. 18) | I 18.9 | anlatılıyor |  |
| sonlandırıcı işlevler ve hata gönderimi | C++ 20425 (d. 21); İleri 2674 (d. 4) | I 18.8 | anlatılıyor |  |
| exception handling ve kalıtım (eception handling & inheritance) | C++ 19338 (d. 20) (metin) | I 18.3 | anlatılıyor |  |
| exception handling ve dinamik ömürlü sınıf nesneleri (exception handling & dynamic objects) | C++ 7089 (d. 12) | I 18.6 | anlatılıyor |  |
| exception  güvenliği için akıllı göstericilerin kullanımı (exception handling & smart pointers) | C++ 1129 (d. 3) | I 18.6; I 25 | anlatılıyor |  |
| işlev try blokları (function try block) | C++ 21055 (d. 21) (metin) | II 13.5 | anlatılıyor |  |
| noexcept belirleyicisi (noexcept specifier) | C++ 20843 (d. 21); İleri 997 (d. 2) | II 13.2; I 18.8 | anlatılıyor |  |
| beklenmeyen hata nesnesi (unexpected excetion) | C++ 20957 (d. 21) | II 13.2 (Standart Notu) | anlatılıyor | Dinamik hata belirtimi (C++17'de kaldırıldı); Aşama 3'te eklendi (2026-12) |
| std::unexpected_exception | C++ 20967 (d. 21) (metin) | II 13.2 (Standart Notu) | anlatılıyor | `std::unexpected` fonksiyonu C++17'de kaldırıldı; Aşama 3'te eklendi (2026-12) |
| std::exception sınıfı ve hiyerarşisi | C++ 19136 (d. 20); İleri 35642 (d. 32) | I 18.4 | anlatılıyor |  |
| ↳ std::exception sınıfı ve what sanal fonksiyonu | C++ 11925 (d. 16) (metin) | I 18.4 | anlatılıyor |  |
| ↳ std::logic_error | C++ 19141 (d. 20) (metin) | I 18.4 | anlatılıyor |  |
| ↳ std::runtime_error | C++ 20097 (d. 21) (metin) | I 18.4 | anlatılıyor |  |
| ↳ std::system_error | C++ 20099 (d. 21) (metin) | I 18.4 | kısmen | Ağaçta ve tek cümleyle; hata kodu mekanizması anlatılmıyor |
| ↳ std::regex_error | — | I 30.2 | anlatılıyor |  |
| ↳ std::bad_alloc | C++ 7147 (d. 12) (metin) | I 15.4 | anlatılıyor |  |
| ↳ std::bad_typeid | C++ 20097 (d. 21) (metin) | I 18.4 | anlatılıyor |  |
| ↳ std::bad_cast | C++ 20097 (d. 21) (metin) | I 19.2 | anlatılıyor |  |
| ↳ std::bad_exception | C++ 20097 (d. 21) (metin) | I 18.4 | anlatılıyor |  |
| ↳ std::bad_weak_ptr | C++ 20097 (d. 21) (metin) | II 17.9 | anlatılıyor |  |
| ↳ std::bad_function_call | C++ 20097 (d. 21) (metin) | I 32.2; I 18.4 | anlatılıyor |  |
| kendi hata sınıflarımızı oluşturmak (custom exception classes) | C++ 19500 (d. 20) (metin) | I 18.4 | anlatılıyor |  |
| exception garantileri (eception guarantees) | C++ 20791 (d. 21); İleri 2360 (d. 3) | II 13.1 | anlatılıyor |  |
| ↳ basic exception guarantee | C++ 20791 (d. 21); İleri 2360 (d. 3) | II 13.1 | anlatılıyor |  |
| ↳ strong exception guarantee | C++ 20816 (d. 21); İleri 2378 (d. 3) | II 13.1 | anlatılıyor |  |
| ↳ no throw guarantee | C++ 20839 (d. 21) | II 13.1 | anlatılıyor |  |
| std::current_exception | İleri 35795 (d. 32) | II 13.4 | anlatılıyor |  |
| std::exception_ptr | İleri 35789 (d. 32) | II 13.4 | anlatılıyor |  |
| std::rethrow_exception | İleri 35798 (d. 32) | II 13.4 | anlatılıyor |  |
| **Çalışma Zamanında Tür Belirlenmesi (RTTI)** | | | | |
| dynamic_cast operatörü | C++ 2323 (d. 5) | I 19.2 | anlatılıyor |  |
| typeid operatörü | C++ 21640 (d. 21) | I 19.3 | anlatılıyor |  |
| std::typeinfo sınıfı | C++ 21640 (d. 21) | I 19.3 | anlatılıyor |  |
| std::bad_typeid | C++ 20097 (d. 21) (metin) | I 18.4 | anlatılıyor |  |
| **std::string sınıfı** | | | | |
| genel kavramlar | C++ 11118 (d. 15); İleri 6326 (d. 7) | I 20.1, I 20.2 | anlatılıyor |  |
| string::size_type | C++ 11259 (d. 15) | I 20.2 | anlatılıyor |  |
| string::npos | C++ 12145 (d. 16) | I 20.3 | anlatılıyor |  |
| arama işlevleri | C++ 12189 (d. 16) | I 20.3 | anlatılıyor |  |
| set işlemleri | C++ 12456 (d. 16) | I 20.4 | anlatılıyor |  |
| erişim işlemleri (a | C++ 11931 (d. 16) | I 20.2, I 20.5 | anlatılıyor |  |
| karşılaştırma işlevleri (comparision functions) | C++ 12576 (d. 16) | I 20.2 | anlatılıyor |  |
| sayısal dönüşüm işlevleri (numeric conversions) | C++ 15009 (d. 17) | I 20.5 | anlatılıyor |  |
| küçük string optimizasyonu (small string optimization) | C++ 8910 (d. 13) | I 20.6 | anlatılıyor |  |
| bir STL kabı olaral string sınıfı (string class as STL container) | — | I 23.24 | anlatılıyor |  |
| **Bileşik Nesneler (Composition)** | | | | |
| öğe olan nesneler ve özel işlevler, kopyalama kontrolü. | C++ 3673 (d. 7); İleri 5042 (d. 6) | I 21.3 | anlatılıyor |  |
| öğe olan nesneler ve erişim kontrolü | C++ 8910 (d. 13); İleri 5042 (d. 6) | I 21.4 | anlatılıyor |  |
| bileşik nesnelerin kullanıldığı temalar | C++ 8910 (d. 13); İleri 5042 (d. 6) | I 21.4 | anlatılıyor |  |
| **İçsel türler (Type Members)** | | | | |
| sınıf içinde yapılan eş isim bildirimleri | C++ 24811 (d. 24) (metin) | I 12.18 | anlatılıyor |  |
| içsel sınıflar (nested classes) | C++ 9742 (d. 14) (metin) | I 12.18; I 21.5 | anlatılıyor |  |
| ↳ erişim kontrolü (access control) | C++ 9742 (d. 14) (metin) | I 21.5 | anlatılıyor |  |
| ↳ pimpl idiyomu (pimpl idiom) | C++ 10023 (d. 14); İleri 34927 (d. 32) | II 14.2 | anlatılıyor |  |
| **Şablonlar (Templates)** | | | | |
| şablon tür parametreleri (template type parameters) | C++ 1049 (d. 3) (metin) | I 22.2, I 22.3 | anlatılıyor |  |
| şablon sabit parametreleri (template non-type parameters) | C++ 22091 (d. 22) | I 22.3; II 4.1 | anlatılıyor |  |
| şablon şablon parametreleri (template template parameters) | İleri 26402 (d. 25) | II 4.1; I 22.3 (geçiyor) | anlatılıyor |  |
| şablon argümanları (template arguments) | C++ 22106 (d. 22); İleri 10922 (d. 10) | I 22.2, I 22.5 | anlatılıyor |  |
| ↳ belirtilmiş template argümanları (explicit template arguments) | C++ 22106 (d. 22) | I 22.2 | anlatılıyor |  |
| ↳ varsayılan template argümanları (default template arguments) | C++ 24614 (d. 24) | I 22.3 | anlatılıyor |  |
| şablonlardan kod üretimi (template instantiation) | C++ 24823 (d. 24); İleri 3381 (d. 4) | I 22.5; II 4.2 | anlatılıyor |  |
| fonksiyon şablonları (function templates) | C++ 1341 (d. 4); İleri 26730 (d. 25) | I 22.2 | anlatılıyor |  |
| ↳ fonksiyon şablonlarında tür çıkarımı (function template argument deduction) | C++ 830 (d. 3); İleri 3687 (d. 5) | I 22.2 | anlatılıyor |  |
| ↳ fonksiyon şablonlarının yüklenmesi (function template overloading) | C++ 23281 (d. 23) | I 22.2 | anlatılıyor |  |
| sınıf şablonları (class templates) | C++ 11118 (d. 15); İleri 7078 (d. 7) | I 22.4 | anlatılıyor |  |
| kurucu işlev ile tür çıkarımı (CTAD) (C++17) | C++ 31633 (d. 29); İleri 9681 (d. 10) | II 4.7 | anlatılıyor |  |
| üye şablonlar (member templates) | C++ 24324 (d. 23) | I 22.4 | anlatılıyor |  |
| şablonların özelleştirilmesi (template specialization) | C++ 24830 (d. 24); İleri 3381 (d. 4) | II 4.3, II 4.4 | anlatılıyor |  |
| ↳ tam özelleştirme (explicit/full specialization) | C++ 24830 (d. 24) | II 4.3 | anlatılıyor |  |
| ↳ kısmi özelleştirme (partial specialization) | C++ 25014 (d. 24); İleri 27132 (d. 25) | II 4.4 | anlatılıyor |  |
| sfinae | C++ 1132 (d. 3) | II 4.8 | anlatılıyor |  |
| değişken sayıda parametreli şablonlar (variadic templates) | C++ 1864 (d. 4); İleri 27887 (d. 25) | II 4.5 | anlatılıyor |  |
| mükemmel gönderim (perfect forwarding) | C++ 549 (d. 2) | II 1.2 | anlatılıyor |  |
| katlama ifadeleri(C++17) (fold expressions) | İleri 29290 (d. 25) | II 4.6 | anlatılıyor |  |
| if constexpr | C++ 44582 (d. 37); İleri 31445 (d. 25) | II 5.4 | anlatılıyor |  |
| değişken şablonları (variable templates) | İleri 26730 (d. 25) | II 4.10 | anlatılıyor |  |
| eş isim şablonları (alias templates) | C++ 25330 (d. 24); İleri 19775 (d. 19) | II 4.10 | anlatılıyor |  |
| **İteratörler (Iterators)** | | | | |
| aralık kavramı (ranges) | C++ 11468 (d. 15); İleri 20312 (d. 20) | II 8 (kavram: II 8.2); I 23.7 | anlatılıyor |  |
| iteratörlerin kategorileri (iterator categories) | C++ 25666 (d. 25) | I 23.2; II 4.11 | anlatılıyor |  |
| ↳ input iterator | C++ 25638 (d. 25); İleri 21301 (d. 20) | I 23.2 | anlatılıyor |  |
| ↳ output iterator | C++ 25633 (d. 25) | I 23.2 | anlatılıyor |  |
| ↳ forward iterator | C++ 25642 (d. 25); İleri 20312 (d. 20) | I 23.2 | anlatılıyor |  |
| ↳ bidirectional iterator | C++ 25647 (d. 25) | I 23.2 | anlatılıyor |  |
| ↳ random access iterator | C++ 25652 (d. 25) | I 23.2 | anlatılıyor |  |
| kapların begin ve end işlevleri | C++ 26523 (d. 25) | I 23.2 | anlatılıyor |  |
| std::begin ve std::end işlevleri | C++ 26552 (d. 25) | I 23.2 | anlatılıyor |  |
| iteratorler üstünde çalışan işlevler | C++ 26613 (d. 26) | I 23.2 | anlatılıyor |  |
| ↳ std::next | C++ 28609 (d. 27) (metin) | I 23.2 | anlatılıyor |  |
| ↳ std::prev | C++ 29587 (d. 28) (metin) | I 23.2 | anlatılıyor |  |
| ↳ std::iter_swap | C++ 26948 (d. 26) | I 23.2 | anlatılıyor |  |
| ↳ std::advance | C++ 26635 (d. 26); İleri 12144 (d. 12) | I 23.2 | anlatılıyor |  |
| ↳ std::distance | C++ 26774 (d. 26) | I 23.2 | anlatılıyor |  |
| iterator uyumlandırıcıları (iterator adaptors) | İleri 5063 (d. 6) | II 4.12 | anlatılıyor |  |
| ↳ akım iteratörleri (stream iterators) | C++ 27706 (d. 26) | II 4.12 | anlatılıyor | Çıkış iteratörü yazmak Aşama 3'te eklendi (2026-12) |
| ↳ reverse iterators | C++ 29566 (d. 28); İleri 5063 (d. 6) | I 23.2 | anlatılıyor |  |
| ↳ move iterators | İleri 5065 (d. 6) (metin) | II 4.12 | anlatılıyor |  |
| ↳ insert iterators | İleri 5063 (d. 6) | II 4.12 | anlatılıyor |  |
| iterator traits | C++ 44767 (d. 37) (metin) | II 4.11 | anlatılıyor |  |
| **Kaplar (Containers)** | | | | |
| STL kapları ve veri yapıları (STL containers & data structures) | C++ 6772 (d. 11); İleri 5037 (d. 6) | I 23.4, I 23.8–23.17 | anlatılıyor | Aşama 3'te genişletildi (2026-12) |
| sıralı kaplar (sequence containers) | C++ 13019 (d. 16) | I 23.4, I 23.8–23.12 | anlatılıyor | Aşama 3'te genişletildi (2026-12) |
| ↳ std::vector | C++ 28428 (d. 27); C++ 29388 (d. 28) | I 23.4, I 23.5, I 23.8 | anlatılıyor |  |
| ↳ std::deque | C++ 30439 (d. 28) | I 23.4, I 23.9 | anlatılıyor |  |
| ↳ std::string | C++ 11118 (d. 15); İleri 6326 (d. 7) | I 20 | anlatılıyor |  |
| ↳ std::array | C++ 33423 (d. 31) | I 23.4, I 23.10 | anlatılıyor |  |
| ↳ std::list | C++ 30502 (d. 28) | I 23.4, I 23.11 | anlatılıyor |  |
| ↳ std::forward_list | C++ 30502 (d. 28) | I 23.4, I 23.12 | anlatılıyor |  |
| ilişkisel kaplar (associative containers) | C++ 30869 (d. 29) | I 23.4, I 23.13, I 23.14 | anlatılıyor |  |
| ↳ std::set | C++ 25361 (d. 24) (metin) | I 23.4, I 23.13 | anlatılıyor |  |
| ↳ std::multiset | C++ 25426 (d. 24) | I 23.4, I 23.13 | anlatılıyor |  |
| ↳ std::map | C++ 25428 (d. 24) | I 23.4, I 23.14 | anlatılıyor |  |
| ↳ std::multimap | C++ 25430 (d. 24) | I 23.4, I 23.14 | anlatılıyor |  |
| sırasız ilişkisel kaplar (unordered containers) | C++ 32760 (d. 30) | I 23.4, I 23.15 | anlatılıyor |  |
| ↳ std::unordered_set | C++ 25434 (d. 24) (metin) | I 23.4, I 23.15 | anlatılıyor |  |
| ↳ std::unordered_multiset | C++ 25434 (d. 24) (metin) | I 23.4, I 23.15 | anlatılıyor |  |
| ↳ std::unordered_map | C++ 25434 (d. 24) (metin) | I 23.4, I 23.15 | anlatılıyor |  |
| ↳ std::unordered_multimap | C++ 25434 (d. 24) (metin) | I 23.4, I 23.15 | anlatılıyor |  |
| kapların tür öğeleri (type members of containers) | C++ 11259 (d. 15) | I 23.17, II 4.11 | anlatılıyor |  |
| kapların emplace işlevleri | C++ 23751 (d. 23) | I 23.5 | anlatılıyor |  |
| **Kap Uyumlandırıcıları (Container Adaptors)** | | | | |
| std::stack | C++ 34887 (d. 31) | I 23.4, I 23.16 | anlatılıyor |  |
| std::queue | İleri 5037 (d. 6) | I 23.4, I 23.16 | anlatılıyor |  |
| std::priority_queue | C++ 34887 (d. 31); İleri 5037 (d. 6) | I 23.4, I 23.16 | anlatılıyor |  |
| **Algoritmalar (Algorithms)** | | | | |
| algoritmaların temel özellikleri ve genel ilkeler | C++ 6772 (d. 11); İleri 4807 (d. 6) | I 23.1, I 23.7 | anlatılıyor |  |
| salt okuyan algoritmalar non-modifying algorithms) | C++ 5938 (d. 10) (metin) | I 23.7, I 23.18 | anlatılıyor |  |
| kap öğelerini değiştiren algoritmalar (modifying algorithms) | C++ 36045 (d. 32); İleri 427 (d. 1) | I 23.7, I 23.19 | anlatılıyor |  |
| kap öğelerini konumlandıran algoritmalar (mutating algorithms) | C++ 30511 (d. 28) | I 23.7, I 23.20, I 29.2 | anlatılıyor | `std::shuffle` I 29.2'de |
| sıralama ile ilgili algoritmalar (sorting algorithms) | C++ 26563 (d. 25) (metin) | I 23.7, I 23.20 | anlatılıyor |  |
| sıralanmış aralıklar üzerinde koşturulan algoritmalar (sorted range algorithms) | C++ 30511 (d. 28) | I 23.7, I 23.21 | anlatılıyor |  |
| nümerik algoritmalar (numeric algorithms) | İleri 20312 (d. 20) | I 23.7, I 23.23 | anlatılıyor |  |
| algoritmaların lambda ifadelerini kullanması | C++ 7591 (d. 12) (metin) | I 23.7; I 24 | anlatılıyor |  |
| **Lambda İfadeleri (Lambda Expressions)** | | | | |
| kapanış türleri ve kapanış nesneleri (closure types and closure objects) | C++ 8071 (d. 13); İleri 18285 (d. 18) | I 24.1; II 12.1 | anlatılıyor |  |
| lambda ifadeleri ve tür çıkarımı (lambda expressions and type deduction) | C++ 27126 (d. 26) (metin) | I 24.2 | anlatılıyor |  |
| lambda yakalama ifadeleri (lambda captures) | C++ 27186 (d. 26); İleri 11844 (d. 11) | I 24.3 | anlatılıyor |  |
| lambda init capture | C++ 27299 (d. 26) (metin) | II 12.3 | anlatılıyor |  |
| capture this | İleri 41599 (d. 44) (metin) | I 24.3 | anlatılıyor | `[=]`, `[=, this]` ve `[*this]` anlatılıyor; tek başına `[this]` açıklanmıyor |
| capture *this | İleri 12667 (d. 12) | I 24.3; II 12.3 | anlatılıyor |  |
| mutable lambdalar | C++ 27364 (d. 26) (metin) | I 24.4; II 12.2 | anlatılıyor |  |
| trailing return type | C++ 27382 (d. 26) (metin) | I 24.2 | anlatılıyor |  |
| genelleştirilmiş lambda ifadeleri (generalized lambda expressions) | C++ 27387 (d. 26) | II 12.4 | anlatılıyor |  |
| algoritmalarda lambda ifadelerinin kullanımı | C++ 8071 (d. 13); İleri 9530 (d. 9) | I 24 | anlatılıyor |  |
| lambda ifadeleri C++11/14/17/20 | C++ 27648 (d. 26); İleri 9530 (d. 9) | I 24; II 12 | anlatılıyor |  |
| lambda idiyomları (lambda idioms) | C++ 27691 (d. 26) | II 12.5, II 12.6 | anlatılıyor |  |
| **Akıllı Gösterici Sınıfları (Standard Smart Pointer Classes)** | | | | |
| std::unique_ptr sınıfı | C++ 7735 (d. 12) | I 25.2 | anlatılıyor |  |
| ↳ std::make_unique işlev şablonu | C++ 24095 (d. 23) | I 25.2 | anlatılıyor |  |
| ↳ std::default_delete ve custom deleters | C++ 37605 (d. 34) | II 17.9 | anlatılıyor |  |
| ↳ tipik hatalar | — | I 25.2, I 25.5 | anlatılıyor |  |
| std::shared_ptr sınıfı | C++ 38227 (d. 34) | I 25.3 | anlatılıyor |  |
| ↳ referans sayımı (reference counting) | C++ 38239 (d. 34) (metin) | I 25.3; II 17.9 | anlatılıyor |  |
| ↳ std::make_shared işlev şablonu | C++ 7572 (d. 12) (metin) | I 25.3 | anlatılıyor |  |
| ↳ std::weak_ptr sınıfı | C++ 38880 (d. 34) | I 25.4 | anlatılıyor |  |
| **Standart Giriş Çıkış Kütüphanesi (iostream Library)** | | | | |
| giriş çıkış akımlarına ilişkin standart sınıflar (standard stream classes) | C++ 39465 (d. 35) | I 26.1 | anlatılıyor |  |
| global akım nesneleri (global stream objects) | C++ 682 (d. 3) (metin) | I 26.1 | anlatılıyor |  |
| formatlı giriş çıkış işlemleri (formatted input output) | C++ 42010 (d. 36); İleri 14179 (d. 14) | I 26.2 | anlatılıyor |  |
| << ve >> operatörlerinin yüklenmesi (inserter & extractors) | C++ 6977 (d. 12) (metin) | I 14.5, I 26.7 | anlatılıyor |  |
| formatlama ve formatlama işlemleri (formatting) | C++ 40453 (d. 35) | I 26.4 | anlatılıyor |  |
| manipülatörler (manipulators) | İleri 6227 (d. 7) | I 26.4 | anlatılıyor |  |
| akımın durumu (condition states) | C++ 40456 (d. 35) (metin) | I 26.3 | anlatılıyor |  |
| string akımları (string streams) | C++ 39459 (d. 35) (metin) | I 26.6 | anlatılıyor |  |
| dosya işlemleri (file operations) | C++ 41774 (d. 36) | I 26.5 | anlatılıyor |  |
| formatsız giriş ve çıkış işlemleri (unformatted input output) | C++ 11863 (d. 16) (metin) | I 26.9, I 26.2 | anlatılıyor |  |
| bellek üstünde yapılan giriş çıkış işlemleri (in-memory input output operations) | C++ 39459 (d. 35) (metin) | I 26.6 | anlatılıyor |  |
| **Bazı önemli STL Öğelerinin Tanıtımı** | | | | |
| std::pair | C++ 24459 (d. 24) | I 23.25 | anlatılıyor |  |
| std::tuple | C++ 34052 (d. 31) | I 23.26, II 4.13 | anlatılıyor |  |
| std::initializer_list | C++ 11614 (d. 15) | I 23.27, I 3.9, I 4.5 | anlatılıyor |  |
| std::bitset | C++ 34376 (d. 31) | I 23.28 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| std::regex | C++ 47082 (d. 39); İleri 36293 (d. 34) | I 30.1–30.3 | anlatılıyor | Notasyon I 30.1'de, eşleme ve arama I 30.2'de, iteratörler ve değiştirme I 30.3'te |
| type_traits kütüphanesi | C++ 24807 (d. 24); İleri 19681 (d. 19) | II 5.3 | anlatılıyor |  |
| std::allocator | C++ 11122 (d. 15) (metin) | II 17.7; I 23.8 (geçiyor) | anlatılıyor | Özel bellek ayırıcı yazmak anlatılıyor |
| std::ratio | C++ 45401 (d. 38) | I 28.1 | anlatılıyor |  |
| std::chrono | C++ 45569 (d. 38); İleri 34473 (d. 32) | I 28.2–28.3, II 16.5 (geçiyor) | anlatılıyor | Süreler I 28.2'de, zaman noktaları ve saatler I 28.3'te |
| standart random kütüphanesi | C++ 46224 (d. 38); C++ 46445 (d. 39) | I 29.1–29.2 | anlatılıyor | Motorlar I 29.1'de, dağılımlar I 29.2'de |
| std::string_view sınıfı (C++17) | C++ 11153 (d. 15); İleri 6326 (d. 7) | II 11.2 | anlatılıyor |  |
| std::optional sınıfı (C++17) | C++ 48441 (d. 40); İleri 7078 (d. 7) | II 11.4 | anlatılıyor |  |
| std::variant sınıfı (C++17) | C++ 16529 (d. 18); İleri 7805 (d. 8) | II 11.5 | anlatılıyor |  |
| std::any sınıfı (C++17) | C++ 48441 (d. 40); İleri 8972 (d. 9) | II 11.6 | anlatılıyor |  |
| std::byte (C++17) | — | II 11.7 | anlatılıyor |  |
| std::invoke | C++ 14978 (d. 17); İleri 21102 (d. 20) | II 4.13 | anlatılıyor |  |
| std::apply | İleri 14137 (d. 13) (metin) | II 4.13 | anlatılıyor |  |
| **Tamamlayıcı Araçlar ve Sentaks Öğeleri** | | | | |
| aralık tabanlı for döngüleri (range based for loops) | C++ 26591 (d. 25) | I 23.3 | anlatılıyor |  |
| ilk değer vermeli if ve switch deyimleri (if/switch with initializers) | C++ 12945 (d. 16) | I 2.2 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| static_assert | C++ 18600 (d. 20) (metin) | II 5.6 | anlatılıyor |  |
| decltype(auto) tür çıkarımı | İleri 4251 (d. 5) | II 1.2.8 | anlatılıyor | Aşama 3'te eklendi (2026-12); "decltype auto tür çıkarımı" maddesiyle aynı konu |
| std::declval | İleri 18865 (d. 18) | II 5.5 | anlatılıyor |  |
| veri elemanı göstericileri (data member pointers) | C++ 36275 (d. 32); İleri 20446 (d. 20) | I 32.3 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| üye fonksiyon göstericileri (member function pointers) | C++ 36339 (d. 32) | I 32.3 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| ham string sabitleri (raw string literals) | İleri 6182 (d. 7) | I 2.8 | anlatılıyor |  |
| ikilik sayı sisteminde yazılan sabitler (binary literals) | C++ 7975 (d. 12) (metin) | I 2.8 | anlatılıyor |  |
| basamak ayırıcısı (digit seperator) | C++ 30227 (d. 28) | I 2.8 | anlatılıyor |  |
| ilk değer vermeli if deyimi (C++17) (if with initializer) | C++ 12945 (d. 16) | I 2.2 | anlatılıyor | "İlk değer vermeli if ve switch deyimleri" maddesiyle aynı konu |
| ilk değer vermeli switch  deyimi (C++17) (switch with initializer) | C++ 12945 (d. 16) | I 2.2 | anlatılıyor | "İlk değer vermeli if ve switch deyimleri" maddesiyle aynı konu; notlardaki örnekte `switch` de var |
| alignas belirteci (alignas specifier) | — | II 17.8 | anlatılıyor |  |
| alignof operatörü (alignof operator) | İleri 37395 (d. 34) (metin) | II 17.8 | anlatılıyor |  |
| yapısal bağlama (C++17)(structural binding) | C++ 31858 (d. 30); İleri 10484 (d. 10) | I 4.7; II 4.14 | anlatılıyor | Temel kullanım I 4.7'de, arayüz (`std::tuple_size`, `std::tuple_element`, `get`) II 4.14'te; aşama 3'te eklendi (2026-12) |
| attribute’lar (attributes) | C++ 51654 (d. 42) | I 31.1–31.2; II 6.8 (`[[no_unique_address]]`) | anlatılıyor | Aşama 3'te eklendi (2026-12): I 31.1 sözdizimi ve uyarılarla ilgili olanlar, I 31.2 `noreturn`, `likely`/`unlikely`, `no_unique_address`, `carries_dependency` |
| **Concurrency** | | | | |
| memory model | İleri 42526 (d. 44) (metin) | II 15.1 | anlatılıyor |  |
| thread’ler ve thread yönetimi | C++ 51713 (d. 42); İleri 39046 (d. 44) | I 27.1; II 15.2 | anlatılıyor |  |
| std::this_thread isim alanı | C++ 52364 (d. 46) (metin) | II 15.2 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| data race kavramı ve data_race’den kaçınma | — | I 27.2 | anlatılıyor | Notlarda "data race" terimi geçmiyor |
| standart mutex sınıfları ve mutex işlemleri | İleri 39092 (d. 44) | II 15.3; I 27.3 | anlatılıyor |  |
| lock_guard ve unique_lock sınıfları | İleri 39214 (d. 44) | I 27.3; II 15.3 | anlatılıyor |  |
| std::condition_variable sınıfı | İleri 41324 (d. 44) (metin) | II 15.4 | anlatılıyor |  |
| std::future ve std::promise sınıfları | İleri 40223 (d. 44) | II 15.5 | anlatılıyor |  |
| std::async işlevi | İleri 40684 (d. 44) | II 15.6 | anlatılıyor |  |
| atomik türler (atomic types) | İleri 41841 (d. 44) | II 15.8 | anlatılıyor |  |
| görev tabanlı (task based) programlama | — | II 15.6, II 15.7, II 15.14 | kısmen | Terim geçmiyor; araçlar anlatılıyor |
| std::packaged_task sınıfı | İleri 41024 (d. 44) | II 15.7 | anlatılıyor |  |
| paralel STL algoritmaları | İleri 43058 (d. 44) (metin) | II 15.9 | anlatılıyor |  |

### Notlarda olup programda olmayan konular

C++ notlarındaki konu başlıklarından, kurs programında karşılığı olmayanlar:

| Konu | Ders notları | Kitapta | Durum | Not |
|---|---|---|---|---|
| `std::function` | C++ 35422 (d. 32) | I 32.2; II 14.3 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| `std::bind` | C++ 35820 (d. 32) | I 32.4 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| `std::reference_wrapper`, `std::ref` | C++ 33827 (d. 31) | I 32.1 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| `std::mem_fn`, `std::not_fn` | C++ 36096 (d. 32) | I 32.4 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| `std::generate`, `std::iota` | C++ 36045 (d. 32) | I 23.19 (`std::generate`), I 23.23 (`std::iota`) | anlatılıyor |  |
| `std::min_element`, `std::max_element`, `std::minmax_element` | C++ 36214 (d. 32) | I 23.18 | anlatılıyor |  |
| *Heap* algoritmaları | C++ 30435 (d. 28) | I 23.22, I 23.7 (geçiyor) | anlatılıyor |  |
| *remove-erase* deyimi | C++ 27902 (d. 27) | I 23.7 | anlatılıyor |  |
| *equality* ve *equivalence* | C++ 31850 (d. 29) | I 23.13 | anlatılıyor | İlişkisel kaplarda karşılaştırma ölçütü |
| Statik ömürlü nesnelerin hayata gelme sırası | C++ 3180 (d. 7) | II 17.5 | anlatılıyor |  |
| Sınıf içi ilk değer verme (*default member initializer*) | C++ 3702 (d. 7) | I 12.11 | anlatılıyor |  |
| *Singleton* | C++ 5984 (d. 10) | II 14.9; II 17.5 (Meyers singleton) | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| *Named constructor* deyimi | C++ 6042 (d. 10) | II 14.9 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| Kısıtlı çok biçimlilik | C++ 17821 (d. 19) | II 6.9 | anlatılıyor |  |
| CRTP | C++ 18570 (d. 19) | II 6.13 | anlatılıyor |  |
| *Exception Dispatcher* deyimi | C++ 20718 (d. 21) | II 14.6 | anlatılıyor |  |
| Dinamik hata belirtimi (*exception specification*) | C++ 20957 (d. 21) | II 13.2 (Standart Notu) | anlatılıyor | C++17'de kaldırıldı; programdaki "beklenmeyen hata nesnesi" maddesiyle aynı konu; Aşama 3'te eklendi (2026-12) |
| `assert` (çalışma zamanı doğrulaması) | C++ 18585 (d. 20) | I 18.11 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| SOLID ilkeleri | C++ 10162 (d. 14) | II 14.11 | anlatılıyor | Aşama 3'te eklendi (2026-12); notlarda yalnızca S açıklanıyor, ötekiler özgün makalelerden |
| Koşullu derleme (`#if`, `#ifdef`) | C++ 6824 (d. 11) | I 0.6, I 0.4, I 9.9, I 16.6 | anlatılıyor | Aşama 3'te eklendi (2026-12). Notlarda ayrı ders yok; yalnızca örneklerde: başlık koruması, `__cplusplus` (C++ 2262), sürüm seçimi (C++ 10901), hata ayıklama kipi (C++ 51903) |

### Programda olup notlarda olmayan konular

Şu program maddeleri notlarda geniş aramayla da bulunamadı: C++ dilinin tarihçesi,
derleyici eklentileri, `std::regex_error`, `std::byte`, `alignas`, "görev tabanlı
programlama" ve "data race" terimleri. Son ikisinin araçları (`std::async`,
`std::packaged_task`; *concurrent* erişim) notlarda işleniyor, terimin kendisi geçmiyor.
Kitaptaki durumları yukarıdaki tabloda.

---

## 2. İleri C++ kursu

**Özet (253 madde):** 245 anlatılıyor · 6 kısmen · 1 yok · 1 bilinçli olarak
dışarıda. `yok` satırının notlarda da karşılığı bulunamadı.

### Doğrulanan adaylar

| Konu | İleri C++ notları | Kitapta | Sonuç |
|---|---|---|---|
| Semaforlar | İleri 43784, 43791, 43816 (d. 44) | Hiç geçmiyor | Doğrulandı: yok |
| `std::call_once` | İleri 32701 (d. 25, *Singleton* örneğinde); d. 44 | Hiç geçmiyor | Doğrulandı: yok |
| `std::regex` | Kendi başlığı: İleri 36293 (d. 34) | Hiç geçmiyor | Doğrulandı: yok |
| `std::expected`, `std::mdspan`, `std::flat_map`/`std::flat_set`, `std::stacktrace`, `if consteval`, çok boyutlu `operator[]` | Geçmiyor | `std::expected` II 11.9, `std::stacktrace` II 13.7, `if consteval` II 18.6, çok boyutlu `operator[]` II 16.8, `std::mdspan` II 11.10, `std::flat_map` ve `std::flat_set` II Kısım 19 | YOL_HARITASI'ndaki ikinci adım: notlarda yok, doğrulandı |
| `std::generator` | Geçmiyor | II 9.7 | Programda ve kitapta var, notlarda yok |

### Programa göre tablo

| Kurs programı | Ders notları | Kitapta | Durum | Not |
|---|---|---|---|---|
| **move semantics** | | | | |
| basic features of move semantics | İleri 1914 (d. 3); C++ 549 (d. 2) | I 13.7, I 2.4.7 | anlatılıyor |  |
| std::move | İleri 393 (d. 1); C++ 4421 (d. 8) | I 2.4.7; I 13.7; II 1.1 | anlatılıyor |  |
| move semantics & special member functions | İleri 822 (d. 2); C++ 3080 (d. 6) | II 2.1, II 2.2 | anlatılıyor |  |
| how to use move semantics | İleri 1914 (d. 3); C++ 549 (d. 2) | II 2.3; I 13.7 | anlatılıyor |  |
| reference qualifiers & move semantics | İleri 4664 (d. 6) | II 16.2 | anlatılıyor |  |
| moved-from state | İleri 610 (d. 2) (metin) | II 2.5 | anlatılıyor |  |
| move semantics & exception guarantees | İleri 401 (d. 1) (metin) | II 2.6 | anlatılıyor |  |
| move only types | İleri 4773 (d. 6) | II 2.3 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| copy elision | İleri 767 (d. 2); C++ 6091 (d. 10) | II 3 | anlatılıyor |  |
| ↳ temporary materialization | — | II 1.1.5, II 3.3 | anlatılıyor | Kitapta *materialization* adıyla |
| ↳ mandatory copy elision | — | II 3.3 | anlatılıyor |  |
| ↳ prvalue to xvalue conversion | — | II 1.1.5 | anlatılıyor |  |
| ↳ unmaterialized object passing | İleri 1129 (d. 3) | II 3.3 | anlatılıyor |  |
| ↳ return value optimization (rvo) | İleri 766 (d. 2) | II 3.3 | anlatılıyor |  |
| ↳ named return value optimization (nrvo) | İleri 1643 (d. 3) (metin) | II 3.4 | anlatılıyor |  |
| ↳ throwing by value | İleri 1107 (d. 3) (metin) | II 3.1–3.3, II 3.7; I 18.3 | anlatılıyor |  |
| ↳ catching by value | İleri 1107 (d. 3) (metin) | I 18.3; II 3.1 (geçiyor) | anlatılıyor |  |
| ↳ scenarios blocking copy elision | — | II 3.5 | anlatılıyor |  |
| typical mistakes & misconceptions | İleri 884 (d. 2); C++ 84 (d. 2) | I 13.11; II 2.6, II 2.7, II 3.5 | anlatılıyor |  |
| move semantics in STL | C++ 43329 (d. 37) | I 23.5, I 23.19; II 2.5, II 4.12 | anlatılıyor |  |
| ↳ std::move_iterator | İleri 5065 (d. 6) (metin) | II 4.12 | anlatılıyor |  |
| ↳ STL moving algorithms | İleri 4863 (d. 6) | I 23.19 | anlatılıyor |  |
| typical mistakes & misconceptions | — | I 13.11, I 13.12; II 2.5, II 2.6, II 2.7, II 3.5 | anlatılıyor | Notlarda bulunamadı |
| guidelines | — | I 13.9, I 13.12; II 2.6, II 2.7 | kısmen | Kurallar konuların içinde; ayrıca toplanmamış. Notlarda bulunamadı |
| **perfect forwarding** | | | | |
| forwarding (universal) references | İleri 2973 (d. 4) | II 1.2 | anlatılıyor |  |
| forwarding reference vs R value reference | İleri 22412 (d. 23) | II 1.2; I 8.9 | anlatılıyor |  |
| std::forward | İleri 3033 (d. 4) (metin) | II 1.2 | anlatılıyor |  |
| auto && for perfect forwarding | C++ 943 (d. 3) | II 1.2; I 23.3 | anlatılıyor |  |
| decltype(auto) and perfect returning | İleri 4251 (d. 5) | II 1.2.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| deferred perfect_returning | — | II 1.2.8 | anlatılıyor | Notlarda bulunamadı |
| perfect forwarding of return values | — | II 1.2.8, II 1.2.7 | anlatılıyor | Notlarda bulunamadı |
| perfect forwarding in STL | C++ 23751 (d. 23) | I 23.5; II 1.2.5, II 4.5 | anlatılıyor |  |
| typical mistakes & misconceptions | — | II 1.2.5, II 1.2.6, II 1.2.8 | anlatılıyor | Notlarda bulunamadı |
| guidelines | — | II 1.2.5, II 1.2.8 | kısmen | Kurallar konuların içinde; ayrıca toplanmamış. Notlarda bulunamadı |
| **type deduction (C++11/14/17/20/23)** | | | | |
| auto type deduction | İleri 3687 (d. 5); C++ 22266 (d. 22) | I 4.1–4.5 | anlatılıyor |  |
| decltype specifier | İleri 4247 (d. 5); C++ 834 (d. 3) | II 1.1.4 | anlatılıyor |  |
| decltype(auto) | İleri 4251 (d. 5) | II 1.2.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| trailing return type | İleri 7156 (d. 7); C++ 1341 (d. 4) | I 4.6 | anlatılıyor |  |
| auto return type type deduction in lambda expressions | C++ 29835 (d. 28) (metin) | I 24.2, I 4.6 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| type deductions in function & class templates | İleri 3687 (d. 5); C++ 830 (d. 3) | I 22.2; II 4.7 | anlatılıyor |  |
| deduction guides | İleri 10080 (d. 10) | II 4.7 | anlatılıyor |  |
| **array type** | | | | |
| pointer to arrays | C++ 599 (d. 3) (metin) | I 8.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| incomplete array types | İleri 28157 (d. 25) (metin) | II 4.4 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| array references | İleri 9769 (d. 10) (metin) | I 8.8 | anlatılıyor |  |
| auto type deduction & arrays | C++ 1938 (d. 4) | I 4.3 | anlatılıyor |  |
| arrays as template arguments | İleri 9734 (d. 10) (metin) | I 22.2; II 4.4, II 4.7 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| arrays and explicit specialization | İleri 27771 (d. 25) (metin) | II 4.4 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| arrays and partial specialization | İleri 27764 (d. 25) (metin) | II 4.4 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| array decay / no array decay | C++ 1938 (d. 4) | I 4.3 | anlatılıyor |  |
| arrays and type alias declarations | İleri 10603 (d. 10) (metin) | I 8.8, I 16.1 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| **constants & constant expressions** | | | | |
| constexpr variables | İleri 1069 (d. 2) (metin) | I 6.5 | anlatılıyor |  |
| constexpr functions | İleri 16260 (d. 16); C++ 1204 (d. 4) | I 6.6; II 18.1 | anlatılıyor |  |
| constexpr functions & undefined behaviors | İleri 16324 (d. 16) | II 18.5 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| constexpr constructors | — | II 18.2 | anlatılıyor |  |
| literal types | C++ 1331 (d. 4) | II 18.2, II 18.1 | anlatılıyor |  |
| consteval & immediate functions | İleri 16575 (d. 16) | II 18.3 | anlatılıyor |  |
| constinit | İleri 16592 (d. 16) | II 18.4 | anlatılıyor |  |
| constexpr virtual functions | — | II 18.1 | kısmen | Tek cümle ("sanal fonksiyon çağrıları") |
| constexpr lambda functions | İleri 12805 (d. 12) (metin) | II 12.7 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| user defined literals | İleri 5430 (d. 6); C++ 44985 (d. 38) | II 16.5 | anlatılıyor |  |
| C++20/23 additions | İleri 16260 (d. 16) | II 18.1 | anlatılıyor |  |
| **lambda expressions C++11/14/17/20/23** | | | | |
| lambda expressions and type deductions | — | I 24.2; II 12.1 | anlatılıyor |  |
| lambda expressions & constexpr | İleri 12805 (d. 12) | II 12.7 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| generalized lambda expressions | C++ 27387 (d. 26) | II 12.4 | anlatılıyor |  |
| lambda init capture | — | II 12.3 | anlatılıyor |  |
| lambda expressions & perfect forwarding | — | II 12.4 | anlatılıyor |  |
| pack expansions in lambda expressions | İleri 30301 (d. 25) (metin) | II 12.9 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| lambda expressions & STL algorithms | — | I 24; I 23.7 | anlatılıyor |  |
| recursive lambda | İleri 33976 (d. 25) | II 12.6 | anlatılıyor |  |
| lambda expressions in member functions | İleri 41599 (d. 44) (metin) | I 24.3; II 12.3 | anlatılıyor |  |
| lambda expressions for functional programming | — | — | yok | Notlarda bulunamadı (fonksiyonel programlama yalnızca ranges bağlamında anılıyor) |
| lambda expressions in (C++20/23) | İleri 13665 (d. 13) (metin) | II 12.4, II 12.6–12.9; II 12.1 | anlatılıyor | C++20 yenilikleri ve açık nesne parametresi; C++23'ün `static` çağrı operatörü bir cümleyle |
| template parameter lists on lambdas (C++20) | İleri 13869 (d. 13) (metin) | II 12.4 | anlatılıyor |  |
| new lambda captures (C++20) | İleri 14085 (d. 13) (metin) | I 24.3 | anlatılıyor |  |
| lambda expressions in unevaluated context (C++20) | İleri 1099 (d. 2); C++ 21726 (d. 21) | II 12.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| lambda init capture pack expansions (C++20) | İleri 14150 (d. 13) (metin) | II 12.9 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| default constructible and assignable stateless lambdas (C++20) | İleri 13188 (d. 13) (metin) | II 12.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| multiple lambda | İleri 8687 (d. 9) | II 14.4 | anlatılıyor |  |
| IIFE | İleri 12144 (d. 12); C++ 27691 (d. 26) | II 12.5 | anlatılıyor |  |
| lambda call once | İleri 42868 (d. 44) | II 15.11 | anlatılıyor | Hemen çağrılan lambda ile `static` değişken; kitapta zaten vardı |
| type distinction through lambda | İleri 34473 (d. 32) | II 14.10; II 12.1, II 12.8; I 24.1 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| **generic programming** | | | | |
| template terminology | — | I 22.3, I 22.5; II 4.2 | kısmen | Şablon terimleri ayrıca toplanmamış |
| function templates | C++ 23768 (d. 23) | I 22.2 | anlatılıyor |  |
| class templates | İleri 25574 (d. 25) (metin) | I 22.4 | anlatılıyor |  |
| variable templates | İleri 26730 (d. 25) | II 4.10 | anlatılıyor |  |
| alias templates | İleri 19775 (d. 19); C++ 25330 (d. 24) | II 4.10 | anlatılıyor |  |
| member templates | C++ 24523 (d. 24) | I 22.4 | anlatılıyor |  |
| template parameters | İleri 25887 (d. 25); C++ 22146 (d. 22) | I 22.3; II 4.1 | anlatılıyor |  |
| ↳ type parameters | İleri 27887 (d. 25); C++ 22072 (d. 22) | I 22.3; II 4.1 | anlatılıyor |  |
| ↳ non-type parameters | İleri 25901 (d. 25); C++ 22091 (d. 22) | I 22.3; II 4.1 | anlatılıyor |  |
| ↳ auto non-type parameters | İleri 16116 (d. 16) (metin) | II 4.15 | anlatılıyor |  |
| ↳ template template parameters | İleri 26402 (d. 25) | II 4.1; I 22.3 (geçiyor) | anlatılıyor |  |
| function templates & overloading | İleri 27141 (d. 25) (metin) | I 22.2 | anlatılıyor |  |
| explicit specialization | C++ 24830 (d. 24) | II 4.3 | anlatılıyor |  |
| partial specialization | İleri 27132 (d. 25); C++ 25014 (d. 24) | II 4.4 | anlatılıyor |  |
| template instantiation | İleri 3381 (d. 4); C++ 24823 (d. 24) | I 22.5; II 4.2 | anlatılıyor |  |
| ↳ explicit instantiation | İleri 30837 (d. 25) | I 22.5; II 4.2 | anlatılıyor |  |
| template arguments | İleri 10922 (d. 10); C++ 22106 (d. 22) | I 22.3, I 22.2 | anlatılıyor |  |
| template argument deduction | C++ 22266 (d. 22) | I 22.2; II 4.7 | anlatılıyor |  |
| dependent & non-dependent names templates & friendship | İleri 819 (d. 2) (metin) | II 4.9, II 4.16 | anlatılıyor |  |
| CTAD | İleri 9681 (d. 10) | II 4.7 | anlatılıyor |  |
| meta functions and standard type_traits library | İleri 19681 (d. 19); C++ 24807 (d. 24) | II 5.1–5.3 | anlatılıyor |  |
| static_assert declarations | İleri 2327 (d. 3) (metin) | II 5.6 | anlatılıyor |  |
| std::type_identity | İleri 32053 (d. 25) | II 5.7 | anlatılıyor |  |
| tag dispatch | İleri 25594 (d. 25) (metin) | II 5.2 | anlatılıyor |  |
| if constexpr (static if) | İleri 31445 (d. 25) | II 5.4 | anlatılıyor |  |
| variadic templates | İleri 27887 (d. 25); C++ 1864 (d. 4) | II 4.5 | anlatılıyor |  |
| ↳ sizeof... operator | İleri 14100 (d. 13) (metin) | II 4.5 | anlatılıyor |  |
| ↳ parameter packs | İleri 31442 (d. 25); C++ 23936 (d. 23) | II 4.5 | anlatılıyor |  |
| ↳ pack expansion patterns | İleri 28012 (d. 25) (metin) | II 4.5 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| ↳ fold expressions / unary_fold / binary_fold | İleri 29290 (d. 25) | II 4.6 | anlatılıyor |  |
| sfinae / std::enable_if / std::void_t | C++ 1132 (d. 3) | II 4.8; II 7.8 | anlatılıyor |  |
| std::declval | İleri 18865 (d. 18) | II 5.5 | anlatılıyor |  |
| C++20/23 additions | İleri 19775 (d. 19) | II 7; II 4.7, II 4.15, II 5.7, II 16.3 | anlatılıyor |  |
| **concepts (C++20)** | | | | |
| constraints | İleri 16798 (d. 17) | II 7.1, II 7.7 | anlatılıyor |  |
| requires clauses | İleri 16911 (d. 17) | II 7.2 | anlatılıyor |  |
| requires expressions | İleri 17408 (d. 17) | II 7.4 | anlatılıyor |  |
| type requirements | İleri 17039 (d. 17) (metin) | II 7.4 | anlatılıyor |  |
| compound requirements | İleri 18126 (d. 18) | II 7.4 | anlatılıyor |  |
| nested requirements | İleri 18285 (d. 18) | II 7.4 | anlatılıyor |  |
| concepts | İleri 17081 (d. 17) | II 7.3 | anlatılıyor |  |
| type constraints and auto | İleri 1025 (d. 2) (metin) | II 7.5 | anlatılıyor |  |
| standard concepts | İleri 34403 (d. 25) | II 7.6 | anlatılıyor |  |
| **exception handling (advanced level)** | | | | |
| exception guarantees (basic / strong / noexcept) | İleri 2360 (d. 3); C++ 20791 (d. 21) | II 13.1 | anlatılıyor |  |
| noexcept specifier | İleri 997 (d. 2); C++ 20843 (d. 21) | II 13.2 | anlatılıyor |  |
| noexcept operator | İleri 1058 (d. 2) (metin) | II 13.2 | anlatılıyor |  |
| when to throw when to catch | — | I 18.7 (yakalama); I 18.1, I 18.11, II 11.9 (gönderme) | anlatılıyor |  |
| what to throw what to catch | İleri 39848 (d. 44) | I 18.3 | anlatılıyor |  |
| std::exception_ptr / std::current_exception / std::rethrow_exception | İleri 35789 (d. 32) | II 13.4 | anlatılıyor |  |
| std::nested_exception | İleri 36081 (d. 32) (metin) | II 13.6 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| polymorphic_exception | İleri 35642 (d. 32) | II 14.3 | anlatılıyor |  |
| exception_dispatcher | İleri 24519 (d. 24) | II 14.6 | anlatılıyor |  |
| **spaceship operator (C++20)** | | | | |
| comparison categories | İleri 11249 (d. 11) | II 16.4 | anlatılıyor |  |
| strong/weak/partial ordering | İleri 11249 (d. 11) | II 16.4 | anlatılıyor |  |
| partial ordering | İleri 11871 (d. 12) | II 16.4 | anlatılıyor |  |
| spaceship operator in STL | İleri 11414 (d. 11) (metin) | I 20.2, I 23.8, I 23.16 | anlatılıyor |  |
| **std::format (C++20)** | | | | |
| std::format | İleri 14814 (d. 15) | II 10.2, II 10.3 | anlatılıyor |  |
| std::format_to | İleri 14493 (d. 14) (metin) | II 10.5 | anlatılıyor |  |
| std::format_to_n | İleri 14608 (d. 14) (metin) | II 10.5 | anlatılıyor |  |
| std::formatted_size | İleri 14599 (d. 14) (metin) | II 10.5 | anlatılıyor |  |
| std::print (C++23) | İleri 34850 (d. 32) (metin) | II 10.6 | anlatılıyor |  |
| **Selected C++23 Language and Library Additions** | | | | |
| std::expected | — | II 11.9 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| C++23 ranges adaptors & ranges::to | İleri 22683 (d. 23) | II 8.6, II 8.11 | anlatılıyor | `slide`, `adjacent`, `pairwise`, `chunk_by`, `join_with`, `repeat` 2026-12'de eklendi |
| explicit object parameter / deducing this | İleri 33668 (d. 25) | II 16.3 | anlatılıyor |  |
| std::print / std::format | İleri 34850 (d. 32) (metin) | II 10.2, II 10.3, II 10.6 | anlatılıyor |  |
| std::mdspan | — | II 11.10 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| std::flat_set, std::flat_map | — | II Kısım 19 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| std::generator ve coroutine connection | — | II 9.7 | anlatılıyor | Notlarda `std::generator` yok |
| std::stacktrace, if consteval, multidimensional operator[] | — | II 13.7, II 16.8, II 18.6 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| **C++ idioms and techniques** | | | | |
| ADL + fallback | İleri 24747 (d. 25) | II 14.4 | anlatılıyor |  |
| attorney - client | İleri 36208 (d. 32) | II 14.2 | anlatılıyor |  |
| biased distribution (std::discrete_distribution) | C++ 46703 (d. 39) (metin) | I 29.2 | anlatılıyor | Hileli zar örneği |
| clamp | İleri 34876 (d. 32) | I 23.18 | anlatılıyor | `std::clamp` (notlarda kendi başlığı) |
| construction tracker | İleri 24422 (d. 24) | II 14.6 | anlatılıyor | Notlardaki adı *Exception Tracker*; anlatımı Aşama 3'te düzeltildi (2026-12) |
| copy & swap idiom | İleri 35561 (d. 32) | II 2.8 | anlatılıyor |  |
| container idioms | — | II 14.12; I 23.7, 23.19, 23.21 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| exception dispatcher | İleri 24519 (d. 24) | II 14.6 | anlatılıyor |  |
| factories | İleri 21630 (d. 22); C++ 6042 (d. 10) | II 14.9 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| gather algorithm | — | II 14.13 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| guarded suspension | — | II 15.4 | anlatılıyor | Teknik `std::condition_variable` ile anlatılıyor; adı eklendi (2026-12) |
| hidden friends | İleri 24835 (d. 25) | II 14.2 | anlatılıyor |  |
| IIFE (immediatly invoked lambda expression) | C++ 27691 (d. 26) | II 12.5 | anlatılıyor |  |
| implementation class | — | — | bilinçli olarak dışarıda | Kullanıcı kararı (2026-12-23); ne kastedildiği doğrulanamadı |
| local buffer optimization | C++ 8910 (d. 13); İleri 800 (d. 2) (metin) | I 20.6 | anlatılıyor | Notlarda SSO/SBO, kitapta küçük yazı optimizasyonu adıyla |
| memory ownership | — | I 25.2, I 25.3, I 25.4, I 25.5; II 14.9 | anlatılıyor | Notlarda bulunamadı |
| mixin classes | İleri 15614 (d. 15) (metin) | II 14.8 | anlatılıyor |  |
| named parameter | C++ 2789 (*fluent api*) | II 14.14 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| nifty counter | İleri 37352 (d. 34) | II 14.5; II 17.5 | anlatılıyor |  |
| non virtual interface (NVI) | İleri 25334 (d. 25) | II 6.6 | anlatılıyor |  |
| pimpl & fast pimpl | İleri 34927 (d. 32); İleri 35476 (d. 32) | II 14.2 | anlatılıyor | *Fast pimpl* Aşama 3'te eklendi (2026-12) |
| positive lambda | İleri 13220 (d. 13) (metin) | II 12.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| propagate const | İleri 35020 (d. 32) | II 14.2 | anlatılıyor | Aşama 3'te eklendi (2026-12); iki `impl()` fonksiyonuyla, notlardaki `const_ptr` şablonu alınmadı |
| proxy | — | II 14.15; I 23.3, 23.28; II 1.2.7 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| raii | C++ 1129 (d. 3) | I 18.6 | anlatılıyor |  |
| scope guards | İleri 25053 (d. 25) | II 14.5 | anlatılıyor |  |
| reference counting | C++ 38239 (d. 34) (metin) | I 25.3; II 17.9 | anlatılıyor |  |
| return type resolver | İleri 25241 (d. 25) | II 14.4 | anlatılıyor |  |
| scope guard | İleri 25053 (d. 25) | II 14.5 | anlatılıyor |  |
| slide algorithm | İleri 22859 (d. 23) | II 8.6 | kısmen | Notlarda yalnızca `std::views::slide` var; o eklendi (2026-12). Program, öğeleri `std::rotate` ile kaydıran algoritmayı kastediyor olabilir |
| strong types | İleri 34473 (d. 32) | II 14.10 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| swap functions | İleri 35561 (d. 32); C++ 4181 (d. 8) | II 2.8, II 14.4, II 14.7 | anlatılıyor |  |
| tag dispatch | İleri 25594 (d. 25) (metin) | II 5.2 | anlatılıyor |  |
| threadsafe interface | İleri 44297 (d. 44) | II 14.2 | anlatılıyor |  |
| type erasure | İleri 44372 (d. 44) | II 14.3; II 6.13 | anlatılıyor |  |
| variant overloader | İleri 8687 (d. 9) | II 14.4 | anlatılıyor |  |
| virtual constructor | C++ 15639 (d. 18) | II 6.5 | anlatılıyor |  |
| virtual friend | C++ 16260 (d. 18), adı geçmeden | II 14.16 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| **std::regex** | | | | |
| regex grammer | İleri 36293 (d. 34); C++ 47082 (d. 39) | I 30.1 | anlatılıyor | Notasyon (ECMAScript dilbilgisi) |
| std::basic_regex | İleri 36293 (d. 34); C++ 47082 (d. 39) | I 30.2 | anlatılıyor |  |
| std::sub_match | — | I 30.2 | anlatılıyor | `std::ssub_match` ve `std::csub_match` adlarıyla; şablonun adı geçmiyor |
| std::match_results | İleri 19388 (d. 19) (metin) | I 30.2 | anlatılıyor |  |
| regex_match | C++ 47748 (d. 40) | I 30.2 | anlatılıyor |  |
| regex_search | C++ 47748 (d. 40) | I 30.2 | anlatılıyor |  |
| regex_replace | İleri 37228 (d. 34) (metin) | I 30.3 | anlatılıyor |  |
| std::regex_iterator | İleri 37073 (d. 34) (metin) | I 30.3 | anlatılıyor |  |
| std::regex_token_iterator | İleri 37137 (d. 34) (metin) | I 30.3 | anlatılıyor |  |
| **std::ranges (C++20)** | | | | |
| basics | İleri 20386 (d. 20) | II 8.1–8.5 | anlatılıyor |  |
| range access | İleri 20557 (d. 20) (metin) | II 8.2 | kısmen | Yalnızca `std::ranges::begin` ve `std::ranges::end`; `cbegin`, `rbegin` gibi ötekiler yok |
| range primitives | C++ 25633 (d. 25) | II 8.2 | anlatılıyor | `std::ranges::size`, `empty` ve `data`; `ssize` ile `cdata` yok |
| range concepts | İleri 21624 (d. 22) | II 8.2 | anlatılıyor |  |
| range_factories | İleri 21630 (d. 22) | II 8.6 | anlatılıyor |  |
| range adaptors | İleri 21630 (d. 22) | II 8.6–8.8 | anlatılıyor |  |
| **coroutines (C++20)** | | | | |
| basics | İleri 44661 (d. 49) | II 9.1–9.4 | anlatılıyor |  |
| promise_type | İleri 44703 (d. 49) | II 9.3 | anlatılıyor |  |
| awaitables and awaiters | İleri 44698 (d. 49) | II 9.5 | anlatılıyor | *Awaiter* terimi geçmiyor; üç üye fonksiyonlu nesne anlatılıyor |
| co_await | İleri 44673 (d. 49) | II 9.5 | anlatılıyor |  |
| co_yield | İleri 44780 (d. 49) | II 9.2 | anlatılıyor |  |
| co_return | İleri 44807 (d. 49) | II 9.2, II 9.3 | anlatılıyor |  |
| promise | İleri 44703 (d. 49) | II 9.3 | anlatılıyor |  |
| generators | — | II 9.7 | anlatılıyor |  |
| tasks | — | II 9.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| cooperative multitasking | — | II 9.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| **new library components** | | | | |
| std::string_view (C++17) | İleri 6326 (d. 7) | II 11.2 | anlatılıyor |  |
| std::optional (C++ 17) | İleri 7078 (d. 7) | II 11.4 | anlatılıyor |  |
| std::variant (C++ 17) | İleri 7805 (d. 8) | II 11.5 | anlatılıyor |  |
| std::any (C++ 17) | İleri 8972 (d. 9) | II 11.6 | anlatılıyor |  |
| std::span (C++20) | İleri 23741 (d. 24) | II 11.3 | anlatılıyor |  |
| std::expected (C++23) | — | II 11.9 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| std::mdspan (C++23) | — | II 11.10 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| std::print(C++23) | İleri 34850 (d. 32) (metin) | II 10.6 | anlatılıyor |  |
| std::flat_set (C++23) | — | II Kısım 19 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| std::flat_map (C++23) | — | II Kısım 19 | anlatılıyor | Aşama 3'te eklendi (2026-12); kaynağı standart |
| **concurrency in C++** | | | | |
| memory model | İleri 37489 (d. 44) | II 15.1 | anlatılıyor |  |
| std::thread | C++ 53331 (d. 48) | II 15.2; I 27.1 | anlatılıyor |  |
| std::this_thread namespace | İleri 38175 (d. 44) (metin) | II 15.2 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| std::jthread | İleri 37997 (d. 44) (metin) | II 15.2 | anlatılıyor |  |
| std::stop_token | İleri 38969 (d. 44) (metin) | II 15.2 | anlatılıyor |  |
| thread_local storage | İleri 38655 (d. 44) (metin) | II 15.13; I 15.1 (tablo) | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| race condition & data race | — | I 27.2 | anlatılıyor |  |
| standard mutex classes | İleri 39097 (d. 44) | II 15.3 | anlatılıyor |  |
| std::lock_guard | İleri 39214 (d. 44) | I 27.3 | anlatılıyor |  |
| std::unique_lock | İleri 40061 (d. 44) (metin) | II 15.3 | anlatılıyor |  |
| std::scoped_lock | İleri 44590 (d. 44) | II 15.3 | anlatılıyor |  |
| std::shared_lock | İleri 40056 (d. 44) | II 15.3 | anlatılıyor |  |
| std::condition_variable | İleri 41324 (d. 44) (metin) | II 15.4 | anlatılıyor |  |
| deadlocks | İleri 39882 (d. 44) | II 15.3 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| livelocks | — | II 15.3 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| std::once_flag & std::call_once | İleri 32701 (d. 25), 42892 (d. 44) (metin) | II 15.11 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| std::promise | İleri 40223 (d. 44) | II 15.5 | anlatılıyor |  |
| std::future, std::shared_future | İleri 40223 (d. 44) | II 15.5, II 15.6 | anlatılıyor |  |
| std::async | İleri 40684 (d. 44) | II 15.6 | anlatılıyor |  |
| std::packaged_task | İleri 41024 (d. 44) | II 15.7 | anlatılıyor |  |
| std::atomic | İleri 41858 (d. 44) | II 15.8 | anlatılıyor |  |
| atomic operations | İleri 41858 (d. 44) | II 15.8 | anlatılıyor |  |
| sequenced before / happens before / syncronised with | İleri 44639 (d. 44) | II 15.1, II 15.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| std::atomic\<shared_ptr> | İleri 42161 (d. 44) (metin) | II 15.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| thread pools | İleri 43645 (d. 44) | II 15.14 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| sequential consistency | İleri 44651 (d. 44) | II 15.1, II 15.8 | anlatılıyor |  |
| acquire release semantics | C++ 37574 (d. 34) | II 15.8 | anlatılıyor |  |
| std::counting_semaphore | İleri 43791 (d. 44) (metin) | II 15.12 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| std::binary_semaphore | İleri 43816 (d. 44) (metin) | II 15.12 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| paralel STL algorithms | İleri 43058 (d. 44) (metin) | II 15.9 | anlatılıyor |  |
| concurrency idioms & techniques | — | II 14.2, II 15.4, II 15.11, II 15.14; I 27.2 | anlatılıyor | Notlarda bulunamadı |

### Notlarda olup programda olmayan konular

İleri C++ notlarındaki konu başlıklarından, kurs programında karşılığı olmayanlar:

| Konu | Ders notları | Kitapta | Durum | Not |
|---|---|---|---|---|
| Fonksiyon parametresi nasıl seçilir (değerle mi, `const` referansla mı) | İleri 4664 (d. 6) | I 2.4.6 | anlatılıyor |  |
| `std::copy`, `std::move`, `std::copy_backward`, `std::move_backward` | İleri 4863 (d. 6) | I 23.19 | anlatılıyor |  |
| C++20 ile gelen küçük değişiklikler (işaretli tamsayı kaydırma, `<bit>`, `std::ssize`, `std::source_location` vb.) | İleri 19339 (d. 19) | I 3.7, I 7.5, I 12.11, I 14.5, I 15.2, I 16.6, I 23.17, I 23.29, II 4.7, II 11.8 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| `std::iota` | İleri 20312 (d. 20) | I 23.7 (sayım), I 23.23 | anlatılıyor |  |
| *Exception Tracker* deyimi | İleri 24422 (d. 24) | II 14.6 | anlatılıyor |  |
| *Fragile Base Class Problem* | İleri 25460 (d. 25) | II 6.12 | anlatılıyor |  |
| Numaralandırma türleri için `operator\|` (bit maskeleri) | İleri 33546 (d. 25) | I 14.7 | anlatılıyor |  |
| Komut satırı argümanlarını tek satırda `std::vector<std::string_view>`'e almak | İleri 33602 (d. 25) | II 11.2; I 0.5 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| `printf` benzeri, `std::string` döndüren fonksiyon (`<cstdarg>`) | İleri 33619 (d. 25) | — | bilinçli olarak dışarıda | Kullanıcı kararı (2026-12-23) |
| `std::exchange` | İleri 34765 (d. 32) | II 2.9 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| Koşullu `explicit` (`explicit(bool)`, C++20) | İleri 37419 (d. 34) | II 16.7 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
| *Strategy* kalıbı | İleri 44168 (d. 44) | II 14.3 | anlatılıyor |  |
| `std::is_constant_evaluated` | İleri 16281 (d. 16) | II 18.6 (Standart Notu) | anlatılıyor | Aşama 3'te `if consteval` ile birlikte eklendi (2026-12) |
| `std::integer_sequence`, `std::index_sequence` | İleri 30387–30716 (d. 25) | II 4.17 | anlatılıyor | Aşama 3'te eklendi (2026-12) |
