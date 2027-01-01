# Tam denetim — Cilt II Kısım 13

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-12-13)

`gecisler/cilt-2-ileri/kisim-12-13.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65568104 | cümle | Kısım 2.6'da `noexcept`'in, bir kabın elemanlarını taşıyıp taşımayacağını belirlediği görülmüştü. | [vector.capacity]/4, [vector.modifiers]/2; Kısım 2.6 kuralı kopyalanabilen türler ve güçlü garanti veren işlemler için aynen söylüyor; geçiş onun özeti. | doğru |
| 8b2cae60 | cümle | Hata göndermeme garantisi, bir fonksiyonun hata karşısında verebileceği garantilerden yalnızca biridir. | Kısım 13.1'deki dört seviye; cppreference 'Exception safety'. | doğru |
| e49705b7 | atıf | Cilt II, Kısım 2.6 | 02-06: noexcept ve std::vector'ün taşıma/kopyalama seçimi anlatılıyor. | uygun |

## Kısım 13 — İleri Hata Yönetimi

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 08b01e26 | atıf | Cilt II, Kısım 13 | Kısım başlığı var. | uygun |
| bf367850 | başlık | Kısım 13 — İleri Hata Yönetimi | Başlık ve üst bilgi uyumlu. | uygun |

## 13.1 Garanti seviyeleri

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-01-garanti-seviyeleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 666e47ca | cümle | Cilt I Kısım 18'de hatanın nasıl gönderilip yakalandığı anlatılmıştı. | Cilt I Kısım 18 hata gönderme ve yakalamayı anlatıyor. | uygun |
| c7e418f1 | cümle | Bu bölümün konusu, bir fonksiyonun hata durumunda **ne vaat ettiğidir.** | Tanıtım cümlesi, iddia yok. | uygun |
| f63fba42 | cümle | Dört seviye vardır ve zayıftan güçlüye sıralanır. | cppreference 'Exception safety': genel kabul gören dört seviye, her biri bir öncekinin üst kümesi. Standart metni bu adları tanımlamaz; metin de standarda mal etmiyor. | doğru |
| 95576032 | cümle | **Garanti yok.** Hata durumunda kaynak sızabilir, nesne tutarsız kalabilir. | cppreference 'No exception guarantee': kaynak sızıntısı, bozulmuş değişmezler olabilir. | doğru |
| 4bc1ed6e | cümle | Kabul edilebilir değildir; bu düzeydeki kod düzeltilmelidir. | Öğüt. | uygun |
| b79cc7c9 | cümle | **Temel garanti** *(basic guarantee)*. | Terim sözlükle aynı: temel garanti (basic guarantee). | uygun |
| c45a1d91 | cümle | Kaynak sızıntısı yoktur ve programın durumu geçerlidir. | cppreference 'Basic exception guarantee': program geçerli durumda, kaynak sızmaz, değişmezler korunur. | doğru |
| ad7d4261 | cümle | Ama hangi duruma geçildiği belirtilmemiştir; nesne değişmiş olabilir. | Temel garanti yalnızca geçerli durum vaat eder; hangi durum olduğunu söylemez (aynı kaynak). | doğru |
| 49ebb30b | cümle | **Güçlü garanti** *(strong guarantee)*. | Terim sözlükle aynı: güçlü garanti (strong guarantee). | uygun |
| c4079473 | cümle | Temel garantinin üzerine şunu ekler: hata oluşursa program, işlem hiç başlamamış gibi **eski durumuna döner.** | cppreference 'Strong exception guarantee': durum çağrıdan hemen önceki hâline döner; seviyeler birbirinin üst kümesi. Standarttaki karşılığı 'there are no effects' ([vector.capacity]/4). | doğru |
| 8ef843bf | cümle | İşlem ya tamamen yapılır ya hiç yapılmaz. | c4079473 ile aynı dayanak; hata yolunda etkisizlik. | doğru |
| aab49a0b | cümle | **Hata göndermeme garantisi** *(nothrow guarantee)*. | Terim sözlükle aynı: hata göndermeme garantisi (nothrow guarantee). | uygun |
| d0cbb191 | cümle | Fonksiyondan hata ile çıkılmaz. | cppreference 'Nothrow exception guarantee'; standarttaki tanım [except.spec]/1 ('cannot exit via an exception'). | doğru |
| 161c5ecb | cümle | Dilde bunu bildirmenin yolu `noexcept` belirtecidir (Kısım 13.2); ama garanti belirtece bağlı değildir, belirteç taşımayan bir fonksiyon da bu garantiyi verebilir. | [except.spec]/1-3: belirtim noexcept-specifier ile açıkça ya da örtülü verilir; belirteçsiz fonksiyon hata göndermiyor olabilir (kütüphanede 'Throws: Nothing' belirtimleri, ör. [vector.modifiers]/4). Kısım 13.2 atfı yerinde. | doğru |
| 9902548f | cümle | Kısım 2.6'daki `std::vector` örneği bu sıralamanın somut uygulamasıydı: `reserve` ve sona tek öğe ekleme gibi işlemlerde `std::vector` güçlü garanti verir; tek istisna aşağıdadır. | [vector.capacity]/4 (reserve), [vector.modifiers]/2 (sona tek öğe): 'no effects'; tek istisna Cpp17CopyInsertable olmayan türün taşıyan kurucusunun gönderdiği hata. N4861 ile aynı. | doğru |
| f7b47155 | cümle | Bu yüzden yer değiştirirken, tür kopyalanabiliyorsa taşıyan kurucu işlevi yalnızca `noexcept` ise kullanır, değilse kopyalar; tür kopyalanamıyorsa hata gönderebilen taşıyan kurucu işlevi de kullanır, ama o durumda güçlü garanti yoktur. | [vector.capacity]/4, [vector.modifiers]/2. Test (iki derleyici): hata gönderebilen taşıması olan kopyalanabilir tür kopyalandı, noexcept olan taşındı; yalnızca taşınabilen türde taşıma hata gönderince eski öğeler bozuldu. | doğru |
| 3e14483a | cümle | Güçlü garanti bedava değildir; genellikle geçici bir kopya oluşturup başarı hâlinde takas etmeyi gerektirir. | 'Genellikle' ile sınırlı tasarım gözlemi. | uygun |
| 9c4082de | cümle | Kısım 2.8'deki copy-and-swap deyimi tam olarak bu düzeni kurar. | 02-08: parametre kopyalanır, sonra noexcept swap; metin güçlü garantinin böyle sağlandığını söylüyor. | doğru |
| ee049783 | cümle | Her fonksiyon için **hangi garantiyi verdiğinizi belgeleyin.** | Öğüt. | uygun |
| c646bdce | cümle | Belgelenmemiş bir garanti, çağıran kod tarafından varsayılamaz. | Öğüt; belgelenmemiş garantiye dayanılmaz. | uygun |
| b1e5bfb8 | atıf | Cilt I, Kısım 18 | Cilt I Kısım 18: Exception Handling. | uygun |
| 4cbb9ffa | atıf | Cilt II, Kısım 13.2 | 13-02 noexcept belirtecini anlatıyor. | uygun |
| 365a44bb | atıf | Cilt II, Kısım 2.6 | 02-06 std::vector örneğini anlatıyor. | uygun |
| 21f6b6f0 | atıf | Cilt II, Kısım 2.8 | 02-08 Copy-and-Swap deyimi. | uygun |
| ae1a73d7 | başlık | 13.1 Garanti seviyeleri | Terimler İngilizcesiyle tanıtılmış, üçü de sözlükte Cilt II 13.1 ile kayıtlı. | uygun |

## 13.2 `noexcept` belirteci ve operatörü

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-02-noexcept-belirteci-ve-operatoru.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f90434b2 | cümle | İkisi ayrı şeylerdir ve aynı anahtar sözcükle yazılırlar. | [except.spec]/1 (noexcept-specifier) ve [expr.unary.noexcept]/1 (noexcept-expression) ayrı sözdizimleridir. | doğru |
| b4c26388 | cümle | **Belirteç**, fonksiyonun dışına hata ile çıkılmayacağını bildirir. | [except.spec]/1. | doğru |
| c429491f | cümle | Fonksiyonun içinde gönderilip yine içinde yakalanan hata bu taahhüdü bozmaz. | [except.spec]/5: std::terminate yalnızca arama fonksiyonun en dış bloğuna ulaşırsa çağrılır. Test: içeride yakalanan hata sorunsuz. | doğru |
| c303a5c1 | kod | 1 satır, ilki: `void f() noexcept;` | [except.spec]/2; derlendi. | uygun |
| f25648c5 | cümle | Koşullu biçimi, `bool` türüne dönüşen bir sabit ifade alır; ifade `true` ise fonksiyon `noexcept`'tir. | [except.spec]/2: bool türüne bağlamsal dönüştürülen sabit ifade; değer true ise belirtim hata göndermez. Dönüşüm daraltıcı olamaz (noexcept(2) hata, Örnek 1); cümle bunu söylemiyor ama yanıltmıyor. | doğru |
| d35bcec4 | cümle | Koşul çoğu zaman aşağıdaki operatörle yazılır; operanda gövdedeki ifade elle konur: bu ifade bir **hata gönderebilen ifade** *(potentially-throwing expression)* değilse fonksiyon da `noexcept` olur. | [expr.unary.noexcept]/3, [except.spec]/2 ve /6. Terim sözlükte: hata gönderebilen ifade. | doğru |
| fe7cae35 | cümle | Koşulun gövdeyle uyumu denetlenmez. | [except.spec]/5 Not 1: gerçekleme, noexcept fonksiyondan hata çıkabilir diye kodu reddedemez. | doğru |
| edb5089d | kod | 5 satır, ilki: `template<typename T>` | Test: swap noexcept ise takas noexcept, değilse değil; iki derleyicide derlendi. | uygun |
| 01ac0214 | cümle | **Operatör**, bir ifadenin hata gönderebilen bir ifade olup olmadığını derleme zamanında sorgular: ifade hata gönderebilen bir ifade değilse `true`, öyleyse `false` üretir. | [expr.unary.noexcept]/2-3, CWG 2792 (DR) ile aynı anlam; sonuç tamsayı sabit ifadesi. | doğru |
| d08dd01b | cümle | Cevap gövdelere bakılarak değil bildirimlere göre verilir: `noexcept` bildirilmemiş sıradan bir fonksiyonun çağrısı, fonksiyon gerçekte hiç hata göndermese de `false` verir. | [except.spec]/6.1-6.2 ve /3: ölçüt çağrılan fonksiyonun hata belirtimi; 'sıradan' sözcüğü sonlandırıcı, deallocation ve ilk bildiriminde default fonksiyonları dışarıda bırakıyor. static_assert ile sınandı. | doğru |
| b8f3c57b | cümle | Operandın kendisinin ya da bir alt ifadesinin bir `throw` ifadesi, çalışma zamanında denetlenen ve referansa dönüştüren bir `dynamic_cast` ya da çok biçimli bir sınıfın göstericisiyle yazılmış bir `typeid(*p)` olması da sonucu `false` yapar. | [except.spec]/6.3-6.6 ve [intro.execution]/3-4; static_assert ile olumlu ve olumsuz hâller iki derleyicide sınandı. | doğru |
| daca0423 | kod | 3 satır, ilki: `void g();` | static_assert'ler iki derleyicide geçti; f bağlamı önceki bloktan. | uygun |
| f934b695 | cümle | Operatör ifadeyi **çalıştırmaz**; operandı, `sizeof`'unki gibi, değerlendirilmeyen bir bağlamdır (bkz. Kısım 5.5). | [expr.unary.noexcept]/1, [expr.context]/1: noexcept ve sizeof operandları unevaluated operand'dır. | doğru |
| 722ced6c | cümle | `noexcept` bildirilmiş bir fonksiyondan yine de hata ile çıkılmaya çalışılırsa, yani uygun `catch` bloğu aranırken fonksiyonun en dış bloğuna ulaşılırsa, `std::terminate` çağrılır; `std::terminate` çağrılmadan önce yığının tamamen mi, kısmen mi geri sarıldığı, yoksa hiç mi geri sarılmadığı gerçeklemeye bağlıdır. | [except.spec]/5, [except.terminate]/1.3 ve /2: tamamen, kısmen ya da hiç; implementation-defined. N4861 ile aynı. | doğru |
| b92e343a | cümle | Belirteç bir dilek değil, bir taahhüttür. | Yargı cümlesi, önceki cümleyle uyumlu. | uygun |
| 2c631f9c | not | Standart Notu — C++17 | N3337/N4140 [except.spec], [except.unexpected], [depr.except.spec]; N4659 [except.spec]/2; N4861 [diff.cpp17.except]; P0003R5. Alt cümleler ayrı denetlendi. | doğru |
| 30b9715b | cümle | **C++17 öncesi:** Bir fonksiyonun gönderebileceği hataların türleri `void f() throw(std::out_of_range, std::runtime_error);` biçiminde yazılabiliyordu; buna | N4140 [except.spec]/1: dynamic-exception-specification throw(type-id-list). | doğru |
| f2eeb635 | cümle | **dinamik hata belirtimi** *(dynamic exception specification)* denirdi. | N4140 [except.spec]/1; terim sözlükte. | doğru |
| c4e91b3a | cümle | `throw()` hiçbir hatanın gönderilmeyeceğini bildirirdi. | N4140 [except.spec]: throw() hiçbir hataya izin vermez; belirtim non-throwing sayılır. | doğru |
| 7d5d2431 | cümle | Fonksiyondan, listedeki türlerden ya da onlardan türetilmiş bir türden olmayan bir hata çıkarsa `std::unexpected` fonksiyonu çağrılırdı; o da başka bir fonksiyon belirtilmemişse `std::terminate`'i çağırırdı. | N3337 [except.spec]/8-9: izin ölçütü T türünde handler eşleşmesi, türetilmiş tür de geçer (Örnek: X, Z); [except.unexpected]/1-2 ve [unexpected.handler]: varsayılan işleyici std::terminate'i çağırır. | doğru |
| a5b3602b | cümle | Bu yazım C++11'den itibaren artık önerilmiyordu. | N3337 D.4 [depr.except.spec]/1 ve N4140 D.4: deprecated. | doğru |
| 6b6efad4 | cümle | **C++17 ile:** Dinamik hata belirtimi ve `std::unexpected` fonksiyonu kaldırıldı. | P0003R5; N4659'da [except.unexpected] yok, unexpected [zombie.names]'te; dilbilgisinde yalnızca throw() kaldı. | doğru |
| a377e43e | cümle | Yalnızca `throw()`, `noexcept` ile aynı anlamda kaldı; o da C++20'de kaldırıldı. | N4659 [except.spec]/2: throw() deprecated, noexcept(true) ile eşdeğer; N4861 [diff.cpp17.except]: throw() kaldırıldı. | doğru |
| 43c1706f | cümle | Eski koddaki `throw()` yerine `noexcept` yazılır; tür listesi olan belirtim ise silinir, çünkü o fonksiyon hata gönderebilir. | N4861 [diff.cpp17.except]: throw() yerine noexcept; P0003R5 'Compatibility Concerns': boş olmayan belirtim silinir. | doğru |
| 0f4fa621 | cümle | **Neden değişti:** Karmaşık ve kırılgan bir özellikti; `noexcept`'in fonksiyon türünün parçası olduğu C++17'de tür sistemiyle uyumsuzluğu daha da belirginleşmişti (P0003R5). | P0003R5, [diff.cpp14.except] metni: 'complex and brittle in use. They interacted badly with the type system, which became a more significant issue...' Gerekçe önergede yazıyor. | doğru |
| ab4d004c | cümle | C++23'te gelen `std::unexpected`'in bu fonksiyonla ilgisi yoktur; o, bir değer ya da bir hata bilgisi tutan `std::expected` (Kısım 11.9) ile kullanılan bir sınıf şablonudur. | [expected.un.general]/1: sınıf şablonu unexpected, expected içindeki hata değerini temsil eder; N4950 ile geldi. | doğru |
| c0ad6d9f | atıf | Cilt II, Kısım 5.5 | 05-05 decltype ve sizeof operandlarını değerlendirilmeyen bağlam olarak gösteriyor; terim ilk orada geçiyor. | uygun |
| 5e4adf40 | atıf | Cilt II, Kısım 11.9 | 11-09 std::expected ve std::unexpected'i anlatıyor. | uygun |
| 52fe35b5 | başlık | 13.2 `noexcept` belirteci ve operatörü | Hata gönderebilen ifade ve dinamik hata belirtimi İngilizcesiyle tanıtılmış, sözlükte. | uygun |

## 13.3 `noexcept` ve geçersiz kılma

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-03-noexcept-ve-gecersiz-kilma.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bcfea6cc | cümle | Sanal bir fonksiyonu geçersiz kılarken `noexcept` **eklenebilir, kaldırılamaz.** | [except.spec]/4. Oradaki istisna (geçersiz kılan fonksiyon = delete) yalnızca taban da silinmişse olur ([class.virtual]); çağrılamayan fonksiyon için sonuç değişmez. | doğru |
| acd4550f | kod | 4 satır, ilki: `class Base                { public: virtual void f(int);          };` | Der geçerli, Der2 iki derleyicide de hata; [except.spec]/4 Örnek 2 ile aynı. | uygun |
| c373694e | cümle | Sebep şudur: taban sınıf göstericisi üzerinden yapılan bir çağrıda `noexcept` sorusu taban sınıftaki bildirime, yani statik türe göre cevaplanır; çalışan gövde ise dinamik türe göre seçilir (Kısım 6.3). | [except.spec]/6.1: ölçüt postfix-expression'ın fonksiyon türü, yani statik tür; gövde dinamik türe göre seçilir. Test: Base& için false, Der& için true. | doğru |
| 9193a72f | cümle | Taban sınıf "hata göndermem" demişse çağıran kod buna güvenir; türemiş sınıf bu vaadi bozamaz. | [except.spec]/4. | doğru |
| a28a61b2 | cümle | Tersi serbesttir: daha güçlü bir vaat, çağıranın güvendiği vaadi bozmaz. | [except.spec]/4, Örnek 2 (g() noexcept geçerli). | doğru |
| 9419aea2 | not | Standart Notu — C++17 | P0012R1; N4140 [except.spec]/5-6; N4659 ve N4950 [conv.fctptr], [dcl.fct]. | doğru |
| ff34db3f | cümle | **C++17 öncesi:** `noexcept` bir fonksiyonun türünün parçası değildi. | P0012R1 giriş cümlesi; CWG 92. | doğru |
| f9d47b10 | cümle | Geçersiz kılmadaki kural ve fonksiyon göstericisine atamadaki benzer denetim yine vardı: `noexcept` bir göstericiye `noexcept` olmayan bir fonksiyon atanamazdı. | N3337/N4140 [except.spec]/5: geçersiz kılma kuralı ve gösterici ataması/ilk değeri için 'similar restriction' (pf2 = pf1 hata). | doğru |
| c9088309 | cümle | Ama göstericiyi gösteren gösterici gibi dolaylı durumlar denetlenmiyordu. | P0012R1 ve CWG 92 ('not currently an error'). Test: void(*p)() noexcept; void(**pp)() = &p; C++14'te kabul, C++17'de hata (iki derleyici). | doğru |
| 452277f0 | cümle | **C++17 ile:** `noexcept` fonksiyon türünün parçası oldu. | P0012R1; [dcl.fct]: hata belirtimi fonksiyon türünün parçasıdır. | doğru |
| a1dfad0b | cümle | `void(*)() noexcept` ile `void(*)()` artık farklı türlerdir; `noexcept` fonksiyonun göstericisi `noexcept` olmayan göstericiye dönüşür, tersi olmaz. | [conv.fctptr]/1; is_same ve is_convertible ile sınandı. | doğru |
| ba812260 | cümle | **Neden değişti:** Belirtecin türün parçası olmaması tür sisteminde boşluklar bırakıyordu; önerge (P0012R1) bunları kapatmak için belirteci türe kattı. | P0012R1 girişi: 'This leads to odd holes in the type system'. Gerekçe önergede yazıyor. | doğru |
| 92699018 | atıf | Cilt II, Kısım 6.3 | 06-03: statik tür / dinamik tür tablosu, çağrılan gövde dinamik türe göre. | uygun |
| cbac7aa4 | başlık | 13.3 `noexcept` ve geçersiz kılma | Terimler sözlükle uyumlu. | uygun |

## 13.4 `std::exception_ptr`

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-04-std-exception-ptr.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d4354926 | cümle | Bir hatayı yakalayıp **işlemeyi başka bir yere ertelemenizi** sağlar. | [propagation]/1, /8-10. | doğru |
| 653a9431 | cümle | C++11 ile geldi. | N3337 [propagation] (18.8.5); N2179. | doğru |
| c8b566ed | kod | 11 satır, ilki: `#include <exception>` | Test: hata saklandı, sonra yeniden gönderildi (iki derleyici); exception_ptr bool bağlamında kullanılabilir (Cpp17NullablePointer). | uygun |
| 12f7e343 | cümle | Üç fonksiyon birlikte çalışır. | Tanıtım cümlesi. | uygun |
| b3181a4c | cümle | `std::current_exception` genellikle bir `catch` bloğu içinde çağrılır ve işlenmekte olan hatayı ya da onun bir kopyasını gösteren bir `std::exception_ptr` döndürür; hangisinin döndüğü belirtilmemiştir. | Giderildi: kopyanın yapılamadığı hâller aynı paragraftaki yeni cümlede (4bff6ac3) anlatılıyor. [propagation]/8. | doğru |
| 4042963c | cümle | İşlenmekte olan bir hata yoksa boş bir değer döndürür. | [propagation]/8; test. | doğru |
| fc01d771 | cümle | `std::rethrow_exception` gösterilen hatayı ya da onun bir kopyasını yeniden gönderir; kopya yapılıp yapılmadığı belirtilmemiştir. | Giderildi: [propagation]/10.1-10.2'nin iki hâli aynı paragraftaki yeni cümlede (4bff6ac3) anlatılıyor. | doğru |
| 07a2026b | cümle | Bu fonksiyon boş bir `std::exception_ptr` ile çağrılmamalıdır; bu ön koşulun ihlali tanımsız davranıştır. | [propagation]/9 Preconditions; [structure.specifications]/3.3: ihlali tanımsız davranıştır. | doğru |
| 4bff6ac3 | cümle | İki fonksiyonda da kopya gerekir ama yapılamazsa asıl hatanın yerini, kopyalama sırasında oluşan hata alır (örneğin bellek yetmezse `std::bad_alloc`); `std::current_exception`'da bu yeni hata da gösterilemiyorsa onun yerini `std::bad_exception` alır. | [propagation]/8 (bad_alloc, kopyalamanın gönderdiği hata, olmazsa bad_exception) ve /10.1-10.2. | doğru |
| 6fe8a655 | cümle | `std::make_exception_ptr` ise bir fabrika fonksiyonudur (Kısım 14.9); elinizdeki hata nesnesinin kopyasını gösteren bir `std::exception_ptr` üretir. | [propagation]/11: e'nin kopyasını gösteren exception_ptr oluşturur; standardın özet cümlesiyle aynı. | doğru |
| 949502b9 | cümle | Asıl kullanım alanı **iş parçacıkları arasıdır.** | N2179 'Language Support for Transporting Exceptions between Threads': özelliğin tasarım amacı. | doğru |
| 4d1fee5f | cümle | Bir iş parçacığında oluşan hata diğerine kendiliğinden geçmez; `std::thread` ya da `std::jthread`'e verilen fonksiyondan yakalanmadan çıkan hatada `std::terminate` çağrılır. | [except.throw]/4 Not 3; [thread.thread.constr]/5, [thread.jthread.cons]/5, [except.terminate]/1.10. | doğru |
| d757b38a | cümle | `std::future` hatayı başka bir iş parçacığına taşıyabilir: `std::promise::set_exception` hatayı `std::exception_ptr` olarak alır, `std::future::get` çağrıldığında saklanan hata yeniden gönderilir (bkz. Kısım 15.5). | [futures.promise]/20-21, [futures.unique.future]/19. | doğru |
| 2d414557 | atıf | Cilt II, Kısım 14.9 | 14.9 fabrika fonksiyonunu İngilizcesiyle tanıtıyor. | uygun |
| 7a19cc59 | atıf | Cilt II, Kısım 15.5 | 15-05 hatanın set_exception ve get ile taşınmasını anlatıyor, 13.4'e geri atıf veriyor. | uygun |
| c32e5f3f | başlık | 13.4 `std::exception_ptr` | Giderildi: fabrika fonksiyonu geçtiği yerde Kısım 14.9'a atıf veriyor; sözlük de orayı gösteriyor. | uygun |

