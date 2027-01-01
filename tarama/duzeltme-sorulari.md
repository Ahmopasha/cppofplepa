# Düzeltme geçişinden önce kullanıcıya sorulacaklar

Tam denetimin işaretleme geçişinde çıkan ve oturumun kendiliğinden karar veremeyeceği konular
(`CLAUDE.md`, "Değişiklik akışı"). Altında "Karar" yazmayan hiçbir öneri karar değildir. Cevap
gelince buraya "Karar" olarak, tarihiyle yazılır. Sekiz haneli özetler `tarama/tam-denetim/`
listelerindeki maddelerdir.

## 1. Kapsam: C++23'ten sonraki kütüphane düzeltmeleri

C++23'ten sonra kabul edilen, ama açıkça kusur raporu denmemiş kütüphane düzeltmeleri kitaba
girsin mi? Kural bugün yalnızca kusur raporlarını istisna sayıyor.

- **LWG 2592** (Cilt I 28.2 tablosu): adb48c5d, 81e41dc9, aa72b80a, 055525c5.
- **LWG 4109 / P4037R1** (`<random>`): 5d328abe, c1a17a08, 5ae3c0b7, 327a0c2e.

**Karar (2026-12-25):** Girmesin. Kitap C++23'ten sonraki değişikliklere göre düzenlenmez; sekiz
madde bugünkü hâliyle "doğru" kalır.

### C++23'ten sonraki kusur raporları

`BAKIM.md`, "Standart ufku" kusur raporlarını istisna sayıyor. Yukarıdaki karar bu istisnayı da
kaldırıyor mu? Aşağıdaki 13 maddenin tek dayanağı, C++23 metninden (N4950) sonra kabul edilmiş bir
kusur raporu; C++23 metnine göre kitaptaki cümleler doğru.

| Yer | Madde | Kusur raporu | Kitaptaki cümle |
|---|---|---|---|
| II 1.1.3 | 9117aa4a | CWG 2865 | Derlenen koda sentaks hatası diyor: `S s; const S cs;` varken `b ? s : cs` |
| II 12.1, 12.8 | 54207784, 23abcd06, 65f20070 | CWG 2561 | Derlenmeyen koda izin veriyor: 12.6'daki `fak` fonksiyon göstericisine dönüşmez |
| I 11.4 | a3722b73 | CWG 2531 | Çok seyrek bir yazımı kapsamıyor |
| I 27.2 | 84ec644a | CWG 1953 | Nesnenin ömrünü bitirmek "yazma" sayılmıyor |
| I 31.1, 31.2 | fdb481d1, 3084f953 | CWG 2733, CWG 2795 | Listede `goto` etiketi yok; "türü farklı" sözü biraz geniş |
| II 1.1.3, 1.1.5 | 0224eff4, 7b42cff8 | CWG 2725, CWG 2813 | Seyrek iki istisna söylenmiyor |
| II 3.3 | 3b81182f | CWG 2595 | "Uygun kurucu" tanımının bir koşulu eski metne göre |
| II 10.6 | 568cc858 | P3107R5, P3235R3 | `std::print`'in ara yazıyla tanımlandığını söylüyor; artık her zaman öyle değil |
| II 16.3 | b7d28651 | CWG 2813 | PR-Value nesneyle çağrı durumu söylenmiyor |

İlk iki satırdaki dört madde iki derleyicide de sınandı (C++20 ve C++23 kipleri): kitaptaki cümle
derlenen kodla çelişiyor. II 18.5'teki üç maddenin (aedf7700, 0bace1fc, 6d2fd308) yalnızca
`[[noreturn]]` yarısı böyle bir rapora (CWG 2763) dayanıyor; `[[assume]]` yarısı C++23'te de geçerli.

**Karar (2026-12-25):** İlk iki satırdaki dört madde düzeltilir, öteki dokuzu kapatıldı. Kural
`BAKIM.md`, "Standart ufku"nda: C++23'ten sonraki bir kusur raporu yalnızca kitaptaki cümle derlenen
kodla çelişiyorsa işlenir.

Dokuzdan biri, fdb481d1 (I 31.1), sonradan geri açıldı (karar, 2026-12-25): 31.1, *attribute*'un
listesi dışındaki bir yere yazılmasına sentaks hatası diyor, oysa `[[maybe_unused]] son: return;`
derleniyor.

