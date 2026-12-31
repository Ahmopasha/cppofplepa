# Tam denetim — Cilt I Kısım 26

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-25-26)

`gecisler/cilt-1-temel/kisim-25-26.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c33aef77 | cümle | Kitabın ilk programından beri kullanılan `std::cout`, bu bölümde ilk kez kendi başına ele alınıyor. | 0.5'teki ilk program std::cout kullanıyor ve Kısım 26'ya gönderiyor; önceki kısımlarda akımın kendisi anlatılmıyor. | uygun |
| cad1f27a | cümle | Arkasında, Cilt I'de anlatılan araçların birçoğunu bir arada kullanan bir kütüphane var. | [iosfwd.syn], [iostream.forward.overview]: şablon, kalıtım, tür eş ismi, operator overloading bir arada. | uygun |

## Kısım 26 — Giriş–Çıkış Akımları

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 14f22110 | atıf | Cilt I, Kısım 26 | Başlık atfı; kısım numarası doğru. | uygun |
| e7cd3b7a | başlık | Kısım 26 — Giriş–Çıkış Akımları |  | uygun |

## 26.1 Hiyerarşi

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-01-hiyerarsi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 45812a8a | cümle | Bu kısımda giriş ve çıkış, **akım** *(stream)* denen nesnelerle yapılır. | Tanıtım cümlesi; 'akım (stream)' sözlükte, ilk geçtiği yer 26.1. | uygun |
| c1f78979 | cümle | Akım sınıfları bir kalıtım hiyerarşisidir. | [iostream.forward.overview]/1-5 | doğru |
| d36cf75a | cümle | Tepedeki `std::ios_base` şablon olmayan bir sınıftır; şemadaki öteki sınıflar karakter türüyle parametrelenen sınıf şablonlarıdır. | [ios.syn] (class ios_base; şablon değil), [iosfwd.syn] (ötekiler charT parametreli sınıf şablonu) | doğru |
| a5e0aee6 | cümle | Günlük kullandığınız tür isimleri, bu şablonların `char` ile kullanılan hâllerinin tür eş isimleridir (Kısım 16.1). | [iostream.forward.overview]/7 ve bildirimleri: istream, ostream gibi adlar şablonların char özelleştirmelerinin typedef adlarıdır. static_assert ile sınandı. | doğru |
| 850806d8 | kod | 8 satır, ilki: `ios_base` | Giderildi: şemada olmayan std::basic_iostream ile std::fstream ve std::stringstream'in yeri şemanın altındaki cümlede söyleniyor. | uygun |
| f05b1e01 | cümle | `std::cout`'un türü olan `std::ostream`, `std::basic_ostream<char>` demektir. | [iosfwd.syn], [ostream.syn]: using ostream = basic_ostream<char>; [narrow.stream.objects]: ostream cout | doğru |
| 70fd7139 | cümle | Şemanın altında dosya akımları (Kısım 26.5) ve **yazı akımları** *(string streams)* (Kısım 26.6) vardır. | [iostream.forward.overview]/3-4; [file.streams], [string.streams] | doğru |
| 9d9c8779 | cümle | Şemada yer almayan `std::basic_iostream<>` hem `std::basic_istream<>`'den hem `std::basic_ostream<>`'den türer; hem okuyup hem yazabilen `std::fstream` ve `std::stringstream` onun altındadır. | [iostream.forward.overview]/1 ve /5, [iostreamclass]: basic_iostream iki koldan türer, basic_fstream ile basic_stringstream onun altındadır. is_base_of ile sınandı. | doğru |
| 8b3fe502 | cümle | `char` için dört standart akım nesnesi vardır: `std::cin` (giriş), `std::cout` (çıkış), `std::cerr` (hata) ve `std::clog` (hata); `wchar_t` için de `w` ön ekli dört karşılığı (`std::wcout` gibi) vardır. | [narrow.stream.objects]/1-6 ve [wide.stream.objects]: dört char, dört wchar_t nesnesi; cerr ve clog stderr'e bağlıdır. | doğru |
| ef379b15 | cümle | Çıkış önce **tampona** *(buffer)* yazılıp toplu aktarılabilir. | [stream.buffers], [filebuf.virtuals]/10: çıktı put alanında birikip overflow/sync ile aktarılır | doğru |
| e23ac9d5 | cümle | `std::cerr`'in tamponu varsayılan olarak her çıkış işleminden sonra boşaltılır; `std::cout` ve `std::clog` için standart bunu istemez. | [narrow.stream.objects]/5 (unitbuf kurulu), /3 ve /6 (cout, clog için istenmiyor); [ios.fmtflags] unitbuf; [ostream.sentry]/4; test: bayrak yalnızca cerr'de kurulu | doğru |
| dcf5c448 | cümle | Hiyerarşinin varlığı pratik bir kazanç sağlar: `std::ostream&` parametreli bir fonksiyon, ekrana da dosyaya da yazı akımına da yazabilir. | [iostream.forward.overview]/4 | doğru |
| 3044ff33 | kod | 4 satır, ilki: `void rapor_yaz(std::ostream& os);` | Derlendi, çalıştırıldı (cout, ofstream, ostringstream). | uygun |
| ce23c865 | atıf | Cilt I, Kısım 16.1 | 16.1 tür eş isimlerini anlatıyor. | uygun |
| 7eab1f9c | atıf | Cilt I, Kısım 26.5 | 26.5 dosya akımları. | uygun |
| 55692705 | atıf | Cilt I, Kısım 26.6 | 26.6 yazı akımları. | uygun |
| fba6e0f0 | başlık | 26.1 Hiyerarşi | akım, yazı akımı, tampon tanıtılmış ve sözlükte (26.1); 'açılım' ad8de4bf'de yazıldı. | uygun |

## 26.2 Biçimli giriş–çıkış

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-02-bicimli-giris-cikis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ffdcd343 | cümle | `<<` ve `>>` operatörleri **biçimli** *(formatted)* işlem yapar: veriyi metne çevirir veya metinden çözer. | [istream.formatted.arithmetic]/1, [ostream.inserters.arithmetic]/1, [istream.formatted.reqmts] | doğru |
| 952fe88c | kod | 3 satır, ilki: `int x;` |  | uygun |
| 89c890cf | cümle | Zincirleme kullanım, operatörlerin akımı referansla döndürmesi sayesinde çalışır (bkz. Kısım 14.5). | [istream.formatted.reqmts]/1, [ostream.formatted.reqmts]/1: *this döner; dönüş türü referans | doğru |
| 0fd35280 | cümle | `>>` operatörü baştaki boşluk karakterlerini (boşluk, sekme, satır sonu gibi) varsayılan olarak atlar, sonra okunan türe göre okur: `std::string` için bir sonraki boşluk karakterine kadar, sayı için sayının parçası olamayan ilk karaktere kadar. | [istream.sentry]/2 (skipws), [string.io]/1.3, [facet.num.get.virtuals]/3 aşama 2; test: "3.14abc" int'e okununca 3, kalan akımda | doğru |
| eb936da8 | cümle | Satırın tamamını `std::getline` okur: | [string.io]/6, /10 (ayraç widen('\n')) | doğru |
| 94ee1368 | kod | 2 satır, ilki: `std::string satir;` |  | uygun |
| 7f3ab08a | cümle | `>>` ile `std::getline` karışık kullanılırsa, `>>` sonrası satırın okunmamış kalanı akımda kalır ve `std::getline` onu okur; yalnızca satır sonu kaldıysa sonuç boş satırdır. | [string.io]/6; test: "42\n" sonrası boş yazı, "42 kalan\n" sonrası kalan okunuyor | doğru |
| 7c483381 | cümle | `std::cin.ignore()` yalnızca bir karakter atar; satır sonundan önce başka karakter kaldıysa yetmez; satırın kalanını atmak için iki argüman verilir: ilki atılacak karakter sayısına sınır koymaz, ikincisi satır sonunu da atıp durur: | [istream.unformatted]/25 (n = 1 varsayılan; 25.1 max() sınır koymaz; 25.3 ayraç da çıkarılır); test edildi | doğru |
| 0a55db70 | kod | 2 satır, ilki: `#include <limits>` | [istream.unformatted]/25.1; streamsize <ios>, numeric_limits <limits> | uygun |
| f3766a23 | cümle | `std::getline` ve `ignore` biçimsiz işlemlerdir; biçimsiz giriş–çıkış Kısım 26.9'da anlatılıyor. | [string.io]/6 (biçimsiz giriş fonksiyonu gibi davranır), [istream.unformatted]/25 | doğru |
| d3961820 | atıf | Cilt I, Kısım 14.5 | 14.5 akım operatörlerinin referans döndürmesini ve zincirlemeyi anlatıyor. | uygun |
| f31a901a | atıf | Cilt I, Kısım 26.9 | 26.9 biçimsiz giriş–çıkış. | uygun |
| 50f94143 | başlık | 26.2 Biçimli giriş–çıkış | biçimli (formatted) tanıtılmış, sözlükte. | uygun |

