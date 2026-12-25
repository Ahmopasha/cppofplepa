# Tam denetim — Cilt I Kısım 18

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-17-18)

`gecisler/cilt-1-temel/kisim-17-18.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 16677480 | cümle | Kısım 17'de kurulan hiyerarşiler, hataların bildirilmesinde de kullanılır: bir hata genellikle bir sınıf nesnesiyle bildirilir ve taban sınıf türünden yakalanabilir. | [except.throw]/1 (nesne geçirilir, türü handler'ı belirler), [except.handle]/3.2 (belirsiz olmayan public taban eşleşir) | doğru |
| 58d9bf22 | cümle | Bu bölüm o mekanizmayı ve etrafında şekillenen kaynak yönetimi ilkesini, RAII'yi ele alıyor. | içerik tanıtımı; RAII'nin açılımı 18.6'da | uygun |
| 0cb30169 | atıf | Cilt I, Kısım 17 | Kısım 17 Kalıtım; hiyerarşi orada kuruluyor | uygun |

## Kısım 18 — Exception Handling

`cilt-1-temel/kisim-18-exception-handling/18-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9e1c9ee3 | atıf | Cilt I, Kısım 18 | Kısım 18'in kendisi | uygun |
| 93e37683 | başlık | Kısım 18 — Exception Handling | Hafif: "exception handling" ne metinde Türkçesiyle tanıtılıyor ne sözlükte var; metin aynı kavrama "hata yönetimi" diyor (18.6, 18.99; Cilt II Kısım 13). Çevrilmeden bırakılan öteki başlık terimleri (concurrency, function overloading) sözlükte kayıtlı. | biçim |

## 18.1 İki yaklaşım

