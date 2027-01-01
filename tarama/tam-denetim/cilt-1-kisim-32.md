# Tam denetim — Cilt I Kısım 32

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-31-32)

`gecisler/cilt-1-temel/kisim-31-32.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f83cfe8a | cümle | Bu bölüm yeniden standart kütüphaneye dönüyor. | Geçiş cümlesi; Kısım 31 attribute'lar, Kısım 32 <functional> | uygun |
| 5d53bdaa | cümle | Buraya kadar algoritmalara ve iş parçacıklarına hep çağrılabilir nesneler verdik: fonksiyonlar, fonksiyon nesneleri ve lambdalar. | Kitap içi özet: 23.18, 23.20 (std::greater, lambda), 27.1 ve 27.2 (std::thread'e fonksiyon) | uygun |
| 6dc38405 | cümle | Şimdi bunları saklamanın, referansla geçirmenin ve birinden ötekini üretmenin araçlarını göreceğiz; aralarında dilin bir özelliği, üye göstericileri de var. | Kısmın içeriğiyle uyuşuyor | uygun |

## Kısım 32 — Çağrılabilir Nesneler

`cilt-1-temel/kisim-32-cagrilabilir-nesneler/32-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c3021d5f | atıf | Cilt I, Kısım 32 | Kısım 32 başlığı | uygun |
| 4a9048d8 | başlık | Kısım 32 — Çağrılabilir Nesneler | Giderildi: çağrılabilir 23.7'de kalın ve İngilizcesiyle (callable) tanıtılıyor, sözlükte Cilt I 23.7 satırı var. | uygun |

## 32.1 `std::reference_wrapper`