## 26.3 Akımın durumu

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-03-akimin-durumu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8bbd5467 | cümle | Her akımın durumu vardır. | [iostate.flags]/3 | doğru |
| 91825ab0 | cümle | Durumu `std::ios_base`'in üyesi olan üç bit belirler; hiçbiri kurulu değilse durum `goodbit`'tir (değeri sıfır). | [ios.iostate]/1-2 (goodbit: sıfır), [iostate.flags]/7 | doğru |
| 8503d510 | tablo | Değer: `goodbit`; Anlamı: Sorun yok | [ios.iostate]/2, [iostate.flags]/7 | doğru |
| 21abaeaf | tablo | Değer: `failbit`; Anlamı: Okuma beklenen karakterleri alamadı ya da yazma istenenleri üretemedi | [ios.iostate] tablo 120, failbit | doğru |
| ca654f09 | tablo | Değer: `eofbit`; Anlamı: Okuma girdinin sonuna vardı | [ios.iostate] tablo 120, eofbit | doğru |
| e6f3e079 | tablo | Değer: `badbit`; Anlamı: Girdinin ya da çıktının bütünlüğü bozuldu (ör. kurtarılamaz okuma hatası) | [ios.iostate] tablo 120, badbit | doğru |
| b5769868 | cümle | Akım nesnesi `bool` bağlamında kullanılabilir; `failbit` veya `badbit` kurulmuşsa yanlış değer üretir. | [iostate.flags]/1, /9: explicit operator bool, !fail(); fail() badbit'e de bakar | doğru |
| 19454c1a | cümle | Okuma döngülerinin doğru yazımı budur: |  | uygun |
| 5ede2a7c | kod | 4 satır, ilki: `int x;` | [iostate.flags]/1; koşul okumanın başarısını sınıyor. | uygun |
| 0cd81a95 | cümle | Yaygın bir hata, `eof()` ile döngü kurmaktır: |  | uygun |
| 4ca1840e | kod | 4 satır, ilki: `while (!std::cin.eof()) {     // YANLIŞ` | Girdi satır sonuyla bitiyorsa son değer iki kez işleniyor (test: "1 2 3\n" için 1,2,3,3); koşulu alttaki metin söylüyor. | uygun |
| b894e017 | cümle | `eofbit`, bir okuma girdinin sonuna vardığında kurulur; kurulu olmaması, bir sonraki okumanın başarılı olacağını göstermez. | [ios.iostate] eofbit; [istream.formatted.reqmts]/1 | doğru |
| 8b720100 | cümle | Girdi, çoğu metin dosyasında olduğu gibi, son sayıdan sonra satır sonuyla bitiyorsa son sayının okunması başarılı olur ama `eofbit` kurulmaz. | [facet.num.get.virtuals]/3, /5: aşama 2 satır sonunda biter, in == end değildir; test: satır sonu yoksa eofbit kuruluyor | doğru |
| ce5c60cf | cümle | Bir sonraki okuma boşluk karakterlerini atlarken girdinin sonuna varır, başarısız olur ve `x`'i değiştirmez; döngü bir fazla döner. | [istream.sentry]/2: boşluk atlanırken eof gelirse failbit \| eofbit, okuma denenmez ve x'e yazılmaz; test edildi | doğru |
| c96b0a7d | cümle | Bir hata oluştuktan sonra akım kullanılamaz hâle gelir; `clear()` ile durum sıfırlanmadan sonraki okumalar çalışmaz. | Giderildi: clear'ın karakterlere dokunmadığı ve ignore gerektiği hemen ardından söyleniyor. Dayanak [istream.formatted.reqmts]/1, [iostate.flags]/3-5. | doğru |
| 00f46baa | cümle | `clear()` yalnızca durumu değiştirir, akımdaki karakterlere dokunmaz: sayı beklenirken `abc` geldiyse bu karakterler akımda kalır ve aynı okuma yine başarısız olur. | [iostate.flags]/3-5: clear yalnızca durumu değiştirir; [facet.num.get.virtuals]/3 (2. aşama): izin verilmeyen karakter akımdan alınmaz. Test: 'abc 5' clear sonrasında yine başarısız. | doğru |
| d866f25e | cümle | Bu yüzden durum sıfırlandıktan sonra hatalı karakterler `ignore` ile atılır (Kısım 26.2). | [istream.unformatted]/1: ignore da sentry kurar, bu yüzden önce durum sıfırlanmalıdır. Test: clear ve ignore sonrasında 5 okundu. | doğru |
| 999a7b26 | atıf | Cilt I, Kısım 26.2 | 26.2 ignore'un tek ve iki argümanlı kullanımını anlatıyor. | uygun |
| f97bd485 | başlık | 26.3 Akımın durumu; tablo: Değer / Anlamı |  | uygun |

