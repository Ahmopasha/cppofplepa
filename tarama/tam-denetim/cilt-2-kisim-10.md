# Tam denetim — Cilt II Kısım 10

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-09-10)

`gecisler/cilt-2-ileri/kisim-09-10.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 786ae938 | cümle | Kısım 7'den bu yana ele alınan kavramlar, aralıklar ve *coroutine*'ler, C++20'nin dili ve kütüphaneyi en çok değiştiren eklemeleri arasındaydı. |  | uygun |
| e6f13752 | cümle | Aynı standart daha küçük ama günlük kodda çok sık karşılaşılan bir kütüphane de getirdi: metin biçimlendirme. | N4861 [format] (C++20'de var, N4659'da yok); P0645R10 | doğru |
| 5c900b57 | atıf | Cilt II, Kısım 7 | Kısım 7 kavramlar | uygun |

## Kısım 10 — `std::format`

`cilt-2-ileri/kisim-10-std-format/10-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b7f87225 | atıf | Cilt II, Kısım 10 |  | uygun |
| a393b65d | başlık | Kısım 10 — `std::format` |  | uygun |

## 10.1 Çözdüğü problem

`cilt-2-ileri/kisim-10-std-format/10-01-cozdugu-problem.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f847656c | cümle | Cilt I Kısım 26.8'de, akım mekanizmasının ayrıntılı olduğu ve manipülatörlerin kalıcı olmasının hata kaynağı olduğu söylenmişti. | 26.8 aynen bunu söylüyor | uygun |
| 69c1052c | cümle | C++ biçimlendirme için iki mirasa sahiptir ve ikisinin de kendine göre sorunları vardır. | [cstdio.syn]; [ostream.formatted]; P0645R10 Introduction ("not one but two standard APIs") | doğru |
| 8b25f91b | cümle | **C'den gelen `std::printf` ailesi.** Kısa ve okunaklıdır, ama **tür güvenli değildir.** | [cstdio.syn]/1 ile C standardına gönderme; C11 7.21.6.1/9 | doğru |
| ce022861 | cümle | **Biçim dizgisi** *(format string)* ile argümanların türleri arasındaki uyum denetlenmez; uyumsuzluk tanımsız davranıştır; tanı gerekmez. | C standardı fprintf/9 (N1570 7.21.6.1): argümanın türü belirtime uymuyorsa davranış tanımsızdır, tanı istenmez. Terim İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| 5680b569 | cümle | Kullanıcı tanımlı türler için de genişletilemez. | C11 7.21.6.1/8-9 (dönüşüm belirteçleri sabit bir listedir); P0645R10 | doğru |
| 1b995c9d | kod | 1 satır, ilki: `std::printf("%d\n", 3.14);      // tanımsız davranış; tanı gerekmez` | C11 7.21.6.1/9 | uygun |
| e644dcee | cümle | **Akımlar.** Tür güvenlidir ve genişletilebilir, ama ayrıntılıdır ve biçim ayarlarının çoğu kalıcıdır: `std::fixed` ya da `std::setprecision` sonraki yazımları da etkiler. | [fmtflags.manip]; [std.manip]; Cilt I 26.4 ile uyumlu | doğru |
| f57c5778 | cümle | İstisnası alan genişliğidir; `std::setw` yalnızca bir sonraki yazımı etkiler (Cilt I Kısım 26.4). | [facet.num.put.virtuals] (`str.width(0)`); [ostream.inserters.character] (`width(0)`); [std.manip] | doğru |
| fc35fa24 | kod | 1 satır, ilki: `std::cout << std::setw(10) << std::fixed << std::setprecision(2) << x << '\n';` | İki derleyicide derlendi ve çalıştırıldı | uygun |
| 1a5157f0 | cümle | C++20'nin `std::format` kütüphanesi ikisinin üstünlüklerini birleştirir: `std::printf` kadar kısa, akımlar kadar tür güvenli ve genişletilebilir. | [format.fmt.string]/3 (tür denetimi); [format.formatter.spec]/3, /6 (genişletme); P0645R10 | doğru |
| 5518dd08 | kod | 2 satır, ilki: `#include <format>` | İki derleyicide derlendi; bir önceki akım örneğiyle aynı çıktıyı verdi | uygun |
| edb18953 | atıf | Cilt I, Kısım 26.8 | 26.8 ayrı bir biçimlendirme kütüphanesini tanıtıyor | uygun |
| 3d3b8019 | atıf | Cilt I, Kısım 26.4 | 26.4 manipülatörleri ve `std::setw` istisnasını anlatıyor | uygun |
| 80a3b2f2 | başlık | 10.1 Çözdüğü problem | Giderildi: 10.1'de 'Biçim dizgisi (format string)' diye tanıtılıyor, sözlükteki ilk geçiş yeri de 10.1. | uygun |