## 2. Eski kararları etkileyen bulgular

Eski iddia tablolarıyla karşılaştırmada çıktı. Kararların çoğunu 2026-10 ve 2026-11 panelleri
"amaç dışı" ya da "basitleştirme" diye vermişti.

**Gerekçesi ortadan kalkanlar.** Karar (2026-12-25): hepsi geri alındı. Aşağıdaki 11 satırın 15
maddesi (CWG 2561 satırı 1. bölümde ayrıca karara bağlandı) düzeltme geçişinde ele alınır; yeni
cümleler panelden geçer.

| Yer | Madde | Eski karar | Şimdi |
|---|---|---|---|
| II 1.1.1, 1.1.4, 1.2.1 | 74aed2f8, c560b2aa, da2e0e4a | Bit alanı ve yapısal bağlama istisnası, konu kitapta olmadığı için yazılmadı | Cilt I 12.11, 4.7 ve Cilt II 4.14'te anlatılıyor |
| I 14.3 | 3c5d1448 | `operator!=` koşulu "C++23'ten itibaren" yazıldı; kusur raporu olduğu doğrulanamamıştı | P2468R2 kusur raporu olarak kabul edildi (N4918, CWG poll 3); C++20'de de geçerli |
| I 8.6 | 1d9c1f09, ded11385 | "Sentaks hatası değildir" C++20'ye göre bırakıldı | C++23'te sentaks hatası; Cilt I örnekleri C++23'te de geçerli olmalı |
| II 12.1, 12.8 | 54207784, 23abcd06, 65f20070 | CWG 2561 "dar bir durum" sayıldı | **Karar (2026-12-25): düzeltilir** (bkz. 1. bölüm) |
| II 12.1 | 3a8eb096 | `static` lambda kapsam dışı bırakıldı | `const` olmayan hâller sayıldığı için C++23'te liste eksik okunuyor |
| I 0.3 | 46114374 | "bkz. Kısım 0.4" bırakıldı; 0.6 o gün yoktu | 0.6 2026-12-23'te eklendi, atıf oraya gitmeli |
| I 0.3 | 1141aaad | Modüller 0.3'ün dışında tutuldu | Modül istisnasını 2.7, 11.3 ve 12.5 anıyor; 2.7'deki 3883621b ile birlikte bakılmalı |
| I 2.2, 2.3 | aaa1ab77, 53b17cc0 | "Teknik olarak doğru, amaç dışı" ve "okur bunu görmedi" diye reddedildi | İkisi de testle doğrulandı; 4.6 sondan yazılan geri dönüş türünü anlatıyor |
| I 2.4.5 | 984d8bec | Cilt II 16.1 atfını panel ekletti | 16.1 referansa dönüşümü anlatmıyor: ya atıf kalkmalı ya 16.1'e bir cümle eklenmeli |
| I 16.5 | 521947e4 | ADL'in ayrıntısı Aşama 3 envanterine bırakıldı | Metinde hâlâ yok |
| I 16.3 | 259e7b4a | Direktifin kapsamı için ek sözü panel ekletti | Söz geniş, gerekçesi yanlış ([namespace.udir]/2) |
| II 10.2 | a677990f | Negatif genişlik "amaç dışı" sayıldı, davranış doğrulanmamıştı | Doğrulandı: `std::format_error` |

**Yalnızca "bu kadarı yeterli mi" seçimi olanlar** (kuralda ayrılık yok). Karar (2026-12-25): "Öneri"
sütunundaki gibi. Cilt I 7.2 kapatıldı; ötekiler bir sözcük ya da kısa bir ekle düzeltilir.

