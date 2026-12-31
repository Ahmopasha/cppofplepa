# Tam denetim — Cilt I Kısım 30

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-29-30)

`gecisler/cilt-1-temel/kisim-29-30.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d8b8256a | cümle | Rastgele sayılar programın kendi ürettiği verilerdi. | İddia yok; Kısım 29 ile bağ kuruyor. | uygun |
| 5617d5ab | cümle | Bu bölüm ise çoğu zaman programa dışarıdan gelen metinlerle ilgileniyor: bir yazının istenen biçime uyup uymadığını sınamak, bir metnin içinde belirli bir kalıba uyan parçaları bulmak, değiştirmek ve metni parçalara ayırmak. | İddia yok; sayılan işler (sınama, arama, değiştirme, parçalama) 30.2 ve 30.3'te anlatılıyor. | uygun |

## Kısım 30 — Düzenli İfadeler

`cilt-1-temel/kisim-30-duzenli-ifadeler/30-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 288df987 | atıf | Cilt I, Kısım 30 | Kısım 30 başlığı var; konu düzenli ifadeler. | uygun |
| 3c9ecfc2 | başlık | Kısım 30 — Düzenli İfadeler | terim_sozlugu.md: regular expression = düzenli ifade, Cilt I 30.1. | uygun |

## 30.1 Düzenli İfade Notasyonu