## 13.5 Fonksiyon try blokları

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-05-fonksiyon-try-bloklari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 76162443 | cümle | **Fonksiyon `try` bloğu** *(function-try-block)*, kurucu işlevde taban sınıf kısımlarının ve veri elemanlarının ilk değer almasında oluşan hatayı, kurucu işlevin kendi `catch` bloğuyla yakalamanın tek yoludur. | [except.pre]/4: alt nesnelerin ilk değer almasındaki hatayı yalnızca fonksiyon try bloğunun işleyicisi alır; gövdedeki try bunu kapsamaz. | doğru |
| d908070b | cümle | Bu, **ilk değer verme listesinin** yanında sınıf içi ilk değerleri ve ikisinde de ilk değeri belirtilmeyen alt nesneleri de kapsar; kurucu işlevin gövdesi de bloğun içindedir. | [except.pre]/4: handler'lar ctor-initializer, gövde ve alt nesnelerin ilk değer almasıyla ilişkilidir. Test: taban, sınıf içi ilk değer, varsayılan ilk değer ve gövde hataları yakalandı. | doğru |
| c288fb78 | cümle | Sıradan bir `try` bloğu gövdenin içindedir ve alt nesnelerin ilk değer almasını kapsamaz. | [except.pre]/1-4: try-block bir deyimdir, compound-statement'ı gövdededir. | doğru |
| bfa5bc9c | kod | 12 satır, ilki: `class Myclass {` | İki derleyicide derlendi ve çalıştı; [except.pre] dilbilgisi: try ctor-initializer compound-statement handler-seq. | uygun |
| 8bead7ea | cümle | İki kısıtı vardır. | Geçiş cümlesi; iki kısıt hemen ardından [except.handle]/10, /12 ve /13 ile uyumlu anlatılıyor. | uygun |
| 53d99b15 | cümle | Birincisi, **kurucu işlevin `catch` bloğu hatayı yutamaz.** | [except.handle]/13; bağlam fonksiyon try bloğunun işleyicisidir. Çalıştırılan örnekte hata dışarı çıktı. | doğru |
| 221a7a9d | cümle | Blok normal biterse hata otomatik olarak yeniden gönderilir; bu blokta `return` yazmak da sentaks hatasıdır. | [except.handle]/13 ve /12; return iki derleyicide de hata verdi. | doğru |
| 882037ed | cümle | Sebep, nesnenin hayata gelmemiş olmasıdır; hata yutulursa çağıran kodun elinde geçersiz bir nesne kalırdı (bkz. Cilt I Kısım 18.9). | [basic.life]/1.2, [except.ctor]/3-4: ilk değer alma tamamlanmaz, alt nesneler handler'dan önce yok edilir. Standart gerekçe yazmaz; aynı gerekçe GotW #66'da. | doğru |
| ece39017 | cümle | İkincisi, `catch` bloğuna girildiğinde kurulması tamamlanmış taban sınıf kısımları ve veri elemanları çoktan yok edilmiştir, ötekilerin kurulması ise hiç tamamlanmamıştır; blokta nesnenin `static` olmayan veri elemanlarına ya da taban sınıf kısımlarına erişmek ve `static` olmayan üye fonksiyonlarını çağırmak tanımsız davranıştır (Kısım 14.6). | [except.ctor]/3: tamamlanmış alt nesneler işleyiciye girilmeden yok edilir; [except.handle]/10: static olmayan üyeye ya da tabana başvurmak tanımsızdır. | doğru |
| dc8a997b | cümle | Kurucu işlevin parametreleri ise kullanılabilir. | [basic.scope.param]/1.1 ve [dcl.fct.def.general]/1: parametrenin kapsamı işleyicileri de içeren fonksiyon tanımının sonuna uzanır; ömrü [expr.call]/6. N4861 [except.handle]/11 bunu açıkça söyler. | doğru |
| 2d697228 | cümle | Bu yüzden kullanım alanı dardır: hatayı **dönüştürmek** veya günlüğe yazmak için uygundur, düzeltmek için değil. | [except.handle]/13'ün sonucu olan kullanım öğüdü; üyelere erişim kısıtı 6656f91d'de yazıldı. | uygun |
| ea841e3a | atıf | Cilt I, Kısım 18.9 | 18-09 nesnenin hayata gelmemiş sayıldığını anlatıyor. | uygun |
| a9e5f999 | atıf | Cilt II, Kısım 14.6 | 14.6 aynı tanımsız davranışı ve parametrenin kullanılabildiğini anlatıyor. | uygun |
| 70269b65 | başlık | 13.5 Fonksiyon try blokları | function-try-block tanıtılmış, sözlükte. | uygun |

