# Tarama — Cilt II Kısım 10 (Kasım 2026)

Kısım 10'daki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla. 10.0 normatif iddia
içermiyor. 10.5 iddiaları doğru.

**İşlem (2026-11):** "düzeltilmeli", "eksik" ve "biçim" sonuçlu bütün iddialar düzeltildi;
metinler AI hakem panelinden geçti (`~/ai-panel/calismalar/2026-11-27_c2-10-tarama`, üç
hakem, iki hakem turu; durma kuralı tur 2'de sağlandı; uzunluk sınırı 730; bitiş
kısaltması 733 → 729). 19 numaralı hız iddiası çıkarıldı; 26 numaralı gerekçe P0645R10'un
girişine, çekinceleriyle dayandırıldı. Panel ayrıca şunları düzeltti: dolgunun yalnızca
hizalamayla yazılabilmesi, işaret seçeneklerinin anlamı, tür verilmeyen duyarlık,
indislemeyi karıştırmanın sentaks hatası olması, kullanılmayan argümanın da
biçimlendirilebilir olması ([format.arg.store]/2), `consteval` kurucu, sıradan yazı sabiti
kodlamasının gerçeklemeye bağlı olması ([lex.charset]/9), `std::printf` öneki. "Yerel"
kitapta "yerel değişken" anlamında kullanıldığı için *locale* = "yerel ayar" seçildi.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 10.1 | `printf`'te biçim dizgisiyle argüman uyumsuzluğu tanımsız davranıştır | C `fprintf` (C++ `<cstdio>`'yu C'den alır; cppreference: "If any argument is not the correct type … the behavior is undefined") | doğru |
| 2 | 10.1 | Kod yorumu: "derleyici uyarabilir ama zorunda değil" | [defns.undefined]: tanımsız davranış için standart hiçbir şey gerektirmez, tanı da gerekmez. Derleyici davranışı anlatılıyor | biçim |
| 3 | 10.1 | Akımlarda "biçimlendirme durumu kalıcıdır" (örnek `std::setw` içeriyor) | Cilt I 26.4: alan genişliği istisnadır, yalnızca sonraki yazımı etkiler. Test: `std::setw(4)` ikinci değere uygulanmıyor, `std::setprecision` kalıcı | eksik |
| 4 | 10.1 | Cilt I 26.8 atfı | Cilt I 26.8 ayrıntılılık ve kalıcılığı söylüyor | doğru |
| 5 | 10.2 | `{1} {0}` indisi; `{{}}` → `{}` | [format.string.general]/1–4. Test | doğru |
| 6 | 10.2 | "Argüman sayısı veya türü uymuyorsa sentaks hatası alırsınız" | [format.string.general]/2: yalnızca `arg-id`'si karşılıksız kalan dizgi biçim dizgisi değildir; fazla argüman hata değildir. [format.fmt.string]/3. Test: `std::format("{}", 1, 2, 3)` → `"1"`; eksik argüman ve `{:d}` ile yazı sentaks hatası | düzeltilmeli |
| 7 | 10.2 | Denetim `consteval` bir sarmalayıcıyla yapılır (Kısım 18.3) | [format.fmt.string]: `basic_format_string`'in kurucusu `consteval`; P2216R3 C++20'ye kusur raporu olarak uygulandı (cppreference "Defect reports") | doğru |
| 8 | 10.2 | `std::vformat`'ta "denetim yoktur ve hata `std::format_error` olarak gelir" | [format.err.report]/1: biçim dizgisi değilse `std::format_error` gönderilir; yani denetim çalışma zamanında yapılır. Test: `std::vformat("{} {}", …)` tek argümanla `std::format_error` | eksik |
| 9 | 10.3 | Genel yapı `[dolgu][hizalama][işaret][#][0][genişlik][.duyarlık][tür]` | [format.string.std]/1: `L` seçeneği eksik (duyarlıkla tür arasında; yerele özgü biçim, /17) | eksik |
| 10 | 10.3 | Tablo: Duyarlık "Ondalık basamak veya yazı uzunluğu" | [format.string.std]/15 ve Tablo 71: kayan noktada kesinlik `std::to_chars`'a verilir (`g`'de anlamlı basamak sayısı); yazıda alanın en uzun öneki. Test: `{:.3g}` 3.14159 → `"3.14"` | eksik |
| 11 | 10.3 | Tablo: Genişlik "En az kaç karakter" | [format.string.std]/2, /9: alan genişliği birimi (terminal sütunu); ASCII için karakter sayısıyla aynı. Basitleştirme | doğru |
| 12 | 10.3 | Hizalama, işaret, `#`, `0`, tür satırları; altı örnek; iç içe genişlik/duyarlık | [format.string.std]/4–10, Tablo 65–71. Test: altı örnek ve `{:{}.{}f}` → `"      3.14"` | doğru |
| 13 | 10.3 | Kalıcı durum yoktur | [format.string.general]/5 (her alan kendi belirtimini taşır) | doğru |
| 14 | 10.4 | `std::formatter`'ın özelleştirilmesi; "Cilt II Kısım 14.7" atfı | [format.formatter.spec]/2, [namespace.std]/2. Atıf aynı cilt içinde "Kısım 14.7" yazılır | biçim |
| 15 | 10.4 | "İki üye işlev yazılır: `parse` … `format` …" | [formatter.requirements] Tablo 73: `format` const nesnede çağrılabilmeli; derleme zamanı denetimi için `parse` sabit ifadede çalışmalı ([format.fmt.string]/3). Kod ikisini de yapıyor, metin söylemiyor. Test: `const` olmayan `format` ile tür biçimlendirilemiyor | eksik |
| 16 | 10.4 | `std::formatter<std::string>`'den türeyince `{:>10}` çalışır; Cilt I 14.5 atfı | Test: `{:>6}` → `"   1/2"`; Cilt I 14.5 `operator<<` yüklemesini anlatıyor | doğru |
| 17 | 10.5 | `std::format_to`, `std::format_to_n`, `std::formatted_size` | [format.functions]/14–27. Test | doğru |
| 18 | 10.6 | `std::print`, `std::println` C++23'te `<print>` | [print.syn], [print.fun]/3–4 | doğru |
| 19 | 10.6 | "Ara yazı oluşturulmadığı için `std::cout << std::format(...)` yazımından hızlıdır" | [print.fun]/7: `vprint_unicode` önce `string out = vformat(fmt, args);` ile ara yazı oluşturur; /12 aynı. Hız standartta yok; P2093R14 §12 kıyaslaması `std::format` ile değil | düzeltilmeli |
| 20 | 10.6 | "Unicode çıktısını da doğru işler" | [print.fun]/2: sıradan dizge değişmezlerinin kodlaması UTF-8 ise `vprint_unicode`; /7: akım Unicode gösterebilen bir terminale bağlıysa yerel Unicode API'siyle yazar, geçersiz kod birimi tanımsız davranış; aksi hâlde değiştirmeden yazar | eksik |
| 21 | 10.6 | Kutu: akım alan biçimleri de C++23'te | [ostream.formatted.print] (`<ostream>`) | doğru |
| 22 | 10.7 | Tablo: "Akımlar (`>>`, `getline`)" | `std::` öneki kuralı | biçim |
| 23 | 10.7 | "`std::print`'in ikinci bir biçimi, akımı doğrudan alır" | [print.fun]/2: `FILE*` alan biçim de var; `std::ostream&` biçimi `<ostream>`'da ([ostream.syn], [ostream.formatted.print]/1) | eksik |
| 24 | 10.7 | Cilt I 26.1 atfı (hiyerarşi) | Cilt I 26.1 | doğru |
| 25 | 10.7 | C++20 kutusu: "Biçim dizgisi derleme zamanında denetlenir" | P2216R3 C++20'ye kusur raporu (BAKIM.md: eski kiplere uygulanan kusur raporları işlenir) | doğru |
| 26 | 10.7 | C++20 kutusu: "**Neden değişti:** İki mevcut yöntemin de eksikleri yıllardır üçüncü parti kütüphanelerle (`fmt`) kapatılıyordu; `std::format` o kütüphanenin standartlaşmış hâlidir" | P0645R10 *Introduction*: C++'ın iki standart aracı var; akımlar güvenlik ve genişletilebilirlik için önerilir, `printf`'in daha doğal çağrı biçimi, iletiyle argümanların ayrılması ve kısa kod gibi üstünlükleri var; öneri `printf` ailesine güvenli ve genişletilebilir bir seçenek, akımları tamamlar. "Yıllardır kapatılıyordu" ve "standartlaşmış hâli" doğrulanamıyor (önerge yalnızca tam gerçeklemenin bir depoda olduğunu söylüyor) | düzeltilmeli (önergeye dayandırılmalı) |

Testler (`-std=c++23 -pedantic-errors`): eksik argüman, `{:d}` ile yazı, sabit olmayan
biçim dizgisi ve otomatik ile elle numaralandırmanın karışması sentaks hatası; fazla
argüman geçerli; 10.3'ün bütün örnekleri, iç içe genişlik ve duyarlık, `{:.3g}`, `{:.3}`
ile yazı beklenen sonucu veriyor; türemiş biçimlendiricide `{:>6}` çalışıyor;
`std::format_to_n` boyutu kesilmemiş uzunluk olarak döndürüyor; `std::vformat` geçersiz
dizgide `std::format_error` gönderiyor; `std::print` ve `std::println` `std::ostream&` ve
`FILE*` ile çalışıyor; `const` olmayan `format` üyesiyle tür biçimlendirilemiyor;
`std::setw` kalıcı değil, `std::setprecision` kalıcı.