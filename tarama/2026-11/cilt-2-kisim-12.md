# Tarama — Cilt II Kısım 12 (Kasım 2026)

Kısım 12'deki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla. 12.0 normatif iddia
içermiyor.

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün
iddialar düzeltildi; metinler AI hakem panelinden geçti
(`~/ai-panel/calismalar/2026-11-28_c2-12-tarama`, üç hakem, dört hakem turu; durma kuralı
tur 4'te sağlandı; uzunluk sınırı 1050; bitiş kısaltması yapılmadı). Panel ayrıca
şunları düzeltti: sarkma kuralının referans değişkenlerde daraltılması, `mutable`
lambdanın `const` nesne üzerinden çağrılması (yakalama listesi boşsa ve lambda
genelleştirilmemişse işlev göstericisine dönüşümle mümkün; test edildi), C++14'teki
`auto` parametrenin lambdayla sınırlanması, 12.6'da terimin ilk kez kutuda geçmesi.
Satır 17'deki "sözlükte yok" tespiti yanlıştı: *init capture* sözlükte vardı.
12.6 kutusuna dokunulmadı.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 12.1 | Lambda isimsiz bir sınıf; **kapanış türü** *(closure type)*; Cilt I 24.1 atfı | [expr.prim.lambda.closure]/1: "a unique, unnamed non-union class type"; Cilt I 24.1 | doğru |
| 2 | 12.1, 12.2 | Kapanış türü modeli `class __Kapanis` (üç kod bloğu) | [lex.name]/3.1: `__` içeren tanıtıcı gerçeklemeye ayrılmıştır; başka biçimde kullanılması derleyicinin bildirmek zorunda olmadığı hatadır | düzeltilmeli |
| 3 | 12.1 | Modelde adlı veri elemanı ve kurucu ("kabaca") | [expr.prim.lambda.capture]/10: adsız veri elemanı, bildirim sırası belirtilmemiş; [expr.prim.lambda.closure]/2: gerçekleme, gözlenebilir davranışı değiştirmedikçe türü farklı tanımlayabilir. "Kabaca" ile verilmiş basitleştirme | doğru |
| 4 | 12.1 | "Referansla yakalamak referans veri elemanı demektir"; sarkmanın sebebi referans veri elemanının sarkması | [expr.prim.lambda.capture]/12: referansla yakalananlar için veri elemanı bildirilip bildirilmediği belirtilmemiş; /11 yalnızca kopyalanarak yakalananları veri elemanına çevirir; /13, /16 | gerçekleme |
| 5 | 12.1 | "`operator()` varsayılan olarak `const`'tur" | [expr.prim.lambda.closure]/5: `mutable` yoksa **ve** açık nesne parametresi yoksa `const`; `static` belirteciyle statik üye işlev (C++23). Kısım 12.6 açık nesne parametresi kullanıyor | eksik |
| 6 | 12.1 | "Her lambda ifadesi ayrı bir türdür … bu yüzden `auto` zorunludur" | /1 (benzersiz tür) doğru. Türe `decltype` ile ulaşılabilir. Test: `decltype(f) g = f;` geçerli | eksik |
| 7 | 12.1 | "Hiçbir şey yakalamayan lambdalar, aynı imzalı işlev göstericisine örtülü olarak dönüşür" | [expr.prim.lambda.closure]/8: koşul *lambda-capture*'ın olmaması (genelleştirilmiş olmayan lambda); /9: yakalamasız genelleştirilmiş lambdada dönüşüm işlevi şablonu. Test: `[=](int x){ return x; }` dönüşmüyor | eksik |
| 8 | 12.2 | Cilt I 24.4 atfı | Cilt I 24.4 | doğru |
| 9 | 12.2 | Kod yorumu "const üye işlevde değiştirme: hata" | Kitapta "hata" exception demektir; bilerek hata veren satır "sentaks hatası" diye yazılır | biçim |
| 10 | 12.2 | `mutable` `const`luğu kaldırır; değişiklik kalıcı; dışarıdaki değişken etkilenmez | [expr.prim.lambda.closure]/5; [expr.prim.lambda.capture]/11 | doğru |
| 11 | 12.2 | `[n = 0]` örneği | İlk değerli yakalama Kısım 12.3'te anlatılıyor; atıf yok | biçim |
| 12 | 12.1, 12.2 | "12.2'nin konusu", "12.1'deki anatomiden" | Atıf "Kısım N.M" | biçim |
| 13 | 12.2 | "Referansla yakalamada `mutable` gerekmez. `const` üye işlev, referans türünden veri elemanının *kendisini* değiştirmenizi engeller; gösterdiği nesneyi değiştirmenizi engellemez (bkz. Cilt I Kısım 6.3)" | Sonuç doğru; gerekçe standarda dayanmıyor: [expr.prim.lambda.capture]/11 yalnızca kopyalanarak yakalananları veri elemanına çevirir, referansla yakalanan ad asıl varlığı gösterir (/12–13; Cilt I 24.4 böyle anlatır). Cilt I 6.3 göstericilerle ilgili | düzeltilmeli |
| 14 | 12.2 | "`mutable` bir lambda, `const` bir bağlamda çağrılamaz" | `const` nesnede `const` olmayan üye işlev çağrılamaz. Test: sentaks hatası | doğru |
| 15 | 12.2 | "algoritmalara yüklem olarak geçirirken buna dikkat edin. Standart kütüphane, yüklemlerin durum taşımamasını bekler." | [algorithms.requirements]/9 Not 2: aksi belirtilmedikçe algoritmalar işlev nesnelerini serbestçe kopyalayabilir; kimlik önemliyse `std::reference_wrapper` gibi bir sarmalayıcı. Genel bir "durum taşımamalı" kuralı yok. Test: kopyalanan `mutable` lambdaların durumları ayrı | eksik |
| 16 | 12.3 | İlk değerli yakalama C++14 | `__cpp_init_captures` 201304L (C++14, cppreference); [expr.prim.lambda.capture]/6 | doğru |
| 17 | 12.3 | "İlk değerli yakalama" terim olarak tanıtılmamış; sözlükte yok | *init-capture* | biçim |
| 18 | 12.3 | "`unique_ptr` gibi kopyalanamaz türleri lambdaya sokmanın tek yolu budur" | Referansla yakalama da mümkün; sahipliği kapanış nesnesine taşımanın yolu ilk değerli yakalama. `std::` öneki. Test: `[p]` sentaks hatası, `[p = std::move(p)]` geçerli | eksik |
| 19 | 12.3 | `[n = v.size()] // size_t olarak sakla` | [expr.prim.lambda.capture]/6: `auto n = v.size();` gibi; tür `std::vector<T>::size_type`, gerçeklemeye bağlı ([vector.overview]). Test | gerçekleme |
| 20 | 12.3 | `[*this]` C++17 | `__cpp_capture_star_this` 201603L (C++17); Cilt I 24.3 | doğru |
| 21 | 12.4 | `auto` parametre C++14; `operator()` şablon | `__cpp_generic_lambdas` 201304L; [expr.prim.lambda.closure]/3 | doğru |
| 22 | 12.4 | "Genelleştirilmiş lambda" yalnızca başlıkta; terim tanıtılmamış (sözlük Cilt II 12.4) | [expr.prim.lambda.general]/6: *generic lambda*, açık şablon parametre listeli lambda da dahil | biçim |
| 23 | 12.4 | Kısım 11.5 atfı; `std::visit` örneği | Kısım 11.5 | doğru |
| 24 | 12.4 | `auto&&` ve `std::forward<decltype(x)>(x)`; Kısım 1.2.7 atfı | [temp.deduct.call]/3 (forwarding reference); Kısım 1.2.7 `auto&&`. Test | doğru |
| 25 | 12.4 | Açık şablon parametre listesi C++20 | `__cpp_generic_lambdas` 201707L (C++20); [expr.prim.lambda.closure]/3 | doğru |
| 26 | 12.4 | "Bu yazım, `auto` ile ulaşılamayan tür bilgisine erişim sağlar" | `auto` parametrede de `decltype` ile ulaşılır. Test: `typename std::decay_t<decltype(c)>::value_type` geçerli. Kazanç: türe adıyla erişim ve parametrenin biçimini (`std::vector<T>`) şart koşmak | eksik |
| 27 | 12.5 | "İngilizcede *IIFE* denir" | Sözlük: IIFE = hemen çağrılan lambda; terim tanıtım biçiminde değil | biçim |
| 28 | 12.5 | "Lambda olmadan ya değişkeni `const` yapamazsınız ya da ayrı bir işlev yazmak zorunda kalırsınız" | Tek ifadeye sığan hesaplama koşul işleciyle de `const` değişkene verilebilir (örnekteki de sığar); iddia deyim gerektiren hesaplama için doğru | eksik |
| 29 | 12.6 | "`auto f = ...` ifadesinde `f` henüz tanımlanmamıştır" | [basic.scope.pdecl]/1: ad, bildirimcinin hemen ardından bildirilmiş olur; [dcl.spec.auto.general]/11: türü çıkarılmamış değişkeni adlandırmak sentaks hatası ("auto n = n; // error"). Test | düzeltilmeli |
| 30 | 12.6 | `std::function` "tür silme maliyeti getirir (bkz. Kısım 14)" | Maliyeti standart belirtmez; [func.wrap.func.con]/5, /7: küçük çağrılabilirler için dinamik bellekten kaçınılmalı (önerilen uygulama). Sözlük: *type erasure* çevrilmez (Kısım 14.3) | gerçekleme |
| 31 | 12.6 | `std::function` ile özyineleme kodu | Test: geçerli | doğru |
| 32 | 12.6 | Açık nesne parametresi "bunu maliyetsiz çözer" | Maliyet standartta yok | gerçekleme |
| 33 | 12.6 | `auto fak = [](this auto&& self, int n) { return n <= 1 ? 1 : n * self(n - 1); };` | [dcl.spec.auto.general]/11: dönüş türü ancak bir `return` deyimi görüldükten sonra kullanılabilir; tek `return`'deki `self(n - 1)` çıkarılmamış türü kullanır, çağrıldığında sentaks hatası. Standardın örneği `-> int` yazar ([expr.prim.lambda.closure]/3, Örnek 1). Test: `fak(5)` sentaks hatası; `-> int` ile ya da önce `if (n <= 1) return 1;` ile 120 | düzeltilmeli |
| 34 | 12.6 | "`self`, kapanış nesnesinin kendisidir" | `auto&&` kapanış nesnesine bağlanır | doğru |
| 35 | 12.6 | Standart Notu — C++23 (açık nesne parametresi) | P0847R7; [expr.prim.lambda.closure]/3–5 | doğru |

Testler (`-std=c++23 -pedantic-errors`): `[=](int x){ return x; }` işlev göstericisine
dönüşmüyor; `decltype(f) g = f;` geçerli; `const` kapanış nesnesinde `mutable` lambda
çağrılamıyor; kopyalanan `mutable` lambdanın durumu ayrı; `[p]` ile `std::unique_ptr`
yakalamak sentaks hatası, `[p = std::move(p)]` geçerli; `[n = v.size()]` türü
`std::vector<int>::size_type`; `auto` parametreden `decltype` ile öğe türüne ulaşılıyor;
`auto f = [&](int n) -> int { return n ? f(n - 1) : 0; };` sentaks hatası; dönüş türü
yazılmamış özyinelemeli açık nesne parametreli lambda çağrılınca sentaks hatası, `-> int`
ile ve özyinelemesiz `return` önce gelince 120 döndürüyor; `std::function` çözümü geçerli.