`cilt-1-temel/kisim-32-cagrilabilir-nesneler/32-01-std-reference-wrapper.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6e8266cb | cümle | Bir referans hayata geldikten sonra başka bir nesneye bağlanamaz ve kaplarda öğe olamaz: `std::vector<int&>` sentaks hatasıdır. | [dcl.ref]/5 (referansa gösterici ve referans dizisi yok), [allocator.requirements.general] (cv-unqualified object type); test: std::vector<int&> iki derleyicide de reddedildi | doğru |
| 8a79603e | cümle | **`std::reference_wrapper<T>`, bir nesneye ya da fonksiyona referans tutan, ama kendisi kopyalanabilen ve atanabilen bir sınıftır** (`<functional>`): | [refwrap.general]/1; [functional.syn] | doğru |
| 21e3376f | kod | 7 satır, ilki: `int x = 10, y = 20;` | x: 11, y: 21, y: 5 doğrulandı; r = 7 reddedildi (FUN(T&&) = delete) | uygun |
| 3cb7b3b7 | cümle | Atama, gösterilen nesneyi değiştirmez; `r`'yi başka bir nesneye bağlar. | [refwrap.assign]/1 | doğru |
| 8c550964 | cümle | Nesnenin kendisine `get()` ile erişilir. | [refwrap.access]/2 | doğru |
| 42d9d4cc | cümle | `T&` beklenen yerde dönüşüm örtülüdür, `++r` bu sayede çalışır. | [refwrap.access]/1 (operator T&, explicit değil); [over.match.oper] yerleşik ++ adayı | doğru |
| 511e9207 | cümle | `.` operatörü ise dönüşüm yapmaz: gösterilen nesnenin üyelerine `r.get().size()` biçiminde erişilir. | [expr.ref]: sol işlenene kullanıcı tanımlı dönüşüm uygulanmaz; test: sirali[0].size() reddedildi | doğru |
| 9575a1fd | cümle | `std::reference_wrapper` boş olamaz: varsayılan kurucu işlevi yoktur ve geçici bir nesneye bağlanamaz. | [refwrap.general] özeti, [refwrap.const]/1-2; test: varsayılan kurma ve reference_wrapper<const int>{7} reddedildi | doğru |
| bd806c2b | cümle | Gösterdiği nesnenin ömrünü uzatmaz; nesne yok edilmişse geriye bir *dangling reference* (Kısım 8.2) kalır. | [refwrap.const]/3; [class.temporary] ömür uzatma yalnızca referans bağlamada; 8.2 terimi tanımlıyor | doğru |
| ce09e80b | cümle | `std::ref(x)` bir `std::reference_wrapper<int>`, `std::cref(x)` ise yalnızca okumaya izin veren bir `std::reference_wrapper<const int>` döndürür. | [refwrap.helpers]/2, /4; is_same testi | doğru |
| 67685839 | cümle | Değerle parametre alan bir fonksiyon şablonuna nesnenin kendisini vermek için kullanılırlar: | [refwrap.helpers], [refwrap.access]; sonraki blok | doğru |
| 6c9be54f | kod | 5 satır, ilki: `template <typename T>` | 10 ve 11 doğrulandı | uygun |
| 12ebebf5 | cümle | `std::make_pair` ve `std::make_tuple` bu sarmalayıcıyı tanır ve öğeyi gerçek bir referans yapar (Kısım 23.26). | [pairs.spec] ve [tuple.creation]: unwrap_ref_decay_t; is_same testi (pair<int&, int>, tuple<int&>) | doğru |
| 74a298de | cümle | Algoritmalar, koşul ya da işlem olarak verilen çağrılabilirleri değerle alır; `std::ref`, büyük bir fonksiyon nesnesinin kopyalanmasını önler: | [algorithms.requirements] (n4861/10 ve n4950/9'daki not: fonksiyon nesneleri kopyalanabilir, reference_wrapper önerilir), [algorithm.syn] | doğru |
| 3362534e | kod | 10 satır, ilki: `struct Yasak_degil {` | 1 4 9 doğrulandı; kopyalayan kurucuya konan yazdırma hiç çalışmadı | uygun |
| 21f473ea | cümle | Bu çalışır, çünkü `std::reference_wrapper` nesnesi çağrıldığında çağrıyı gösterdiği nesneye iletir. | [refwrap.invoke]/2 | doğru |
| 69439218 | cümle | `std::list`'in iteratörleri rastgele erişimli olmadığı için liste `std::sort` ile sıralanamaz. | [alg.sort]: random access iterator ister, [list.overview]/1: bidirectional; test: std::sort reddedildi | doğru |
| 666d1195 | cümle | Öğelere referans tutan bir `std::vector` ise sıralanabilir; öğeler kopyalanmaz, listenin sırası da değişmez: | [refwrap.general]/1, [refwrap.assign]/1; sonraki blok | doğru |
| 450a1411 | kod | 10 satır, ilki: `std::list<std::string> isimler{"derya", "ali", "can"};` | Yorumdaki iki sıra da doğrulandı | uygun |
| ba854241 | cümle | Karşılaştırma ölçütü gereklidir: `std::reference_wrapper<std::string>` nesneleri `<` ile doğrudan karşılaştırılamaz, lambdanın `const std::string&` parametreleri ise örtülü dönüşümü sağlar. | [string.cmp]: şablon operatörlerde çıkarım reference_wrapper için başarısız; test: < reddedildi (C++20 ve C++23). reference_wrapper karşılaştırmaları C++26 ile geliyor, ufkun dışında | doğru |
| a663d711 | atıf | Cilt I, Kısım 8.2 | 8.2 dangling reference'ı tanımlıyor | uygun |
| 31186426 | atıf | Cilt I, Kısım 23.26 | 23.26 std::ref ile make_tuple'ı anlatıyor, make_pair için aynı kuralı 23.25'e bağlıyor | uygun |
| 65036a2e | başlık | 32.1 `std::reference_wrapper`; `std::ref` ve `std::cref`; Kaplarda referans tutmak | Başlıklar içerikle uyuşuyor | uygun |

## 32.2 `std::function`

`cilt-1-temel/kisim-32-cagrilabilir-nesneler/32-02-std-function.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 812ce982 | cümle | Her lambdanın türü ayrıdır; bir fonksiyonun göstericisi ile bir fonksiyon nesnesinin türü de farklıdır. | [expr.prim.lambda.closure]/1: unique, unnamed class type | doğru |
| 414677a8 | cümle | **`std::function<R(Args...)>`, `Args...` türünden argümanlarla çağrılıp `R` veren farklı çağrılabilirleri aynı türle tutar** (`<functional>`). | [func.wrap.func.general]/1-3, [functional.syn] | doğru |
| 36cd54a1 | cümle | `std::function<int(int)>`, bir `int` ile çağrılıp `int` veren çağrılabilirleri tutar: | [func.wrap.func.general]/2-3 | doğru |
| 74a0452b | kod | 15 satır, ilki: `int kare(int n) { return n * n; }` | 25 15 105 doğrulandı | uygun |
| c5fb940e | cümle | İmzanın birebir aynı olması gerekmez: `int` ile çağrılabilmesi ve sonucun `int`'e örtülü dönüşebilmesi yeterlidir. | [func.wrap.func.general]/2, [func.require]/2 (INVOKE<R>); kopyalanabilirlik koşulu aynı başlıkta aşağıda söyleniyor; test: double(double) lambdası kabul edildi | doğru |
| f8924135 | cümle | Çağrılabilirin **çalışma zamanında seçildiği ya da saklandığı** yerlerde. | Kullanım önerisi | uygun |
| 3c88ef96 | cümle | Fonksiyon parametresi, geri dönüş değeri, veri elemanı ya da kap öğesi olabilir. | [func.wrap.func.general]/1: saklanabilen, kopyalanabilen nesne türü; [func.wrap.func.con]/3 | doğru |
| dcbcad09 | cümle | Aşağıdaki fonksiyon, seçtiği çağrılabiliri döndürüyor: | Örneği tanıtan cümle | uygun |
| 7dd96c4c | kod | 8 satır, ilki: `std::function<int(int, int)> sec(char islem)` | sec('+')(3, 4) 7, sec('*')(3, 4) 12, sec('?') boş | uygun |
| 35ee082d | cümle | `switch`'in dallarındaki türler farklıdır; hepsi aynı dönüş türüne dönüşür. | [func.wrap.func.con]: function(nullptr_t) ve function(F) dönüştüren kurucular; [stmt.return] | doğru |
| e6d466ad | cümle | Çağrılabiliri yalnızca hemen çağıracak bir fonksiyonda ise şablon parametresi yeter; `std::function` çağrıyı dolaylı yapar ve bunun ek bir maliyeti olabilir (Cilt II, Kısım 14.3). | [func.def]/5, [func.wrap.func.inv]/1: çağrı saklanan hedefe iletilir; maliyet "olabilir" diye söylenmiş; 14.3 açıldı | doğru |
| 16cc7357 | cümle | Varsayılan kurucu işlevle ya da `nullptr` ile oluşturulan nesne boştur. | [func.wrap.func.con]/1-2 | doğru |
| 2db74422 | cümle | `bool`'a dönüşümle sınanır; boş nesneyi çağırmak `std::bad_function_call` türünden bir hata gönderir (Kısım 18.4): | [func.wrap.func.cap]/1, [func.wrap.func.inv]/2 | doğru |
| 7cdd167a | kod | 9 satır, ilki: `std::function<int(int, int)> f = sec('?');` | "boş" çıktısı doğrulandı | uygun |
| 798a4f1d | cümle | `std::function`, verilen nesnenin bir kopyasını tutar; `std::function` kopyalanınca o da kopyalanır. | [func.wrap.func.con]/3, /13: hedef decay_t<F> türünden ayrı bir nesne | doğru |
| 5e11e05a | cümle | Bu yüzden tutulan nesne kopyalanabilir olmalıdır: `std::unique_ptr`'yi kendi içine taşıyan bir lambda (`[p = std::move(p)]`) verilemez. | n4861 [func.wrap.func.con]/8 (Cpp17CopyConstructible önkoşul), n4950 /10-11 (Mandates: is_copy_constructible_v); test: iki derleyicide de reddedildi. [p = std::move(p)] yazımı 24.5'te Cilt II'ye atıfla anılmıştı | doğru |
| 35846a55 | cümle | Durumu olan bir nesnenin kendisi çağrılsın isteniyorsa `std::ref` kullanılır: | [refwrap.invoke]/2, [func.wrap.func.con]/28-29 | doğru |
| 31179c0b | kod | 9 satır, ilki: `struct Sayac {` | 0 ve 1 doğrulandı | uygun |
| eeb3efc7 | atıf | Cilt II, Kısım 14.3 | 14.3 type erasure'ı ve std::function'ın bu deyimin uygulaması olduğunu anlatıyor | uygun |
| d5b921dd | atıf | Cilt I, Kısım 18.4 | 18.4 std::bad_function_call'u anlatıyor | uygun |
| 6c0dc2c4 | başlık | 32.2 `std::function`; Nerede kullanılır; Boş `std::function`; Çağrılabilir kopyalanır | Başlıklar içerikle uyuşuyor | uygun |

## 32.3 Üye Göstericileri

`cilt-1-temel/kisim-32-cagrilabilir-nesneler/32-03-uye-gostericileri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 13cce8e8 | cümle | **Üye göstericisi *(pointer to member)*, bir nesneyi değil, bir sınıfın hangi üyesinin kullanılacağını gösterir.** | [dcl.mptr]/1-3, [expr.unary.op]/3.1; terim sözlükte (Cilt I 32.3) | doğru |
| c42d8713 | cümle | Hangi nesnenin üyesi olduğu, kullanılırken `.*` ya da `->*` operatörüyle belirtilir. | [expr.mptr.oper]/2-3 | doğru |
| c7633ed1 | kod | 8 satır, ilki: `struct Nokta { int x = 1, y = 2; };` | 10 ve 20 doğrulandı | uygun |
| 79a62d1b | cümle | `p`'nin türü `int Nokta::*`'dır; `auto p = &Nokta::x;` de yazılabilir. | [expr.unary.op]/3.1, [dcl.spec.auto]; is_same testi | doğru |
| 1918d53f | cümle | Üye göstericisi `nullptr` olabilir ve o durumda kullanılması tanımsız davranıştır. | [conv.mem]/1, [expr.mptr.oper]/6: null değerle davranış tanımsız | doğru |
| 9b1e55b9 | kod | 17 satır, ilki: `class Hesap {` | 70 doğrulandı; hata yorumlu iki satır iki derleyicide de reddedildi | uygun |
| b7aca981 | cümle | `&` zorunludur: sıradan fonksiyon isminden farklı olarak `Hesap::yatir` kendiliğinden göstericiye dönüşmez. | [expr.unary.op]/4, [conv.func]/1 dipnotu (static olmayan üye fonksiyona uygulanmaz); test: f = Hesap::yatir reddedildi | doğru |
| e9ba3326 | cümle | `(h.*f)` parantezi zorunludur, çünkü çağrının önceliği `.*`'dan yüksektir. | [expr.mptr.oper] ve [expr.post] dilbilgisi; [expr.mptr.oper]/6 | doğru |
| c8f7a5d3 | cümle | Sınıfın kendi üye fonksiyonu içinde `(this->*f)(100)` yazılır. | [expr.mptr.oper]/3, /6; derlendi | doğru |
| 5249ca30 | cümle | `const`, türün parçasıdır: `&Hesap::oku`, `const`'suz `int (Hesap::*)()` türüne atanamaz. | [dcl.fct] (cv-qualifier-seq fonksiyon türünün parçası), [conv.mem]; test reddedildi | doğru |
| 5b3f6900 | cümle | `static` üye fonksiyon çağrılmak için bir nesneye ihtiyaç duymadığı için (Kısım 12.14) göstericisi sıradan bir fonksiyon göstericisidir: | [expr.unary.op]/3.2, [class.static.mfct]; 12.14 açıldı | doğru |
| 7884ced1 | kod | 2 satır, ilki: `int (*s)(int) = &Hesap::faiz;` | 20 doğrulandı | uygun |
| 0e41c871 | cümle | Türün yazımı uzundur; tür eş ismi (Kısım 16.1) okunurluğu artırır. | Öneri; 16.1 aynı gerekçeyi veriyor | uygun |
| c195988c | cümle | Aşağıda bir dizide tutulan üye fonksiyon göstericileri sırayla kullanılıyor: | Örneği tanıtan cümle | uygun |
| 29b57ad0 | kod | 5 satır, ilki: `using Islem = void (Hesap::*)(int);` | Derlendi, bakiye 50 - 50 = 0 | uygun |
| eb1960a1 | cümle | Üye göstericileri `std::invoke` ile (Cilt II, Kısım 4.13) ya da `std::mem_fn` ile sarılarak (Kısım 32.4) öteki çağrılabilirlerle aynı biçimde çağrılabilir. | [func.invoke]/2, [func.memfn]/1, [func.require]/1 | doğru |
| f906ddf8 | atıf | Cilt I, Kısım 12.14 | 12.14 static üye fonksiyonları anlatıyor | uygun |
| ad72f291 | atıf | Cilt I, Kısım 16.1 | 16.1 fonksiyon göstericilerinde tür eş ismini gösteriyor | uygun |
| 235c0191 | atıf | Cilt II, Kısım 4.13 | 4.13'ün son bölümü std::invoke'u üye göstericileriyle anlatıyor | uygun |
| 62df23de | atıf | Cilt I, Kısım 32.4 | 32.4 std::mem_fn ile başlıyor | uygun |
| 1292d64a | başlık | 32.3 Üye Göstericileri; Veri elemanı göstericisi; Üye fonksiyon göstericisi | Başlıklar içerikle uyuşuyor | uygun |

## 32.4 `std::mem_fn`, `std::not_fn` ve `std::bind`

`cilt-1-temel/kisim-32-cagrilabilir-nesneler/32-04-mem-fn-not-fn-bind.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 70b2b498 | cümle | Bu üç fonksiyon şablonu (`<functional>`), verilen bir çağrılabilirden yeni bir çağrılabilir üretir. | [func.memfn]/1, [func.not.fn]/4, [func.bind.bind]/4; [functional.syn] | doğru |
| 4d205fda | cümle | Döndürdükleri tür belirtilmemiştir; sonuç `auto` ile tutulur ya da doğrudan bir algoritmaya verilir. | [func.memfn], [func.not.fn], [func.bind.bind]: dönüş türü "unspecified" | doğru |
| 7aef9bea | cümle | Üye göstericisini (Kısım 32.3) sıradan bir çağrılabilire dönüştürür. | [func.memfn]/1 | doğru |
| f7e4d392 | cümle | Nesne ilk argüman olur; nesnenin kendisi, göstericisi ya da akıllı göstericisi verilebilir: | [func.require]/1.1-1.6: T, reference_wrapper ya da *t1; test: nesne, gösterici, std::unique_ptr | doğru |
| 43e92fb3 | kod | 13 satır, ilki: `class Tarih {` | 1993 1993 ve 2020 2024 doğrulandı | uygun |
| 2d0dea2c | cümle | Standart kütüphane sınıflarının üye fonksiyonlarını böyle kullanmayın; lambda yazın: `[](const std::string& s) { return s.size(); }`. | [namespace.std]/6: standart kütüphane üye fonksiyonuna gösterici oluşturmak belirtilmemiş (possibly ill-formed) | doğru |
| 8876e954 | not | Standart Notu — C++20 | P0551R3 kural C++20'de: n4861 [namespace.std]/6'da var, n4659'da yok | doğru |
| e402fa8e | cümle | **C++20 öncesi:** `&std::string::size` gibi bir gösterici oluşturmak yasak değildi, ama gerçekleme üye fonksiyonu farklı bir imzayla bildirebildiği için göstericinin türü garanti değildi. | n4659 [member.functions]/2 (farklı imza kümesi bildirebilir); n3337 [member.functions] dipnotu 187 (adres belirtilmemiş türde) | doğru |
| 00273f9f | cümle | **C++20 ile:** Böyle bir gösterici oluşturan programın davranışı belirtilmemiştir; program derlenmeyebilir de. | n4861 ve n4950 [namespace.std]/6: "unspecified (possibly ill-formed)", pointer-to-member dahil | doğru |
| daf6d4cf | cümle | **Neden değişti:** Programlar kütüphane fonksiyonlarının imzasına bağımlı kalmasın ve kütüphaneye ileride yeni *overload*'lar ya da varsayılan argümanlar eklenebilsin diye (P0551R3, P0921R2). | P0551R3 §2 (P0684R0'dan alıntı: "do not depend on the signature of standard APIs"), P0921R2 (yeni overload ve varsayılan argüman ekleme hakkı) | doğru |
| ad9546a2 | cümle | C++17'de gelen `std::not_fn`, çağrılabilirin sonucunun mantıksal tersini veren bir çağrılabilir döndürür: | [func.not.fn]/4; n4659'da var, n4140'ta yok | doğru |
| 89330dbf | kod | 4 satır, ilki: `bool cift_mi(int n) { return n % 2 == 0; }` | 2 ve 3 doğrulandı | uygun |
| 3d5143b7 | cümle | Bir çağrılabilirin argümanlarından bazılarını ya da hepsini önceden bağlar. | [func.bind.bind]/4, /7 | doğru |
| cb4eab85 | cümle | Çağrı sırasında verilecek argümanların yerine `std::placeholders` isim alanındaki **placeholder**'lar yazılır: `_1` çağrının birinci, `_2` ikinci argümanıdır. | [func.bind.bind]/7.3 ve [func.bind.place] (n4861 ile n4950'de aynı): _j yerine çağrının j. argümanı geçer, adlar std::placeholders'tadır. Test iki derleyicide, C++20 ve C++23'te 2 11 1 verdi. | doğru |
| 35a37e35 | kod | 12 satır, ilki: `void yaz(int a, int b, int c)` | 10 11 12 ve 2 11 1 doğrulandı | uygun |
| 3db682de | cümle | **Bağlanan argümanlar değerle saklanır:** bir değişken verilirse kopyası tutulur. | [func.bind.bind]/1.5, 1.7: decay_t türünden bound argument entity | doğru |
| 86bbecfd | cümle | Nesnenin kendisi bağlanacaksa `std::ref` kullanılır; `std::cout` kopyalanamadığı ve taşınamadığı için yalnızca `std::ref` ile bağlanabilir. | [func.bind.bind]/2-3, /7.1; [ostream] (kopya kurucu deleted, taşıma protected); test: std::cout ve std::move(std::cout) reddedildi, std::ref(std::cout) derlendi | doğru |
| 9e26e5ae | cümle | *Placeholder* ile verilen argüman ise kopyalanmadan iletilir: | [func.bind.bind]/7.3: placeholder'ın karşılığı std::forward<Uj>(uj), türü Uj&&'dir; kopya yapılmaz (n4861 ile n4950 aynı). Testte kopyalayan ve taşıyan kurucu hiç çağrılmadı, x 11 oldu. | doğru |
| 2a4f5743 | kod | 4 satır, ilki: `void artir(int& a, int& b) { ++a; ++b; }` | 10 21 ve 11 22 doğrulandı | uygun |
| c6986dbe | cümle | Üye fonksiyon da bağlanabilir; nesne ilk argümandır: `std::bind(&Tarih::yil, t)`. | [func.bind.bind]/4, [func.require]/1.1; test: 1993 | doğru |
| a970312c | cümle | **Yeni kodda lambda tercih edin.** Neyin kopyalandığı, neyin referansla alındığı ve argümanların nereye gittiği lambdada açıkça görünür: | Öneri ve gerekçesi; [func.bind.bind]/7'deki örtülü kurallarla uyuşuyor | uygun |
| 1dff80d3 | kod | 6 satır, ilki: `int sinir = 3;` | 2 ve 2 doğrulandı | uygun |
| 87e55a11 | atıf | Cilt I, Kısım 32.3 | 32.3 üye göstericileri | uygun |
| e479ee2c | başlık | 32.4 `std::mem_fn`, `std::not_fn` ve `std::bind`; `std::mem_fn`; `std::not_fn`; `std::bind` | Başlıklar içerikle uyuşuyor | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 42d9d4cc: `std::reference_wrapper<int>`, `++` için örtülü olarak `int&`'e dönüşür

