# Tarama — Cilt II Kısım 14 (Kasım 2026)

Kısım 14'teki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla. 14.0 normatif iddia
içermiyor; deyimlerin adları ve tasarım tavsiyeleri normatif sayılmadı.

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün
iddialar düzeltildi; metinler AI hakem panelinden geçti
(`~/ai-panel/calismalar/2026-11-29_c2-14-tarama`, üç hakem, dört hakem turu; durma kuralı
tur 4'te sağlandı; uzunluk sınırı 1400, tur 4'ten itibaren 1450 (brief v2, kullanıcı
kararı); bitiş kısaltması yapılmadı). Panel ayrıca şunları düzeltti: Nifty Counter'da
ortak sayaç ile çeviri birimi başına yardımcı nesnenin ayrılması, Overloader'da bileşik
tür koşulları ve C++20 ek adayının koşulları, Scope Guard'da `std::FILE`, `Nokta`'ya
`operator==`, boş tabanda en dıştaki katman ve sanal tabanlı katman. Yazar kararıyla
14.7'ye Standart Notu — C++20 kutusu açıldı (C++17: N4659 [namespace.std]/1; C++20:
N4861 [namespace.std]/2; P0551R3). Sözlüğe program-defined type = program tanımlı tür,
user-defined type = kullanıcı tanımlı tür, binary compatibility = ikili uyumluluk.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 14.1 | Dizin tablosunun atıfları (6.6, 6.13, 2.8, 6.5, Cilt I 18.6, Cilt I 13.9) | Başlıklar var. Not: Kısım 6.13 CRTP'nin ayrıntısı için Kısım 14.8'e atıf yapıyor, 14.8 ise CRTP'yi yalnızca karşılaştırıyor (Kısım 6.13'ün sorunu; tarama sonuna) | doğru |
| 2 | 14.2 | Pimpl: `~Myclass(); // tanımı kaynak dosyada olmak ZORUNDA`; başlıkta `= default` yazılırsa `std::unique_ptr` tamamlanmamış türü yok etmeye çalışır ve derlenmez | [unique.ptr.dltr.dflt]/3: `default_delete::operator()` için "Mandates: T is a complete type". [class.base.init]/12: kurucu işlevde her alt nesnenin sonlandırıcı işlevi potansiyel olarak çağrılır; kurucu işlevin tanımı da `Impl` tamamlanmadan derlenmez. Test: başlıkta `= default` sonlandırıcı ve başlıkta tanımlı kurucu, ikisi de derlenmiyor | eksik |
| 3 | 14.2 | "**İkili uyumluluk** korunur: sınıfın boyutu değişmediği için kütüphane güncellenirken kullanıcı kodu yeniden derlenmeyebilir" | İkili uyumluluk standardın konusu değildir; standart ayrı derlenen birimlerin bağlanmasını sınıf düzeninin değişmemesine bağlayan bir güvence vermez | gerçekleme |
| 4 | 14.2 | "Bedeli, her erişimde bir dolaylılık ve bir dinamik bellek ayırmadır" | Dinamik bellek ayırma erişim başına değil nesne başınadır (kurucu işlevde) | biçim |
| 5 | 14.2 | Fast Pimpl; `placement new` (Kısım 17.3) | Kısım 17.3 | doğru |
| 6 | 14.2 | `unique_ptr`, `mutex` (metinde) | `std::` öneki | biçim |
| 7 | 14.2 | "`friend` bildirimi … sınıfın **bütün** `private` bölümünü açar" | [class.friend]/1–2: `private` ve `protected` üyelere erişim. Cilt I 12.16: "`private` ve `protected` bölümüne erişim hakkı" | eksik |
| 8 | 14.2 | Attorney-Client kodu | Test: `Musteri` yalnızca `Vekil` üzerinden `gizli_a`'ya erişiyor | doğru |
| 9 | 14.2 | "Bir işlevi sınıf içinde `friend` olarak **tanımlamak**, onu yalnızca ADL yoluyla bulunabilir hâle getirir" | [dcl.meaning.general]/2.1: `friend` bildirimi ad bağlamaz; [basic.lookup.argdep]/4.2: ADL ilişkili sınıfların `friend` işlevlerini bulur. Ancak aynı işlev isim alanında ayrıca bildirilirse sıradan aramada da bulunur. Test: `friend void g() { }` için `g();` sentaks hatası, `f(S{})` geçerli | eksik |
| 10 | 14.2 | "Kazancı, işlevin isim aramaya hiç katılmamasıdır. Aday listesine girmediği için derleme hızlanır" | ADL de isim aramadır; işlev yalnızca sıradan (nitelenmiş ve nitelenmemiş) aramada bulunmaz. Derleme hızı standardın konusu değildir | düzeltilmeli |
| 11 | 14.2 | Thread-Safe Interface: "bir `public` işlev diğerini çağırdığında aynı kilit iki kez alınmaya çalışılmaz" | Deyim `public` işlevlerin birbirini değil `private` işlevleri çağırmasına dayanır; cümle `public`→`public` çağrıyı da kapsıyor gibi okunuyor. [thread.mutex.requirements.mutex.general]/6: `std::mutex`'i sahibi olan iş parçacığının yeniden kilitlemesi ön koşul ihlalidir, yani tanımsız davranış ([structure.specifications]/3.3). Deyimin gerekçesi bu; metinde söylenmiyor | eksik |
| 12 | 14.2 | `mutable` mutex, `const` üye işlevde kilitleme (Cilt I 12.15) | Cilt I 12.15 | doğru |
| 13 | 14.3 | Type erasure kodu; Kısım 6.13 atfı | Kısım 6.13 | doğru |
| 14 | 14.3 | "`std::function` bu deyimin standart kütüphanedeki uygulamasıdır; `std::any` de öyle" | [func.wrap.func.general]/1: "polymorphic wrappers … can store, copy, and call arbitrary callable objects"; [any.class.general]/1. Standart gerçekleme tekniğini belirtmez, davranış type erasure'dır; Kısım 12.6 da böyle anlatır | doğru |
| 15 | 14.3 | Strategy: "Şablon parametresiyle kurulan biçim derleme zamanında çözülür ve maliyetsizdir; STL kaplarının karşılaştırıcı ve ayırıcı parametreleri bu biçimdedir" | "Maliyetsiz" bir başarım iddiası; standart belirtmez. Kap parametreleri doğru ([unord.req.general]/3, [associative.reqmts]) | gerçekleme |
| 16 | 14.3 | Polymorphic Exception: "taban sınıf referansıyla tutulan bir hata nesnesini yeniden göndermek dilimlenmeye yol açabilir" | [expr.throw]/2: `throw h;` hata nesnesinin türünü işlenenin statik türünden alır, dilimlenir; /3: parametresiz `throw;` var olan hata nesnesini yeniden gönderir, dilimlemez. Deyim, hata işlenmekte değilken (saklanmış referans) gerekir. Test | eksik |
| 17 | 14.4 | Overloader kodu ve "Deyim üç mekanizmayı bir arada kullanır: … ve deduction guide (bkz. Kısım 4.7)" | C++20'den beri toplu türlerde çıkarım adayı ([over.match.class.deduct]/1, "aggregate deduction candidate"); `__cpp_deduction_guides` 201907L. `Overloader` toplu tür olduğundan C++20'de deduction guide gerekmez. Test: deduction guide olmadan `std::visit(Overloader{...}, v)` geçerli | eksik |
| 18 | 14.4 | `using` bildirimiyle paket açma (Kısım 4.5) | `__cpp_variadic_using` 201611L (C++17); Kısım 4.5 | doğru |
| 19 | 14.4 | ADL Fallback: `T`'nin isim alanında `swap` varsa ADL onu bulur, yoksa `std::swap` (Cilt I 16.5) | [basic.lookup.argdep]; Cilt I 16.5. Basitleştirme (ikisi birlikte aday olur, yükleme çözümlemesi seçer) | doğru |
| 20 | 14.4 | Return Type Resolver kodu; Kısım 16.1 | Test: `int x = Olustur{};` ve `std::string s = Olustur{};` geçerli | doğru |
| 21 | 14.5 | Scope Guard kodu ve kullanım örneği `FILE* f = std::fopen(...); ScopeGuard kapat{[&] { std::fclose(f); }};` | `std::fopen` başarısız olursa boş gösterici döndürür; örnek denetlemeden `std::fclose`'a geçiriyor. Örnek anlatılanı yanlış kullanım biçimiyle gösteriyor | düzeltilmeli |
| 22 | 14.5 | Nifty Counter: "Farklı çeviri birimlerindeki statik ömürlü nesnelerin hayata gelme sırası belirtilmemiştir (bkz. Cilt I Kısım 12.14)" | Atıf yanlış: Cilt I 12.14 `static` üyeler; konu Kısım 17.5'te. [basic.start.dynamic]: sıra sorunu yalnızca **dinamik** ilk değer vermededir; statik ilk değer verme önce tamamlanır | eksik |
| 23 | 14.5 | Sayaç sıfırdan bire çıkınca `placement new`, birden sıfıra inince sonlandırıcı işlev elle | Deyimin tarifi; normatif değil | doğru |
| 24 | 14.5 | "`std::cout` ve diğer akım nesneleri bu mekanizmayla kurulmuştur; `<iostream>` başlığını dahil eden her çeviri birimi bir sayaç taşır" | [iostream.objects.overview]/3, /5: `<iostream>`'u dahil etmenin sonucu, sanki başlık statik ömürlü bir `std::ios_base::Init` nesnesi tanımlıyormuş gibidir; nesneler program boyunca yok edilmez. [ios.init]/2: sayaç (`init_cnt`) yalnızca açıklama içindir. Mekanizma "as if" ile tarif edilir | gerçekleme |
| 25 | 14.6 | Exception Dispatcher kodu | Test: `catch (...)` içinden çağrılan işlevde `throw;` hatayı yeniden gönderiyor | doğru |
| 26 | 14.6 | "Parametresiz `throw;` yalnızca `catch` bloğu içinde geçerlidir, ama o blok tarafından **çağrılan** bir işlevin içinde de çalışır" | [expr.throw]/3: işlenmekte olan hatayı yeniden gönderir; /4: işlenmekte olan hata yoksa `std::terminate`. Sözdizimsel bir sınır yok; ölçüt işlenmekte olan bir hatanın varlığıdır. Test: `catch` dışında `throw;` içeren işlev derleniyor, işlenen hata yokken çağrılınca `std::terminate` | düzeltilmeli |
| 27 | 14.7 | "Kendi türünüzü `std::unordered_map` anahtarı yapmak için `std::hash` şablonunun o tür için özelleştirilmesi gerekir"; "kendi türünüz için yapmanız şarttır" | [unord.req.general]/3: kap `Hash` türüyle parametrelidir; `std::hash` yalnızca varsayılandır ([unord.hash]/1). Test: kendi karma türüyle `std::unordered_map<Nokta2, int, K2>` geçerli | eksik |
| 28 | 14.7 | "Bu, standart kütüphane şablonlarının tam özelleştirilmesine izin verilen az sayıdaki durumdan biridir" | [namespace.std]/2: açıkça yasaklanmadıkça, program tanımlı bir türe bağlı olan ve asıl şablonun gereklerini karşılayan özelleştirme her standart sınıf şablonu için eklenebilir; işlev şablonları, üye işlevler ve değişken şablonları için yasak (/3, /4) | düzeltilmeli |
| 29 | 14.7 | `template<> struct std::hash<Nokta>` (nitelenmiş ad, `std` dışında) | [temp.expl.spec]/3: asıl şablonun tanımlanabileceği her kapsamda. Test | doğru |
| 30 | 14.7 | "İkinci gereklilik `operator==`'dır; sırasız kaplar çarpışma durumunda eşitliğe bakar" | [unord.req.general]/5: anahtarların eşdeğerliği `Pred` ile belirlenir (varsayılanı `std::equal_to`, yani `==`); "çarpışma durumunda" bir gerçekleme ayrıntısı. [unord.hash]/5.2: eşit anahtarların karma değerleri eşit olmalı | gerçekleme |
| 31 | 14.7 | Kısım 16.4 `= default` atfı; Cilt I 23.4 atfı | Kısım 16.4; Cilt I 23.4 | doğru |
| 32 | 14.8 | Mixin kodu, `using Taban::Taban;` | Test: geçerli | doğru |
| 33 | 14.8 | CRTP/mixin karşılaştırması; Kısım 6.13 atfı | Kısım 6.13 CRTP'yi tanıtıyor | doğru |
| 34 | 14.8 | "Durumsuz bir sınıfın boyutu sıfır olamaz, ama taban sınıf olarak kullanıldığında derleyicinin ona yer ayırmama izni vardır (bkz. Kısım 6.8). Bu, mixin tekniğinin maliyetsiz olmasının sebebidir." | [intro.object]/8: standart düzenli bir sınıfın veri elemanı olmayan taban alt nesnesi sıfır boyutludur; öteki durumlar gerçeklemeye bağlı (Kısım 6.8 böyle anlatır). Doğrusal mixin zincirinde mixin'ler çoğunlukla türemiş sınıftır, boş taban değil; boş taban kuralı ancak zincirin altındaki sınıf da boşsa devreye girer | düzeltilmeli |
| 35 | 14.8 | "Aynı davranışları composition ile eklemek … her katman için en az bir bayt maliyet getirirdi" | C++20 `[[no_unique_address]]` ile veri elemanı da sıfır boyutlu olabilir; gerçeklemeye bağlı ([dcl.attr.nouniqueaddr], [intro.object]/8; Kısım 6.8 kutusu) | eksik |
| 36 | 14.8 | "Mixin'de eklenen işlevler nesnenin `public` arayüzünde görünür; ilke sınıflarında görünmez" | İlke sınıfı kalıtımla da kullanılabilir (metin "kalıtım zorunlu değildir" diyor); kalıtımla kullanıldığında işlevleri arayüzde görünebilir. Bu örnekteki (veri elemanı olarak) kullanım için doğru | eksik |
| 37 | 14.8 | `std::vector`'ün ayırıcı parametresi ve birleşik kapların karşılaştırıcı parametresi | [associative.reqmts]; Kısım 17.7 | doğru |

Testler (`-std=c++23 -pedantic-errors`): başlıkta `~Myclass() = default;` ve başlıkta
tanımlı kurucu işlev, `Impl` tamamlanmamışken derlenmiyor; `friend void g() { }` için
`g();` sentaks hatası, `friend void f(S) { }` için `f(S{})` geçerli; deduction guide
olmadan `Overloader{...}` ile `std::visit` geçerli; `Olustur` ile `int` ve `std::string`
ilk değer alıyor; `catch` dışında `throw;` içeren işlev derleniyor, `catch` içinden
çağrılınca yeniden gönderiyor, işlenen hata yokken `std::terminate`; `std::hash<Nokta>`
özelleştirmesiyle ve özelleştirme olmadan kendi karma türüyle `std::unordered_map`
geçerli; `throw h;` dilimliyor, `throw;` ve `h.raise()` dilimlemiyor; Attorney-Client ve
mixin örnekleri geçerli.
