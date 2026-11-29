# Tarama — Cilt II Kısım 13 (Kasım 2026)

Kısım 13'teki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla; C++14 metni N4140. 13.0
normatif iddia içermiyor.

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün
iddialar düzeltildi; metinler AI hakem panelinden geçti
(`~/ai-panel/calismalar/2026-11-29_c2-13-tarama`, üç hakem, iki hakem turu; durma kuralı
tur 2'de sağlandı; uzunluk sınırı 750; bitiş kısaltması yapılmadı). Panel ayrıca şunları
düzeltti: operanddaki `throw` ifadesi, yığının kısmen geri sarılması
([except.terminate]/2), `std::rethrow_exception`'ın boş değer ön koşulu ([propagation]/9),
işlev `try` bloğunun gövdeyi de kapsaması. Sözlüğe nothrow guarantee = hata göndermeme
garantisi, potentially-throwing expression = hata gönderebilen ifade, function-try-block =
işlev `try` bloğu.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 13.1 | Cilt I Kısım 18 atfı | Cilt I Kısım 18 (hata yönetimi) | doğru |
| 2 | 13.1 | "Dört seviye vardır"; temel ve güçlü garanti tanımları | Standart bu seviyeleri adlandırmaz; kütüphane güçlü garantiyi "there are no effects" diye yazar ([vector.modifiers]/2, [vector.capacity]/4). Kavram olarak doğru; sözlük: basic / strong guarantee = temel / güçlü garanti (Cilt II 13.1) | doğru |
| 3 | 13.1 | "**`noexcept` garantisi.** İşlev hiç hata göndermez." | Garanti ile dil belirteci aynı ad altında karışıyor: belirteç taşımayan işlev de bu garantiyi verebilir (C kütüphanesi işlevleri, [res.on.exception.handling]/2); terim tanıtım biçiminde değil | biçim |
| 4 | 13.1 | "Garanti yok … kabul edilebilir değildir" | Tavsiye; normatif değil | doğru |
| 5 | 13.1 | "`vector`, yeniden yer ayırırken güçlü garanti vermek zorunda olduğu için, taşıyan kurucu işlevi yalnızca `noexcept` ise kullanır" | [vector.capacity]/4, /9, /16, [vector.modifiers]/2: güçlü garanti `reserve`, sona tek öğe ekleme, `resize` ve `shrink_to_fit` gibi işlemlerde; tür kopyalanamıyorsa hata gönderebilen taşıyan kurucu kullanılır ve garanti yoktur (Kısım 2.6 böyle anlatır). `std::` öneki. Test: kopyalanabilen türde `noexcept` olmayan taşıyan kurucuyla `reserve` kopyalıyor, `noexcept` ile taşıyor; kopyalanamayan türde taşıyor | eksik |
| 6 | 13.1 | "Cilt II Kısım 2.6", "Cilt II Kısım 2.8" | Aynı ciltte atıf "Kısım N.M" | biçim |
| 7 | 13.1 | Güçlü garanti geçici kopya ve takas; copy-and-swap | Kısım 2.8 | doğru |
| 8 | 13.2 | "**Belirteç**, işlevin hata göndermeyeceğini bildirir" | [except.spec]/1: işlevin **dışına** hata ile çıkılamayacağını bildirir; içeride gönderilip yakalanan hata serbest. Test: `noexcept` işlev içinde `throw 1` ve `catch (int)` sorunsuz | eksik |
| 9 | 13.2 | "Koşullu biçimi, başka bir ifadenin `noexcept`liğine bağlar"; örnek `void g(T t) noexcept(std::is_nothrow_copy_constructible_v<T>)` | [except.spec]/2: koşul `bool`'a bağlamsal dönüştürülen bir sabit ifade; bir ifadenin `noexcept`liği ancak `noexcept` operatörüyle sorulur. Örnek anlatılanı göstermiyor: parametrenin kopyalanması çağıran işlevin bağlamında yapılır ([expr.call]/6), `g`'nin belirtecinin kapsamında değildir. Test: kopyalayan kurucusu hata gönderen türle `noexcept` işlev çağrısındaki hata çağıranda yakalanıyor; `noexcept(noexcept(a.swap(b)))` örneği geçerli | eksik |
| 10 | 13.2 | **Operatör** derleme zamanında `bool` üretir | [expr.unary.noexcept]/2: `bool` türünden prvalue; Not 1: tamsayı sabit ifadesi | doğru |
| 11 | 13.2 | Operatör "bir ifadenin hata gönderip göndermeyeceğini … sorgular" | [expr.unary.noexcept]/3: ifade *potentially-throwing* değilse `true`; karar bildirimlerdeki belirteçlere göre verilir ([except.spec]/6), ifadenin gerçekte hata gönderip göndermediğine bakılmaz. Test: tanımı olmayan `void g();` için `noexcept(g())` `false` | eksik |
| 12 | 13.2 | Operatör ifadeyi çalıştırmaz; değerlendirilmeyen bağlam; Kısım 5.5 atfı | [expr.unary.noexcept]/1: *unevaluated operand*. Kısım 5.5. Test: `noexcept(artir())` sayacı artırmıyor | doğru |
| 13 | 13.2 | "`noexcept` bildirilmiş bir işlev yine de hata gönderirse, yakalanmaz; `std::terminate` çağrılır" | [except.spec]/5: uygun yakalayıcı aranırken işlevin en dış bloğuna ulaşılırsa `std::terminate`; işlev içinde yakalanabilir. [except.terminate]/2: yığının geri sarılıp sarılmadığı gerçeklemeye bağlı. Test | eksik |
| 14 | 13.3 | Geçersiz kılmada `noexcept` eklenebilir, kaldırılamaz; kod | [except.spec]/4 (Örnek 2). Test: `Der2` sentaks hatası | doğru |
| 15 | 13.3 | "Sebep, Cilt II Kısım 6.3'teki ilkeyle aynıdır: çağıran kod taban sınıfın sözleşmesine güvenir" | Kısım 6.3 statik/dinamik tür ayrımını anlatır; "sözleşme" ilkesi orada yok. İlgili bağ: `noexcept` sorusu statik türdeki bildirime göre cevaplanır, gövde dinamik türe göre seçilir ([expr.unary.noexcept]/3, [except.spec]/6.1). Test: `Base2* p` için `noexcept(p->g(1))` `false`, gövde `noexcept` olsa da | düzeltilmeli |
| 16 | 13.3 | Kutu: "C++17 öncesi: `noexcept` bir işlevin türünün parçası değildi" | N4140 [except.spec]/13: "An exception-specification is not considered part of a function's type." | doğru |
| 17 | 13.3 | Kutu: "İşlev göstericilerine atamada denetlenmezdi" | N4140 [except.spec]/5: işlev göstericilerine atama ve ilk değer vermede hedef, kaynağın izin verdiği hataların hepsine izin vermeli. Test (`-std=c++14`): `void (*p)() throw() = a;` sentaks hatası | düzeltilmeli |
| 18 | 13.3 | Kutu: "C++17 ile: `noexcept` işlev türünün parçası oldu; `void(*)() noexcept` ile `void(*)()` farklı türler" | P0012R1; `__cpp_noexcept_function_type` 201510L (C++17, cppreference); [conv.fctptr]/1: `noexcept` işlev göstericisi `noexcept` olmayana dönüşür, tersi yok. Test | doğru |
| 19 | 13.3 | Kutu: "C++17 ile … geçersiz kılmada yukarıdaki kural uygulanır" | Kural C++17'den önce de vardı: N4140 [except.spec]/5. C++17 değişikliği değil | düzeltilmeli |
| 20 | 13.3 | Kutu, Neden değişti: "Taşıma semantiğinin `noexcept`e bağımlı hâle gelmesi … gerekli kıldı" | P0012R1 *Introduction*: belirtecin türün parçası olmaması tür sisteminde boşluklara yol açıyordu (CWG 92, 1946, 2010; `void (**pp)() throw() = &p;` hata değildi); taşıma semantiği anılmıyor | düzeltilmeli |
| 21 | 13.4 | `std::exception_ptr` C++11 | cppreference: since C++11; [propagation] | doğru |
| 22 | 13.4 | Kod örneği | Test: `std::current_exception`, `std::rethrow_exception`, `std::make_exception_ptr` birlikte çalışıyor | doğru |
| 23 | 13.4 | "`std::current_exception` … işlenmekte olan hatayı bir nesnede tutar" | [propagation]/8: işlenmekte olan hatayı **ya da kopyasını** gösteren bir `std::exception_ptr` döndürür (hangisi belirtilmemiş); işlenen hata yoksa boş. Test: `catch` dışında boş | eksik |
| 24 | 13.4 | `std::rethrow_exception` yeniden gönderir; `std::make_exception_ptr` hata nesnesinden üretir | [propagation]/10–11 | doğru |
| 25 | 13.4 | `exception_ptr` (iki yerde) | `std::` öneki | biçim |
| 26 | 13.4 | "Bir iş parçacığında oluşan hata, diğerine sıçramaz" | [thread.thread.constr]/5: iş parçacığına verilen işlevden yakalanmadan çıkan hatada `std::terminate` | doğru |
| 27 | 13.4 | "`std::future` mekanizması hatayı `exception_ptr` olarak taşır ve `get()` çağrıldığında yeniden gönderir (bkz. Kısım 15)" | [futures.state]/1: paylaşılan durumun sonucu bir değer ya da bir hata olabilir; saklama biçimi belirtilmez. `std::promise::set_exception` hatayı `std::exception_ptr` olarak alır ([futures.promise]); `get()` saklanan hatayı gönderir ([futures.unique.future]/19). Atıf Kısım 15.5 | gerçekleme |
| 28 | 13.5 | "Kurucu işlevin **ilk değer verme listesinde** oluşan hatayı yakalamanın tek yoludur" | [except.pre]/4: işlev `try` bloğu kurucu işlevde alt nesnelerin ilk değer almasının tamamını kapsar (liste dışında, sınıf içi ilk değer ve varsayılan kurucuyla alınan ilk değer dahil) | eksik |
| 29 | 13.5 | Sıradan `try` bloğu listeyi kapsamaz; kod örneği | [except.pre]/4. Kod denetimi geçiyor | doğru |
| 30 | 13.5 | Kurucu işlevin `catch` bloğu hatayı yutamaz; normal biterse yeniden gönderilir | [except.handle]/13 (sonlandırıcı işlevde de); /12: kurucu işlevin işlev `try` bloğunun yakalayıcısında `return` sentaks hatası. Test: yeniden gönderiliyor; `return;` sentaks hatası | doğru |
| 31 | 13.5 | Gerekçe: nesne hayata gelmemiştir; Cilt I Kısım 18.9 atfı | Cilt I 18.9: kurucu işlev hata gönderirse nesne hayata gelmemiş sayılır | doğru |
| 32 | 13.5 | Hatayı dönüştürmek ya da günlüğe yazmak için uygundur | Test: yakalayıcıda başka bir hata göndermek geçerli | doğru |

Testler (`-std=c++23 -pedantic-errors`): `Der2` sentaks hatası; `noexcept(f())` `true`,
tanımsız `void g();` için `false`, `noexcept(artir())` sayacı değiştirmiyor; `noexcept`
işlevin içinde gönderilip yakalanan hata sorunsuz, dışına çıkan hata `std::terminate`;
`void (*p)() noexcept = a;` sentaks hatası, `void (*q)() = b;` geçerli, iki gösterici türü
farklı; `-std=c++14` ile `void (*p)() throw() = a;` sentaks hatası; `std::exception_ptr`
örneği çalışıyor, `catch` dışında `std::current_exception()` boş; işlev `try` bloğunda
`catch` bloğu sonunda hata yeniden gönderiliyor, `catch` bloğunda `return;` sentaks
hatası, `catch` bloğunda başka hata göndermek geçerli; parametre kopyalanırken gönderilen
hata `noexcept` işlevi çağıranda yakalanıyor; `reserve` kopyalanabilen türde `noexcept`
olmayan taşıyan kurucuyla kopyalıyor, `noexcept` olanla ve kopyalanamayan türde taşıyor;
`noexcept(noexcept(a.swap(b)))` geçerli; `Base2* p` üzerinden `noexcept(p->g(1))` `false`.