## 13.6 `std::nested_exception`

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-06-std-nested-exception.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b557bf57 | cümle | Alt katmandan gelen hatayı üst katmanın diline çevirmek (Cilt I, Kısım 18.7) asıl sebebi kaybettirir: yeni hata nesnesi, eskisi hakkında bir şey bilmez. | 18.7'deki çevirme; yeni nesnenin eskisini bilmediği açık. | uygun |
| ca537952 | cümle | Mesajları birleştirmek yazıyı korur, ama eski hatanın türü yine kaybolur. | Doğru gözlem, dil iddiası yok. | uygun |
| b2025510 | cümle | C++11'de gelen *nested exception* araçları (`<exception>`), **yakalanan hatayı yeni hatanın içinde saklar.** | N3337 [except.nested]; [except.nested]/1. | doğru |
| 142ade2b | kod | 44 satır, ilki: `void baglan()` | Apple Clang ve GCC (-O2) ile beklenen üç satır. GCC -O0 bu Mac'te terminate etti: saklanan gösterici boş kalıyor, büyük olasılıkla nested_exception'ın zayıf simgeleri sistemin libc++'ıyla birleştiği için; ortam sorunu, kodla ilgisi yok. | uygun |
| 67b1fa76 | cümle | Program dıştan içe üç satır yazar: `rapor hazırlanamadı`, `veriler alınamadı`, `sunucu yanıt vermiyor`. | Program çalıştırıldı; sıra aynen bu. | doğru |
| ff942bf0 | cümle | **`std::throw_with_nested`**, türü belirtilmemiş bir hata nesnesi gönderir. | [except.nested]/8: genel durum. Sınıf olmayan ve final türler aşağıda söyleniyor; std::nested_exception'dan zaten türeyen tür olduğu gibi gönderilir (söylenmiyor, sonucu değiştirmiyor). | doğru |
| 0937592f | cümle | Bu tür hem verilen hatanın sınıfından hem `std::nested_exception`'dan `public` kalıtımla türer. | [except.nested]/8: 'publicly derived from both U and nested_exception'. | doğru |
| db7eae27 | cümle | Birinci taban sayesinde hata, `catch (const std::logic_error&)` gibi bir blokla her zamanki gibi yakalanır; ikincisi, kurulurken işlenmekte olan hatayı `std::current_exception` ile saklar (Kısım 13.4). | [except.handle]/3.2; [except.nested]/3: kurucu current_exception() sonucunu saklar. | doğru |
| 6f6e0e42 | cümle | **`std::rethrow_if_nested`**, argümanın statik türü çok biçimli bir sınıfsa ve dinamik türü `std::nested_exception`'dan türüyorsa saklanan hatayı yeniden gönderir, öteki durumlarda hiçbir şey yapmaz. | [except.nested]/9, LWG 2484 ve 2784. Erişilemeyen ya da çift anlamlı taban ayrıntısı da 'hiçbir şey yapmaz' tarafında; boş saklanan hata aşağıda ayrıca söyleniyor. | doğru |
| 123be14c | cümle | `yazdir` fonksiyonunun kendini çağırması bu yüzden en içteki hatada biter. | [except.nested]/9: en içteki std::runtime_error nested_exception'dan türemez, etki yok; program böyle bitti. | doğru |
| 88c70f56 | cümle | Kaç hatanın iç içe olduğu önceden bilinmediği için iç içe `try` blokları yazmak yerine fonksiyon kendini çağırır. | Tasarım gerekçesi, dil iddiası yok. | uygun |
| 330264c9 | cümle | Statik tür koşulunu `std::exception`'dan türeyen hata sınıfları sağlar; sanal fonksiyonu olmayan bir hata sınıfıyla yakalanan nesnede ise içteki hata gönderilmez. | [exception] (virtual ~exception), [except.nested]/9. Test: sanal fonksiyonsuz sınıf referansıyla yakalanınca içteki hata gönderilmedi. | doğru |
| af8df63b | cümle | İki noktaya dikkat edin: | Giriş cümlesi. | uygun |
| 74992f44 | cümle | `std::throw_with_nested` bir hata işlenirken çağrılmalıdır. | Öğüt; gerekçesi sonraki cümlede. | uygun |
| 76d2fb77 | cümle | İşlenmekte olan bir hata yoksa saklanacak bir şey de yoktur; böyle bir nesneyle çağrılan `std::rethrow_if_nested`, `std::terminate`'i çağırır. | [propagation]/8 (boş gösterici), [except.nested]/4 ve /9, [except.terminate]/1.9; test: sonlandı. | doğru |
| dd79f3f9 | cümle | Verilen hatanın türü bir sınıf değilse ya da `final` ise ondan türetilemez; hata olduğu gibi gönderilir ve içteki hata kaybolur. | [except.nested]/8, LWG 2483: is_class_v ve !is_final_v koşulları; aksi hâlde std::forward<T>(t) gönderilir. int ve final sınıfla sınandı. | doğru |
| 2ccbb06b | atıf | Cilt I, Kısım 18.7 | 18-07 başka bir hata nesnesine çevirmeyi anlatıyor, 13.6'ya atıf veriyor. | uygun |
| e1e773e3 | atıf | Cilt II, Kısım 13.4 | 13-04 std::current_exception'ı anlatıyor. | uygun |
| b0fea31c | başlık | 13.6 `std::nested_exception` | nested exception sözlükte (çevrilmedi). | uygun |