`cilt-1-temel/kisim-18-exception-handling/18-01-iki-yaklasim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5e51307d | cümle | Bir fonksiyon, isteneni yapamadığında bunu çağırana nasıl bildirir? | iddia içermiyor | uygun |
| 76e57bcc | cümle | İki yaklaşım vardır. | iddia içermiyor | uygun |
| be08d606 | cümle | **Hata kodu döndürmek.** Fonksiyon geri dönüş değeriyle veya bir çıkış parametresiyle durumu bildirir. | yaklaşımın tarifi | uygun |
| 3b7c94d8 | cümle | Çağıran kod her çağrıdan sonra denetim yapar. | iddia içermiyor | uygun |
| 5ad94b7b | cümle | **Hata göndermek.** Fonksiyon, sorunu tarif eden bir nesne gönderir ve programın akışı o nesneyi karşılamaya hazır olan yere sıçrar. | [except.pre]/1, [except.throw]/1-2 | doğru |
| 083a247f | cümle | Bu kitap bu nesneye **hata** *(exception)*, nesneyi göndermeye **hata göndermek** *(throw)*, karşılamaya da **yakalamak** *(catch)* der. | terimler sözlükle aynı (exception, throw, catch: Cilt I 18.1) | uygun |
| f534a18d | cümle | «Hata kodu», «sentaks hatası» gibi ifadelerde ise sözcük genel anlamıyla kalır. | sözlükle uyumlu | uygun |
| 185c42c3 | cümle | İkincisinin üstünlüğü, hatanın **oluştuğu yer** ile **ele alınacağı yerin** birbirinden uzak olabilmesidir. | [except.throw]/2, [except.handle]/6 ile uyumlu değerlendirme | uygun |
| ecca4b36 | cümle | Hata kodu yaklaşımında aradaki her katman kodu taşımak zorundadır; hata gönderme yaklaşımında aradaki katmanlar hiçbir şey yapmaz. | karşılaştırma; aradaki katmanların kaynak temizliği 18.5-18.6'da anlatılıyor | uygun |
| e170bd18 | cümle | Ayrıca bazı yerlerde hata kodu döndürmek mümkün değildir: kurucu işlevlerin geri dönüş değeri yoktur, operatör fonksiyonlarının geri dönüş değeri başka bir iş için ayrılmıştır. | Hafif: Bölüm hata kodu yaklaşımını "geri dönüş değeriyle veya bir çıkış parametresiyle" diye tanımlıyor; burada ise yalnızca geri dönüş değeri olmadığı için kurucu işlevde "mümkün değildir" deniyor. Kurucu işlev çıkış parametresi alabilir; standart kütüphanede örneği var: directory_iterator(const path&, error_code&), [fs.dir.itr.members]/2. Geri dönüş değeri bölümü doğru ([class.ctor]). test a.cpp (clang++ ve g++-16, C++20/23) | eksik |
| 08c00070 | başlık | 18.1 İki yaklaşım | iddia içermiyor | uygun |

## 18.2 `try`, `catch`, `throw`

`cilt-1-temel/kisim-18-exception-handling/18-02-try-catch-throw.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6f69e34f | kod | 10 satır, ilki: `try {` | test a.cpp (clang++ ve g++-16, C++20/23); sıralama türemişten tabana, [except.handle]/3-4 | uygun |
| de06c17e | cümle | `throw` ile bir nesne gönderilir: | [expr.throw]/2, [except.throw]/1 | doğru |
| b1a7d3fc | kod | 2 satır, ilki: `if (bolen == 0)` | derlendi; throw std::runtime_error{...} geçerli | uygun |
| 288a4fc0 | cümle | `try` ve `catch` blokları da birer bloktur; blok kapsamı kurallarına tabidirler. | [except.pre]/1 (compound-statement, handler), [basic.scope.block]/1 | doğru |
| 8c0e2d51 | cümle | `try` içinde tanımlanan bir değişkene `catch` içinden erişemezsiniz. | [basic.scope.block]/1: try'ın compound-statement'ı ayrı blok kapsamıdır | doğru |
| 9b5dad21 | cümle | `catch` blokları **yukarıdan aşağıya sırayla** denenir ve ilk uyan çalışır. | [except.handle]/4 | doğru |
| 2116d8b4 | cümle | Bu yüzden taban sınıf türünden yakalayan blok **en sona** yazılmalıdır; başa yazarsanız türemiş sınıflar için yazdığınız bloklara hiç sıra gelmez. | [except.handle]/4 ve Not 2 (belirsiz olmayan public tabandan sonra yazılan türemiş handler'a sıra gelmez); catch(...) varsa o yine de en sonda olmalı ([except.handle]/5), sonraki cümleler söylüyor | doğru |
| f1e15001 | cümle | `catch (...)` yazımı, türünden bağımsız olarak her şeyi yakalar. | [except.handle]/5 | doğru |
| 90ce069d | cümle | Yalnızca en sonda kullanılır. | [except.handle]/5: "shall be the last handler"; başka yerde sentaks hatası (test cl.cpp, iki derleyici) | doğru |
| 42afe052 | başlık | 18.2 `try`, `catch`, `throw` | iddia içermiyor | uygun |

## 18.3 Değerle gönder, referansla yakala

`cilt-1-temel/kisim-18-exception-handling/18-03-degerle-gonder-referansla-yakala.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3a3feefb | cümle | Bu bölümün en çok tekrarlanması gereken kuralı: | iddia içermiyor | uygun |
| 9cbce58e | cümle | **`throw by value, catch by reference`.** | öğüt; gerekçeleri aşağıda veriliyor | uygun |
| 702d12c0 | cümle | **Gönderirken geçici nesne kullanın.** `throw`'un gönderdiği, `catch` bloğunun yakaladığı nesneye **hata nesnesi** *(exception object)* denir; Kısım 18.1'de «hata» dediğimiz nesne budur. | [except.throw]/3, [expr.throw]/2; CWG2711 ve CWG2854 (hata nesnesinin depolaması) tanımı değiştirmiyor | doğru |
| 881b769c | cümle | İsimlendirilmiş bir nesne gönderirseniz `throw` ondan ayrı bir hata nesnesi oluşturur; bu da geçerlidir, ama geçici nesne yazmak hem kısa hem açıktır: | Hafif: "throw ondan ayrı bir hata nesnesi oluşturur" her zaman doğru değil. İşlenen, en içteki try bloğunun dışına taşmayan, volatile olmayan otomatik ömürlü bir nesnenin adıysa (parametre değilse) kopyalama/taşıma atlanıp nesne doğrudan hata nesnesinin yerinde kurulabilir: [class.copy.elision]/1.2 (n4861 ve n4950). Ayrı nesne garanti değil, olağan durum. | eksik |
| 6c6a895c | kod | 1 satır, ilki: `throw std::runtime_error{"mesaj"};      // doğru` | iddia içermiyor | uygun |
| ecdfee97 | cümle | **Yakalarken `const` referans kullanın**, sınıf türünün kendisini değil: | öğüt; gerekçe sonraki cümlelerde | uygun |
| 314f75d8 | kod | 2 satır, ilki: `catch (const std::exception& ex)        // doğru` | "yanlış" sentaks hatası değil, kaçınılacak yazım anlamında; açıklaması altında. test a.cpp (clang++ ve g++-16, C++20/23) | uygun |
| 8a2f1835 | cümle | İkinci yazımda yakalanan hata nesnesi kopyalanır. | [except.handle]/14 (n4861'de /15): parametre hata nesnesinden copy-initialize edilir; yalnızca tür aynıysa ve anlam değişmiyorsa [class.copy.elision]/1.4 atlamaya izin verir | doğru |
| a9b0be28 | cümle | Standart hata sınıflarının kopyalayan kurucu işlevi hata göndermez, ama kendi yazdığınız bir hata sınıfınınki gönderebilir; bu kopyalama sırasında hata çıkarsa program `std::terminate` ile sonlanır. | [exception]/2 (exception'dan türeyen standart sınıfların kopyalayanı noexcept), [except.throw]/7 ve örneği, [except.terminate]/1.1; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| d36491f5 | cümle | Daha önemlisi, türemiş sınıf türünden bir hata taban sınıf türünden bir parametreyle yakalanırsa parametreye yalnızca taban sınıf kısmı kopyalanır, yani **dilimlenir** (Kısım 17.9); bu parametre üzerinden yapılan sanal fonksiyon çağrıları türemiş sınıfın sürümünü çalıştırmaz. | [except.handle]/14.1 (n4861'de /15.1), [class.virtual]; test a.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 6a3ce028 | atıf | Cilt I, Kısım 18.1 | 18.1 «hata» terimini tanıtıyor | uygun |
| 0525b88e | atıf | Cilt I, Kısım 17.9 | 17.9 dilimlenmeyi anlatıyor | uygun |
| 867963eb | başlık | 18.3 Değerle gönder, referansla yakala | hata nesnesi (exception object) sözlükte: Cilt I 18.3 | uygun |

## 18.4 Standart hata sınıfları

`cilt-1-temel/kisim-18-exception-handling/18-04-standart-hata-siniflari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ffcbb3fa | cümle | Standardın kütüphane fonksiyonları için yazdığı hatalar `std::exception` sınıfından türeyen sınıflardandır. | [exception]/1, [res.on.exception.handling]/1 | doğru |
| a464e60f | cümle | Bu sayede `std::exception` türüne referans alan tek bir `catch` bloğu bunların hepsini yakalayabilir; standartta hangi hataları gönderebileceği yazılmamış fonksiyonların hatalarının türü ise gerçeklemeye bağlıdır. | [except.handle]/3.2; [res.on.exception.handling]/4: Throws paragrafı olmayan, hata gönderebilen fonksiyonlar gerçeklemeye bağlı hata gönderebilir, standart sınıflardan türemesi yalnızca öneri | doğru |
| f3cddd44 | cümle | (Sizin türlerinizin işlemlerinden çıkan hatalar ise `std::exception`'dan türemek zorunda değildir.) | [except.throw]/1, [func.wrap.func.inv]/2 (hedefin gönderdiği hata olduğu gibi çıkar) | doğru |
| d3b8c84d | cümle | Aşağıda bu hiyerarşinin bir kısmı var: | iddia içermiyor | uygun |
| 0e3af7cf | kod | 19 satır, ilki: `std::exception` | taban ilişkileri [std.exceptions], [futures.future.error], [syserr.syserr.overview]/2, [ios.failure], [bad.alloc], [bad.cast], [bad.typeid], [func.wrap.badcall], [util.smartptr.weak.bad], [bad.exception]; açıklamalar [std.exceptions]/2-3; test a.cpp (clang++ ve g++-16, C++20/23) | uygun |
| 156cd846 | cümle | Ağaçtaki bazı sınıflar dilin ya da kütüphanenin belirli bir olanağına bağlıdır. | iddia içermiyor | uygun |
| 8f504640 | cümle | `std::bad_alloc`, örneğin bir `new` ifadesi bellek ayıramadığında gönderilir (`new (std::nothrow)` ise `nullptr` döndürür; Kısım 15.4). | [bad.alloc]/1, [expr.new] (ayırma fonksiyonu null döndürürse new ifadesi null), [new.delete.single]/7-9 | doğru |
| 2c7af257 | cümle | `std::bad_cast`, referans türüne yapılan bir `dynamic_cast` başarısız olduğunda (Kısım 19.2); `std::bad_typeid`, `typeid` işleneni çok biçimli bir sınıf türünü (Kısım 17.6) gösteren null bir göstericiye `*` uygulanarak elde edildiğinde (Kısım 19.3) gönderilir. | [expr.dynamic.cast]/9, [expr.typeid]/3 (n4861'de /2); test a.cpp (clang++ ve g++-16, C++20/23) | doğru |
| fa07e454 | cümle | `std::system_error`, bir hata koduyla ilişkili hata durumlarını bildirir. | [syserr.syserr.overview]/1 | doğru |
| 2eec1886 | cümle | Giriş çıkış akımları, işlemlerde saptadıkları hataları varsayılan olarak hata göndererek bildirmez; bu biçimde ayarlandıklarında gönderdikleri hataların tabanı `std::ios_base::failure`'dır ve bu sınıf `std::system_error`'dan türer. | [iostate.flags]/4 , [basic.ios.cons] init() sonrası exceptions() == goodbit, [ios.failure]/1 ve sınıf bildirimi (system_error'dan türer); test a.cpp (clang++ ve g++-16, C++20/23). Akım tamponunun gönderdiği yabancı hata badbit maskesiyle olduğu gibi yeniden gönderilir ([istream.formatted.reqmts]/1); cümle akımın saptadığı hatalarla sınırlı olduğundan standardın ifadesiyle uyuşuyor | doğru |
| 0bacb9ba | cümle | `std::bad_weak_ptr`, süresi dolmuş bir `std::weak_ptr` (Kısım 25.4) `std::shared_ptr`'ın kurucu işlevine verildiğinde gönderilir; `std::weak_ptr`'ın `lock()` fonksiyonu ise hata göndermez. | [util.smartptr.weak.bad]/1, [util.smartptr.shared.const] (Throws: r.expired() ise bad_weak_ptr), [util.smartptr.weak.obs]/3 (lock noexcept); test a.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 5e58b8fe | cümle | `std::bad_function_call`, hedefi olmayan bir `std::function` nesnesi çağrıldığında gönderilir (Kısım 32.2). | [func.wrap.badcall]/1, [func.wrap.func.inv]/2; test a.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 2658947c | cümle | `std::future_error` ve `std::bad_exception` Cilt II'deki olanaklara bağlıdır: `std::future_error`, `std::future` ve `std::promise` ile ilgili hataları bildirir (Cilt II, Kısım 15.5); `std::bad_exception`, `std::current_exception` işlenen hata nesnesini kopyalarken hata çıkar ve bu hata da döndürülemezse kullanılır (Cilt II, Kısım 13.4). | [futures.future.error], [bad.exception]/1, [propagation]/8 | doğru |
| 4064647e | cümle | `std::exception` sınıfının `what()` üye fonksiyonu, hatayı açıklayan bir yazı döndürür. | Hafif: [exception]/5'e göre std::exception::what() gerçeklemeye bağlı bir yazı döndürür; bad_alloc, bad_cast, bad_typeid ve bad_function_call için de böyledir. Cümle içeriğin hatayı açıkladığını koşulsuz söylüyor, gerçeklemeye bağlı olduğu bölümde hiç geçmiyor (Kısım 30.2'deki kod yorumunda ve 19.3'te name() için söyleniyor). Metni programcının verdiği sınıflarda (runtime_error, logic_error) sorun yok. | eksik |
| d8e54e96 | cümle | Sanal bir fonksiyondur; kendi hata sınıflarınızda geçersiz kılabilirsiniz. | Hafif: what() noexcept bir sanal fonksiyondur; geçersiz kılan bildirim de noexcept olmak zorundadır, değilse sentaks hatası ([exception], [except.spec]/4). 17.6'daki tanım (aynı isim, parametre listesi, niteleyiciler) ile yazan okurun `const char* what() const override` bildirimi derlenmez (test w.cpp, iki derleyici, C++20/23); koşul ne burada ne Cilt I'in başka yerinde söyleniyor (Cilt II 13.3). | eksik |
| 26c487c4 | cümle | Kendi hata sınıfınızı yazarken bu hiyerarşiden türetin: | öğüt | uygun |
| 3c11deb7 | kod | 4 satır, ilki: `class VeritabaniHatasi : public std::runtime_error {` | [class.inhctor.init], [namespace.udecl]; test a.cpp (clang++ ve g++-16, C++20/23) | uygun |
| bbc1209c | cümle | `using` bildirimi taban sınıfın kurucu işlevlerini kullanılabilir yapar (Kısım 17.12). | [namespace.udecl], [class.inhctor.init]/1; 17.12 anlatıyor | doğru |
| 7237d90b | cümle | Türetme sayesinde sizin hatanız da `catch (const std::exception&)` ile yakalanabilir hâle gelir. | [except.handle]/3.2; test a.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 59551f0c | cümle | Yerleşik türden değerleri (`int`, `const char*`) göndermek mümkündür ama yapılmamalıdır; bunlar `std::exception`'dan türemediği için `catch (const std::exception&)` bloğu onları yakalamaz ve `what()` ile açıklama alınamaz. | [except.throw]/1 örneği (const char*), [except.handle]/3; test a.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 90324c35 | atıf | Cilt I, Kısım 15.4 | 15.4 new ve new (std::nothrow) davranışını anlatıyor | uygun |
| 3b5b82c7 | atıf | Cilt I, Kısım 19.2 | 19.2 referans biçiminde std::bad_cast'i anlatıyor | uygun |
| 3973036e | atıf | Cilt I, Kısım 17.6 | 17.6 çok biçimli sınıfı tanımlıyor | uygun |
| 6a732f66 | atıf | Cilt I, Kısım 19.3 | 19.3 typeid'i ve typeid(*s)'i anlatıyor; null gösterici durumu yalnızca bu cümlede yazılı | uygun |
| be742a78 | atıf | Cilt I, Kısım 25.4 | 25.4 std::weak_ptr ve lock() | uygun |
| 72785a74 | atıf | Cilt I, Kısım 32.2 | 32.2 boş std::function'ı ve bad_function_call'ı anlatıyor | uygun |
| 3b23ceac | atıf | Cilt II, Kısım 15.5 | 15.5 std::future ve std::promise'i anlatıyor | uygun |
| 93d726a6 | atıf | Cilt II, Kısım 13.4 | 13.4 std::current_exception'ı anlatıyor | uygun |
| b1380333 | atıf | Cilt I, Kısım 17.12 | 17.12 kalıtımla alınan kurucu işlevler | uygun |
| 26189bb4 | başlık | 18.4 Standart hata sınıfları | iddia içermiyor | uygun |

## 18.5 Yığının geri sarılması

`cilt-1-temel/kisim-18-exception-handling/18-05-yiginin-geri-sarilmasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 54d5ff74 | cümle | Bir hata gönderildiğinde, programın akışı uygun `catch` bloğuna sıçrar. | [except.throw]/2; uygun blok yoksa e1880d5e | doğru |
| 2ff2a732 | cümle | Bu sıçrama sırasında, o `catch` bloğunun bağlı olduğu `try` bloğuna girildikten sonra hayata gelmiş ve henüz yok edilmemiş **otomatik ömürlü nesnelerin sonlandırıcı işlevleri çalıştırılır.** | [except.ctor]/2 (n4861 ve n4950) | doğru |
| c4b9b372 | cümle | Buna **yığının geri sarılması** *(stack unwinding)* denir. | [except.ctor]/1; sözlük: Cilt I 18.5 | doğru |
| e1880d5e | cümle | Uygun bir `catch` bloğu bulunamazsa `std::terminate` çağrılır; o durumda yığının geri sarılıp sarılmayacağı gerçeklemeye bağlıdır. | [except.handle]/9, [except.terminate]/2 | doğru |
| 85011e2c | kod | 6 satır, ilki: `void f()` | [except.ctor]/2; hata yukarıda yakalanıyorsa s yok edilir, yakalanmama durumu bir üstteki cümlede | uygun |
| 9757d795 | cümle | Bu mekanizma, hata durumunda kaynakların serbest bırakılmasını **otomatik** hâle getirir. | iddia içermiyor | uygun |
| 314979dc | cümle | Ama yalnızca sonlandırıcı işlevi olan nesneler için. | sonraki cümle açıyor | uygun |
| d1c03503 | cümle | Çıplak `new` ile ayırdığınız bellek serbest bırakılmaz: | [except.ctor]/2 yalnızca nesneleri yok eder; new ile alınan bellek [basic.stc.dynamic] gereği delete'e kadar kalır | doğru |
| e57b4785 | kod | 6 satır, ilki: `void f()` | g()'den hata çıkarsa delete çalışmaz; doğru | uygun |
| 5df862b7 | başlık | 18.5 Yığının geri sarılması | yığının geri sarılması (stack unwinding) sözlükte | uygun |

## 18.6 Asıl cevap: RAII

`cilt-1-temel/kisim-18-exception-handling/18-06-asil-cevap-raii.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 894c9a8e | cümle | Yukarıdaki sorunun çözümü, her `new`'in yanına `try`/`catch` yazmak değildir. | iddia içermiyor | uygun |
| 94f3479f | cümle | Çözüm, kaynağı bir nesnenin sonlandırıcı işlevine bağlamaktır. | iddia içermiyor | uygun |
| 53591776 | cümle | **RAII** *(Resource Acquisition Is Initialization)*: kaynak, bir nesnenin kurucu işlevinde edinilir ve sonlandırıcı işlevinde bırakılır. | yerleşik tanım (standartta terim olarak geçmez); [except.ctor]/2 ile uyumlu | uygun |
| dd0fdb23 | cümle | Nesnenin ömrü bittiğinde — normal yoldan da, yığın geri sarılarak da — kaynak serbest kalır. | [stmt.jump]/2 Not 1, [except.ctor]/2 | doğru |
| f4e363eb | kod | 5 satır, ilki: `void f()` | [except.ctor]/2, [unique.ptr.single.dtor]; hata yakalanmazsa geri sarılma gerçeklemeye bağlı (18.5) | uygun |
| a643f48e | cümle | Bu, Kısım 13.9'daki Rule of Zero ile aynı fikrin başka bir yüzüdür. | 13.9 ile uyumlu | uygun |
| a5065525 | cümle | `std::string`, `std::vector` ve akıllı göstericiler zaten RAII uygular; siz de kaynak yönetirken aynısını yapmalısınız. | iddia içermiyor | uygun |
| fa984000 | cümle | **C++'ta hata yönetiminin temeli `try`/`catch` değil, RAII'dir.** `try`/`catch`, hataya *müdahale edeceğiniz* yerde kullanılır; kaynak temizliği için değil. | yazar görüşü, açık | uygun |
| adadd4bf | atıf | Cilt I, Kısım 13.9 | 13.9 Rule of Zero | uygun |
| e671c1f8 | başlık | 18.6 Asıl cevap: RAII | RAII açılımıyla tanıtılmış, sözlükte | uygun |

## 18.7 Nerede yakalamalı

`cilt-1-temel/kisim-18-exception-handling/18-07-nerede-yakalamali.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 549fc1c6 | cümle | Hatayı, **müdahale edebileceğiniz** yerde yakalayın. | öğüt | uygun |
| 46dbf3b4 | cümle | Müdahale edemeyecekseniz yakalamayın; bırakın üst katmana gitsin. | öğüt; 18.10'daki "main içinde yakalayın" önerisi kaynak temizliği için, çelişmiyor | uygun |
| c7449e97 | cümle | Yakaladıktan sonra seçenekleriniz şunlardır: sorunu çözüp devam etmek, kullanıcıya bildirmek, günlüğe yazıp aynı hatayı yeniden göndermek, veya farklı bir hata nesnesine çevirip göndermek. | seçenek listesi; hepsi dilde mümkün | uygun |
| 8f1ec8e2 | kod | 4 satır, ilki: `catch (const std::exception& ex) {` | [expr.throw]/3; yorum doğru, test b.cpp (clang++ ve g++-16, C++20/23) | uygun |
| 60ad1128 | cümle | Tek başına `throw;` yazımı, o an yakalanmış ve işlenmekte olan hatayı yeniden gönderir; yeni bir nesne oluşturulmaz. | [expr.throw]/3: var olan hata nesnesi yeniden etkinleşir, yeni nesne oluşturulmaz; test b.cpp (clang++ ve g++-16, C++20/23) (aynı adres) | doğru |
| a80ef5a3 | cümle | Genellikle `catch` bloğunun içinde yazılır, ama oradan çağrılan bir fonksiyonda da kullanılabilir. | [expr.throw]/3 (currently handled exception; yer koşulu yok), [except.handle]/7-8; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| f211f5db | cümle | İşlenmekte olan bir hata yokken çalışırsa `std::terminate` çağrılır. | [expr.throw]/4, [except.terminate]/1.8; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| beca5410 | cümle | `throw ex;` yazarsanız kopyalama olur ve dilimlenme riski doğar. | [expr.throw]/2 (statik tür), [except.throw]/3; catch parametresinde kopyalama atlanamaz ([class.copy.elision]/1.2); test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 39c6ef96 | cümle | Farklı bir hata nesnesine çevirirken asıl hatayı da saklamanın yolu Cilt II, Kısım 13.6'dadır. | iddia içermiyor | uygun |
| 69cf7c15 | atıf | Cilt II, Kısım 13.6 | 13.6 nested_exception, asıl hatayı yeni hatanın içinde saklamayı anlatıyor | uygun |
| 1a360b5b | başlık | 18.7 Nerede yakalamalı | iddia içermiyor | uygun |

## 18.8 Sonlandırıcı işlevler hata göndermemeli

`cilt-1-temel/kisim-18-exception-handling/18-08-sonlandirici-islevler-hata-gondermemeli.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 564aa064 | cümle | Yığın geri sarılırken bir sonlandırıcı işlev hata gönderirse, ortada aynı anda iki hata olur ve program `std::terminate` çağrısıyla sonlanır. | Hafif: Koşul iki hatanın aynı anda bulunması değil, geri sarmanın çağırdığı sonlandırıcıdan hatayla çıkılmasıdır ([except.throw]/7 ve Not 5, [except.terminate]/1.4). Sonlandırıcının içinde gönderilip yine içinde yakalanan hatada iki yakalanmamış hata bir arada bulunur ve program sürer ([except.uncaught]/1; test: uncaught_exceptions() 2 verdi, std::terminate çağrılmadı). Cümledeki gerekçe bunu da kapsıyor; 18.10 aynı durumu "dışına hata çıkması" diye doğru söylüyor. | eksik |
| d5253371 | cümle | Bu yüzden sonlandırıcı işlevler C++11'den itibaren **örtülü olarak `noexcept`**'tir; `noexcept(false)` yazılırsa (fonksiyonun hata gönderebileceğini açıkça bildirir; Cilt II, Kısım 13) ya da bir veri elemanının veya taban sınıfın sonlandırıcısı hata gönderebilirse bu geçerli olmaz. | [except.spec]/8 (n4861 ve n4950 aynı); C++11: n3337 [class.dtor]/3, [except.spec]/14, N3204; gerekçe (geri sarılırken sonlanma) N3166; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 5759e145 | cümle | `noexcept` bir fonksiyondan hata dışarı çıkarsa `std::terminate` çağrılır. | [except.spec]/5, [except.terminate]/1.3; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 4acb5785 | cümle | Gövdede hata gönderebilecek bir iş yapıyorsanız, onu sonlandırıcı işlevin içinde yakalayıp yutmanız gerekir. | [except.spec]/5, [except.terminate]/1.4; noexcept(false) seçeneği bir önceki cümlede | doğru |
| 302b4571 | not | Standart Notu — C++11 | Sürüm doğru: n3337 [class.dtor]/3, [diff.cpp03.special] ([class.dtor] maddesi), N3204, CWG1147. Kutuda önerge numarası ve "Neden değişti" satırı yok | doğru |
| 66440924 | cümle | **C++11 öncesi:** Hata gönderebileceği belirtilmemiş bir sonlandırıcı da hata gönderebilirdi; gönderdiği hata (yığın geri sarılırken değilse) çağırana yayılırdı. | n3337 [diff.cpp03.special], CWG1147 (önceden noexcept(false) sayılırdı), N3166 (yalnızca geri sarılırken sonlanma) | doğru |
| 2d0927ac | cümle | **C++11 ile:** Böyle bir sonlandırıcı, yukarıdaki koşullar dışında örtülü olarak `noexcept`'tir; hata dışarı çıkarsa `std::terminate` çağrılır. | n3337 [class.dtor]/3 ve [except.spec]/14; n4950 [except.spec]/5 ve /8 | doğru |
| e50c1d69 | cümle | `noexcept` anahtar sözcüğü, bir fonksiyonun hata göndermeyeceğini bildirir: | [except.spec]/1-2; dışarı çıkarsa ne olacağı 5759e145'te | doğru |
| d794ac9a | kod | 1 satır, ilki: `void f() noexcept;` | iddia içermiyor | uygun |
| d8447dea | cümle | Taşıyan fonksiyonlarda `noexcept` bildiriminin performans üzerindeki belirleyici rolü Cilt II, Kısım 2.6'da anlatılıyor. | Cilt II 2.6 ile uyumlu (std::vector yer değiştirirken) | uygun |
| b1cea1a2 | atıf | Cilt II, Kısım 13 | 13.2 noexcept belirtecinin koşullu biçimini anlatıyor | uygun |
| 0cf46811 | atıf | Cilt II, Kısım 2.6 | 2.6 noexcept ve taşıma | uygun |
| ea669d76 | başlık | 18.8 Sonlandırıcı işlevler hata göndermemeli | iddia içermiyor | uygun |

## 18.9 Kurucu işlevde hata

`cilt-1-temel/kisim-18-exception-handling/18-09-kurucu-islevde-hata.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1efea480 | cümle | Kurucu işlev hata gönderirse nesne **hayata gelmemiş sayılır** ve sonlandırıcı işlevi çağrılmaz. | [basic.life]/1.2, [except.ctor]/3; devreden kurucu işlev ayrımı 380ed3f9'da; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 8832a8d3 | cümle | Ancak o ana kadar hayata gelmiş taban sınıf kısımlarının ve veri elemanlarının sonlandırıcı işlevleri çalıştırılır. | [except.ctor]/3 (n4861 ve n4950; CWG2601 yalnızca izlenen alt nesneleri netleştiriyor); test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 380ed3f9 | cümle | Devreden kurucu işlevin gövdesinden hata ile çıkılırsa durum farklıdır (Kısım 12.12). | [except.ctor]/4; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 1f81da48 | cümle | Sonuç: veri elemanlarınız RAII uyguluyorsa, kurucu işlevde hata oluşsa bile kaynak sızmaz. | [except.ctor]/3 | doğru |
| ee670233 | cümle | Çıplak kaynak tutuyorsanız sızar. | [except.ctor]/3: yalnızca alt nesnelerin sonlandırıcısı çalışır, nesneninki çalışmaz | doğru |
| c131194f | cümle | Bu, Rule of Zero'yu tercih etmenin bir sebebi daha. | 13.9 ile uyumlu | uygun |
| 7068ebdc | atıf | Cilt I, Kısım 12.12 | 12.12 gövdeden hatayla çıkışta sonlandırıcının çağrıldığını anlatıyor | uygun |
| 21aa58a0 | başlık | 18.9 Kurucu işlevde hata | iddia içermiyor | uygun |

## 18.10 `std::terminate` ve `std::set_terminate`

`cilt-1-temel/kisim-18-exception-handling/18-10-std-terminate-ve-std-set-terminate.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ae0dcd96 | cümle | Bazı durumlarda dil `std::terminate`'i çağırır. | [except.terminate]/1-2 | doğru |
| bf334f56 | cümle | Bunların bir kısmını önceki bölümlerde gördünüz: gönderilen hata için uygun bir `catch` bloğu bulunamaması (Kısım 18.5), hata nesnesini değerle yakalayan bir `catch` parametresine kopyalayan fonksiyonun dışına hata çıkması (Kısım 18.3), işlenmekte olan bir hata yokken `throw;` ifadesinin çalıştırılması (Kısım 18.7), yığın geri sarılırken yok edilen bir nesnenin sonlandırıcı işlevinin dışına hata çıkması (Kısım 18.8), `noexcept` bir fonksiyonun dışına hata çıkması (Kısım 18.8). | [except.terminate]/1.1, 1.2, 1.3, 1.4, 1.8; atıf yapılan bölümlerin hepsinde ilgili durum yazılı; test b.cpp (clang++ ve g++-16, C++20/23) | doğru |
| 1df401f9 | cümle | `std::terminate` geri dönmez. | [terminate]: [[noreturn]] void terminate() noexcept | doğru |
| 86ae7654 | cümle | Yaptığı iş, olağan durumda o anda geçerli olan *terminate handler* fonksiyonunu çağırmaktır. | [terminate]/1 (n4861'de /2) | doğru |
| 17c84a27 | cümle | Varsayılan *terminate handler*, sonlandırıcı işlevleri çalıştırmadan programı sonlandıran `std::abort`'u çağırır. | [terminate.handler]/3, [support.start.term]/5 | doğru |
| 9d35e729 | cümle | `<exception>` başlığındaki `std::set_terminate`, parametresiz ve `void` döndüren bir fonksiyonun adresini alır (Kısım 4.3), onu *terminate handler* yapar ve öncekini döndürür: | [terminate.handler], [set.terminate]/1-2 (n4861'de /1, /3), [support.exception] | doğru |
| 4ad560da | kod | 14 satır, ilki: `#include <cstdlib>` | derlendi ve çalıştırıldı: son_islem çağrıldı, program abort ile sonlandı (iki derleyici, C++20/23) | uygun |
| 134b23ba | cümle | Dönen değeri saklayıp daha sonra yeniden `std::set_terminate`'e verirseniz önceki *terminate handler*'a dönersiniz; önceki varsayılan olansa bu, varsayılana dönmek demektir. | [set.terminate]/1-2, [terminate.handler]/3 | doğru |
| 3bff29b9 | cümle | `std::set_terminate` bir hata gönderilmiş ve henüz işi bitmemişken çağrıldıysa `std::terminate`'in hangi *terminate handler*'ı çağıracağını standart belirtmez. | [terminate]/1 (n4861'de /2): "unspecified ... if an exception is active during a call to set_terminate" | doğru |
| 96573541 | cümle | Kendi *terminate handler*'ınız programı sonlandırmalıdır; geri dönerse davranış tanımsızdır. | [terminate.handler]/2 (Required behavior), [res.on.functions]/2.2 | doğru |
| f6ba39c9 | cümle | **Uygun bir `catch` bloğu bulunamazsa yığının geri sarılıp sarılmayacağı gerçeklemeye bağlıdır (Kısım 18.5); sarılmazsa yerel RAII nesnelerinin sonlandırıcı işlevleri çalışmaz ve tuttukları kaynaklar bırakılmayabilir.** | [except.handle]/9, [except.terminate]/2 | doğru |
| 6a7e982f | cümle | Kaynakların bırakılmasını güvenceye almak için hatayı yakalayın (örneğin `main` içinde; Kısım 18.7); yakalanan hatada yığın `catch` bloğuna kadar geri sarılır (Kısım 18.6). | Hafif: iddia doğru ([except.handle]/7 notu ve /9, [except.ctor]/1-2), ama "yığın catch bloğuna kadar geri sarılır" için gösterilen 18.6 RAII bölümüdür ve bunu anlatmaz, yalnızca sonucuna değinir; anlatım 18.5'te (Yığının geri sarılması). Aynı bölümdeki önceki paragraf bu konu için 18.5'i gösteriyor. | biçim |
| 8c4e1282 | atıf | Cilt I, Kısım 18.5 | 18.5 eşleşme bulunamaması ve gerçeklemeye bağlı geri sarılmayı anlatıyor | uygun |
| a309ce1b | atıf | Cilt I, Kısım 18.3 | 18.3 değerle yakalamada kopyalama hatasını anlatıyor | uygun |
| 8d208b1c | atıf | Cilt I, Kısım 18.7 | 18.7 throw; kuralını ve nerede yakalanacağını anlatıyor (main örneği orada geçmiyor) | uygun |
| 0bee09bd | atıf | Cilt I, Kısım 18.8 | 18.8 iki durumu da anlatıyor | uygun |
| c5a47915 | atıf | Cilt I, Kısım 4.3 | 4.3 fonksiyon isminin fonksiyon göstericisine dönüşmesini anlatıyor | uygun |
| d22825d7 | atıf | Cilt I, Kısım 18.6 | Hafif: "yakalanan hatada yığın catch bloğuna kadar geri sarılır (Kısım 18.6)" deniyor; bu kural 18.5'te (Yığının geri sarılması) anlatılıyor. 18.6 RAII'yi anlatıyor, geri sarılmaya yalnızca değiniyor. | sorun |
| 1160a56a | başlık | 18.10 `std::terminate` ve `std::set_terminate` | Hafif: bölümün tanıttığı ve baştan sona kullandığı *terminate handler* terimi sözlükte yok; çevrilmeden bırakılan öteki terimler "çevrilmedi" diye kayıtlı (BAKIM.md, Terimler). | biçim |

## 18.11 `assert`

`cilt-1-temel/kisim-18-exception-handling/18-11-assert.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 87693cce | cümle | Çalışma zamanında karşılaşılan sorunlar iki türlüdür. | sınıflandırma; [std.exceptions]/1 ile uyumlu | uygun |
| f00358ad | cümle | Açılacak dosyanın bulunamaması, doğru yazılmış bir programın da başına gelir; hata göndermek öncelikle bu durum içindir. | görüş; [std.exceptions]/3 ile uyumlu | uygun |
| 796b7b99 | cümle | Bir fonksiyonun, kabul etmediği bir argümanla çağrılması ise bir programlama hatasıdır; çözümü hata gönderip yakalamak değil, kodu düzeltmektir. | tasarım görüşü; standardın logic_error tarifiyle ([std.exceptions]/2, önlenebilir program hatası) çelişmiyor | uygun |
| df02e8af | cümle | Programlama hatalarını geliştirirken bulmak için `<cassert>` başlığındaki `assert` makrosu kullanılır. | [assertions]/1, [cassert.syn] | doğru |
| 03f2f061 | cümle | Ona, doğru olması gereken koşul verilir: | iddia içermiyor | uygun |
| 64c3304a | kod | 9 satır, ilki: `#include <cassert>` | derlendi, çalıştırıldı; boş vector'de abort. test as.cpp, NDEBUG'lı ve NDEBUG'sız (clang++ ve g++-16, C++20/23) | uygun |
| 2f1e14a2 | cümle | Koşul `true` ise `assert` bir şey yapmaz. | C11 7.2.1.1/2 ([cassert.syn]/1 içeriği C'ye bırakır; [cassert.syn] ISO/IEC 9899:2018 7.2'yi gösterir); test as.cpp, NDEBUG'lı ve NDEBUG'sız (clang++ ve g++-16, C++20/23) | doğru |
| 835f6036 | cümle | `false` ise standart hata akımına koşulun metnini, dosyanın adını, satır numarasını ve fonksiyonun adını yazar, sonra `std::abort`'u çağırır (Kısım 18.10); yazının biçimi gerçeklemeye bağlıdır. | C11 7.2.1.1/2: argümanın metni, dosya, satır, fonksiyon adı; biçim implementation-defined; ardından abort | doğru |
| cd9134a7 | cümle | Hata gönderilmez: `assert`'in durdurduğu program bir `catch` bloğunda sürdürülemez ve sonlandırıcı işlevler çalışmaz. | [support.start.term]/5, C11 7.2.1.1/2; test as.cpp, NDEBUG'lı ve NDEBUG'sız (clang++ ve g++-16, C++20/23) | doğru |
| f4b77541 | cümle | **`NDEBUG` makrosu `assert`'leri kapatır.** `<cassert>`'in dahil edildiği yerde `NDEBUG` tanımlıysa `assert(kosul)` hiçbir iş yapmayan `((void)0)` ifadesine açılır; koşul hesaplanmaz. | C11 7.2/1: #define assert(ignore) ((void)0), her dahil edişte yeniden tanımlanır; [cassert.syn]/1; test as.cpp, NDEBUG'lı ve NDEBUG'sız (clang++ ve g++-16, C++20/23) | doğru |
| 7308ba46 | cümle | Böylece kullanıcıya verilecek sürümde denetimin maliyeti kalmaz. | önceki cümledeki NDEBUG koşuluna bağlı | uygun |
| 391161a0 | cümle | Bunun iki sonucu vardır. | iddia içermiyor | uygun |
| 59349ef4 | cümle | Koşulun yan etkisi olmamalıdır: | gerekçe f4b77541'de | uygun |
| 4314f5d4 | kod | 5 satır, ilki: `int say(int& sayac)` | yorum doğru: NDEBUG ile sayac artmadı. test as.cpp, NDEBUG'lı ve NDEBUG'sız (clang++ ve g++-16, C++20/23) | uygun |
| c333871e | cümle | Ayrıca kullanıcıdan ya da dosyadan gelen verinin denetimi `assert`'e bırakılmaz; o denetim her sürümde gerekir. | öğüt; NDEBUG kuralından çıkıyor | uygun |
| f91a0425 | cümle | Yalnızca bir `assert` koşulunda kullanılan değişken, `NDEBUG` tanımlıyken hiç kullanılmamış olur. | C11 7.2/1; [dcl.attr.unused]/5 örneği | doğru |
| 31d61dc9 | cümle | Derleyicinin bunun için uyarı vermesi istenmiyorsa değişken `[[maybe_unused]]` ile bildirilir (Kısım 31.1). | [dcl.attr.unused]/4-5 (örnek doğrudan assert ile); n4861 ve n4950 | doğru |
| 0f42b26a | cümle | Koşul derleme zamanında biliniyorsa `assert` yerine `static_assert` kullanılır: koşul sağlanmıyorsa program derlenmez (Cilt II, Kısım 5.6). | [dcl.pre]/10 (n4861'de /6): koşul true değilse program ill-formed; n4950'deki şablon tanımı istisnası (CWG2518) somutlaştırılmamış şablonlarla ilgili, bu cümleyi yanıltıcı kılmıyor | doğru |
| 4c236857 | atıf | Cilt I, Kısım 18.10 | 18.10 std::abort'u anlatıyor | uygun |
| 7d24477b | atıf | Cilt I, Kısım 31.1 | 31.1 [[maybe_unused]]'ı anlatıyor | uygun |
| 1af9af96 | atıf | Cilt II, Kısım 5.6 | Cilt II 5.6 static_assert | uygun |
| 23e541d0 | başlık | 18.11 `assert` | iddia içermiyor | uygun |

## Geçiş (18.99)

`cilt-1-temel/kisim-18-exception-handling/18-99-cilt-ii-ye-gecis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5d33c0d8 | cümle | **Cilt II'ye geçiş** Buraya kadarki bilgi, hata yönetimini doğru kullanarak kod yazmaya yeter. | iddia içermiyor | uygun |
| 87b54cf8 | cümle | Bir fonksiyonun hata durumunda ne vaat ettiği, `noexcept` belirteciyle operatörünün ayrımı, hatanın iş parçacığı sınırını aşması ve kurucu işlevin ilk değer verme listesindeki hatalar için: **Cilt II, Kısım 13.** | konular Cilt II 13.1, 13.2, 13.4 ve 13.5'te var | uygun |
| 37d6e9c2 | cümle | Hata yönetimi deyimleri için: | "deyim" burada idiom anlamında; Cilt I'in öteki geçiş kutularındaki kullanımla aynı | uygun |
| 2b62aedf | cümle | **Cilt II, Kısım 14.** | iddia içermiyor | uygun |
| 423eb934 | atıf | Cilt II, Kısım 13 | 13.1, 13.2, 13.4, 13.5 | uygun |
| b3c84e71 | atıf | Cilt II, Kısım 14 | 14.6 Hata yönetimi deyimleri | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 3 — 564aa064: sonlandırıcının içinde yakalanan hata programı sonlandırmaz

```cpp
#include <iostream>

struct S {
    ~S() { try { throw 1; } catch (int) { } }      // dışına hata çıkmıyor
};

int main()
{
    try { S s; throw 2; }
    catch (int i) { std::cout << i; }      // 2
}
```

### Test 1 — d8e54e96: `what()` geçersiz kılınırken `noexcept` yazılmalıdır

```cpp
#include <exception>

struct IyiHata : std::exception {
    const char* what() const noexcept override { return "iyi"; }
};
struct KotuHata : std::exception {
    const char* what() const override { return "kotu"; }      // sentaks hatası
};
```

### Test 2 — e170bd18: kurucu işlev çıkış parametresiyle hata bildirebilir

```cpp
#include <system_error>

struct Dosya {
    Dosya(const char* ad, std::error_code& hata) noexcept
    {
        if (!ad) hata = std::make_error_code(std::errc::invalid_argument);
    }
};
void dene() { std::error_code hata; Dosya d{nullptr, hata}; }
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 2eec1886 | Giriş çıkış akımları, işlemlerde saptadıkları hataları varsayılan olarak hata göndererek bildirmez; bu biçimde ayarlandıklarında gönderdikleri hataların tabanı `std::ios_base::failure`'dır ve bu sınıf `std::system_error`'dan türer. |  doğru |
| 0f42b26a | Koşul derleme zamanında biliniyorsa `assert` yerine `static_assert` kullanılır: koşul sağlanmıyorsa program derlenmez (Cilt II, Kısım 5.6). |  doğru |
| 7237d90b | Türetme sayesinde sizin hatanız da `catch (const std::exception&)` ile yakalanabilir hâle gelir. |  doğru |
| 0bacb9ba | `std::bad_weak_ptr`, süresi dolmuş bir `std::weak_ptr` (Kısım 25.4) `std::shared_ptr`'ın kurucu işlevine verildiğinde gönderilir; `std::weak_ptr`'ın `lock()` fonksiyonu ise hata göndermez. |  doğru |
| c4b9b372 | Buna **yığının geri sarılması** *(stack unwinding)* denir. |  doğru |
| f4b77541 | **`NDEBUG` makrosu `assert`'leri kapatır.** `<cassert>`'in dahil edildiği yerde `NDEBUG` tanımlıysa `assert(kosul)` hiçbir iş yapmayan `((void)0)` ifadesine açılır; koşul hesaplanmaz. |  doğru |
| 86ae7654 | Yaptığı iş, olağan durumda o anda geçerli olan *terminate handler* fonksiyonunu çağırmaktır. |  doğru |
| 6a7e982f | Kaynakların bırakılmasını güvenceye almak için hatayı yakalayın (örneğin `main` içinde; Kısım 18.7); yakalanan hatada yığın `catch` bloğuna kadar geri sarılır (Kısım 18.6). |  biçim |
| 702d12c0 | **Gönderirken geçici nesne kullanın.** `throw`'un gönderdiği, `catch` bloğunun yakaladığı nesneye **hata nesnesi** *(exception object)* denir; Kısım 18.1'de «hata» dediğimiz nesne budur. |  doğru |
| ffcbb3fa | Standardın kütüphane fonksiyonları için yazdığı hatalar `std::exception` sınıfından türeyen sınıflardandır. |  doğru |

10 iddianın 10'unda içerik doğru çıktı. Yalnızca 6a7e982f'nin atfı yanlış (18.6 yerine 18.5);
bunu ilk denetim atfın kendi satırına zaten yazmıştı (d22825d7). Kural gereği kalan
59 "doğru" da yeniden denetlendi: iki hafif eksik daha çıktı (564aa064 ve 4064647e).

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-18.md`'deki 21 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 4 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