## 26.4 Manipülatörler

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-04-manipulatorler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a3f23d05 | cümle | **Manipülatörler** *(manipulators)*, akım işlemine (`<<` ya da `>>`) katılarak akımın ayarlarını değiştiren ya da akımda bir iş yapan (ör. `std::endl`) fonksiyon ya da nesnelerdir. | [std.ios.manip], [ostream.manip] (fonksiyonlar), [std.manip]/2-7 (belirtilmemiş türden nesneler) | doğru |
| 54055f58 | cümle | `std::hex` gibi argümansız biçim ayarları `<ios>`, `std::setw` gibi argüman alanlar `<iomanip>`, `std::endl` `<ostream>` başlığındadır. | [ios.syn], [iomanip.syn], [ostream.syn]; n4861 ile aynı | doğru |
| 3d5c0f85 | kod | 5 satır, ilki: `#include <iomanip>` | Çıktı: ........42, 3.14, ff, true (iki derleyici, iki standart). | uygun |
| c8434774 | cümle | Biçim ayarları **kalıcıdır**: sonraki işlemleri etkiler. | [std.ios.manip] (setf), [std.manip]/5-6 (fill, precision); test: hex sonraki sayıda da sürüyor | doğru |
| 44553625 | cümle | İstisnası **alan genişliğidir** *(field width)*: `std::setw` ile verilen genişlik, onu kullanan ilk işlemden sonra sıfırlanır. | [facet.num.put.virtuals]/5 (3. aşama), [ostream.inserters.character]/1 ve /4, [string.io]/2: genişliği kullanan işlem width(0) çağırır. | doğru |
| 42391cc1 | cümle | Sayı (örnekte `42`), karakter, yazı ve gösterici yazımı ile `>>` kullanılarak yapılan `std::string` ya da `char` dizisi okuması bu işlemlerdendir; sayı okuması genişliği kullanmaz. | [facet.num.put.virtuals]/5, [ostream.inserters.character]/1 ve /4, [string.io]/2, [istream.extractors]/9; [facet.num.get.virtuals] genişlikten söz etmez. Test: int okumasından sonra genişlik değişmedi. | doğru |
| d796b19d | cümle | `std::endl` ile `'\n'` arasındaki fark bilinmelidir: `std::endl` satır sonu yazar **ve tamponu boşaltır.** | [ostream.manip]/2: put(widen('\n')), sonra flush() | doğru |
| acd67785 | cümle | Boşaltma maliyetlidir; döngü içinde `std::endl` kullanmayın, `'\n'` yeterlidir. | Uygulama öğüdü; standart maliyetten söz etmez, metin de standarda dayandırmıyor. | uygun |
| fbbc38ed | başlık | 26.4 Manipülatörler | manipülatör ve alan genişliği tanıtılmış, sözlükte. | uygun |