## 13.7 `std::stacktrace`

`cilt-2-ileri/kisim-13-ileri-hata-yonetimi/13-07-std-stacktrace.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6757e5e4 | cümle | `std::source_location` (Cilt I, Kısım 7.5) tek bir yeri gösterir. | [support.srcloc.class]; Cilt I 7.5 ile uyumlu. | doğru |
| 6299628a | cümle | Oraya hangi çağrılarla gelindiğini ise *stack trace* gösterir: o anda sürmekte olan fonksiyon çağrılarının listesi. | [stacktrace.general]/2-3. | doğru |
| 4eb3d644 | cümle | C++23'te gelen `std::stacktrace` (`<stacktrace>`) bu listeyi tutar; `static` üye fonksiyonu `current()`, çağrıldığı iş parçacığının listesini döndürür: | [stacktrace.syn], [stacktrace.basic.overview], [stacktrace.basic.cons]/1; N4861'de [stacktrace] yok, P0881R7 ile geldi. | doğru |
| e3d9b842 | kod | 12 satır, ilki: `#include <iostream>` | Sözdizimi libstdc++ başlığıyla denetlendi; yerel kütüphanelerde stacktrace desteği olmadığı için çalıştırılamadı. operator<< [stacktrace.basic.nonmem]/6; yorum 'örneğin' ile sınırlı. | uygun |
| baf4c02e | cümle | Liste en içteki çağrıdan dışa doğru sıralanır: ilk kayıt `current()`'ın çağrıldığı yeri, son kayıt iş parçacığının ilk fonksiyonunu gösterir. | [stacktrace.basic.cons]/1 Not 1: front() yaklaşık olarak geçerli değerlendirmeyi, back() iş parçacığının ilk fonksiyonunu gösterir; yaklaşıklık aşağıda söyleniyor. | doğru |
| a42c7baa | cümle | `main`'den önce çalışan başlatma kodu da listede yer alabilir. | [stacktrace.general]/3 (yaklaşık gösterim) buna izin verir; P0881R7'nin örnek çıktısında main'den sonra başlatma kodunun kayıtları var. | doğru |
| fe02eb41 | cümle | Her kayıt bir `std::stacktrace_entry` nesnesidir: | [stacktrace.basic.overview]: value_type = stacktrace_entry. | doğru |
| 2f275d4d | kod | 3 satır, ilki: `for (const std::stacktrace_entry& kayit : std::stacktrace::current())` | [stacktrace.entry.query]; begin/end const üyeler; sözdizimi denetlendi. | uygun |
| 4a3fb941 | cümle | **Listenin eksiksiz olduğuna güvenmeyin.** Standart yalnızca yaklaşık bir gösterim ister: bir çağrı listede görünmeyebilir. | [stacktrace.general]/3: 'approximate representation of an invocation sequence'. | doğru |
| cc03c5dd | cümle | `description()` yazısının biçimi belirtilmemiştir, yazı boş da olabilir; dosya bilinmiyorsa `source_file()` boş yazı, satır bilinmiyorsa `source_line()` 0 döndürür. | [stacktrace.entry.query]/2, /4, /6 ve Not 1. | doğru |
| 5bbe1016 | cümle | Liste hiç alınamazsa `current()` hata göndermez, boş bir nesne döndürür. | [stacktrace.basic.cons]/1: current noexcept; frames_ kurulamazsa boş nesne. | doğru |
| 23a052bb | cümle | *Stack trace* bu yüzden programın kararlarında değil, hata ayıklarken ve günlük tutarken kullanılır. | Öğüt; P0881R7'nin amacıyla (hata ayıklama) uyumlu. | uygun |
| 2d6ed0f1 | cümle | `catch` bloğuna gelindiğinde yığın geri sarılmıştır (Cilt I, Kısım 18.5); orada alınan liste hatanın gönderildiği yeri göstermez. | [except.handle]/7 Not 3, [except.ctor]/1-2. | doğru |
| 2c44bb2f | cümle | Liste, hata nesnesi oluşturulurken alınıp nesnenin içinde saklanır: | Aşağıdaki örneğin tanıtımı. | uygun |
| c224baa2 | kod | 22 satır, ilki: `class IzliHata : public std::runtime_error {` | Sözdizimi libstdc++ başlığıyla denetlendi (yalnızca derleme). Varsayılan argüman dosya_ac'taki ifadenin parçası; referansla yakalıyor. | uygun |
| 3874b42a | cümle | `current()` burada `std::source_location`'daki gibi varsayılan argümandır: kurucu işlevin içinde değil, onu çağıran `dosya_ac`'ta değerlendirilir. | [dcl.fct.default]/9, [intro.execution]/3.4, [expr.call]/6: varsayılan argüman çağrıyı içeren ifadenin alt ifadesidir, çağıran fonksiyonda değerlendirilir. | doğru |
| 30927ba3 | cümle | Bir fonksiyon listeyi kendi gövdesinde alıyor ama kendisinin görünmesini istemiyorsa `current(1)` yazar; argüman, en içten kaç kaydın atlanacağını belirtir. | [stacktrace.basic.cons]/2-3: t.begin() + min(n, skip)'ten başlar. | doğru |
| 82408b0a | cümle | `std::stacktrace`'i, dolayısıyla `IzliHata`'yı kopyalamak bellek ayırabilir ve hata gönderebilir. | [stacktrace.basic.overview], [stacktrace.basic.cons]/10: kopyalayan kurucu noexcept değil; gerçekleme belirtimi güçlendirebilir. Cümle '-ebilir' diyor, yeterli. | doğru |
| b8f820aa | cümle | Bu yüzden nesneyi örnekteki gibi referansla yakalayın: değerle yakalarken kopyalama hata gönderirse program sonlanır. | [except.throw]/7, [except.terminate]/1.1; test: kopyalama hata gönderince std::terminate (iki derleyici). | doğru |
| 00202fbb | cümle | Kayıtların açıklamasını, dosyasını ve satırını sorgulamak ağır bir işlem olabilir; `IzliHata` bu yüzden hazır bir yazı değil, listenin kendisini saklar. | P0881R7: 'Querying information about the frame is a heavy operation'; sorgular isteğe bağlı (lazy) tasarlanmış. | doğru |
| 139f3b25 | cümle | Listeyi sık çalışan bir kodda almadan önce maliyetini ölçün. | Öğüt; P0881R7'nin performans notuyla uyumlu. | uygun |
| 1dd088fb | not | Standart Notu — C++23 | P0881R7; [version.syn] __cpp_lib_stacktrace 202011L; N4861'de [stacktrace] yok. Gerekçe satırı yok, kural öyle istiyor. | doğru |
| 71a0693c | cümle | **C++23 öncesi:** Standart kütüphanede sürmekte olan çağrıların listesini almanın bir yolu yoktur. | P0881R7 girişi: 'there is no way to get, store and decode the current call sequence'; N4861'de bölüm yok. | doğru |
| af7274e5 | cümle | **C++23 ile:** `<stacktrace>` başlık dosyası ve `std::stacktrace` eklendi. | [stacktrace.syn]. | doğru |
| 84ea8a06 | atıf | Cilt I, Kısım 7.5 | 07-05 std::source_location'ı anlatıyor. | uygun |
| 16e6bcb0 | atıf | Cilt I, Kısım 18.5 | 18-05 yığının geri sarılmasını anlatıyor. | uygun |
| 78d2e6ca | başlık | 13.7 `std::stacktrace`; Hatanın gönderildiği yeri saklamak | stack trace sözlükte (çevrilmedi); alt başlık içerikle uyumlu. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — b0c34e85: `noexcept` operatörünü `false` yapan yalnızca `throw` değildir