`cilt-1-temel/kisim-30-duzenli-ifadeler/30-01-duzenli-ifade-notasyonu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 375a4f2a | cümle | **Bir düzenli ifade, metinler için bir kalıbı küçük bir notasyonla tarif eder.** Bir **düzenli ifade** *(regular expression)* "dört rakam" gibi bir kuralı yazıya döker; bu kuralla bir yazının kalıba uyup uymadığı sınanabilir, bir metinde kalıba uyan parçalar bulunup değiştirilebilir ya da metin parçalara ayrılabilir. | n4861 [defns.regex.regular.expression] (n4950'de [re.def] kaldırıldı); [re.alg.match]/2, [re.alg.search]/2, [re.alg.replace]/1, [re.tokiter]/2. | doğru |
| e55adefa | cümle | `<regex>` kütüphanesi C++11'den itibaren vardır. | [re.syn]: <regex> n3337'de (C++11) var; C++03 kütüphanesinde yok. | doğru |
| fc8dc463 | cümle | Bu bölüm önce notasyonu, sonra kütüphaneyi anlatıyor. | İddia yok; 30.1 notasyon, 30.2 ve 30.3 kütüphane. | uygun |
| adc136b5 | cümle | Kalıp bir `std::regex` nesnesine yazı olarak verilir. | [re.regex.construct]/2-5, /12-14: kalıp karakter dizisinden kurulur. | doğru |
| aee4b9ba | cümle | Bir yazının **eşleşme** *(match)* sağlayıp sağlamadığını iki fonksiyon sınar: `std::regex_match` yazının bütünü kalıba uyuyorsa, `std::regex_search` bir parçası uyuyorsa `true` döndürür (ikisinin ayrıntıları bölümün devamında): | [re.alg.match]/2 (dizinin tamamı), [re.alg.search]/2 (alt dizi); n4861 = n4950. Ayrıntı 30.2'de. | doğru |
| 88399928 | kod | 4 satır, ilki: `std::regex sayi{R"(\d+)"};                          // bir ya da daha çok rakam` | test (g++-16, clang++; C++20/23): true, false, true. | uygun |
| 91316550 | cümle | Bundan sonraki örneklerde bir yazının kalıba "uyması", yazının bütününün uyması (`std::regex_match`'in `true` döndürmesi) demektir; yazının bir parçasının uyması "parça bulur" diye anılır. | [re.alg.match]/2: yalnızca yazının tamamını kapsayan eşleşme sayılır; [re.alg.search]/2 bir parçayı arar. Sonraki örnekler bu kullanıma uyuyor. | doğru |
| e7d7627e | cümle | **Kalıplar en rahat ham yazı sabitiyle yazılır.** Notasyon ters bölüyü çok kullanır; C++'ın sıradan yazı sabitlerinde de ters bölü kaçış dizisi başlatır. | [lex.string] (raw-string, escape-sequence), [lex.ccon]; ECMA-262 3. baskı 15.10.1 (AtomEscape). | doğru |
| 2ca64854 | cümle | Kalıptaki her `\` sıradan bir yazı sabitinde `\\` diye yazılmalıdır: `\d+` kalıbı `"\\d+"` olur. | [lex.ccon] Tablo 9/10 (\\); ECMA-262 3. baskı 15.10.4.1 notu; test (g++-16, clang++; C++20/23). | doğru |
| 5f80f534 | cümle | Sıradan yazı sabitindeki `"\."` ise anlamını standardın belirlemediği bir kaçış dizisidir: gerçekleme bunu hiç desteklemeyebilir, destekliyorsa anlamı gerçeklemeye bağlıdır. | n4861 [lex.ccon]: tabloda olmayan kaçış dizisi koşullu desteklenir, anlamı gerçeklemeye bağlıdır. n4950 [lex.string]/10.3 de anlamı gerçeklemeye bırakır; P2029R4 bu dizileri koşullu desteklenen diye niteler. | doğru |
| da33d29e | cümle | `"\b"` gibi C++'ta anlamı olan bir kaçış dizisi ise kalıba ters bölüyü değil, o karakteri (burada geri silme karakterini) verir. | [lex.ccon] Tablo 9 (n4950'de Tablo 10): \b backspace. | doğru |
| efc38905 | cümle | Ham yazı sabitinde (Kısım 2.8) ters bölü olduğu gibi kalır: `R"(\d+)"` ile `"\\d+"` aynı yazıdır. | [lex.string]: r-char dizisinde kaçış dizisi yok; test (g++-16, clang++; C++20/23): iki yazı eşit. Atıf 2.8 ham yazı sabitini anlatıyor. | doğru |
| 208629af | cümle | **Notasyonun bazı karakterleri kendi anlamlarının dışında bir anlam taşır.** Varsayılan olarak `std::regex` ECMAScript'in düzenli ifade **dilbilgisini** *(grammar)* kullanır (ECMAScript, JavaScript dilinin dayandığı standarttır; C++ standardı onun 1999 tarihli 3. baskısındaki dilbilgisini, bazı ekleme ve değişikliklerle kullanır); başka dilbilgileri kurulumda seçilebilir. | [re.synopt]/1 ve Tablo (ECMAScript varsayılan; basic, extended, awk, grep, egrep); [re.grammar]/1, /3-7 (değişiklikler); [intro.refs]: Ecma-262, third edition, 1999 (n4861 /1.1, n4950 /1.9, ikisinde de aynı). | doğru |
| e5360340 | cümle | Sık kullanılan öğeler şunlardır: | Tabloyu tanıtıyor; "sık kullanılan" dediği için eksiksizlik iddiası yok. | uygun |
| 7a9ad522 | tablo | Öğe: `.`; Anlamı: Satır sonu karakterleri (`\n`, `\r` gibi) dışında herhangi bir karakter | ECMA-262 3. baskı 15.10.2.8 (Atom :: .): <LF>, <CR>, <LS>, <PS> dışındaki bütün karakterler; test (g++-16, clang++; C++20/23). | doğru |
| 0f3014b9 | tablo | Öğe: `[aei]`; Anlamı: Köşeli parantez içindeki karakterlerden biri | ECMA-262 3. baskı 15.10.2.13-15; test (g++-16, clang++; C++20/23). | doğru |
| c2595d9f | tablo | Öğe: `[^aei]`; Anlamı: Köşeli parantez içindekilerin dışında bir karakter | ECMA-262 3. baskı 15.10.2.13 ([^ ClassRanges ], invert); test (g++-16, clang++; C++20/23). | doğru |
| 39354d6d | tablo | Öğe: `[d-m]`; Anlamı: `d` ile `m` arasındaki karakterlerden biri (`d` ve `m` dahil) | [re.grammar]/14.2 (c1 <= c && c <= c2); ECMA-262 3. baskı 15.10.2.15; test (g++-16, clang++; C++20/23): d ve m uyuyor. | doğru |
| 18642482 | tablo | Öğe: `[[:digit:]]`; Anlamı: Adı verilen **karakter sınıfından** *(character class)* bir karakter | [re.grammar]/3-5, /7 (ClassAtomExClass); [re.traits] sınıf adları tablosu. | doğru |
| f34c24e1 | tablo | Öğe: `\d`, `\s`, `\w`; Anlamı: Sırasıyla: rakam; boşluk karakteri (boşluk, sekme, satır sonu gibi); harf, rakam ya da `_` | Giderildi: tablonun altındaki paragraf harfin yerel ayarla belirlendiğini ve varsayılanda a-z, A-Z olduğunu söylüyor. Dayanak [re.grammar]/7, [re.traits]/12 ve /18. | doğru |
| fb6d8abe | tablo | Öğe: `\D`, `\S`, `\W`; Anlamı: Sırasıyla bunların dışında bir karakter | [re.grammar]/7: \D [^[:digit:]], \S [^[:space:]], \W [^_[:alnum:]]. "Harf"in kapsamı için bkz. f34c24e1. | doğru |
| 4cd6e678 | tablo | Öğe: `*`; Anlamı: Önceki öğeden sıfır ya da daha çok | ECMA-262 3. baskı 15.10.2.7 (*: 0, sonsuz). | doğru |
| 3e62837b | tablo | Öğe: `+`; Anlamı: Önceki öğeden bir ya da daha çok | ECMA-262 3. baskı 15.10.2.7 (+: 1, sonsuz). | doğru |
| 0e63c7c2 | tablo | Öğe: `?`; Anlamı: Önceki öğeden sıfır ya da bir | ECMA-262 3. baskı 15.10.2.7 (?: 0, 1). | doğru |
| 25bb3090 | tablo | Öğe: `{n}`, `{n,}`, `{n,m}`; Anlamı: Önceki öğeden tam `n`, en az `n`, `n` ile `m` arası (ikisi de dahil) | ECMA-262 3. baskı 15.10.2.7 ({i}, {i,}, {i,j}); test (g++-16, clang++; C++20/23). | doğru |
| ce33f985 | tablo | Öğe: `x\|y`; Anlamı: `x` ya da `y` | ECMA-262 3. baskı 15.10.2.3 (Disjunction). | doğru |
| bb532d5d | tablo | Öğe: `(...)`; Anlamı: Gruplama; eşleştiği parça ayrıca saklanır | ECMA-262 3. baskı 15.10.2.8 (Atom :: ( Disjunction )) ve açıklaması; [re.results]/4. | doğru |
| 2607c15a | tablo | Öğe: `(?:...)`; Anlamı: Yalnızca gruplama | ECMA-262 3. baskı 15.10.2.8 (Atom :: (?: Disjunction )). | doğru |
| d8ac3365 | tablo | Öğe: `\1`, `\2`, ...; Anlamı: 1., 2., ... `(...)` öğesinin eşleştiği parçanın aynısı | ECMA-262 3. baskı 15.10.2.9, 15.10.2.11. | doğru |
| f6aae6f2 | tablo | Öğe: `\b`, `\B`; Anlamı: **Kelime sınırı** *(word boundary)*, kelime sınırı olmayan yer | ECMA-262 3. baskı 15.10.2.6 (\b, \B). | doğru |
| a36cb1be | tablo | Öğe: `^`, `$`; Anlamı: Yazının başı, yazının sonu | ECMA-262 3. baskı 15.10.2.6: Multiline false iken yalnızca baş ve son. multiline istisnası aynı dosyada anlatılıyor. | doğru |
| 620455ea | cümle | Hangi karakterlerin harf sayılacağını **yerel ayar** *(locale)*, yani dile ve bölgeye bağlı ayarları taşıyan `std::locale` nesnesi belirler. | [re.traits]/12 ve /18: sınıf üyeliğini getloc() yerel ayarının ctype yüzü belirler. Terim kalın ve İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| 23054f4d | cümle | Program bu ayarı değiştirmedikçe yalnızca `a`–`z` ve `A`–`Z` harf sayılır; `ş`, `ğ`, `ı` gibi harfler `\w`'ye uymaz. | [re.traits]/18, [locale.cons]/1, [facet.ctype.char.statics]/1: başlangıçta klasik C yerel ayarı geçerlidir. Test: ş, ğ, ı \w ve \w+ kalıbına uymadı. | doğru |
| f55861e8 | cümle | `std::regex` yazıyı tek tek `char` elemanları olarak eşler; bu harfler birden çok `char` tutuyorsa (örneğin UTF-8'de) yerel ayar değiştirilse de tek bir `\w` harfin tamamına uymaz; `\w+` kalıbının uyacağı da güvence altında değildir. | [re.grammar]/14.4: sınıf üyeliği tek tek charT karakterleri için sınanır; [re.traits]/12 sonucu ctype yüzüne bırakır. | doğru |
| b9d7b839 | cümle | Özel bir karakteri kendi anlamıyla kullanmak için önüne `\` konur: `.zge` kalıbı `izge`, `ezge` gibi yazılara uyar; yalnızca `.zge` yazısına uyan kalıp `\.zge`'dir. | ECMA-262 3. baskı 15.10.1 (PatternCharacter), 15.10.2.10; [re.grammar]/3 IdentityEscape (LWG 2584, C++17); test (g++-16, clang++; C++20/23). | doğru |
| cc4568ed | cümle | **Köşeli parantez tek bir karakteri tarif eder.** `k[aei]r` kalıbı `kar`, `ker` ve `kir`'e uyar; `k[^aei]r` bunlara değil `kor`'a uyar. | ECMA-262 3. baskı 15.10.2.8 (CharacterSetMatcher bir karakter tüketir), 15.10.2.13; test (g++-16, clang++; C++20/23). | doğru |
| 666c392a | cümle | Köşeli parantez içinde `-` bir aralık bildirir: `k[d-m]r` kalıbı `kfr`'ye uyar, `kar`'a uymaz. | ECMA-262 3. baskı 15.10.2.15; [re.grammar]/14.2; test (g++-16, clang++; C++20/23). | doğru |
| 181c5e52 | cümle | Köşeli parantez içinde `.`, `*`, `+`, `?`, `(` gibi karakterler kendi anlamını taşır; `-` başta ya da sonda yazılırsa aralık değil kendisidir (`[-+]`). | ECMA-262 3. baskı 15.10.1 ClassAtomNoDash (yalnızca \ ] - dışta) ve 15.10.2.16 açıklaması (ilk ya da son - kendisidir); test (g++-16, clang++; C++20/23). | doğru |
| 177165cd | cümle | Aralıklar ve karakterler yan yana yazılabilir: `[a-f0-9xy]`. | ECMA-262 3. baskı 15.10.1 (NonemptyClassRanges); test (g++-16, clang++; C++20/23). | doğru |
| 5444d1ce | cümle | `[:digit:]` gibi bir karakter sınıfı yalnızca köşeli parantezin içinde bu anlamı taşır; bu yüzden tek başına `[[:digit:]]` diye yazılır ve başka karakterlerle birleşebilir. | [re.grammar]/3-5: ClassAtomExClass yalnızca ClassAtom içinde; test (g++-16, clang++; C++20/23): [:digit:] tek başına "7"ye uymuyor, "g"ye uyuyor; [[:digit:]ab]+ uyuyor. | doğru |
| f96e6144 | cümle | `\d` ile `[[:digit:]]`, `\s` ile `[[:space:]]`, `\w` ile `[_[:alnum:]]` aynı anlamdadır; `ar\dxy` kalıbı `ar7xy`'ye, `\d\s\d` kalıbı `9 9`'a uyar. | [re.grammar]/7 (eşdeğer yazımlar), n4861 = n4950; test (g++-16, clang++; C++20/23). | doğru |
| 509f7e2a | cümle | **Nicelik** *(quantifier)* **bildiren öğeler kendilerinden önceki öğeye uygulanır:** | ECMA-262 3. baskı 15.10.1 (Term :: Atom Quantifier), 15.10.2.5. | doğru |
| 96e9d1fc | kod | 6 satır, ilki: `std::regex sifir_ya_da_cok{"ba*k"};   // "bk", "bak", "baaaak" uyar` | ECMA-262 3. baskı 15.10.2.7; test (g++-16, clang++; C++20/23): yorumlardaki bütün uyan ve uymayan yazılar doğru. | uygun |
| a751dcc2 | cümle | `{n,m}` içine boşluk yazılmaz: `ba{3, 6}k` gibi geçersiz bir kalıpla kurulan `std::regex` hata gönderir (ayrıntısı bölümün devamında). | ECMA-262 3. baskı 15.10.1: QuantifierPrefix'te boşluk yok, { PatternCharacter değil; [re.regex.construct]/5 regex_error; test (g++-16, clang++; C++20/23): iki derleyicide de hata gönderiyor. Ayrıntı 30.2'de. | doğru |
| 3d6d49c4 | cümle | **Parantez öğeleri gruplar; `\|` seçeneklerden birini seçer.** `(ar){2,4}` kalıbında nicelik parantezin içindeki kalıbın tamamına uygulanır: `arar` ve `arararar` uyar. | ECMA-262 3. baskı 15.10.2.5, 15.10.2.8; test (g++-16, clang++; C++20/23): arar ve arararar uyuyor, ar ve beş yineleme uymuyor. | doğru |
| 243b1e7c | cümle | `\|` en düşük öncelikli öğedir: `ka\|el` kalıbı `ka` ya da `el` yazısına uyar; `kal` ya da `kel` için `k(a\|e)l` yazılır. | ECMA-262 3. baskı 15.10.1 (Pattern :: Disjunction, Alternative \| Disjunction); test (g++-16, clang++; C++20/23). | doğru |
| b28aa86e | cümle | `(...)` biçimindeki parantezin içindeki kalıba **alt ifade** *(sub-expression)* denir. | n4861 [defns.regex.subexpression]; [re.results]/4. | doğru |
| 7a026fba | cümle | Bir alt ifadenin eşleştiği parça ayrıca saklanır ve sonradan kullanılabilir; yalnızca gruplamak için `(?:...)` yazılır. | ECMA-262 3. baskı 15.10.2.8 ve açıklaması (geri başvuru, değiştirme yazısı, sonuç); [re.results]/4. | doğru |
| fe58bf75 | cümle | `(?:...)` bir alt ifade değildir; eşleştiği parça saklanmaz, numaralamada da sayılmaz. | ECMA-262 3. baskı 15.10.2.1 (NCapturingParens yalnızca ( Disjunction ) sayar), 15.10.2.8; test (g++-16, clang++; C++20/23): mark_count. | doğru |
| bafdc443 | cümle | **`\1`, `\2` gibi bir geri başvuru, o numaralı alt ifadenin eşleştiği parçanın aynısını ister.** Bir **geri başvuru** *(back reference)* ters bölü ve bir alt ifade numarasından oluşur; alt ifadeler açılan parantezlerine göre soldan sağa 1'den başlayarak numaralanır. | ECMA-262 3. baskı 15.10.2.9, 15.10.2.11, 15.10.2.1 ve 15.10.2.8 (parenIndex: açılan parantez sırası). Uç durum: alt ifade eşleşmeye hiç katılmadıysa geri başvuru boş olarak başarılı olur; cümle eşleşmiş parçadan söz ettiği için yanlışlanmıyor. | doğru |
| d71ea69e | cümle | Aşağıdaki tarih kalıbında 2. alt ifadenin eşleştiği parça gün ile ay arasındaki ayıraçtır; `\2` ay ile yıl arasında aynı ayıracın gelmesini ister: | ECMA-262 3. baskı 15.10.2.9; kalıpta 2. açılan parantez ([-./]); test (g++-16, clang++; C++20/23). | doğru |
| 95612d2e | kod | 6 satır, ilki: `std::regex tarih{R"((0[1-9]\|[12][0-9]\|3[01])([-./])(0[1-9]\|1[012])\2(19\|20)\d\d)"};` | test (g++-16, clang++; C++20/23): true, true, false, false, true. | uygun |
| 9f59b5b2 | cümle | **`\b`, `^` ve `$` bir karakter değil, bir konum tarif eder.** `\b` bir kelime karakterinin (`a`–`z`, `A`–`Z`, `0`–`9` ya da `_`) kelime karakteri olmayan bir karaktere ya da yazının başına veya sonuna komşu olduğu konuma uyar. | ECMA-262 3. baskı 15.10.2.6 (IsWordChar: altmış üç karakter; baş ve son false). [re.grammar] \b'yi değiştirmiyor. | doğru |
| 91eadf3d | cümle | `\bpr[aoei]` kalıbı `proje` içinde parça bulur, `apron` ve `alpro` içinde bulmaz; `pr[aoei]\b` yalnızca `alpro` içinde bulur. | ECMA-262 3. baskı 15.10.2.6; test (g++-16, clang++; C++20/23): altı durum da söylendiği gibi. | doğru |
| 236567a2 | cümle | `^` yazının başına, `$` yazının sonuna uyar. | ECMA-262 3. baskı 15.10.2.6 (Multiline false); istisna sonraki cümlede. | doğru |
| d6ad8a10 | cümle | C++17'den itibaren `std::regex::multiline` **bayrağıyla** *(flag)* (`std::regex_constants::multiline` ile aynı sabit) kurulan bir `std::regex`'te `^` ve `$` her satırın başına ve sonuna da uyar. | [re.synopt] Tablo (multiline): n4659, n4861, n4950'de var, n4140'ta yok; LWG 2503 (C++17), LWG 2343. ECMA-262 3. baskı 15.10.2.6. [re.regex] static constexpr multiline = regex_constants::multiline. | doğru |
| c883f63e | cümle | Bayraklar C++'ın `\|` operatörüyle birleştirilir; `std::regex::ECMAScript` varsayılan dilbilgisini seçer ve `multiline` yalnızca bu dilbilgisinde etkilidir: | [re.synopt]/1 (bitmask type; dilbilgisi verilmezse ECMAScript) ve Tablo: "if the ECMAScript engine is selected". (Sonradan yalnızca 'işleç' yerine 'operatör' yazıldı.) | doğru |
| 4cb36381 | kod | 5 satır, ilki: `std::regex bas{"^pr[aoei]"};` | test (g++-16, clang++; C++20/23): true, false, true. | uygun |
| a3d07757 | cümle | Aşağıdaki kalıp, isteğe bağlı bir işaretten sonra yalnızca rakamlardan ve en çok bir noktadan oluşan, rakamla biten bir sayıyı; ikincisi ise iki yanı kelime sınırı (`\b`) olan, 0 ile 255 arasındaki bir rakam dizisini tarif eder: | ECMA-262 3. baskı 15.10.2.6-7; test (g++-16, clang++; C++20/23): "-78.5", ".7", "5" uyuyor; "5.", "1.2.3" uymuyor; bayt kalıbı 0 ve 255'i buluyor, 256'yı bulmuyor. | doğru |
| 713d7b76 | kod | 5 satır, ilki: `std::regex gercek{R"([-+]?[0-9]*\.?[0-9]+)"};       // "-78.5", ".7" uyar; "5." uymaz` | test (g++-16, clang++; C++20/23): yorumlar doğru (true, false, false). | uygun |
| db023c8d | atıf | Cilt I, Kısım 2.8 | 2.8 "Sabitlerin yazımı" ham yazı sabitlerini anlatıyor. | uygun |
| 59257c45 | başlık | 30.1 Düzenli İfade Notasyonu; tablo: Öğe / Anlamı | Eski sorunların ikisi de giderildi: 'koşullu olarak desteklenen' terimi kaldırıldı, 'işleciyle' yerine sözlükteki 'operatörüyle' yazıldı. | uygun |

## 30.2 Eşleme ve Arama

`cilt-1-temel/kisim-30-duzenli-ifadeler/30-02-esleme-ve-arama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3ae84d5f | cümle | **`std::regex` kalıbı kurulurken denetler; geçersiz bir kalıp kurulumda hata gönderir.** `std::regex`, `std::basic_regex<char>` sınıfının tür eş ismidir. | [re.syn] (using regex = basic_regex<char>); [re.regex.construct]/5, /14. | doğru |
| 0666ad5a | cümle | Kurucu işlev kalıbı ve isteğe bağlı olarak bayrakları (Kısım 30.1) alır; dilbilgisi bayrağı verilmezse ECMAScript dilbilgisi kullanılır. | [re.regex.construct] (flag_type f = regex_constants::ECMAScript); [re.synopt]/1 "If no grammar element is set, the default grammar is ECMAScript". 30.1 bayrakları anlatıyor. | doğru |
| 83e9b58f | cümle | Kalıp geçerli değilse kurucu işlev `std::regex_error` türünden bir hata gönderir. | [re.regex.construct]/5, /9, /14, /17; [re.regex]/3. | doğru |
| 2e126df6 | cümle | `std::regex_error`, `std::runtime_error`'dan türemiştir (Kısım 18.4); `code` üye fonksiyonu hatanın türünü `std::regex_constants` isim alanındaki bir sabitle bildirir: | [re.badexp] (public runtime_error; code()); [re.err]; test (g++-16, clang++; C++20/23) (is_base_of). | doğru |
| c4c85745 | kod | 7 satır, ilki: `try {` | [re.err] error_brack (mismatched [ and ]); [exception]: what() implementation-defined; test (g++-16, clang++; C++20/23): true, iletiler farklı. | uygun |
| cb5f8705 | cümle | `mark_count` üye fonksiyonu kalıptaki alt ifadelerin sayısını verir; `(?:...)` sayılmaz. | [re.regex.operations]/1; ECMA-262 3. baskı 15.10.2.1; test (g++-16, clang++; C++20/23). | doğru |
| 89b4e5ff | cümle | Kurulumda verilen bayraklar kalıbın nasıl yorumlanacağını değiştirir: `std::regex::icase` büyük ve küçük harf ayrımı yapılmadan eşleme yapılmasını sağlar; `std::regex::nosubs` ile kalıptaki parantezler alt ifade sayılmaz, `(?:...)` gibi yalnızca gruplar. | [re.synopt] Tablo (icase, nosubs); [re.grammar]/14.1.1; LWG 2359 (C++14: nosubs kalıbın yorumunu değiştirir). | doğru |
| 47597ebf | cümle | Bu yüzden `mark_count` 0 döner ve başarılı bir eşlemede yalnızca kalıbın tamamının eşleştiği parça saklanır: | [re.synopt] Tablo (nosubs), [re.regex.construct]/4, [re.alg.match] Tablo (size = 1 + mark_count); LWG 2359; test (g++-16, clang++; C++20/23): mark_count 0, size 1. | doğru |
| 2a2e1faa | kod | 6 satır, ilki: `std::regex tarih{R"((\d{4})-(\d{2})(?:-\d{2}))"};` | test (g++-16, clang++; C++20/23): 2, 0, true. | uygun |
| b2824389 | cümle | Bu bayraklar `std::regex_constants` isim alanında tanımlıdır; `std::regex::icase` ile `std::regex_constants::icase` aynı sabittir. | [re.synopt]; [re.regex] (static constexpr flag_type icase = regex_constants::icase). | doğru |
| 486f79cd | cümle | **`std::regex_match` yazının bütününü, `std::regex_search` bir parçasını kalıpla eşler.** İki fonksiyon da bir yazı (C yazısı, Kısım 20.2, ya da `std::string`) ve bir `std::regex` alır, eşleşme varsa `true` döndürür. | [re.alg.match]/2 ve [re.alg.search]/2; [re.syn] C yazısı ve std::string alan biçimleri bildirir. | doğru |
| df9d7c24 | cümle | `std::regex_match` yalnızca yazının tamamını kapsayan eşleşmeleri kabul eder; `std::regex_search` yazının içinde soldan başlayarak kalıba uyan ilk parçayı arar. | [re.alg.match]/2 ("only potential matches that match the entire character sequence are considered"); [re.alg.search]/2 ve [re.grammar]/14 ile ECMA-262 3. baskı 15.10.6.2 (konum 0'dan artırılarak aranır). | doğru |
| 3db1d08b | cümle | Bir kelime listesini kalıba göre süzmek için `std::regex_match` kullanılır: | [re.alg.match]/2; öneri niteliğinde, yanıltmıyor. | uygun |
| bd2e8b71 | kod | 5 satır, ilki: `std::vector<std::string> kelimeler{"present", "apple", "statement", "measure"};` | test (g++-16, clang++; C++20/23): present, statement, measure. | uygun |
| d33cb6b3 | cümle | **Eşleşmenin ayrıntıları bir `std::smatch` ya da `std::cmatch` nesnesine yazılır.** İki fonksiyonun, ikinci argüman olarak bir `std::match_results` nesnesi alan biçimleri de vardır. | [re.syn]: match_results alan biçimlerde ikinci parametre (yazı alan biçimler; iteratör çifti alanlarda üçüncü, ama metin yazı alan biçimlerden söz ediyor). | doğru |
| 3b8021ec | cümle | `std::smatch`, `std::match_results<std::string::const_iterator>`; `std::cmatch` ise `std::match_results<const char*>` türünün tür eş ismidir; `std::string` için `std::smatch`, C yazısı için `std::cmatch` kullanılır. | [re.syn]: smatch ve cmatch tanımları aynen böyledir; static_assert ile sınandı. | doğru |
| 5aa690af | cümle | Eşleşme bulunursa nesnenin 0 indisli öğesi kalıbın tamamının eşleştiği parçayı, `n` indisli öğesi `n`. alt ifadenin eşleştiği parçayı tutar; `size` alt ifade sayısının bir fazlasını verir. | [re.results]/4, [re.results.size]/1; [re.alg.match] ve [re.alg.search] tabloları. | doğru |
| df1f8cc5 | cümle | Her öğe bir **alt eşleşme** *(sub-match)* nesnesidir (`std::ssub_match` ya da `std::csub_match`): `str` eşleşen parçayı bir `std::string` olarak, `length` uzunluğunu verir; nesne `std::string`'e dönüşür ve `<<` ile yazdırılabilir. | [re.submatch], [re.submatch.members]/2-4, [re.submatch.op]/10; [re.syn] (ssub_match, csub_match). | doğru |
| 1121e4d4 | cümle | `std::smatch` ve `std::cmatch` nesnelerinin `str(n)`, `length(n)` ve `position(n)` üye fonksiyonları `n` indisli öğenin parçasını, uzunluğunu ve aranan yazının başından konumunu verir; `n` verilmezse 0 alınır, yani eşleşmenin tamamı. | [re.results.acc]/1-6 (varsayılan sub = 0; konum hedef dizinin başından). | doğru |
| 61ca243c | cümle | `prefix` eşleşmeden önceki, `suffix` sonraki parçayı birer alt eşleşme olarak verir: | [re.results.acc]/9-12. | doğru |
| 81db9f26 | kod | 11 satır, ilki: `std::string metin{"alican7642.fdce.9245enes"};` | test (g++-16, clang++; C++20/23): 4, 7642.fdce.9245, fdce, 11, 14, alican\|enes. | uygun |
| 1c66a258 | cümle | İki fonksiyonun farkı aynı kalıpta görülür. | Sonraki örneği tanıtıyor. | uygun |
| 9158a95b | cümle | `Get\|GetValue` kalıbı `"GetValue"` yazısıyla eşlenirken varsayılan ECMAScript dilbilgisinde `\|` seçenekleri soldan sağa denenir: `std::regex_search` ilk seçenekle eşleşen `Get` parçasını bulur; `std::regex_match` ise yazının tamamını kapsayan eşleşmeyi arar ve `GetValue`'yu bulur. | [re.alg.match]/2 örneği (aynı kalıp ve yazı); ECMA-262 3. baskı 15.10.2.3; LWG 2273. | doğru |
| e7abca90 | cümle | Eşleşme bulunamazsa `std::match_results` nesnesi boştur, `size` 0 verir: | [re.alg.match]/3, [re.alg.search]/3: size() 0, empty() true. | doğru |
| 55490f42 | kod | 5 satır, ilki: `std::regex secim{"Get\|GetValue"};` | [re.alg.match]/2 örneği; test (g++-16, clang++; C++20/23): Get, GetValue, false ve size 0. | uygun |
| 1114a344 | cümle | `std::regex_search` yalnızca ilk eşleşmeyi bulur; bir metindeki bütün eşleşmeleri gezmek için iteratörler kullanılır (bölümün devamında). | [re.alg.search]/2-3; [re.regiter]/1. Ayrıntı 30.3'te. | doğru |
| 6a4ab784 | cümle | Eşleşmeye katılmamış bir alt ifadenin öğesinde `matched` üyesi `false`, `str` boş yazı, `length` 0'dır; örneğin `(a)?b` kalıbı `"b"` yazısıyla eşlendiğinde 1 indisli öğe böyledir. | [re.results]/4; [re.submatch.members]/2-4; test (g++-16, clang++; C++20/23): size 2, matched false, uzunluk 0. | doğru |
| 2d98c11d | cümle | **`std::smatch` aranan yazının içini gösterir; bu yüzden geçici bir `std::string` ile kullanılamaz.** `std::smatch`'in öğeleri, aranan `std::string`'in karakterlerini gösteren iteratör çiftleridir; parçaları kopyalamaz. | [re.submatch] (pair<BidirectionalIterator, BidirectionalIterator>); [re.results]/4; silinmiş biçimler [re.syn]. | doğru |
| 613df2e8 | cümle | Yazı yok olursa öğeler geçersiz yerleri gösterir. | [iterator.requirements.general] (invalid iterator); öğeler yazının iteratörlerini tutar ([re.submatch]). | doğru |
| 76424074 | cümle | Bu yüzden geçici bir `std::string` ile `std::match_results` alan biçimler C++14'ten itibaren silinmiştir (`= delete`); aranan yazı, `std::smatch` kullanıldığı sürece yaşayan bir nesne olmalıdır ve iteratörlerini geçersizleştirecek biçimde değiştirilmemelidir (Kısım 23.6): | [re.syn]: const basic_string&& alan regex_match ve regex_search = delete, n4140'tan beri (n3337'de yok); LWG 2329 (C++14). 23.6 iteratör geçersizleşmesini ve std::string kuralını anlatıyor. | doğru |
| 6cb234ea | kod | 3 satır, ilki: `std::smatch m2;` | test (g++-16, clang++; C++20/23): "deleted function" hatası, dört derlemede de. | uygun |
| 0f2f7ffa | cümle | Aynı durum `std::cmatch` için de geçerlidir: öğeleri aranan C yazısının karakterlerini gösterir, ancak C yazısı alan biçimler silinmemiştir; dizinin `std::cmatch` kullanıldığı sürece yaşamasını programcı sağlamalıdır. | [re.syn]: yalnızca geçici basic_string ile match_results alan biçimler silinmiştir. Test: c_str() ile çağrı derlendi, geçici std::string ile çağrı hata verdi. | doğru |
| 57874e8f | atıf | Cilt I, Kısım 30.1 | 30.1 bayrakları (multiline, \| ile birleştirme) anlatıyor. | uygun |
| f3d4e086 | atıf | Cilt I, Kısım 18.4 | 18.4 standart hata sınıflarını ve std::runtime_error'ı anlatıyor. | uygun |
| 98249f0a | atıf | Cilt I, Kısım 20.2 | 20.2 C yazısını İngilizcesiyle tanıtıyor. | uygun |
| 1781fee5 | atıf | Cilt I, Kısım 23.6 | 23.6 "İteratör geçersizleşmesi"; std::string için 23.24'e gönderiyor. | uygun |
| 3e90dd82 | başlık | 30.2 Eşleme ve Arama | Giderildi: 'C dizgesi' kalmamış, her yerde 'C yazısı' yazıyor; öteki terimler sözlüğe uyuyor. | uygun |

## 30.3 Eşleşmeleri Gezme ve Değiştirme

`cilt-1-temel/kisim-30-duzenli-ifadeler/30-03-eslesmeleri-gezme-ve-degistirme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0c3307c5 | cümle | **`std::sregex_iterator` bir yazıdaki bütün eşleşmeleri sırayla gezer.** `std::regex_search` yalnızca ilk eşleşmeyi bulur (Kısım 30.2). | [re.regiter]/1; [re.alg.search]/2-3. 30.2 bunu anlatıyor. | doğru |
| a5643296 | cümle | Bütün eşleşmeler için `std::regex_iterator` sınıf şablonu kullanılır; `std::sregex_iterator`, `std::regex_iterator<std::string::const_iterator>`, `std::cregex_iterator` ise `std::regex_iterator<const char*>` türünün tür eş ismidir. | [re.syn]; test is_same. | doğru |
| d779f92a | cümle | İteratör aranacak aralığın başını ve sonunu, bir de `std::regex` alır; kurulurken ilk eşleşmeyi arar, her `++` işleminde bir önceki eşleşmenin bittiği yerden aramayı sürdürür. | [re.regiter.cnstr]/2; [re.regiter.incr]/1-4 (start = match[0].second). Boş eşleşmede önce aynı yerde boş olmayan eşleşme denenir, olmazsa bir karakter ileriden sürdürülür (/3); cümle bununla çelişmiyor. | doğru |
| 0556ef46 | cümle | Varsayılan kurucu işlevle kurulan iteratör sonu gösterir; eşleşme kalmayınca iteratör ona eşit olur. | [re.regiter]/1, [re.regiter.cnstr]/1-2, [re.regiter.incr]/4. | doğru |
| 872b8ae4 | cümle | İteratörün gösterdiği öğe bir `std::match_results` nesnesidir (`std::smatch` ya da `std::cmatch`); `str`, `position` ve `[]` Kısım 30.2'deki gibi kullanılır. | [re.regiter] (value_type = match_results), [re.regiter.deref]. | doğru |
| 733ee02b | cümle | `position`, konumu aramanın sürdüğü yerden değil, iteratöre verilen aralığın (aranan yazının) başından sayar: | [re.regiter.incr]/5-6 (distance(begin, match[i].first)). | doğru |
| 2c339c7c | kod | 4 satır, ilki: `std::string liste{"10:15, 11:40 ve 13:05"};` | test (g++-16, clang++; C++20/23): 10@0 11@7 13@16. | uygun |
| 48962174 | cümle | İteratör olduğu için iteratör alan standart kütüphane fonksiyonlarına da verilebilir; örneğin `std::distance` (Kısım 23.2) eşleşmelerin sayısını verir: | [re.regiter]: iterator_category forward_iterator_tag; [iterator.operations]/5 distance adım sayısını verir. Test: 3. | doğru |
| 46503bab | kod | 2 satır, ilki: `auto adet = std::distance(std::sregex_iterator{liste.cbegin(), liste.cend(), saat},` | test (g++-16, clang++; C++20/23): 3. | uygun |
| 4003d27c | cümle | İteratör aranan yazının içini gösterir ve `std::regex` nesnesinin adresini saklar. | [re.regiter.cnstr]/2 (pregex = addressof(re); begin, end). | doğru |
| 73b7679a | cümle | Bu yüzden ikisi de iteratör kullanıldığı sürece yaşamalıdır. | [re.regiter.cnstr]/2, [re.regiter.incr]/3-4 (*pregex ve [start, end) yeniden kullanılır). | doğru |
| abe3c41f | cümle | Geçici bir `std::regex` alan kurucu işlev C++14'ten itibaren silinmiştir: | [re.regiter]: const regex_type&& alan kurucu işlev = delete, n4140'tan beri (n3337'de yok); LWG 2332 (C++14). | doğru |
| e12c7b57 | kod | 2 satır, ilki: `std::string yazi{"a1b2"};` | test (g++-16, clang++; C++20/23): "deleted" hatası, dört derlemede de. | uygun |
| 3ddb5b1d | cümle | Aranan yazı için böyle bir denetim yoktur; yok olmuş bir yazıyı gösteren iteratörü kullanmak tanımsız davranıştır. | [re.regiter] (kurucu işlev yalnızca iteratör çifti alır); [iterator.requirements.general] (geçersizleşmiş iteratör). | doğru |
| 2a935edc | cümle | **`std::sregex_token_iterator` her eşleşmeden seçilen alt eşleşmeleri ya da eşleşmelerin arasında kalan parçaları gezer.** `std::sregex_token_iterator`, `std::regex_token_iterator<std::string::const_iterator>`, `std::cregex_token_iterator` ise `std::regex_token_iterator<const char*>` türünün tür eş ismidir. | [re.tokiter]/1-2; [re.syn]; test is_same. | doğru |
| ab2f5cd7 | cümle | Kurucu işlevin dördüncü argümanı hangi parçaların gezileceğini seçer: `0` (varsayılan) eşleşmenin tamamını, `n` `n`. alt ifadenin alt eşleşmesini, `{1, 2}` gibi bir `std::initializer_list<int>` (Kısım 23.27) her eşleşmeden sırasıyla birden çok alt eşleşmeyi, `-1` ise eşleşmelerin arasında kalan parçaları verir. | [re.tokiter] (submatch = 0; initializer_list<int>), [re.tokiter.cnstr]/2-4, [re.tokiter]/2, /9. 23.27 std::initializer_list'i anlatıyor. | doğru |
| 88e964ce | cümle | İteratörün gösterdiği öğe bir alt eşleşmedir. | [re.tokiter] (value_type = sub_match). | doğru |
| beedf562 | cümle | Geçici `std::regex` alan kurucu işlevler burada da silinmiştir: | [re.tokiter]: const regex_type&& alan dört kurucu işlev = delete, n4140'tan beri; LWG 2332; test (g++-16, clang++; C++20/23). | doğru |
| 0e15d456 | kod | 5 satır, ilki: `std::string cumle{"bu projede profesyonel programcılar var"};` | test (g++-16, clang++; C++20/23): jede\|fesyonel\|gramcılar\|. | uygun |
| e198a4b6 | cümle | Aynı yazı ve kalıp için dördüncü argümanın değerine göre gezilen parçalar: | Tabloyu tanıtıyor. | uygun |
| 62f7a51f | tablo | Dördüncü argüman: `0`; Gezilen parçalar: `"projede"`, `"profesyonel"`, `"programcılar"` | [re.tokiter]/9; test (g++-16, clang++; C++20/23). | doğru |
| 9c9f2d62 | tablo | Dördüncü argüman: `1`; Gezilen parçalar: `"pro"`, `"pro"`, `"pro"` | [re.tokiter]/9; test (g++-16, clang++; C++20/23). | doğru |
| f24c4213 | tablo | Dördüncü argüman: `2`; Gezilen parçalar: `"jede"`, `"fesyonel"`, `"gramcılar"` | [re.tokiter]/9; test (g++-16, clang++; C++20/23). | doğru |
| d2611011 | tablo | Dördüncü argüman: `{1, 2}`; Gezilen parçalar: `"pro"`, `"jede"`, `"pro"`, `"fesyonel"`, `"pro"`, `"gramcılar"` | [re.tokiter.incr]/3-4; test (g++-16, clang++; C++20/23). | doğru |
| c940913a | tablo | Dördüncü argüman: `-1`; Gezilen parçalar: `"bu "`, `" "`, `" "`, `" var"` | [re.tokiter]/9 (prefix), [re.tokiter.incr]/5 (son parça); test (g++-16, clang++; C++20/23). | doğru |
| dfb2031d | cümle | `-1` ile yazı, kalıbın ayıraç olarak tanımladığı yerlerden parçalara ayrılır. | [re.tokiter]/2 (field splitting). | doğru |
| 5bf5ba2a | cümle | Her eşleşmeden önceki parça verilir; yazı bir ayıraçla başlıyorsa ilk parça boştur. | [re.tokiter]/9; test (g++-16, clang++; C++20/23): " a b " için ilk parça boş. | doğru |
| 0c2b355f | cümle | Son eşleşmeden sonra kalan parça ise yalnızca boş değilse verilir. | [re.tokiter]/4, [re.tokiter.incr]/5 (suffix().length() is not 0); test (g++-16, clang++; C++20/23). | doğru |
| 7581e439 | cümle | Düzenli ifade hiç eşleşmezse yazının tamamı tek parça olarak verilir: | [re.tokiter.cnstr]/4 (suffix iterator, [a, b)); test (g++-16, clang++; C++20/23). | doğru |
| d9ffd641 | kod | 5 satır, ilki: `std::string satir{"kalem, silgi ve defter alındı..."};` | test (g++-16, clang++; C++20/23): kalem\|silgi\|ve\|defter\|alındı\|. | uygun |
| bf4f933c | cümle | **`std::regex_replace` eşleşmeleri değiştirilmiş yeni bir yazı döndürür; aranan yazı değişmez.** Fonksiyon aranan yazıyı, kalıbı ve her eşleşmenin yerine konacak yazıyı alır. | [re.alg.replace]/3-6 (yeni basic_string döndürür, s const). Çıktı iteratörü alan biçimler anlatılmıyor; cümle yazı alan biçimleri anlatıyor. | doğru |
| ef6213b2 | cümle | Eşleşmeyen parçalar olduğu gibi kopyalanır. | [re.alg.replace]/1 (/1.1); [re.matchflag] format_default. Aksi ancak format_no_copy ile istenir. | doğru |
| 3fa70808 | cümle | Yerine konacak yazıdaki `$` işaretleri varsayılan olarak ECMAScript'in kurallarıyla yorumlanır: `$&` yerine eşleşmenin tamamı, `$n` (`$1`, `$2` …) yerine `n`. alt ifadenin eşleştiği parça gelir; `$$` tek bir `$` yazar. | [re.matchflag] (format_default, 15.5.4.11); ECMA-262 3. baskı 15.5.4.11 tablosu ($$, $&, $n). | doğru |
| 609410cf | cümle | `std::regex_constants::format_first_only` bayrağı verilirse yalnızca ilk eşleşme değiştirilir: | [re.matchflag] (format_first_only); [re.alg.replace]/1. | doğru |
| 0ce75590 | kod | 7 satır, ilki: `std::string kisa{"proje ve program"};` | test (g++-16, clang++; C++20/23): dört sonuç da yorumlardaki gibi. | uygun |
| 9b95c10d | cümle | Yazının satır sonlarını boşluğa çevirmek ya da art arda iki kez yazılmış bir kelimeyi tekine indirmek gibi işler tek çağrıyla yapılır. | [re.alg.replace]; test (g++-16, clang++; C++20/23). Yineleme kalıbı \w kullandığından Türkçe harfli kelimelerdeki sınır f34c24e1'de. | doğru |
| b2ea1c06 | cümle | İkinci örnekteki `\1` bir geri başvurudur (Kısım 30.1); sondaki `\b` olmasaydı `"ve vergi"` de yinelenen bir kelime sayılır, `"vergi"`'ye dönerdi: | [re.grammar]/1 (ECMA-262 geri başvurusu). Test: sondaki \b olmadan sonuç 'bu kitap vergi', varken 'bu kitap ve vergi'. | doğru |
| 6b0ccb34 | kod | 6 satır, ilki: `std::string satirlar{"bir\r\niki\nüç"};` | test (g++-16, clang++; C++20/23): "bir iki üç", "bu kitap ve vergi". | uygun |
| c596b806 | atıf | Cilt I, Kısım 30.2 | 30.2 regex_search'ün yalnızca ilk eşleşmeyi bulduğunu, str, position ve []'yi anlatıyor. | uygun |
| 4af09d44 | atıf | Cilt I, Kısım 23.2 | 23.2 std::distance'ı anlatıyor. | uygun |
| 23da6931 | atıf | Cilt I, Kısım 23.27 | 23.27 std::initializer_list'i anlatıyor. | uygun |
| 62cfcf05 | atıf | Cilt I, Kısım 30.1 | 30.1 geri başvuruyu anlatıyor. | uygun |
| e62b6260 | başlık | 30.3 Eşleşmeleri Gezme ve Değiştirme; tablo: Dördüncü argüman / Gezilen parçalar | Terimler (eşleşme, alt ifade, alt eşleşme, geri başvuru, bayrak) sözlükle uyumlu; yeni terim yok. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — f34c24e1: `\w`, yerel ayar değiştirilmedikçe yalnızca a–z ve A–Z harflerine uyar

```cpp
#include <iostream>
#include <regex>
#include <string>

int main()
{
    const std::regex kelime{"\\w+"};
    std::cout << std::regex_match(std::string{"seker"}, kelime);      // 1
    std::cout << std::regex_match(std::string{"şeker"}, kelime);      // 0
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| d8ac3365 | Öğe: `\1`, `\2`, ...; Anlamı: 1., 2., ... `(...)` öğesinin eşleştiği parçanın aynısı |  doğru |
| 177165cd | Aralıklar ve karakterler yan yana yazılabilir: `[a-f0-9xy]`. |  doğru |
| b9d7b839 | Özel bir karakteri kendi anlamıyla kullanmak için önüne `\` konur: `.zge` kalıbı `izge`, `ezge` gibi yazılara uyar; yalnızca `.zge` yazısına uyan kalıp `\.zge`'dir. |  doğru |
| 2d98c11d | **`std::smatch` aranan yazının içini gösterir; bu yüzden geçici bir `std::string` ile kullanılamaz.** `std::smatch`'in öğeleri, aranan `std::string`'in karakterlerini gösteren iteratör çiftleridir; parçaları kopyalamaz. |  doğru |
| dfb2031d | `-1` ile yazı, kalıbın ayıraç olarak tanımladığı yerlerden parçalara ayrılır. |  doğru |
| 0f3014b9 | Öğe: `[aei]`; Anlamı: Köşeli parantez içindeki karakterlerden biri |  doğru |
| c2595d9f | Öğe: `[^aei]`; Anlamı: Köşeli parantez içindekilerin dışında bir karakter |  doğru |
| 3d6d49c4 | **Parantez öğeleri gruplar; `\|` seçeneklerden birini seçer.** `(ar){2,4}` kalıbında nicelik parantezin içindeki kalıbın tamamına uygulanır: `arar` ve `arararar` uyar. |  doğru |
| cc4568ed | **Köşeli parantez tek bir karakteri tarif eder.** `k[aei]r` kalıbı `kar`, `ker` ve `kir`'e uyar; `k[^aei]r` bunlara değil `kor`'a uyar. |  doğru |
| 9f59b5b2 | **`\b`, `^` ve `$` bir karakter değil, bir konum tarif eder.** `\b` bir kelime karakterinin (`a`–`z`, `A`–`Z`, `0`–`9` ya da `_`) kelime karakteri olmayan bir karaktere ya da yazının başına veya sonuna komşu olduğu konuma uyar. |  doğru |

## Akıcılık notları