## 26.5 Dosya akımları

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-05-dosya-akimlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5fe9f0e5 | kod | 5 satır, ilki: `#include <fstream>` | [ofstream.cons]/2, [filebuf.cons]/5; derlendi | uygun |
| 8d119346 | cümle | Dosya akımları RAII uygular (bkz. Kısım 18.6); nesnenin hayatı bittiğinde dosya kapanır. | [filebuf.cons]/5: ~basic_filebuf close() çağırır | doğru |
| 5f709b8f | cümle | Açma kipleri `\|` ile birleştirilir: | [ios.openmode]/1 (bitmask türü); C++23'te noreplace eklendi, cümleyi etkilemiyor | doğru |
| c72a2add | kod | 2 satır, ilki: `std::ofstream log{"log.txt", std::ios::app};        // sona ekle` | [ios.openmode] app; [filebuf.members]/3 tablosunda iki birleşim de geçerli (ab/a, r+b). std::fstream'in şemada olmayışı 850806d8'de yazıldı. | uygun |
| 35b6f52b | cümle | `std::ios::binary` dosyayı ikili kipte açar; ikili kip ve metin kipi Kısım 26.9'da anlatılıyor. | [ios.openmode] tablo: binary | doğru |
| d03f3c4f | cümle | Dosyanın açılıp açılmadığını **her zaman denetleyin**; açılmamış bir akıma yazmak sessizce başarısız olur. | [ofstream.cons]/2 (açılamazsa setstate(failbit)), [ostream.sentry]/3; varsayılan exceptions() goodbit ([basic.ios.cons]); test edildi | doğru |
| 38bf6838 | atıf | Cilt I, Kısım 18.6 | 18.6 RAII'yi anlatıyor. | uygun |
| 1fbcc288 | atıf | Cilt I, Kısım 26.9 | 26.9 ikili ve metin kipini anlatıyor. | uygun |
| ca959eb4 | başlık | 26.5 Dosya akımları |  | uygun |