```cpp
#include <typeinfo>

struct Taban { virtual ~Taban() = default; };
struct Turemis : Taban { };

Taban* p = nullptr;
Taban& r = *new Turemis;

static_assert(!noexcept(typeid(*p)));
static_assert(!noexcept(dynamic_cast<Turemis&>(r)));
static_assert(noexcept(dynamic_cast<Turemis*>(&r)));
```

### Test 2 — 672cb2c0: elemanın kurucusundan gelen hata lambda içinde de yakalanabilir

```cpp
#include <iostream>

struct Eleman { explicit Eleman(int x) { if (x < 0) throw x; } };

class Sinif {
    Eleman e;
public:
    explicit Sinif(int x)
        : e{[x] { try { return Eleman{x}; } catch (int) { return Eleman{0}; } }()} { }
};

int main()
{
    Sinif s{-1};
    std::cout << "kuruldu";      // kuruldu
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| ad7d4261 | Ama hangi duruma geçildiği belirtilmemiştir; nesne değişmiş olabilir. |  doğru |
| a5b3602b | Bu yazım C++11'den itibaren artık önerilmiyordu. |  doğru |
| b4c26388 | **Belirteç**, fonksiyonun dışına hata ile çıkılmayacağını bildirir. |  doğru |
| 123be14c | `yazdir` fonksiyonunun kendini çağırması bu yüzden en içteki hatada biter. |  doğru |
| 74c73dbc | Blok normal biterse hata otomatik olarak yeniden gönderilir. |  doğru |
| 8ef843bf | İşlem ya tamamen yapılır ya hiç yapılmaz. |  doğru |
| 9419aea2 | Standart Notu — C++17 |  doğru |
| cc03c5dd | `description()` yazısının biçimi belirtilmemiştir, yazı boş da olabilir; dosya bilinmiyorsa `source_file()` boş yazı, satır bilinmiyorsa `source_line()` 0 döndürür. |  doğru |
| 882037ed | Sebep, nesnenin hayata gelmemiş olmasıdır; hata yutulursa çağıran kodun elinde geçersiz bir nesne kalırdı (bkz. Cilt I Kısım 18.9). |  doğru |
| b2025510 | C++11'de gelen *nested exception* araçları (`<exception>`), **yakalanan hatayı yeni hatanın içinde saklar.** |  doğru |

Ortam notu: iki denetçi de 13.6'nın programını bu Mac'te g++-16 ile iyileştirmesiz derleyince
`std::terminate` ile bittiğini gördü; `-O2` ile ve clang++ ile beklenen üç satır yazılıyor. Neden
kesinleştirilmedi, büyük olasılıkla kitaplık karışması. 13.7'nin `std::stacktrace` örnekleri iki
derleyicide de çalıştırılamadı; yalnızca standart metninden denetlendi.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-13.md`'deki 32 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 5 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