## 10.2 Temel kullanım

`cilt-2-ileri/kisim-10-std-format/10-02-temel-kullanim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5d078129 | cümle | `std::format`, bir yazı döndürür; yazdırmaz. | [format.functions]/2, /6 | doğru |
| 56ac29fa | kod | 1 satır, ilki: `std::string s = std::format("{} yaşında {}", 30, "Ahmet");` | İki derleyicide derlendi, çıktı yorumla aynı (test/ok.cpp) | uygun |
| 1c43cd52 | cümle | **Format specifier**'lar `{}` ile yazılır (standarttaki adı *replacement field*) ve sırayla argümanlara karşılık gelir. | [format.string.general]/1 ve /4: alanın standarttaki adı replacement field'dır, arg-id yazılmazsa argümanlar 0, 1, 2 sırasıyla kullanılır. Terim sözlüğe uygun. | doğru |
| 9354ca81 | cümle | Sırayı değiştirmek için indis verilir: | [format.string.general]/2, /4 | doğru |
| 35cd6e43 | kod | 1 satır, ilki: `std::format("{1} {0}", "dünya", "merhaba");      // "merhaba dünya"` | İki derleyicide derlendi, çıktı yorumla aynı (test/ok.cpp) | uygun |
| bfda78e3 | cümle | Süslü parantezin kendisini yazdırmak için ikilenir: | [format.string.general]/1 (escape sequence) | doğru |
| 5ee51c76 | kod | 1 satır, ilki: `std::format("{{}}");      // "{}"` | İki derleyicide derlendi, çıktı yorumla aynı (test/ok.cpp) | uygun |
| 98027ae5 | cümle | **Biçim dizgisi derleme zamanında denetlenir.** Biçim dizgisi geçersizse (ör. otomatik ve elle indisleme karıştırılmışsa), bir *format specifier*'ın karşılığı olan argüman yoksa ya da içinde belirtilen biçim argümanın türüne uymuyorsa sentaks hatası alırsınız; bu, `std::printf`'e göre en belirgin kazançtır. | [format.fmt.string]/3 ile [format.string.general]/2, /4 ve /5: dizgi args için geçerli değilse consteval kurucu sabit ifade olmaz. Karışık indisleme, eksik argüman, uyumsuz tür ve kapanmamış alan iki derleyicide de reddedildi; genişlik ve duyarlık argümanının istisnası 10.3'te. | doğru |
| 2992ff44 | cümle | Fazla argüman ise sentaks hatası değildir; kod geçerlidir ve kullanılmayan argüman biçimlendirilmez. | [format.string.general]/1-2 (yalnızca karşılığı olmayan arg-id dizgiyi geçersiz kılar); [format.fmt.string]/3; `std::format("{}", 1, 2)` iki derleyicide "1" | doğru |
| 1bb33d04 | cümle | Ama kullanılmayan argümanın türü de biçimlendirilebilir bir tür olmalıdır. | [format.arg.store]/2 (Args içindeki her tür için); biçimlendirilemeyen fazla argüman iki derleyicide de hata | doğru |
| 9667bdf8 | kod | 3 satır, ilki: `std::format("{} {}", 1);          // sentaks hatası — argüman eksik` | İlk iki satır iki derleyicide de hata, üçüncüsü geçerli | uygun |
| e2ef3376 | cümle | Denetim, biçim dizgisinin, kurucusu `consteval` olan `std::format_string` türüne dönüştürülmesiyle yapılır (bkz. Kısım 18.3); bu yüzden bu dönüşüme verilen dizgi bir sabit ifade olmalıdır. | [format.fmt.string]/1-3; `std::format_string` adı P2508R1 ile (C++23) geldi, N4950 [format.syn]'de var; `std::string` değişkeni vermek iki derleyicide de hata | doğru |
| e8bd6f26 | cümle | Çalışma zamanında belirlenen bir biçim dizgisi kullanmanız gerekiyorsa `std::vformat` çağrılır; orada denetim çalışma zamanında yapılır ve dizgi geçersizse ya da argümanlara uymuyorsa `std::format_error` gönderilir. | [format.functions]/6-7; [format.err.report]/1; iki uyumsuzluk da çalışma zamanında `std::format_error` gönderdi | doğru |
| 5aa4638a | atıf | Cilt II, Kısım 18.3 | 18.3 `consteval` anlatıyor | uygun |
| fa7f4203 | başlık | 10.2 Temel kullanım | Giderildi: 'Yer tutucular (replacement fields)' ve 'biçim belirteci (format specifier)' 10.2'de tanıtılıyor, ikisi de sözlükte. Cilt I 32.4 ile ad ortaklığı kullanıcı kararını bekliyor. | uygun |