## 26.6 Yazı akımları

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-06-yazi-akimlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9b0b53cb | cümle | Bellekteki bir yazıyı akım gibi kullanmaya yarar. | [string.streams], [iostream.forward.overview]/3-4 | doğru |
| 4b120ef7 | cümle | Metin ayrıştırma ve biçimlendirme için kullanılır. |  | uygun |
| c9a291d0 | kod | 7 satır, ilki: `#include <sstream>` | Test: i 42, d 3.14, s merhaba; sonuc "deger: 42" | uygun |
| 6ab3fcde | başlık | 26.6 Yazı akımları | yazı akımı 26.1'de tanıtılmış. | uygun |

## 26.7 Kendi türünüz için `<<`

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-07-kendi-turunuz-icin.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ba42a65f | cümle | Kısım 14.5'te anlatıldı; burada tekrarlanmıyor. | 14.5'te anlatılıyor. | uygun |
| a5b35d0a | cümle | Özet: sınıfın üyesi olamaz, sınıfın bulunduğu isim alanında yazılır, akımı referansla alır ve referansla döndürür. | [over.binary]/1 (n4950 [over.binary.general]/1): üye operatörde sol operand sınıfın nesnesi olur; akım solda olduğu için fonksiyon üye olamaz. İsim alanı ve referans öğütleri 14.3 ve 14.5 ile uyumlu. | doğru |
| fdc3d00f | cümle | Okuma için `>>` de aynı biçimde yazılır, ancak okunan nesneyi `const` olmayan referansla alır; onun örneği de Kısım 14.5'tedir. | 14.5'teki operator>> örneği okunan nesneyi const olmayan referansla alıyor; örnek iki derleyicide derlenip çalıştırıldı. | doğru |
| fffe9d2f | kod | 4 satır, ilki: `std::ostream& operator<<(std::ostream& os, const Kesir& k)` | Derlendi: 1/2 | uygun |
| b460aa1c | cümle | Akım nesnesini `std::ostream&` olarak alın, `std::cout` olarak değil; fonksiyonunuz böylece dosya ve yazı akımlarıyla da çalışır. | [iostream.forward.overview]/4: dosya ve yazı akımları basic_ostream'den türer | doğru |
| 64b40a3c | atıf | Cilt I, Kısım 14.5 | 14.5 akım operatörlerini anlatıyor. | uygun |
| 0fd0dbbd | başlık | 26.7 Kendi türünüz için `<<` |  | uygun |