```cpp
#include <functional>

constexpr int f()
{
    int x = 1;
    std::reference_wrapper<int> r{x};
    ++r;
    return x;
}
static_assert(f() == 2);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 798a4f1d | `std::function`, verilen nesnenin bir kopyasını tutar; `std::function` kopyalanınca o da kopyalanır. |  doğru |
| 6e8266cb | Bir referans hayata geldikten sonra başka bir nesneye bağlanamaz ve kaplarda öğe olamaz: `std::vector<int&>` sentaks hatasıdır. |  doğru |
| e402fa8e | **C++20 öncesi:** `&std::string::size` gibi bir gösterici oluşturmak yasak değildi, ama gerçekleme üye fonksiyonu farklı bir imzayla bildirebildiği için göstericinin türü garanti değildi. |  doğru |
| 5e11e05a | Bu yüzden tutulan nesne kopyalanabilir olmalıdır: `std::unique_ptr`'yi kendi içine taşıyan bir lambda (`[p = std::move(p)]`) verilemez. |  doğru |
| 42d9d4cc | `T&` beklenen yerde dönüşüm örtülüdür, `++r` bu sayede çalışır. |  doğru |
| f7e4d392 | Nesne ilk argüman olur; nesnenin kendisi, göstericisi ya da akıllı göstericisi verilebilir: |  doğru |
| e6d466ad | Çağrılabiliri yalnızca hemen çağıracak bir fonksiyonda ise şablon parametresi yeter; `std::function` çağrıyı dolaylı yapar ve bunun ek bir maliyeti olabilir (Cilt II, Kısım 14.3). |  doğru |
| c8f7a5d3 | Sınıfın kendi üye fonksiyonu içinde `(this->*f)(100)` yazılır. |  doğru |
| 21f473ea | Bu çalışır, çünkü `std::reference_wrapper` nesnesi çağrıldığında çağrıyı gösterdiği nesneye iletir. |  doğru |
| 00273f9f | **C++20 ile:** Böyle bir gösterici oluşturan programın davranışı belirtilmemiştir; program derlenmeyebilir de. |  doğru |

## Akıcılık notları
