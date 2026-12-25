# Tarama — Cilt II Kısım 17 (Aralık 2026, ikinci tur)

Kısım 17'deki normatif iddialar; birinci turun tablosu `tarama/2026-10/cilt-2-kisim-17.md`.
"Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda aykırı), **eksik** (doğru ama
standardın söylediğinden dar ya da geniş), **gerçekleme** (standardın söylemediği bir
gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim tanıtımı, atıf, yazım).
Kaynaklar C++23 (N4950) bölüm adlarıyla; C++11 metni N3337, C++14 metni N4140, C++17 metni
N4659. Kusur raporları CWG listesinin 121. sürümünden (2026-10-10). 17.0 normatif iddia
içermiyor. 17.6 ve 17.9 ilk kez taranıyor (birinci turda panelden yeni geçtikleri için
atlanmışlardı).

Tablo, `BAKIM.md`, "Doğruluk taraması"ndaki dört kurala göre tamamlandı (47–67. satırlar).
Kısmın bölümlerine değen ve N4950'den sonra kabul edilen kusur raporlarından ikisi metni
etkiliyor: CWG 2719 (13, 37) ve CWG 2929 (22). CWG 2684, 2941, 3011 ve 3100'ün metni
okundu; kitaptaki cümleleri değiştirmiyorlar. LWG listesine bölüm ve başlık düzeyinde
bakıldı; bu kısmı ilgilendiren çıkmadı.

**Sonuç:** 67 iddianın 52'si doğru; 2'si düzeltilmeli, 10'u eksik, 3'ü gerçekleme.