## 10.3 Biçim belirtme dili

`cilt-2-ileri/kisim-10-std-format/10-03-bicim-belirtme-dili.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 948c052e | cümle | *Format specifier*'ın içinde, iki nokta üst üsteden sonra biçim belirtilir. | [format.string.general]/1: format-specifier, iki nokta ve ardından gelen format-spec'ten oluşur. Sözlükteki 'biçim' kullanımına uygun. | doğru |
| 6ecdb3a8 | cümle | Sayılar, yazılar, karakterler, `bool` ve `void*` göstericileri için yapısı şudur (zaman türlerinin ve C++23'te aralıklarla demetlerin kendi yapıları vardır): | [format.string.std]/1 ve [format.formatter.spec]/2: temel türler, yazılar ve void göstericileri std-format-spec kullanır. Zaman türleri, aralıklar ve demetlerin ayrı yapısı var ([format.string.general]/5, [format.range.formatter], [format.tuple]). | doğru |
| 9c2b9b93 | kod | 1 satır, ilki: `{:[[dolgu]hizalama][işaret][#][0][genişlik][.duyarlık][L][tür]}` | [format.string.std]/1 sözdizimiyle aynı sıra | uygun |
| c3a6537f | tablo | Alan: Dolgu ve hizalama; Değerler: `<` `>` `^`; Anlamı: Sola, sağa, ortaya; dolgu karakteri isteğe bağlıdır ve yalnızca hizalamadan önce, onunla birlikte yazılabilir | [format.string.std]/1 (fill-and-align), /3-4, Table 65 | doğru |
| 029251a1 | tablo | Alan: İşaret; Değerler: `+` `-` (boşluk); Anlamı: `+`: negatif olmayan sayılarda da işaret; `-`: yalnızca negatifte (varsayılan); boşluk: negatif olmayan sayıların önüne boşluk | [format.string.std]/5, Table 66 | doğru |
| f0321c35 | tablo | Alan: `#`; Değerler: —; Anlamı: Alternatif biçim (ör. `0x`, `0b` ön ekleri) | [format.string.std]/7, Table 68 | doğru |
| 755ececa | tablo | Alan: `0`; Değerler: —; Anlamı: Sıfırla doldur; hizalama da yazılmışsa etkisi yoktur (`{:<08}` sıfır koymaz) | [format.string.std]/8: hizalama varsa eklenen sıfır sayısı 0'dır. Test: {:<08} ile -42, iki derleyicide de sıfırsız ve boşlukla dolduruldu. | doğru |
| 42728a32 | tablo | Alan: Genişlik; Değerler: sayı; Anlamı: En az kaç karakter | [format.string.std]/2, /9 (alan genişliği birimiyle ölçülür; Türkçe harflerde karakter sayısına eşit) | doğru |
| d99081e4 | tablo | Alan: Duyarlık; Değerler: `.sayı`; Anlamı: Gerçek sayıda: `f` ve `e`'de ondalık basamak, `g`'de ve tür verilmediğinde anlamlı basamak sayısı; yazıda en çok kaç karakter alınacağı | [format.string.std]/15 ve Tablo 71: f ve e fixed/scientific, g ve (duyarlık verilmişse) türsüz biçim general kullanır; yazıda en uzun ön ek alınır. İki derleyicide denendi. | doğru |
| 79009d33 | tablo | Alan: `L`; Değerler: —; Anlamı: **Yerel ayara özgü biçim** *(locale-specific form)*; yerel ayar *(locale)*, sayı yazımı gibi bölgesel kurallardır (ör. basamak ayırıcıları) | [format.string.std]/17 | doğru |
| a7fd1d7f | tablo | Alan: Tür; Değerler: örneğin `d` `x` `b` `o` `f` `e` `g` `s`; Anlamı: Gösterim biçimi | Sayılan türlerin hepsi [format.string.std]/1 dil bilgisinde var; 'örneğin' listenin tam olmadığını söylüyor. | uygun |
| 559af4d7 | cümle | İşaret, `#`, `0` ve `L` yazılarda ve göstericilerde kullanılamaz; işaret, `#` ve `0`, `bool` ve karakterlerde ancak `d` ya da `x` gibi bir tamsayı gösterim türüyle kullanılabilir. | N4950 [format.string.std]/5, /7, /8, /17 ile birebir uyuyor. Göstericide 0'a izin veren P2510R3 kusur raporu olarak değil C++26 değişikliği olarak kabul edildi (N4957, LWG oylaması 10), ufuk dışıdır. | doğru |
| bf50709f | kod | 6 satır, ilki: `std::format("{:>10}", "sag");         // "       sag"` | Altı satırın çıktısı iki derleyicide yorumlarla aynı | uygun |
| a677990f | cümle | Genişlik ve duyarlık, argümandan da alınabilir: | Giderildi: örnekten sonraki iki cümle tür ve negatiflik koşulunu, std::format_error'ı ve derleme zamanı denetiminin sınırını söylüyor ([format.string.std]/10). | doğru |
| 8976d2bc | kod | 1 satır, ilki: `std::format("{:{}.{}f}", 3.14159, 10, 2);      // genişlik 10, duyarlık 2` | Çıktı iki derleyicide 10 genişlikte `3.14` | uygun |
| 240126e7 | cümle | Bu iki argüman standart işaretli ya da işaretsiz bir tamsayı türünden olmalı ve negatif olmamalıdır (`bool`, `char` ve `wchar_t` kabul edilmez). | [format.string.std]/10: argüman standart işaretli ya da işaretsiz tamsayı türünden olmalı, negatif olmamalı. bool ve char iki derleyicide reddedildi. | doğru |
| dc996262 | cümle | Tür uygun değilse ya da değer negatifse `std::format`, `std::format_error` gönderir; Kısım 10.2'deki derleme zamanı denetiminin bunu yakalayacağına güvenmeyin. | [format.string.std]/10: iki durumda da format_error gönderilir. Negatif değer iki derleyicide çalışma zamanında yakalandı; tür denetiminin derleme zamanına alınması C++26'dır (P2757R3). | doğru |
| 0d68344c | cümle | Akımlardaki manipülatörlerden farkı, **her *format specifier*'ın kendi biçimini taşımasıdır.** | [format.string.general]/1 ve /5: her replacement field kendi format-spec'ini taşır. Testte {:x}{} ikinci sayıyı ondalık yazdı (ff255). | doğru |
| 07e65fb3 | cümle | Bir çağrıda belirttiğiniz biçim başka bir çağrıyı etkilemez; ama `L` seçeneği, `std::format`'a yerel ayar verilmemişse `std::locale::global` ile kurulan yerel ayarı kullanır. | [format.string.std]/17, [format.context]/6 (yerel ayar verilmemişse std::locale()), [locale.cons]/1, [locale.statics]/1. Testte global() sonrası {:L} ayırıcı koydu, L’siz çağrı ve locale verilen çağrı etkilenmedi. | doğru |
| 4135d07f | atıf | Cilt II, Kısım 10.2 | 10.2 biçim dizgisinin derleme zamanındaki denetimini anlatıyor. | uygun |
| 80d4730b | başlık | 10.3 Biçim belirtme dili; tablo: Alan / Değerler / Anlamı | Yerel ayar ve yerel ayara özgü biçim tanıtılmış, sözlükte var | uygun |

## 10.4 Kendi türünüz için biçimlendirici

`cilt-2-ileri/kisim-10-std-format/10-04-kendi-turunuz-icin-bicimlendirici.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d156d67c | cümle | Kullanıcı tanımlı bir türü `std::format` ile kullanmak için `std::formatter` şablonunun o tür için özelleştirilmesi gerekir. | Giderildi: hemen ardından gelen parantez C++23'teki input_range istisnasını söylüyor. Kalan kural [format.formatter.spec]/3. | doğru |
| 20f462f4 | cümle | (C++23'ten itibaren, elemanları biçimlendirilebilen bir `std::ranges::input_range` için genellikle gerekmez; standart kütüphane `std::vector` gibi aralıkları `[1, 2, 3]` biçiminde yazar.) | [format.syn] formatter<R, charT> ve [format.range.fmtkind]/2: sequence türü köşeli ayraçla yazılır, istisnalar 'genellikle' ile karşılanmış. begin/end üyeli kullanıcı sınıfı iki derleyicide [1, 2, 3] verdi. | doğru |
| 46e42977 | cümle | Bu özelleştirme, Kısım 14.7'deki `std::hash` özelleştirmesiyle aynı mekanizmadır. | İkisi de program tanımlı tür için std sınıf şablonu özelleştirmesidir ([namespace.std]/2, [format.formatter.spec]/6, [unord.hash]); 14.7 bunu anlatıyor. | doğru |
| 9da54930 | cümle | İki üye fonksiyon gerekir: `parse` *format specifier*'daki biçimi okur, `format` çıktıyı üretir; bunlar bir taban sınıftan da gelebilir. | [formatter.requirements] Tablo 73: parse format-spec'i ayrıştırır, format çıktıyı yazar. [format.formatter.spec]/6'daki örnekte parse taban sınıftan geliyor. | doğru |
| f6802c31 | cümle | `format`, `const` bir biçimlendirici (`std::formatter` nesnesi) üzerinde de çağrılabilmelidir; yani `const` üye fonksiyon olarak yazılır. | [formatter.requirements]/3.1 (`f` olası `const` F), Table 73; [format.formattable]/1 (`cf.format`); LWG3636. `const` olmayan `format` iki derleyicide de hata | doğru |
| e0f8766e | kod | 12 satır, ilki: `struct Kesir { int pay, payda; };` | [format.formatter.spec]/6 Example 1 ile aynı imza. `{:x}` verilince iki derleyicide de derleme hatası. Not: `format` yalnızca `std::format_context` aldığı için `std::vector<Kesir>` iki derleyicide de biçimlenmiyor; metin bunu iddia etmiyor | uygun |
| d3e6509b | kod | 1 satır, ilki: `std::format("{}", Kesir{1, 2});      // "1/2"` | İki derleyicide derlendi, çıktı yorumla aynı (test/ok.cpp) | uygun |
| 3f9ad676 | cümle | Kendi biçiminizi desteklemek isterseniz `parse` fonksiyonunda onu okur ve saklarsınız. | [formatter.requirements] Tablo 73: parse, ayrıştırdığı belirtimleri *this içinde saklar. Kendi biçimini okuyup saklayan bir parse iki derleyicide de çalıştı. | doğru |
| 10edc396 | cümle | Daha kısa bir yol, mevcut bir biçimlendiriciden türemektir: | [format.formatter.spec]/6 Example 1 aynı yolu gösteriyor | uygun |
| e67664e7 | kod | 8 satır, ilki: `template<>` | İki derleyicide derlendi; ilk özelleştirmenin seçeneği olduğu metinden anlaşılıyor (ikisi birlikte yazılamaz) | uygun |
| ac54dcae | cümle | Bu yazımla, yazılarda kullanılan `{:>10}` gibi *format specifier*'lar kendiliğinden çalışır. | parse std::formatter<std::string>'den gelir ve std-format-spec'i okur ([format.formatter.spec]/2). {:>10} ve {:*^9} Kesir ile iki derleyicide de beklenen sonucu verdi. | doğru |
| f80ee82f | cümle | Akımlar için `operator<<` *overload*'uyla karşılaştırması (bkz. Cilt I Kısım 14.5): orada tek bir fonksiyon yeterliydi, burada bir sınıf şablonu özelleştirmesi gerekiyor. | [ostream.formatted]; [format.formatter.spec]/3; 14.5'te `Kesir` için tek `operator<<` var | doğru |
| 9f57e9c7 | cümle | Karşılığında *format specifier* içinde biçim belirtme desteği kazanıyorsunuz. | [format.string.general]/5.3: kullanıcı tanımlı formatter'da format-spec'in nasıl yorumlanacağını parse belirler. Terim sözlüğe uygun. | doğru |
| 09459adc | atıf | Cilt II, Kısım 14.7 | 14.7 `std::hash` özelleştirmesini anlatıyor | uygun |
| f9a1935c | atıf | Cilt I, Kısım 14.5 | 14.5'in "Akım operatörleri" paragrafı `Kesir` için `operator<<` yazıyor; 26.7 de oraya gönderiyor | uygun |
| 3ec2cd6d | başlık | 10.4 Kendi türünüz için biçimlendirici | Biçimlendirici, `std::formatter` nesnesi diye açıklanmış | uygun |

## 10.5 Çıktıyı yönlendirmek

`cilt-2-ileri/kisim-10-std-format/10-05-ciktiyi-yonlendirmek.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65d3922e | cümle | `std::format` her çağrıda yeni bir `std::string` oluşturur. | [format.functions]/2, /6 | doğru |
| 2506ba91 | cümle | Bunu istemediğiniz durumlar için üç yardımcı vardır. | [format.functions]/7-26 | doğru |
| 5c278c7b | cümle | **`std::format_to`**, sonucu bir çıktı iteratörüne yazar (bkz. Kısım 4.12): | [format.functions]/7-8, /13-16 | doğru |
| fa3299ea | kod | 2 satır, ilki: `std::string s;` | İki derleyicide derlendi; `s` "1 2" oldu | uygun |
| 199fa01e | cümle | **`std::format_to_n`**, en fazla `n` karakter yazar; tampon taşmasını önler. | [format.functions]/18.3, /21-22 (`n` tamponun boyutunu aşmadıkça); sonlandırıcı null karakter eklenmez, metin eklendiğini söylemiyor | doğru |
| 20e33928 | cümle | **`std::formatted_size`**, sonucun kaç karakter olacağını hesaplar; tamponu önceden doğru boyutta ayırmak için kullanılır. | [format.functions]/26 | doğru |
| 4e800666 | atıf | Cilt II, Kısım 4.12 | 4.12 ekleme iteratörlerini ve `std::back_inserter`'ı anlatıyor | uygun |
| 4053bf56 | başlık | 10.5 Çıktıyı yönlendirmek |  | uygun |

## 10.6 `std::print`

`cilt-2-ileri/kisim-10-std-format/10-06-std-print.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 694e9f33 | cümle | C++23, doğrudan yazdırmak için iki fonksiyon ekledi: | [print.syn]; [print.fun]; N4861'de `<print>` yok; P2093R14. Alt düzey `vprint_*` fonksiyonları sayılmamış, yanıltmıyor | doğru |
| d9e1a4ec | kod | 3 satır, ilki: `#include <print>` | İki derleyicide derlendi ve çalıştırıldı | uygun |
| 568cc858 | cümle | Standart, `std::print`'in hızını belirtmez; davranışını, sonucu `std::vformat` ile bir ara yazıda toplayıp yazmak olarak tanımlar. | N4950 metniyle uyumlu ([print.fun]/7), ama P3107R5 (Mart 2024, N4982 LWG Poll 6: "Accept as a Defect Report") ve P3235R3 (Haziran 2024, N4987 LWG Poll 8: "Accept as a Defect Report") bunu değiştirdi. Artık bütün argümanların biçimlendiricisi izin veriyorsa (temel türler ve yazılar, örnekteki `30` dahil) sonuç, `std::FILE*` akımı kilitlenerek ara yazı olmadan doğrudan yazılır; ara yazı yalnızca ötekiler (ör. kullanıcının izin vermeyen biçimlendiricisi) içindir. Hızın belirtilmediği kısım doğru. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (P3107R5 ve P3235R3), işlenmeyecek. | kapatıldı |
| ff2da828 | cümle | Programın **sıradan yazı sabiti kodlaması** *(ordinary literal encoding)* (gerçeklemeye bağlıdır) UTF-8 ise ve çıktı Unicode gösterebilen bir terminale gidiyorsa, yazı terminale işletim sisteminin Unicode arayüzüyle yazılır; bu durumda yazı geçerli UTF-8 değilse davranış tanımsızdır. | [print.fun]/2, /7; [ostream.formatted.print]/1, /3; [lex.charset]/8-9 (kodlama gerçeklemenin tanımladığıdır). LWG4044 (C++26 taslağı) koşulu "yalnızca yerel Unicode arayüzüyle gösterebilen" terminale daraltıyor; kusur raporu olarak işaretlenmediği için sayılmadı | doğru |
| 44d11c76 | cümle | Öteki durumlarda yazı akıma olduğu gibi yazılır. | [print.fun]/7 ("Otherwise writes out to stream unchanged"), /12; [ostream.formatted.print]/3 | doğru |
| bdb48970 | not | Standart Notu — C++23 | [print.syn] N4950'de var, N4861'de yok; kutuda önerge numarası yok | doğru |
| 0575b0e4 | cümle | **C++23 öncesi:** `<print>` yoktur; C++20'de biçimlendirilmiş çıktı `std::cout << std::format(...)` ile yazılabilir. | N4861 başlık listesinde `<print>` yok; `std::format` N4861 [format.functions]/1-2 | doğru |
| e0cb3840 | cümle | **C++23 ile:** `std::print` ve `std::println` eklendi; akım alan biçimleri de (Kısım 10.7) bunlara dahildir. | [print.syn]; [ostream.syn]; P2093R14 | doğru |
| 7313489b | atıf | Cilt II, Kısım 10.7 | 10.7 `std::ostream&` ve `std::FILE*` alan biçimleri anlatıyor | uygun |
| d417833d | başlık | 10.6 `std::print` | Sıradan yazı sabiti kodlaması tanıtılmış, sözlükte var | uygun |

## 10.7 Akımların yerini alıyor mu

`cilt-2-ileri/kisim-10-std-format/10-07-akimlarin-yerini-aliyor-mu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3fe9f36e | cümle | Tamamen değil. |  | uygun |
| 9aa3c82f | cümle | `std::format` **çıktı biçimlendirmesini** devralır; akımların diğer iki görevi yerinde kalır. | Cümle alttaki tabloyla uyumlu: çıktı biçimlendirme std::format'a, girdi ayrıştırma ve akım soyutlaması akımlara ayrılmış. | uygun |
| 9c2844fb | tablo | İş: Çıktı biçimlendirme; Araç: `std::format` / `std::print` | [format.functions]; [print.fun] | doğru |
| 5f3d2bb7 | tablo | İş: Girdi ayrıştırma; Araç: Akımlar (`>>`, `std::getline`) | [format.syn] ve [print.syn] girdi fonksiyonu sunmuyor; [istream.formatted] | doğru |
| 0ad6289b | tablo | İş: Dosya ve bellek üzerinde akım soyutlaması; Araç: Akımlar | Cilt I 26.5 ve 26.6 ile uyumlu | uygun |
| 5a55df2c | cümle | Cilt I Kısım 26.1'deki hiyerarşi hâlâ geçerli ve `std::ostream&` parametreli fonksiyon yazma alışkanlığı da öyle. | 26.1 hem hiyerarşiyi hem `std::ostream&` parametreli fonksiyonu anlatıyor | uygun |
| 5c04fe98 | cümle | `std::print` ve `std::println`'in (Kısım 10.6), çıktının gideceği yeri ilk argüman olarak alan biçimleri de vardır: C akımı için `std::FILE*` alanlar `<print>`'te, `std::ostream&` alanlar `<ostream>`'dadır: | [print.syn]: FILE* alan print ve println <print>'te; [ostream.syn]: ostream& alanlar <ostream>'da. İkisi de iki derleyicide çalıştı. | doğru |
| 24fe47bf | kod | 1 satır, ilki: `std::print(dosya_akimi, "{}\n", x);` | `std::ofstream` ile iki derleyicide derlendi ve çalıştırıldı | uygun |
| cff6c72f | not | Standart Notu — C++20 | Kütüphane N4861 [format]'ta var, N4659'da yok; önerge P0645R10 (kutuda numarası yazılmamış); gerekçe önergenin girişinde var | doğru |
| 5437729a | cümle | **C++20 öncesi:** Biçimlendirme için ya tür güvenli olmayan `std::printf`, ya ayrıntılı ve çoğu kalıcı durum taşıyan akım manipülatörleri kullanılırdı. | C11 7.21.6.1/9; [fmtflags.manip]; [std.manip] | doğru |
| f298aea3 | cümle | `std::printf` kullanıcı tanımlı türler için genişletilemez. | C11 7.21.6.1/8-9; P0645R10 | doğru |
| cbf0b4cf | cümle | **C++20 ile:** `std::format` kısa, tür güvenli ve genişletilebilir bir üçüncü yol sunar. | [format.fmt.string]/3; [format.formatter.spec]/6; P0645R10 | doğru |
| 5f3e8e06 | cümle | Biçim dizgisi derleme zamanında denetlenir. | [format.fmt.string]/3. Yayımlanan C++20'de (N4861 [format.functions]) denetim çalışma zamanındaydı; P2216R3 C++20'ye kusur raporu olarak kabul edildi (N4893, LWG Poll 16), bu yüzden "C++20 ile" doğru | doğru |
| da572b47 | cümle | **Neden değişti:** C++'ın iki standart biçimlendirme aracı vardı. | P0645R10 Introduction ("not one but two standard APIs for producing formatted output") | doğru |
| c3486eef | cümle | Akımlar güvenlik ve genişletilebilirlik için genellikle önerilse de `std::printf`'in tartışmaya açık olsa da daha doğal bir çağrı biçimi, iletinin argümanlardan ayrı yazılması ve çoğu zaman daha kısa kaynak ve ikili kod gibi üstünlükleri vardı; `std::format`, `std::printf` ailesine güvenli ve genişletilebilir bir seçenek olarak, akımları tamamlamak üzere önerildi. | P0645R10 Introduction (arguably more natural function call API; separation of formatted message and arguments; often more compact source and binary code; safe and extensible alternative; intended to complement) | doğru |
| 006f3ba2 | atıf | Cilt I, Kısım 26.1 | 26.1 akım hiyerarşisini anlatıyor | uygun |
| a74abf8e | atıf | Cilt II, Kısım 10.6 | 10.6 std::print ve std::println'i anlatıyor, notu da 10.7'ye karşılıklı atıf veriyor. | uygun |
| 826cfa71 | başlık | 10.7 Akımların yerini alıyor mu; tablo: İş / Araç |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — d156d67c: aralık olan kullanıcı türü `std::formatter` yazılmadan biçimlenir

```cpp
#include <format>
#include <iostream>
#include <vector>

struct Benim {
    std::vector<int> v{1, 2, 3};
    auto begin() const { return v.begin(); }
    auto end() const { return v.end(); }
};

static_assert(std::format_kind<Benim> == std::range_format::sequence);

int main()
{
    std::cout << std::format("{}", Benim{});      // [1, 2, 3]
}
```

### Test 2 — a677990f: argümandan alınan genişlik negatifse `std::format` hata gönderir

```cpp
#include <format>
#include <iostream>

int main()
{
    int g = -5;
    try { std::cout << std::format("{:{}}", 1, g); }
    catch (const std::format_error&) { std::cout << "format_error"; }
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| e8bd6f26 | Çalışma zamanında belirlenen bir biçim dizgisi kullanmanız gerekiyorsa `std::vformat` çağrılır; orada denetim çalışma zamanında yapılır ve dizgi geçersizse ya da argümanlara uymuyorsa `std::format_error` gönderilir. |  doğru |
| 7cb1f83b | Alan: Duyarlık; Değerler: `.sayı`; Anlamı: Kayan noktada: `f` ve `e`'de ondalık basamak, `g`'de ve tür verilmediğinde anlamlı basamak sayısı; yazıda en çok kaç karakter alınacağı |  doğru |
| bdb48970 | Standart Notu — C++23 |  doğru |
| 79009d33 | Alan: `L`; Değerler: —; Anlamı: **Yerel ayara özgü biçim** *(locale-specific form)*; yerel ayar *(locale)*, sayı yazımı gibi bölgesel kurallardır (ör. basamak ayırıcıları) |  doğru |
| 1483443d | Yer tutucunun içine iki nokta üst üsteden sonra biçim belirtilir. |  doğru |
| 36c14ce0 | Kendi biçim belirtecinizi desteklemek isterseniz `parse` fonksiyonunda onu okur ve saklarsınız. |  doğru |
| bfda78e3 | Süslü parantezin kendisini yazdırmak için ikilenir: |  doğru |
| e683353e | Akımlardaki manipülatörlerden farkı, **her yer tutucunun kendi biçimini taşımasıdır.** |  doğru |
| fcb9067a | Kalıcı durum yoktur; bir yerde yaptığınız ayar başka bir çağrıyı etkilemez. |  doğru |
| 199fa01e | **`std::format_to_n`**, en fazla `n` karakter yazar; tampon taşmasını önler. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-10.md`'deki 26 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 4 ayrılık çıktı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, 568cc858 (satır 19; yeni denetim haklı): Eski tablo N4950'ye
  dayanarak `std::print`'in sonucu bir ara yazıda topladığını yazdırmış; yeni liste bunu
  "düzeltilmeli" sayıyor. Kusur raporu sayılan iki önergeden sonra, bütün biçimlendiriciler izin
  veriyorsa çıktı akım kilitlenerek ara yazı olmadan yazılır. Eski tablonun hız iddiasını çıkarma
  kararı geçerli kalıyor. Sonra (2026-12-25) kullanıcı kararıyla kapatıldı: iki önerge C++23'ten
  sonra kabul edildi.
- **Eski kararı etkiliyor**, 458ee770 (satır 12; kuralda ayrılık yok, seçim): Yeni liste `0`
  satırında "hizalama da yazılmışsa etkisizdir" bilgisini eksik sayıyor. Panelde aynı bulgu "amaç
  dışı ayrıntı" diye reddedilmişti. Bilginin doğruluğunda iki taraf uyuşuyor; ayrılık yalnızca
  kapsamda.
- **Eski kararı etkiliyor**, b598279c (satır 12; kuralda ayrılık yok, seçim): Yeni liste "Tür"
  satırının tam liste olmamasını ve bunun belirtilmemesini eksik sayıyor. Eski denetim bu satırın
  örnek liste olmasını ve `?` türünü bilerek eleştiri dışı bırakmıştı. Satırın örnek liste olduğu
  tek sözcükle söylenirse karar korunur.
- **Eski kararı etkiliyor**, a677990f (satır 12; yeni denetim haklı): Yeni liste, argümandan
  alınan genişlik negatifse `std::format`'ın çalışma zamanında `std::format_error` göndermesini
  eksik sayıyor. Panelde bu uç durum 10.2 için "amaç dışı" diye reddedilmiş, davranışın kendisi
  de "doğrulanmalı" diye açık kalmıştı. Davranış şimdi doğrulandı; 10.2 bu hatayı yalnızca
  `std::vformat` ile andığı için bulgu yerinde.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