## 26.8 Biçimlendirme için ayrı bir araç

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-08-bicimlendirme-icin-ayri-bir-arac.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a88ffb91 | cümle | Akım mekanizması güçlüdür ama ayrıntılıdır ve manipülatörlerin kalıcı olması hata kaynağıdır. | Değerlendirme; biçim ayarlarının kalıcılığı için 26.4. | uygun |
| cbffc5a1 | cümle | C++20, **çıktı biçimlendirmesi** için ayrı bir kütüphane getirdi: | n4861 [format] (n4659'da yok); P0645R10 | doğru |
| 42a32809 | kod | 1 satır, ilki: `std::format("{:.2f}", 3.14159);` | [format.functions]/1; çıktı 3.14 | uygun |
| c191032d | cümle | Bu kütüphane akımların yerini almaz; yalnızca biçimlendirme işini devralır. | Cilt II 10.7 ile uyumlu değerlendirme. | uygun |
| b1414584 | cümle | Girdi ayrıştırma ve dosya/bellek üzerinde akım soyutlaması bu bölümde anlatıldığı gibi kalır. |  | uygun |
| fb838e79 | cümle | Ayrıntısı: **Cilt II, Kısım 10.** |  | uygun |
| e86cda8a | atıf | Cilt II, Kısım 10 | Cilt II Kısım 10: std::format | uygun |
| e5076bac | başlık | 26.8 Biçimlendirme için ayrı bir araç |  | uygun |

## 26.9 Biçimsiz giriş–çıkış

`cilt-1-temel/kisim-26-giris-cikis-akimlari/26-09-bicimsiz-giris-cikis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 667aacfb | cümle | **Biçimsiz** *(unformatted)* **işlemler veriyi metne çevirmez, metinden çözmez; karakterlerle doğrudan çalışır.** | [istream.unformatted]/1, /6, /29; [ostream.unformatted]/2, /5 | doğru |
| a2edafff | cümle | `>>` varsayılan olarak baştaki boşluk karakterlerini atlar; biçimsiz okuma işlemleri bu atlamayı kendiliğinden yapmaz. | [istream.sentry]/2; [istream.unformatted]/1: noskipws true ile kurulan sentry | doğru |
| 8418306b | cümle | Kısım 26.2'deki `std::getline` ve `ignore` da biçimsiz işlemlerdir. | [string.io]/6, [istream.unformatted]/25 | doğru |
| a9b81a24 | cümle | **Karakter karakter okumak için `get`, yazmak için `put` üye fonksiyonu kullanılır.** `get(c)` sıradaki karakteri, boşluk karakteri ya da satır sonu da olsa, `c`'ye atar ve akımı döndürür; okunacak karakter kalmamışsa `failbit` ve `eofbit` kurulur. | [istream.unformatted]/1 (eofbit), /6-7 (failbit, *this); [ostream.unformatted]/2; test: EF | doğru |
| fc33c3a3 | cümle | Bu yüzden okuma döngüsü `>>` ile okumadaki gibi kurulur (Kısım 26.3). | [iostate.flags]/1 | uygun |
| 5f3dbe83 | cümle | `put(c)` bir karakter yazar ve akımı döndürür: | [ostream.unformatted]/2, /4 | doğru |
| 0c3b19fd | kod | 4 satır, ilki: `std::istringstream giris{"a b\nc"};` | Çıktı doğru: a b, alt satırda c. | uygun |
| 73ca8ce4 | cümle | Aynı döngü `giris >> c` ile kurulsaydı boşluk ve satır sonu atlanır, `abc` yazılırdı. | [istream.sentry]/2; test: abc | doğru |
| 285505a7 | cümle | **Argümansız `get()` okuduğu karakteri `int` olarak döndürür; karakter kalmamışsa `EOF` döndürür.** `EOF`, `<cstdio>` başlık dosyasında tanımlı bir makrodur; değeri, okunabilecek hiçbir karakterin `get()` tarafından döndürülen değerine eşit değildir. | [istream.unformatted]/4-5; [char.traits.specializations.char]/3 (eof() EOF döner), [char.traits.require] eof(); [cstdio.syn]; test: 0xFF baytı 255 dönüyor | doğru |
| c1256390 | cümle | `char` türünün her değeri bir karakter olabileceği için dönüş değeri `char`'a alınırsa `EOF` bir karakterle karışabilir ya da hiç yakalanamaz. | [basic.fundamental]/7: char işaretliyse EOF bir karakterle çakışır, işaretsizse hiç eşitlenmez; [char.traits.require] eof() | doğru |
| 923bafbe | cümle | Bu yüzden dönüş değeri `char` türünden bir değişkene değil, `int` türünden bir değişkene alınıp `EOF` ile karşılaştırılır: | [char.traits.specializations.char]: int_type int | doğru |
| 8be61ea5 | kod | 4 satır, ilki: `std::istringstream giris{"xyz"};` | Çıktı xyz. | uygun |
| 972060bd | cümle | **`write` ve `read` belirli sayıda karakteri bir diziden akıma ya da akımdan bir diziye aktarır.** `write(p, n)`, `p` adresinden başlayan `n` karakteri yazar (`char` bir bayttır; bu yüzden `sizeof` ile bulunan bayt sayısı doğrudan karakter sayısı olarak verilir). | [ostream.unformatted]/5, [istream.unformatted]/29; [expr.sizeof]/1: sizeof(char) 1 | doğru |
| 8aa5d485 | cümle | `read(p, n)`, `n` karakter okuyup `p` adresinden başlayarak saklar; girdi `n` karakter okunmadan biterse `failbit` ve `eofbit`'i kurar. | [istream.unformatted]/29.1-29.2 | doğru |
| b00353d5 | cümle | İkisi de akımı döndürür. | [istream.unformatted]/30, [ostream.unformatted]/6 | doğru |
| 11fc0933 | cümle | Aynı akımda son çağrılan biçimsiz okuma üye fonksiyonunun (`get`, `read`, `ignore` gibi) kaç karakter okuduğunu `gcount()` verir; `std::getline` bu değeri değiştirmez. | [istream.unformatted]/3, [string.io]/6; test: getline sonrası gcount değişmiyor (C++23'teki taşma kuralı, LWG 3464, cümleyi etkilemiyor) | doğru |
| f4710a22 | cümle | Parça parça okuyan bir `while (giris.read(...))` döngüsü, son parça eksik kaldığında o parçayı işlemez; döngüden sonra `gcount()` denetlenir. | [istream.unformatted]/29.2: eksik son parça saklanır, failbit kurulur; /3 | doğru |
| e23edd94 | cümle | **Bir nesnenin bellekteki baytlarını olduğu gibi yazıp geri okumak için `write` ve `read` kullanılır; dosya bu iş için ikili kipte** *(binary mode)* **açılır (`std::ios::binary`, Kısım 26.5).** | [ostream.unformatted]/5, [istream.unformatted]/29, [ios.openmode] binary; C11 7.21.2/3 | doğru |
| 95ebf3ff | cümle | Bu yol `int`, `double` gibi aritmetik türler ve bunların dizileri için geçerlidir; `std::string`, `std::vector` gibi kaynak yöneten türlerde bu yol kullanılmaz: bu nesnelerin baytlarının üzerine yazmanın sonucunu standart tanımlamaz (tanımsız davranış). | [basic.types.general]/2-3, /9 (güvence yalnızca trivially copyable türlere); [defns.undefined]: tanımlanmamış davranış | doğru |
| fe84bb8c | cümle | `std::ios::binary` verilmezse dosya **metin kipinde** *(text mode)* açılır; bu kipte sistem, biçimsiz işlemlerde de, metni kendi kurallarına uydurmak için okuma ve yazma sırasında karakter ekleyebilir, değiştirebilir ya da silebilir; ikili kipte aynı gerçeklemede yazılan karakterler aynen geri okunur (standart, dosyanın sonuna gerçeklemeye bağlı sayıda sıfır değerli karakter eklenmesine izin verir; aşağıdaki sonuçlar böyle bir ekleme yapılmadığında geçerlidir). | [filebuf.members]/3 (fopen kipleri); C11 7.21.2/2-3: metin akımında karakter eklenir, değiştirilir, silinir; ikili akım aynı gerçeklemede aynen okunur, sona sıfır karakterler eklenebilir | doğru |
| 56b801f0 | cümle | Nesnenin adresi yazarken `const char*`'a, okurken `char*`'a `reinterpret_cast` ile dönüştürülür; bir nesneye `char` üzerinden erişmek Kısım 10.4'teki istisnalardandır. | [expr.reinterpret.cast]/7, [basic.lval]/11.3; write const char_type*, read char_type* alır | doğru |
| b1e10b9a | cümle | Böyle bir dosyanın biçimi (ör. `int`'in kaç bayt olduğu ve baytların sırası; Cilt II, Kısım 11.8) gerçeklemeye bağlıdır; dosya başka bir gerçeklemeyle derlenmiş bir programda aynı değerleri vermeyebilir: | [expr.sizeof]/1 (sizeof(int) gerçeklemeye bağlı), [basic.types.general]/4, [bit.endian] | doğru |
| 9adae00d | kod | 10 satır, ilki: `int asal[]{2, 3, 5, 7, 11};` | Çıktı 2 3 5 7 11; döngü EF durumuyla bitiyor. | uygun |
| 00c4f70d | cümle | **Okuma konumu `seekg`, yazma konumu `seekp` ile değiştirilir.** `seekg(uzaklık, yön)` biçiminde yön `std::ios::beg` (baştan), `std::ios::cur` (o anki konumdan) ya da `std::ios::end` (sondan) olabilir; metin kipinde açılmış bir dosyada karakter sayarak (ör. `sizeof` ile) hesaplanmış bir uzaklık kullanılmaz; bu iş için dosya ikili kipte açılır ve uzaklık baştan ya da o anki konumdan verilir; `seekg(0, std::ios::beg)` akımı başa alır. | [istream.unformatted]/42, [ostream.seeks]/5, [ios.seekdir]; [filebuf.virtuals]/13 (fseek); C11 7.21.9.2/3-4: metin akımında uzaklık sıfır ya da ftell değeri olmalı, ikili akımda SEEK_END desteklenmek zorunda değil | doğru |
| 3fb45a73 | cümle | O anki konumu `tellg` ve `tellp` verir. | [istream.unformatted]/39, [ostream.seeks]/2 | doğru |
| 4df23933 | cümle | `seekg` önce `eofbit`'i temizler, ama akım başarısız durumdaysa (`failbit` ya da `badbit` kuruluysa) konumu değiştirmez; yukarıdaki döngü `failbit`'i kurarak bittiği için önce `clear()` çağrılır. | [istream.unformatted]/42; [istream.sentry]/2; test: clear() olmadan failbit sürüyor, konum değişmiyor | doğru |
| 558b84a6 | cümle | Aşağıda dosyanın tamamı, dosyadakinden çok `int` alabilen bir diziye okunuyor; `read` dosya bitince durur ve `gcount()` okunan karakter sayısını verir; son üç satır üçüncü öğeye (indis 2) konumlanıp tek bir `int` okur: | [istream.unformatted]/29.2, /3; test: gcount 5 * sizeof(int) | doğru |
| 60c78559 | kod | 8 satır, ilki: `giris.clear();                  // durumu sıfırla (Kısım 26.3)` | Test: adet 5, x 5; durum EF. | uygun |
| 110f24d2 | atıf | Cilt I, Kısım 26.2 | 26.2 getline ve ignore. | uygun |
| 335ceca2 | atıf | Cilt I, Kısım 26.3 | 26.3 okuma döngüsü ve clear(). | uygun |
| 6b735b41 | atıf | Cilt I, Kısım 26.5 | 26.5 std::ios::binary ve akımın kapanması. | uygun |
| 02c4bfd7 | atıf | Cilt I, Kısım 10.4 | 10.4 char istisnasını anlatıyor. | uygun |
| e38e6515 | atıf | Cilt II, Kısım 11.8 | Cilt II 11.8 bayt sırasını anlatıyor ve 26.9'a geri gönderiyor. | uygun |
| 75b8a829 | başlık | 26.9 Biçimsiz giriş–çıkış | biçimsiz, ikili kip, metin kipi tanıtılmış ve sözlükte. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — c96b0a7d: `clear()` yanlış karakteri akımdan atmaz

```cpp
#include <iostream>
#include <sstream>
#include <string>

int main()
{
    std::istringstream g{"abc 5"};
    int n = 0;
    g >> n;                  // başarısız
    g.clear();
    std::cout << !(g >> n);  // 1: aynı karaktere takılır
    g.clear();
    std::string s;
    g >> s >> n;
    std::cout << n;          // 5
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 4df23933 | `seekg` önce `eofbit`'i temizler, ama akım başarısız durumdaysa (`failbit` ya da `badbit` kuruluysa) konumu değiştirmez; yukarıdaki döngü `failbit`'i kurarak bittiği için önce `clear()` çağrılır. |  doğru |
| c1f78979 | Akım sınıfları bir kalıtım hiyerarşisidir. |  doğru |
| a3f23d05 | **Manipülatörler** *(manipulators)*, akım işlemine (`<<` ya da `>>`) katılarak akımın ayarlarını değiştiren ya da akımda bir iş yapan (ör. `std::endl`) fonksiyon ya da nesnelerdir. |  doğru |
| 8aa5d485 | `read(p, n)`, `n` karakter okuyup `p` adresinden başlayarak saklar; girdi `n` karakter okunmadan biterse `failbit` ve `eofbit`'i kurar. |  doğru |
| a2edafff | `>>` varsayılan olarak baştaki boşluk karakterlerini atlar; biçimsiz okuma işlemleri bu atlamayı kendiliğinden yapmaz. |  doğru |
| 35b6f52b | `std::ios::binary` dosyayı ikili kipte açar; ikili kip ve metin kipi Kısım 26.9'da anlatılıyor. |  doğru |
| c1256390 | `char` türünün her değeri bir karakter olabileceği için dönüş değeri `char`'a alınırsa `EOF` bir karakterle karışabilir ya da hiç yakalanamaz. |  doğru |
| 3fb45a73 | O anki konumu `tellg` ve `tellp` verir. |  doğru |
| b460aa1c | Akım nesnesini `std::ostream&` olarak alın, `std::cout` olarak değil; fonksiyonunuz böylece dosya ve yazı akımlarıyla da çalışır. |  doğru |
| cbffc5a1 | C++20, **çıktı biçimlendirmesi** için ayrı bir kütüphane getirdi: |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-26.md`'deki 18 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