**İşlem (2026-12):** iddia tablosu ve test kodları hazır. Düzeltmeler henüz metne
işlenmedi ve panelden geçmedi.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 17.1 | "`operator new`, imzası `void* operator new(std::size_t)` olan sıradan bir fonksiyondur. `new` ifadesi arka planda onu çağırır" | [new.delete.single]/1, [expr.new]/19: hizalaması `__STDCPP_DEFAULT_NEW_ALIGNMENT__`'ten büyük türlerde `operator new(std::size_t, std::align_val_t)` çağrılır (C++17, P0035R4). Kitapta `std::align_val_t` hiç geçmiyor, 17.8 ise genişletilmiş hizalamayı anlatıyor. Ekim turunun brief'i hizalı `new`'u bilerek tur dışında bırakmıştı; eklemek kapsam kararıdır | eksik (test 1) |
| 2 | 17.1 | "`new` ifadesi arka planda onu çağırır" | [expr.new]/13: gerçekleme, yerine başkası konabilen *(replaceable)* global ayırma fonksiyonuna yapılan çağrıyı atlayabilir. C++14'ten beri (N4140'ta var, N3337'de yok). Sınıf düzeyindeki `operator new` bunun dışındadır | eksik |
| 3 | 17.1 | `std::malloc`'tan üç fark: new handler'ı çağırıp yeniden dener; handler yoksa `std::bad_alloc` gönderir; program yerini alabilir | [new.delete.single]/2, /4; [c.malloc] | doğru |
| 4 | 17.1 | `delete` önce sonlandırıcı işlevi, sonra bir `operator delete`'i çağırır | [expr.delete]/6–7. Tek istisna C++20'nin *destroying operator delete* biçimidir; kitabın kapsamında yok | doğru |
| 5 | 17.1 | Çağrılan `operator delete`: `(void*)` ya da `(void*, std::size_t)` | [expr.delete]/10.2: 1. satırdaki türlerde `std::align_val_t` parametreli biçim yeğlenir. Kapsam notu 1. satırdaki gibi | eksik (test 1) |
| 6 | 17.1 | Global boyutlu biçim C++14'ten beri; seçim kuralı; `int` dizisinde belirtilmemiş | N3778; [expr.delete]/10.5–10.6 | doğru |
| 7 | 17.2 | Sınıf düzeyindeki fonksiyonlar örtülü olarak `static`'tir | [class.free]/1, /3 | doğru |
| 8 | 17.2 | Yalnızca `operator new` *overload* edilirse global `operator delete` çağrılır; `std::malloc` belleği için tanımsız davranıştır | [expr.new]/26–28, [expr.delete]/9.2, [new.delete.single]/10. Birinci turun 1. testi | doğru |
| 9 | 17.2 | Dizi biçimleri ayrıdır | [expr.new]/11, [class.free]/2 | doğru |
| 10 | 17.2 | Sınıfta yalnızca boyutlu biçim varsa boyut ona geçirilir; ikisi varsa boyutsuz seçilir | [expr.delete]/10.3–10.4, /11. Birinci turun 2. testi | doğru |
| 11 | 17.3 | `new` ile adres verilir; ayırma adımı atlanır, yalnızca kurucu işlev çağrılır | [new.delete.placement]/2–3, ama ad önce sınıf kapsamında aranır ([expr.new]/12, [class.free]/2 örneği): kendi `operator new`'u olan sınıfta `new (tampon) T` sentaks hatasıdır, `::new (tampon) T` yazılır. Kısım 17.2'nin `Myclass`'ı tam bu durumdadır, 17.3 de `Myclass` kullanıyor | eksik (test 2) |
| 12 | 17.3 | `delete` yazılamaz, çünkü ortada `operator new` ile ayrılmış bellek yoktur | [new.delete.single]/10. Birinci tur kaynak olarak [expr.delete]/2'yi vermişti; o madde tek nesnede yetmez, çünkü *placement new* de bir *new ifadesidir* | doğru |
| 13 | 17.3 | `alignas` olmazsa "hizalama hatası oluşabilir" | CWG 2719 (Haziran 2023'te kusur raporu olarak kabul edildi), [basic.align]/1: hizalaması uygun olmayan bellekte nesne oluşturmaya çalışmak tanımsız davranıştır. 17.8 aynı durum için "tanımsız davranıştır" diyor | eksik (test 3) |
| 14 | 17.4 | `operator new` başarısız olunca handler çağrılır, ayırma yeniden denenir (döngü) | [new.delete.single]/4: bu, kütüphanenin **varsayılan** tanımının davranışıdır. Programın kendi koyduğu ya da sınıf düzeyindeki fonksiyon döngüyü kendisi yazmazsa handler çağrılmaz; 17.2'deki örnek de çağırmıyor | eksik (test 4) |
| 15 | 17.4 | Handler üç şeyden birini yapmak zorundadır; biri `std::bad_alloc` göndermek | [new.handler]/2.2: `std::bad_alloc` ya da ondan türeyen bir sınıf | eksik (test 4) |
| 16 | 17.4 | `std::set_new_handler` önceki handler'ı döndürür | [set.new.handler]/2 | doğru |
| 17 | 17.5 | Statik ilk değer verme (sabit, sıfırla) her dinamik ilk değer vermeden önce tamamlanır; gerçekleme dinamik olanı statik yapabilir | [basic.start.static]/2–3 | doğru |
| 18 | 17.5 | Dinamik ilk değer vermenin ertelenmesi gerçeklemeye bağlıdır; ertelenirse ODR kullanımından önce yapılır | [basic.start.dynamic]/4–5 | doğru |
| 19 | 17.5 | Sıralı, kısmen sıralı, sırasız; `inline` değişken örneği; arayüz bağımlılığı | [basic.start.dynamic]/1–3 | doğru |
| 20 | 17.5 | Kurucu işlevi çalışmamış sınıf nesnesine erişim tanımsızdır; skalerde sıfır ya da son değer okunur, hangisi belirtilmemiştir | [class.cdtor]/1, [basic.start.static]/3 ve notu | doğru |
| 21 | 17.5 | Yerel `static` denetim bildirimden ilk geçtiğinde ilk değer alır; eşzamanlı gelen iş parçacığı bekler | [stmt.dcl]/3 | doğru |
| 22 | 17.5 | "Hayatın sonlanma sırası, hayata gelme sırasının tersidir" | CWG 2929 (Kasım 2025'te kusur raporu olarak kabul edildi), güncel taslakta [basic.start.term]/3: sonlandırması sabit ifade olan nesneler *(constant destruction)* öbür bütün statik ömürlü nesnelerden ve `std::atexit` fonksiyonlarından sonra yok edilir. Sınıf olmayan türler hep böyledir ([expr.const]/9.1). Ters sıra kuralı yalnızca kalanlar içindir | eksik (test 5) |
| 23 | 17.6 | Döndürülen referans için ömür uzamaz, çünkü "uzatma, referansın bağlandığı kapsamla sınırlıdır. Referans fonksiyondan döndüğünde o kapsam kapanır ve geçici nesne yok edilir" | [class.temporary]/6.11: ömür hiç uzatılmaz; geçici nesne `return` deyimindeki tam ifadenin sonunda yok edilir. Sonuç doğru, gerekçe yanlış; bölümün konusu gerekçedir | düzeltilmeli (test 6) |
| 24 | 17.6 | `bozuk()` örneği geçerli koddur, sentaks hatası değildir | [class.temporary]/6.11, [dcl.init.ref]. P2748R5 (C++26) bunu sentaks hatası yaptı, ama kusur raporu olarak kabul edilmedi (N4982, CWG Poll 2: "Apply the changes"); ufkun dışında | doğru |
| 25 | 17.6 | Kurucu işlevin referans parametresine bağlanan geçici nesne tam ifadenin sonuna kadar yaşar; var olan referans üzerinden bağlama uzatmaz | [class.temporary]/6, /6.9 | doğru |
| 26 | 17.6 | Küme parantezli bileşik tür ilk değer vermesinde, `new` ifadesi dışında, ömür uzar | [class.temporary]/6.12 ve notu. Parantezle ilk değer vermede uzamaz (/6.10, C++20); Kısım 16.6 parantezli biçimi bu farkı söylemeden tanıtıyor | eksik (test 7) |
| 27 | 17.6 | Geçici nesneyi ilk değer verme listesinde bağlamak sentaks hatasıdır; C++14 metni izin veriyordu; CWG 1696, C++17 | [class.base.init]/8; N3337 ve N4140 [class.temporary]/5; N4659 [class.base.init]; CWG 1696 (Kasım 2014'te kusur raporu) | doğru |
| 28 | 17.7 | `std::allocator`: "Kapların bellek ayırma biçimini değiştirmeye yarayan ilke sınıfıdır" | [default.allocator], [allocator.members]/5, /12: `std::allocator` kapların **varsayılan** ayırıcısıdır, belleği `::operator new` ile alır. Biçimi değiştiren, onun yerine verilen ayırıcıdır | düzeltilmeli (test 8) |
| 29 | 17.7 | 17.2'deki *overload*'dan farkı kap düzeyinde çalışmasıdır | [allocator.members]/5: `std::vector<Myclass>`, `Myclass::operator new`'u çağırmaz | doğru (test 8) |
| 30 | 17.7 | Asgari arayüz; kurucu işlevler, `==` ve `deallocate` hata göndermez | [allocator.requirements.general]/49, /55, /64, /66, /68, /70 | doğru |
| 31 | 17.7 | `rebind` için varsayılanın koşulu | [allocator.traits.types]/11 | doğru |
| 32 | 17.7 | Durumsuz ayırıcının kabın boyutunu artırmaması zorunlu değildir | Standartta böyle bir şart yok; Kısım 6.8 | doğru |
| 33 | 17.8 | `alignof(char)` 1'dir; `int` ve `double` gerçeklemeye bağlıdır | [basic.align]/1, /6; [expr.sizeof]/1 | doğru |
| 34 | 17.8 | Sınıfın hizalaması için alt sınır; bit alanları ve referanslar | [basic.align]/1, [class.bit]/1, [dcl.ref]/4 | doğru |
| 35 | 17.8 | `alignas` yalnızca artırır; genişletilmiş hizalamanın desteği gerçeklemeye bağlıdır | [dcl.align]/5, [basic.align]/3 | doğru |
| 36 | 17.8 | `alignas(std::max_align_t)` her skaler tür için uygundur | [support.types.layout]/5 | doğru |
| 37 | 17.8 | Hizasız adrese yerleştirme tanımsız davranıştır | CWG 2719, [basic.align]/1 | doğru (test 3) |
| 38 | 17.8 | `std::hardware_destructive_interference_size` "önbellek satırı boyutunu bildiren sabittir" | [hardware.interference]/1: eşzamanlı erişilen iki nesne arasında, çekişmeden doğan yavaşlamayı önlemek için **önerilen en küçük uzaklık**; değeri gerçeklemeye bağlıdır, en az `alignof(std::max_align_t)`'dir. Standart önbellek satırından söz etmez | gerçekleme (test 9) |
| 39 | 17.9 | Silici `std::unique_ptr` türünün parçasıdır; fonksiyon göstericisi silici kurucuya verilmek zorundadır; C++20'de *stateless lambda* varsayılan kurulur; taşıyarak atama koşulu | [unique.ptr.single.general], [unique.ptr.single.ctor]/5, [unique.ptr.single.asgn]/6 | doğru |
| 40 | 17.9 | `std::unique_ptr` boş göstericiyi siliciye vermez, `std::shared_ptr` verir; silici hata göndermemelidir | [unique.ptr.single.dtor]/1–2, [util.smartptr.shared.const]/10–12, [util.smartptr.shared.dest]/1.2 | doğru (test 10) |
| 41 | 17.9 | "Silici, aşağıda anlatılan kontrol bloğunda saklanır. Bu yüzden silicileri farklı iki `std::shared_ptr<std::FILE>` aynı türdendir" | [util.smartptr.shared.const]/11: `std::shared_ptr` siliciye sahiptir; nerede saklandığı söylenmez. Türlerin aynı olmasının nedeni silicinin şablon parametresi olmamasıdır. Bölümün devamı kontrol bloğunu gerçekleme ayrıntısı sayıyor; bu cümle o düzeltmede kalmış | gerçekleme |
| 42 | 17.9 | Yalnızca gösterici alan kurucu göstericiyi statik türüyle sahiplenir; `Derived` olarak yok edilir; `use_count` 1'dir | [util.smartptr.shared.const]/6–7, [util.smartptr.shared.dest]/1.3 | doğru (test 10) |
| 43 | 17.9 | `std::make_shared` için en fazla bir ayırma önerilir | [util.smartptr.shared.create]/7.1 | doğru |
| 44 | 17.9 | `enable_shared_from_this` tabanı erişilebilir ve belirsizliksiz olmalıdır; `public` unutulursa derlenir, `std::bad_weak_ptr` gönderilir | [util.smartptr.shared.const]/1, [util.smartptr.enab]/7 | doğru (test 10) |
| 45 | 17.9 | Standart Notu: C++17 öncesi tanımsız, C++17 ile `std::bad_weak_ptr`; `weak_from_this` C++17 | N4140 [util.smartptr.enab]/7 ("Requires: ... at least one `shared_ptr` instance"); N4659 aynı bölüm; P0033R1 | doğru |
| 46 | Kısım 17 | Atıflar (Cilt I 2.5, 2.7, 8.3, 15.1, 15.2, 17.7, 25.3–25.5; Cilt II 6.8, 6.13, 11.2, 12.8, 14.3, 14.5, 14.9, 15.10, 15.11, 16.6, 18.4) | Başlıklar okundu; hepsi konusunu gösteriyor | doğru |
| 47 | 17.1 | `new T` bellek ayırır ve kurucu işlevi çağırır; `operator new` yalnızca ham bellek ayırır | [expr.new]/11, /23; [new.delete.single]/1. Yerleşik tür ayrımı Cilt I 15.2'de | doğru |
| 48 | 17.3 | Kullanım alanları: kapların ham bellekte eleman oluşturması, `std::optional` ve `std::variant`'ın içlerindeki nesneyi yönetmesi | Kaplar için: [allocator.traits.members]/6, [specialized.construct]/2 (`::new (voidify(*location)) T(...)`). `std::optional` ve `std::variant` için standart yalnızca nesnenin kendi belleklerinde durduğunu ve ek bellek kullanılamayacağını söyler ([optional.optional.general]/1, [variant.variant.general]/1); nasıl oluşturulduğunu söylemez | gerçekleme |
| 49 | 17.4 | Handler hiçbir şey yapmazsa döngü sonsuza gider | [new.delete.single]/4.3–4.4 | doğru (test 14) |
| 50 | 17.5 | `constexpr` ya da `constinit` nesneyi statik ilk değer verme aşamasına taşır | [dcl.constinit]/2 ve notu, [expr.const]/2, [basic.start.static]/2 | doğru |
| 51 | 17.5 | Standart, akım nesneleri için Nifty Counter'a benzer bir davranış ister | [iostream.objects.overview]/3, /5 | doğru |
| 52 | 17.5 | Her nesne için ayrı ayrı bir kez yapılacak işte `std::call_once` kullanılır | [thread.once.callonce]; Kısım 15.11 | doğru |
| 53 | 17.5 | Sonlanmada da aynı belirsizlik vardır; sonlandırıcı işlev yok edilmiş bir global nesneye erişebilir | [basic.start.term]/3: sıra, ilk değer vermenin sırasına bağlıdır; farklı çeviri birimlerinde o da belirsizdir. Sonlandırması sabit ifade olan nesneler için bkz. 22 | doğru |
| 54 | 17.6 | "İkisinin ortak nedeni şudur: ömür uzatma, derleyicinin yerel olarak görebildiği bir bağlamda çalışır" | Standart böyle bir gerekçe vermez. Kural, referansın bağlandığı ifadenin biçimine ([class.temporary]/6.1–6.8) ve sayılan istisnalara (/6.9–6.12) bakar | eksik |
| 55 | 17.6 | Aynı uyarı `std::string_view` ve `std::span` için de geçerlidir | Kısım 11.2; `tarama/2026-11/cilt-2-kisim-11.md`, 5 ve 6 | doğru |
| 56 | 17.8 | Adres hizalamanın katıdır; elemanlar arasına dolgu girebilir, `sizeof` toplamdan büyük olabilir | [basic.align]/1, [class.mem.general], [expr.sizeof]/2 | doğru |
| 57 | 17.9 | Varsayılan silici `delete` uygular | [unique.ptr.dltr.dflt]/4, [util.smartptr.shared.dest]/1.3 | doğru |
| 58 | 17.9 | Silici türleri farklı `std::unique_ptr`'lar farklı türlerdir; `d1 = std::move(d2);` derlenir, `d1 = std::move(dosya);` derlenmez | [unique.ptr.single.asgn]/6.3 | doğru (test 12) |
| 59 | 17.9 | Silici `std::unique_ptr` nesnesinin içinde saklanır; boyut etkisi yaygın gerçeklemelere aittir | [unique.ptr.single.ctor]/3, /7 ("stored deleter"); metin boyutu gerçekleme diye sunuyor | doğru |
| 60 | 17.9 | `std::make_shared` özel silici kabul etmez | [util.smartptr.shared.create]/3: argümanlar nesnenin ilk değeridir | doğru |
| 61 | 17.9 | `std::fclose`'a boş gösterici vermek tanımsız davranıştır | C standardı, 7.1.4/1 (N1570) | doğru |
| 62 | 17.9 | `use_count` sahipliği paylaşanların sayısıdır, `expired()` sahipliğin bitip bitmediğini söyler; iki sayaç yaygın gerçeklemedir | [util.smartptr.shared.obs]/13, [util.smartptr.weak.obs]/1–2 | doğru (test 13) |
| 63 | 17.9 | `std::unique_ptr<Derived>`'dan `std::unique_ptr<Base>`'e dönüşümde silici `std::default_delete<Base>` olur; sanal sonlandırıcı yoksa silme tanımsızdır | [unique.ptr.dltr.dflt]/1–2, [expr.delete]/3 | doğru (test 13) |
| 64 | 17.9 | Aynı adresten iki `std::shared_ptr` (`this`'ten kurmak dahil) çifte yıkıma yol açar | [util.smartptr.shared.const]/6–7, [new.delete.single]/10 | doğru |
| 65 | 17.9 | `std::make_shared` ile ayrılan ortak blok son `std::weak_ptr`'a kadar geri verilemez; `new` ile kurmak nesnenin belleğini erken geri verdirir | Metin ortak bloğu yaygın gerçekleme diye sunuyor; ikinci yarı [util.smartptr.shared.dest]/1.3 | doğru |
| 66 | 17.9 | `shared_from_this`, tabandaki `std::weak_ptr`'dan üretir; örnekte `use_count` 2 olur | [util.smartptr.enab]/7–8 | doğru (test 13) |
| 67 | 17.9 | Standart Notu, "Neden değişti": C++17, `std::weak_ptr`'ın ne zaman doldurulacağını kesinleştirdi | P0033R1, III ve IV | doğru |

## Önerilen düzeltmeler

Panele gidecek taslağın dayanağı; metin değildir.

- **17.1 (1, 2, 5):** Hizalaması olağandan büyük türler için C++17'den beri
  `std::align_val_t` alan `operator new` ve `operator delete` biçimleri olduğu söylenmeli,
  Kısım 17.8'e atıf verilmeli (kapsam kararı kullanıcının). Global fonksiyonlara yapılan
  çağrının atlanabildiği tek cümleyle eklenmeli.
- **17.3 (11, 13, 48):** Kendi `operator new`'u olan sınıfta `::new (tampon)` yazılacağı
  eklenmeli; "hizalama hatası oluşabilir" yerine "tanımsız davranıştır" denmeli. `std::optional` ve
  `std::variant` örneği kullanım alanı olarak kalabilir, ama standardın şartı gibi durmamalı.
- **17.4 (14, 15):** Döngünün varsayılan tanıma ait olduğu, 17.2'deki gibi yazılan
  fonksiyonun handler'ı çağırmadığı söylenmeli; "ya da ondan türeyen bir hata" eklenmeli.
- **17.5 (22):** Ters sıra kuralının dışında kalan nesneler tek cümleyle eklenmeli.
- **17.6 (23, 26, 54):** Birinci istisnanın gerekçesi [class.temporary]/6.11'e göre yeniden
  yazılmalı; sondaki "ortak neden" paragrafı standardın kuralıyla değiştirilmeli. Parantezli bileşik
  tür ilk değer vermesinde ömrün uzamadığı eklenmeli.
- **17.7 (28):** `std::allocator` varsayılan ayırıcı olarak tanıtılmalı; değiştirme işi
  programın verdiği ayırıcıya bağlanmalı.
- **17.8 (38):** Sabit, standardın tanımıyla anlatılmalı; önbellek satırı amaç olarak kalabilir.
- **17.9 (41):** Neden–sonuç cümlesi silicinin şablon parametresi olmamasına bağlanmalı.

## Başka kısımlar için not

- **Cilt I 8.6:** `int& bozuk() { int x = 10; return x; }` örneği için "Bu kod sentaks hatası
  değildir" deniyor. C++20'de doğru; C++23'te `return x` ifadesindeki `x` X-Value sayılır
  ([expr.prim.id.unqual]/4, P2266R3) ve `const` olmayan L-Value referans ona bağlanamaz: sentaks
  hatasıdır. Kümülatif ilkeye aykırı. Birinci tur bu cümleyi yalnızca C++20'ye göre
  doğrulamıştı (`tarama/2026-10/cilt-1-kisim-08.md`, 17). Cilt I Kısım 8 taramasında ele
  alınacak (test 11). Cilt I'in 493 kod bloğu deneme için C++23 ile derlendi; derlenmeyen tek
  blok budur.

## Test 1 — iddia 1 ve 5: olağandan büyük hizalamada `std::align_val_t` alan biçimler çağrılır

```cpp
#include <cstdio>
#include <cstdlib>
#include <new>

int hizali_new = 0;
int hizali_delete = 0;

void* operator new(std::size_t n, std::align_val_t h)
{
    ++hizali_new;
    std::size_t a = static_cast<std::size_t>(h);
    if (void* p = std::aligned_alloc(a, (n + a - 1) / a * a))
        return p;
    throw std::bad_alloc{};
}
void operator delete(void* p, std::align_val_t) noexcept { ++hizali_delete; std::free(p); }
void operator delete(void* p, std::size_t, std::align_val_t) noexcept
{
    ++hizali_delete;
    std::free(p);
}

struct alignas(4 * __STDCPP_DEFAULT_NEW_ALIGNMENT__) Genis { char c; };

int main()
{
    Genis* volatile g = new Genis;
    delete g;
    int* volatile i = new int;
    delete i;
    std::printf("%d %d\n", hizali_new, hizali_delete);     // 1 1: yalnızca Genis için
}
```

## Test 2 — iddia 11: sınıfın kendi `operator new`'u placement biçimini gizler

```cpp
#include <new>

struct Havuzlu {
    static void* operator new(std::size_t n) { return ::operator new(n); }
    static void operator delete(void* p) noexcept { ::operator delete(p); }
};

alignas(Havuzlu) unsigned char tampon[sizeof(Havuzlu)];

void f()
{
    Havuzlu* p = ::new (tampon) Havuzlu;     // geçerli: ad global kapsamda aranır
    p->~Havuzlu();
    Havuzlu* q = new (tampon) Havuzlu;       // sentaks hatası: sınıftaki ad globali gizler
}
```

## Test 3 — iddia 13 ve 37: hizasız adreste nesne oluşturmak

```cpp
#include <cstdio>
#include <new>

alignas(int) unsigned char tampon[2 * sizeof(int)];

int main()
{
    int* p = new (tampon + 1) int{5};      // hizasız adres: tanımsız davranış
    std::printf("%d\n", *p);
}
```

## Test 4 — iddia 14 ve 15: sınıfın kendi fonksiyonu handler'ı çağırmaz

```cpp
#include <cstdio>
#include <new>

struct Doyumsuz {
    static void* operator new(std::size_t) { throw std::bad_alloc{}; }
    static void operator delete(void*) noexcept { }
};

struct Ozel : std::bad_alloc { };

int cagri = 0;

void handler()
{
    ++cagri;
    throw Ozel{};      // std::bad_alloc'tan türeyen bir hata da gönderilebilir
}

int main()
{
    std::set_new_handler(handler);
    try { delete new Doyumsuz; } catch (const std::bad_alloc&) { }
    std::printf("%d\n", cagri);      // 0
}
```

## Test 5 — iddia 22: sonlandırması sabit ifade olan nesne en son yok edilir

Çıktı kuralı tek başına kanıtlamaz; örnek, kusur raporunun tanımlı kıldığı erişimi gösterir.

```cpp
#include <cstdio>

int oku() { return 5; }

extern int sayi;
struct Son { Son() { } ~Son() { std::printf("%d\n", sayi); } };

Son son;             // önce hayata gelir, sonlandırıcı işlevi sayi'yi okur
int sayi = oku();    // sonra hayata gelir; int olduğu için son'dan sonra yok edilir

int main() { }       // 5
```

## Test 6 — iddia 23: `return` ifadesindeki geçici nesne tam ifadenin sonunda yok edilir

```cpp
#include <cstdio>

struct Gecici {
    const char* ad;
    ~Gecici() { std::printf("~%s ", ad); }
};

const Gecici& dondur()
{
    return Gecici{"yan"}, Gecici{"bagli"};
}

int main()
{
    {
        const Gecici& r = (Gecici{"yan"}, Gecici{"bagli"});
        std::printf("%s | ", r.ad);     // ~yan bagli | ~bagli: bağlanan nesnenin ömrü uzadı
    }
    std::printf("\n");
    /*
    * ~bagli ~yan | cagiran: ikisi de return ifadesinin sonunda, ters sırayla yok oldu;
    * dönen referans kullanılmıyor, kullanılsaydı tanımsız davranış olurdu
    */
    dondur();
    std::printf("| cagiran\n");
}
```

## Test 7 — iddia 26: küme parantezi ömrü uzatır, parantez uzatmaz

```cpp
#include <cstdio>

struct Gecici { ~Gecici() { std::puts("gecici yok edildi"); } };
struct Kume { const Gecici& r; };

int main()
{
    {
        Kume a{Gecici{}};
        std::puts("a kullanilabilir");     // geçici nesne bundan sonra yok edilir
    }
    {
        Kume b(Gecici{});                  // geçici nesne burada yok edilir
        std::puts("b.r dangling");
    }
}
```

## Test 8 — iddia 28 ve 29: `std::allocator` sınıfın `operator new`'unu çağırmaz

```cpp
#include <cstdio>
#include <memory>
#include <vector>

int sinif_new = 0;

struct Myclass {
    int x{};
    static void* operator new(std::size_t n) { ++sinif_new; return ::operator new(n); }
    static void operator delete(void* p) noexcept { ::operator delete(p); }
};

template<typename T>
struct Sayan {
    using value_type = T;
    static inline int ayirma = 0;
    Sayan() = default;
    template<typename U>
    Sayan(const Sayan<U>&) noexcept { }
    T* allocate(std::size_t n) { ++ayirma; return std::allocator<T>{}.allocate(n); }
    void deallocate(T* p, std::size_t n) noexcept { std::allocator<T>{}.deallocate(p, n); }
    friend bool operator==(const Sayan&, const Sayan&) noexcept { return true; }
};

int main()
{
    std::vector<Myclass> v(3);
    std::printf("%d\n", sinif_new);                    // 0
    std::vector<Myclass, Sayan<Myclass>> w(3);
    std::printf("%d\n", Sayan<Myclass>::ayirma > 0);   // 1: ayırma biçimini Sayan değiştirdi
}
```

## Test 9 — iddia 38: standardın verdiği tek alt sınır

```cpp
#include <cstddef>
#include <new>

static_assert(std::hardware_destructive_interference_size >= alignof(std::max_align_t));
```

## Test 10 — iddia 40, 42 ve 44

```cpp
#include <cstdio>
#include <memory>

struct Base { ~Base() { std::puts("~Base"); } };
struct Derived : Base { ~Derived() { std::puts("~Derived"); } };

class Gizli : std::enable_shared_from_this<Gizli> {      // public unutulmuş
public:
    void dene()
    {
        try { shared_from_this(); }
        catch (const std::bad_weak_ptr&) { std::puts("bad_weak_ptr"); }
    }
};

int main()
{
    { std::shared_ptr<Base> p{new Derived}; }            // ~Derived ~Base

    auto sil = [](int* p) { std::puts(p ? "dolu" : "bos"); delete p; };
    { std::shared_ptr<int> s{static_cast<int*>(nullptr), sil}; }     // bos
    { std::unique_ptr<int, decltype(sil)> u{nullptr, sil}; }         // silici çağrılmaz

    std::make_shared<Gizli>()->dene();                   // bad_weak_ptr
}
```

## Test 11 — Cilt I 8.6 notu: C++23'te yerel nesneye `const` olmayan L-Value referans

```cpp
int& bozuk()
{
    int x = 10;
    return x;        // C++23'te sentaks hatası
}
```

## Test 12 — iddia 58

```cpp
#include <cstdio>
#include <memory>
#include <type_traits>
#include <utility>

struct DosyaKapat { void operator()(std::FILE* f) const { if (f) std::fclose(f); } };
void kapat(std::FILE* f) { if (f) std::fclose(f); }

void f()
{
    auto sil = [](std::FILE* f) { if (f) std::fclose(f); };
    std::unique_ptr<std::FILE, decltype(&kapat)> d1{nullptr, kapat};
    std::unique_ptr<std::FILE, decltype(sil)> d2{nullptr};          // C++20: silici verilmedi
    std::unique_ptr<std::FILE, DosyaKapat> dosya;
    static_assert(!std::is_same_v<decltype(d1), decltype(d2)>);
    d1 = std::move(d2);
    d1 = std::move(dosya);      // sentaks hatası
}
```

## Test 13 — iddia 62, 63 ve 66

```cpp
#include <cstdio>
#include <memory>
#include <type_traits>
#include <vector>

struct Base { };
struct Derived : Base { };
using Donusum = decltype(std::unique_ptr<Base>{std::unique_ptr<Derived>{}});
static_assert(std::is_same_v<Donusum::deleter_type, std::default_delete<Base>>);

class Gorev : public std::enable_shared_from_this<Gorev> {
public:
    void kaydet(std::vector<std::shared_ptr<Gorev>>& kuyruk)
    {
        kuyruk.push_back(shared_from_this());
    }
};

int main()
{
    auto g = std::make_shared<Gorev>();
    std::vector<std::shared_ptr<Gorev>> kuyruk;
    g->kaydet(kuyruk);
    std::printf("%ld\n", g.use_count());                 // 2

    std::weak_ptr<Gorev> w = g;
    kuyruk.clear();
    g.reset();
    std::printf("%d\n", w.expired());                    // 1

    Gorev sahipsiz;
    std::printf("%d\n", sahipsiz.weak_from_this().expired());     // 1
}
```

## Test 14 — iddia 49: bellek sağlamadan dönen handler yeniden çağrılır

Fonksiyon burada yalnızca derlenir, çünkü denetimin kullandığı adres denetleyicisi bu
büyüklükteki isteği handler'a ulaşmadan reddeder. Denetleyicisiz ayrıca çalıştırıldı: handler
üçüncü çağrıda programı sonlandırdı.

```cpp
#include <cstdio>
#include <cstdlib>
#include <new>

int cagri = 0;

void handler()
{
    if (++cagri == 3)
        std::exit(0);      // gerçek bir handler ya bellek sağlar ya hata gönderir ya da sonlandırır
}

void dene()
{
    std::set_new_handler(handler);
    void* p = ::operator new(static_cast<std::size_t>(-1) / 2);
    ::operator delete(p);
}
```