| Yer | Madde | Soru | Öneri |
|---|---|---|---|
| I 0.4 | 08d714ec | Listeye `inline` olmayan değişkenler eklensin mi? | Eklensin: birden çok dosyaya dahil edilen başlıktaki `int sayac = 0;` bağlama hatası verir |
| I 1.3 | b2e7f294 | İsim alanındaki `const`'un iç bağlantısı burada da yazılsın mı (6.5'te var)? | Yazılsın, 6.5 atfıyla: bölüm C'den gelen okur için |
| I 4.1 | 634101f3 | "C'deki anlamıyla ilgisi yoktur" C23'te doğru değil; 1.1'deki "C = C17" kaydı yeter mi? | "C17'deki" yazılsın: 1.1, C bilmeyene bölümü atlatıyor |
| I 4.4 | 5d2f59fc | "`auto` doğru tür yazmayı garantilemek için vardır" yazarın görüşü olarak kalsın mı? | Yumuşatılsın: hemen alttaki öğüt uzun adı kısaltmayı öneriyor |
| I 7.2 | 03af730a | Önceki bildirimle birikme ve parametre paketi istisnası yazılsın mı? | Kalsın: seyrek, Cilt I okuru için gereksiz ayrıntı |
| I 14.2 | 1a4867af | "Kullanıcı tanımlı tür"ün numaralandırma türlerini kapsadığı söylensin mi? | Söylensin: 14.7 buna dayanıyor |
| II 7.2 | f5368e0f | Birincil ifade sayımına `requires` ifadesi eklensin mi? | Liste "örneğin" ile açılsın, konu eklenmesin |
| II 10.2 | 458ee770, b598279c | Hizalama varken `0`'ın etkisizliği yazılsın mı; "Tür" satırına "örneğin" yeter mi? | İlki yazılsın (`{:<08}` sıfırla doldurmaz); ikincisine "örneğin" yeter |
| II 16.5 | 91a38561 | Hazır son ek örneklerine `sv` eklensin mi, "örneğin" yeter mi? | "örneğin" yeter |
| II 18.4 | eb6365d9 | `constinit`'in sıradan yerel değişkene yazılamadığı söylensin mi? | Söylensin: okur denerse sentaks hatası alır |

## 3. Kitapta olmayan konular

**Karar (2026-12-25):** Aşağıdaki iki öneri de kabul edildi. On konu, kendi alt başlığı açılmadan, var
olan bölümlere notlardaki derinlikte eklenir; öteki eksikler ilgili cümleye bir iki cümlelik ekle
giderilir. Metinler panelden geçer. Bunların dışında yeni konu eklenmez. Tabloya 2026-12-29'da on
birinci satır eklendi: `std::ostreambuf_iterator` (kullanıcı kararı: bir cümleyle eklenir).

**Kurs programında olup kitapta eksik çıkanlar.** `kapsam.md` bunlara "anlatılıyor" diyordu.
Kullanıcının 2026-12-03 kararı, notlarda olan konunun kitapta eksik kalmamasıydı; notlarda olmayan
program konuları da Aşama 3'te kısaca eklenmişti. "Notlar" sütunu 2026-12-25'te notlardan bakılarak
yazıldı. Hepsi eklenir.

| Konu | Nereye | Kitapta | Notlar |
|---|---|---|---|
| Kendi türü için `operator>>` | I 14.5, 26.7 | Hiç yok; yalnızca `operator<<` anlatılıyor | C++ ders 12, 13, 16: örnekli |
| `operator()` ve "fonksiyon nesnesi" terimi | I 14.5 | Terim I 29.1, 29.2, 32.1 ve 32.2'de tanımlanmadan kullanılıyor | C++ ders 13: ayrı başlık |
| `operator->` ve `operator*` | I 14.5 | Yalnızca I 25.1'deki örnekte, bir cümle | C++ ders 11, 12, 24: örnekli |
| `*this` | I 12.6 | `return *this;` I 17.11 ve 22.4'te açıklanmadan kullanılıyor | C++ ders 6: zincirleme çağrı örneğiyle |
| İç sınıfın, onu saran sınıfın `private` üyelerine erişimi | I 12.18 | Yalnızca dışarıdan erişim anlatılıyor | C++ ders 14: örnekli |
| `extern template` (63120bb0) | II 4.2 | Hiç yok; açık örneklemeyi anlatan cümle bu yüzden yanıltıyor | İleri C++ ders 25: örnekli |
| `std::shared_future`; `get()`'in yalnızca bir kez çağrılabilmesi | II 15.5 | 2026-10-28 düzeltmesinde (`b9444f6`) gerekçesiz çıkmış | İleri C++ ders 44: örnekli |
| `std::get_new_handler` | II 17.4 | Hiç olmadı | C++ ders 33: bir cümle |
| Ranges'ın temel araçları (`std::ranges::empty`, `data`, `std::ranges::range_value_t` gibi) | II 8.2 | `begin`, `end` ve `size` birer kez geçiyor, ötekiler yok | Yalnızca örneklerde kullanılıyor |
| `std::void_t` | II 4.8 | Hiç olmadı | Yok; yalnızca programda |
| `std::ostreambuf_iterator` | II 14.12, `std::istreambuf_iterator` paragrafı | Hiç olmadı; bir cümle eklenir. Karakterleri kurulduğu akıma arka arkaya yazar ([ostreambuf.iterator.general]/1) | C++ ders 25: çıktı iteratörü örneği olarak, bir cümle |

**Notlarda ve programda olmayanlar.** Konu olarak değil, kitaptaki bir cümleyi eksik bıraktıkları
için çıktılar. O cümleye bir iki cümlelik ek yapılır.

| Eksik | Nereye | Madde |
|---|---|---|
| Hizalamalı `operator new` / `operator delete` | II 17.1 | bca32a73, 7003766f, 8a318d10 |
| Aralık tabanlı `for`'da geçici nesnenin ömrü, C++23'te değişti (P2718R0) | I 8, II 17 | 31f59969, 56faca98, 00a5caf1 |
| `std::initializer_list` kopyasının gösterdiği dizinin ömrü | I 23.27 | 14576fc2 |
| Kurucu ya da sonlandırıcıdan saf sanal çağrının tanımsız davranış oluşu | I 17.10, II 6.2 | 81c97e1f, 43f68ab8 |
| `static` lambda | II 12.1 | 3a8eb096; karar verildi (2. bölüm): düzeltilir |

## 4. Kitabın kendi hakkındaki sözleri

Ön metinlerdeki bu sözler bugünkü kitapla tutmuyor. Karar (2026-12-25): "Öneri"
sütunundaki gibi; `BAKIM.md`'deki kutu kuralı da buna göre değişti.

| Söz | Yer (madde) | Neden tutmuyor | Öneri |
|---|---|---|---|
| "Cilt I'in söylediği hiçbir şey Cilt II'de geri alınmaz" | I ve II ön metinleri (8b629823, 460186d0) | 12.6 her `static` olmayan üye fonksiyonda `this` olduğunu, 12.7 `const` nesnede yalnızca `const` fonksiyonların çağrılabildiğini söylüyor; C++23'ün açık nesne parametresi ikisini de bozuyor (II 16.3) | Söz kalsın; 12.6 ve 12.7'ye kısa bir kayıt ve II 16.3 atfı eklensin |
| "C++23 ile gelenlerden kitapta yer alanlar Cilt II'dedir" | I ön metni (058cee48) | I 14.2, 14.3 ve 24.2'de yalnızca Cilt I'de anlatılan C++23 kuralları var | Söz yumuşatılsın: "çoğu Cilt II'dedir; Cilt I'de geçenler yerinde belirtilir" |
| "C++23 özelliği ilk geçtiği yerde kutuyla işaretlenir" | II ön metni (50e0df46), I 0.2, `BAKIM.md` | Açık nesne parametresi II 9.3 ve 12.1'de, `std::exchange`'in `noexcept`'i II 2.9'da kutusuz | Söz ve kural yumuşatılsın: kutu asıl anlatıldığı yerdedir; geçerken anılan yerde atıf ya da "C++23'ten itibaren" sözü yeter |
| "Geçiş kutuları konunun Cilt II'de nereden sürdüğünü gösterir" ve "aynı bağları ters yönden kurar" | I ön metni ve II açılışı (80f1eaef, 9f5f15e8) | Cilt I'de altı geçiş kutusu var; bağların çoğunu metin içi atıflar kuruyor | Söz yumuşatılsın: "geçiş kutuları ve metin içi atıflar" |

## 5. Terimler

**Karar (2026-12-25):** İki tablodaki bütün öneriler kabul edildi; düzeltme geçişinde kitaba ve
sözlüğe uygulanır. Sayılar 2026-12-25'te
kitap metninden ve ders notlarından (iki dosya birlikte) alındı; "—", notlarda yok demektir.

**Aynı kavram, iki karşılık.** Soldaki karşılık kalır, sağdaki ona çevrilir.

| Kavram | Kalsın | Çevrilsin | Notlar | Gerekçe |
|---|---|---|---|---|
| handle | tutamaç (15) | tutamak (14, II 9) | — | Sözlükte "düğüm tutamacı"; TDK tutamağı tutamaca gönderiyor |
| index | indis (31) | indeks (13) | indis 93, indeks 49 | Notlarda ve kitapta çoğunluk |
| operand | operand (50) | işlenen (5) | operand 140, işlenen 1 | Notlarda ve kitapta çoğunluk |
| operator | operatör (279) | işleç (3) | işleç — | Notlarda ve kitapta çoğunluk |
| input / output iterator | girdi / çıktı iteratörü (7) | giriş / çıkış iteratörü (3) | — | Sözlük |
| floating-point | gerçek sayı (12) | kayan nokta(lı) (11) | gerçek sayı 17, kayan nokta — | Sözlük ve notlar |
| suffix, prefix | son ek (7), ön ek (4) | sonek (11), önek (10) | son ek 2 | TDK ayrı yazıyor |
| string | yazı | dizge (4), "dizgi sabiti" (1) | yazı | Sözlük. "Biçim dizgisi" (format string) yerleşik terim olarak kalsın |
| allocator | bellek ayırıcı (3) | ayırıcı (18, Cilt II) | — | Sözlük; tek başına "ayırıcı" separator için de kullanılıyor |
| ambiguous | çift anlamlı (13) | bu anlamdaki "belirsiz" (7) | — | Sözlük; "belirsiz değer" kalır |
| enumerator | numaralandırıcı (9) | bu anlamdaki "sabit" (10) | — | Sözlük; "sabit" constant için de kullanılıyor |
| forward declaration | ileri bildirim (2) | ön bildirim (2) | — | Sözlük |
| specifier | belirteç | bu anlamdaki "belirleyici" (1, II 6.5) | — | "Erişim belirleyicisi" sözlükte olduğu gibi kalsın |
| fundamental type | yerleşik tür (18) | bu anlamdaki "temel tür" (1, II 14.10) | — | "Temel tür" sözlükte *underlying type* karşılığı |
| Birer kez geçenler | tam özelleştirme, tür eş ismi, global, türemiş sınıf, gerçekleme, argümana bağlı isim arama | açık özelleştirme, takma ad, küresel, türetilmiş sınıf, implementasyon, argümana bağlı arama | | Sözlük |

**Tek tek kararlar:**

| Konu | Karar |
|---|---|
| Yanlış İngilizce: "pessimistic move" (II 2.7), "life extension" (I 8.3, 12.17) | *pessimizing move* ve *lifetime extension* ([class.temporary]) yazılsın; sözlük de düzelsin |
| İngilizcesi verilmeyen ya da sözlükte satırı olmayan terimler (80 dolayında; ör. tür çıkarımı, akıllı gösterici, imza, kısıt) | Hepsi ilk geçtiği yerde İngilizcesiyle tanıtılsın. Birden çok bölümde geçen sözlüğe de girsin |
| Cilt II 14'teki deyim adları (Pimpl, Attorney-Client, Hidden Friend, Scope Guard, Nifty Counter …) | "Çevrilmedi" diye sözlüğe girsin; okur kitabın sonundan bulabilsin |
| "aralık" (range) hiç tanıtılmıyor; sözlük II 8.2'yi gösteriyor | I 23.7'de tanıtılsın, sözlükteki yer düzelsin |
| "deyim" hem *statement* hem *idiom* karşılığı | İkisi de kalsın (yerleşik, bağlamdan ayrılıyor); sözlüğe iki anlamı yazılsın |
| Çevrilmeyen terimin ilk geçişi: bugün 37'si italik, 30'u kalın | Tanıtıldığı yerde kalın, sonraki yerlerde italik; Türkçe terimlerin kuralı da böyle. `BAKIM.md`'ye yazılsın |
| "Derleyicinin bildirmek zorunda olmadığı hata" için sözlüğün gösterdiği 12.12'de terim geçmiyor (99d627ab) | Metin değil sözlük düzeltilsin |

## 6. Sürüm

Cilt I'in düzeltmeleri bitince ara sürüm yayımlansın mı? (2026-12-25 kararı gereği o zaman sorulur.)

**Karar (2027-01-01):** Yayımlanmaz. Cilt II'nin düzeltmelerine geçilir; sürüm kapanışta sorulur.
