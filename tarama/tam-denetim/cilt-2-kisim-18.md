# Tam denetim — Cilt II Kısım 18

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-17-18)

`gecisler/cilt-2-ileri/kisim-17-18.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 293520f3 | cümle | Kısım 17.5'te, statik ömürlü nesnelerin hayata gelme sırasından doğan sorunun bir çözümünün ilk değeri derleme zamanına taşımak olduğu söylendi. | Hafif: Eski tablonun bulgusu (2026-10, satır 23 ve 27). Standart "derleme zamanı" demez; statik ilk değer verme, dinamik olandan önce tamamlanan aşamadır ([basic.start.static]/2). 17.5 ve 18.4 buna göre düzeltilmişti (17.5: "statik ilk değer verme aşamasına taşırsanız"); geçiş metni eski kaldı. | gerçekleme |
| eb8c747d | cümle | Bu bölüm, derleme zamanında yapılabilecek hesabın C++11'den bu yana nasıl genişlediğini ve bu süreçte dile eklenen üç anahtar sözcüğü ele alıyor. | N3337 [dcl.constexpr] (constexpr, C++11); N4861 [dcl.constexpr]/1 ve [dcl.dcl] belirteç listesi (consteval, constinit); N4659'da ikisi yok | doğru |
| 434bfd93 | atıf | Cilt II, Kısım 17.5 | 17.5 açıldı: hayata gelme sırası ve çözümler orada | uygun |

## Kısım 18 — Derleme Zamanı Hesaplamanın Evrimi

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| df634df8 | atıf | Cilt II, Kısım 18 | kısmın kendi başlığı | uygun |
| 406f450e | başlık | Kısım 18 — Derleme Zamanı Hesaplamanın Evrimi | kısmın kendi başlığı | uygun |

## 18.1 `constexpr` fonksiyonların gevşeyen kısıtları

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-01-constexpr-fonksiyonlarin-gevseyen-kisitlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 556d096f | cümle | Cilt I, Kısım 6.6'da `constexpr` fonksiyonların sabit ifadede yürütülen koduna sınır konduğu söylenmiş, bu sınırların standarttan standarda gevşediği buraya bırakılmıştı. | Cilt I 6.6 açıldı: "Sabit ifadede neler yapılamaz?" paragrafı ve Cilt II Kısım 18'e bırakan son cümle | doğru |
| 3e0205b7 | cümle | **C++11.** Gövdede `return` dışında yalnızca boş deyimler, `static_assert` bildirimleri, sınıf ya da numaralandırma tanımlamayan `typedef` ve takma ad bildirimleri, `using` bildirimleri ve yönergeleri bulunabilirdi; çalışan tek deyim bir `return`'dü. | N3337 [dcl.constexpr]/3.4.1-3.4.6 (liste birebir), 3.4.6 "exactly one return statement" | doğru |
| 2e441393 | cümle | Döngü, yerel değişken, `if` deyimi yazılamazdı. | N3337 [dcl.constexpr]/3.4 (listede bildirim, if ve yineleme deyimi yok; örnekteki g "error") | doğru |
| 594dc1d5 | cümle | Koşullu hesaplama `?:`, `&&` ve `\|\|` ile yapılabiliyordu; tekrarlama için genellikle özyineleme kullanılıyordu. | N3337 [dcl.constexpr]/3.4, /3 örneği (abs, ?:), [expr.const]/2; test c11.cpp | doğru |
| dbd4e309 | kod | 4 satır, ilki: `constexpr int faktoriyel(int n)          // C++11'de tek yol` | Hafif: Yorumdaki "C++11'de tek yol" doğru değil ve hemen üstteki "genellikle özyineleme kullanılıyordu" cümlesiyle çelişiyor. N3337 [dcl.constexpr]/3.4'e uyan özyinelemesiz yazımlar da var; ör. constexpr bir tablodan okuyan `return tablo[n];` iki derleyicide C++11 ile derleniyor (test c11.cpp). Kodun kendisi doğru. | sorun |
| 80e8d815 | cümle | **C++14.** Yerel değişkenler, döngüler, `if` ve `switch` deyimleri, birden fazla `return` serbest bırakıldı. | Hafif: "Yerel değişkenler ... serbest bırakıldı" istisnasız. N4140 [dcl.constexpr]/3.4.4 static/thread_local, literal türden olmayan ve ilk değer almamış yerel değişkeni yasaklıyordu. İlk ikisi ancak C++23 kutusunda söyleniyor; ilk değersiz değişken yasağı (N4659/3.4.5'te de var, N4861'de kalktı) bölümde hiç geçmiyor, C++20 listesinde de yok. Test: `int t; t = n;` C++14 ve C++17'de hata, C++20'de geçerli | eksik |
| 0587f048 | cümle | `constexpr` fonksiyonlar sıradan fonksiyonlar gibi yazılabilir hâle geldi. | Betimleme; N4140 [dcl.constexpr]/3.4'te kalan yasaklar bölümün C++20 ve C++23 paragraflarında geliyor | uygun |
| 26a5496c | kod | 7 satır, ilki: `constexpr int faktoriyel(int n)          // C++14` | Derlendi, faktoriyel(5)==120 (g++-16, clang++); N4140 [dcl.constexpr]/3 | uygun |
| 8c575766 | cümle | **C++17.** `if constexpr` gövdede kullanılabilir hâle geldi (Kısım 5.4). | N4659 [stmt.if]/2; N4140 [stmt.if]'te yok; N4659 [dcl.constexpr]/3 yasaklamıyor | doğru |
| aa7d93e1 | cümle | Lambda ifadelerinin çağrı operatörü de `constexpr` fonksiyon şartlarını sağladığında örtülü olarak `constexpr` oldu (Kısım 12.7). | N4659 [expr.prim.lambda.closure] (constexpr yazılmışsa ya da constexpr fonksiyon şartlarını sağlıyorsa); N4950 aynı yer | doğru |
| a541c46e | cümle | **C++20.** En büyük adım burada atıldı. | Yazarın değerlendirmesi | uygun |
| 83290b74 | cümle | `try`/`catch` blokları, sanal fonksiyon çağrıları, `union` üyesi değiştirme, `constexpr` sonlandırıcı işlevler ve — en önemlisi — **geçici dinamik bellek ayırma** serbest bırakıldı. | Hafif: "`union` üyesi değiştirme serbest bırakıldı" yanlış genellemeye götürüyor. Etkin üyenin değerini değiştirmek C++14'ten beri serbestti (N4140 [expr.const]: yasak yalnızca etkin olmayan üyeye erişimde; N4659 [expr.const]/2.10 yalnızca "change the active member"). C++20'nin getirdiği, etkin üyeyi değiştirmektir (P1330R0). Test uni.cpp: `u.a = 2` C++14 ve C++17'de derleniyor, `u.b = 3` ancak C++20'de. Ötekiler doğru: N4659/N4861 [dcl.constexpr]/3 farkı, N4861 [expr.const]/5.5, 5.17-5.20. | eksik |
| 2b1466dd | cümle | Geçici olması şu demektir: derleme zamanında ayrılan bellek, yine derleme zamanında serbest bırakılmak zorundadır. | Şart olduğundan geniş yazılmış: belleğin "derleme zamanında" geri verilmesi yetmez, onu ayıran ifadenin değerlendirilmesi içinde geri verilmesi gerekir ([expr.const]/5.18, 5.20 "deallocated within the evaluation of E"). Okur `constexpr std::vector<int> v{1, 2, 3};` satırının geçerli olduğunu sanabilir; iki derleyici de reddediyor (test hata18_1.cpp). Doğru kural 18.5'te ve Cilt I 6.6'da yazılı; 18.5 bu kural için buraya atıf veriyor. | eksik |
| 406cddba | cümle | Bu sayede `std::vector` ve `std::string` derleme zamanında kullanılabilir hâle geldi. | N4861 [vector.overview] ve [basic.string] (constexpr üyeler), N4659'da yok; P0784R7, P1004R2, P0980R1 | doğru |
| d63e55b5 | not | Standart Notu — C++23 | Sürüm doğru: P2242R3 C++23 taslağına Ekim 2021'de olağan değişiklik olarak girdi, kusur raporu değil (N4902, CWG poll 2); P2448R2 de öyle (N4916/N4918, CWG poll 9). N4861 ve N4950 [dcl.constexpr]/3 karşılaştırıldı | doğru |
| ac6addc9 | cümle | **C++23 öncesi:** `constexpr` fonksiyon gövdesinde `static` ya da `thread_local` değişken ile türü literal tür olmayan yerel değişken tanımlanamaz; `case` ile `default` dışındaki etiketler ve `goto` da yer alamaz. | N4861 [dcl.constexpr]/3.5.1-3.5.3; "identifier label" [stmt.label] (case/default dışındakiler); CWG2163 | doğru |
| 068b6723 | cümle | Cilt I, Kısım 6.6 `constexpr` fonksiyonun sabit ifadedeki sınırlarını anlatır. | Cilt I 6.6 açıldı: "Sabit ifadede neler yapılamaz?" | doğru |
| 766c4285 | cümle | **C++23 ile:** Aşağıdaki gevşemeler geçerlidir; `goto` ile birlikte bu etiketlerin yasağı da kalkar. | N4950 [dcl.constexpr]/3 (yalnızca coroutine ve sanal taban sınıf kaldı); P2242R3 | doğru |
| df9ccfe8 | cümle | **C++23.** Gövdeye yazılabilecekler yeniden genişledi. | N4950 [dcl.constexpr]/3; P2242R3, P2448R2 | doğru |
| 3e8f9b77 | cümle | `static` ve `thread_local` değişkenler, türü **literal tür** *(literal type)* olmayan yerel değişkenler ve `goto` artık gövdede yer alabilir (literal tür şartları için Kısım 18.2). | N4861 [dcl.constexpr]/3.5 kalktı, N4950 [dcl.constexpr]/3; test ok18_1.cpp | doğru |
| 63c2aa30 | cümle | `static` ya da `thread_local` değişkenin bildirimine ve `goto`'ya **derleme zamanında yürütülen yolda gelinmemelidir**; gelinirse o çağrı sabit ifade olmaz. | [expr.const]/5.2 ve 5.30; istisnası iki cümle sonra yazılı; CWG2552 ve CWG2710 bakıldı; test hata18_1.cpp | doğru |
| 6941ca1a | cümle | Türü literal tür olmayan yerel değişkende ise şart farklıdır: değişkeni oluşturan kurucu işlev ya da sonlandırıcı işlev `constexpr` değilse bildirimine gelindiğinde çağrı sabit ifade olmaz. | [expr.const]/5.3 (constexpr olmayan fonksiyon çağrısı; kurucu ve sonlandırıcı dâhil); test hata18_1.cpp (nl(42)) | doğru |
| af164c86 | cümle | Sabit ifadelerde kullanılabilen `static` ve `thread_local` değişkenler (ör. `static constexpr`) ise gelinmeme kuralının dışındadır; derleme zamanında da kullanılabilir: | [expr.const]/5.2 "unless that variable is usable in constant expressions", /4.1; P2647R1 (kusur raporu olarak kabul: N4933 ve N4929 CWG poll 8; değiştirdiği 5.2 maddesi C++23'le geldiği için C++20 metnini etkilemiyor); test ok18_1.cpp | doğru |
| 2be3a0fd | kod | 6 satır, ilki: `constexpr char onaltilik(int n)          // C++23` | Derlendi (g++-16, clang++, -std=c++23); [expr.const]/5.2 örneği; P2647R1 | uygun |
| f205ce93 | cümle | Ayrıca hiçbir argümanla derleme zamanında çalıştırılamayan bir `constexpr` fonksiyon (ör. gövdesinde koşulsuz olarak `constexpr` olmayan bir fonksiyonu çağıran) C++23 öncesinde derleyicinin bildirmek zorunda olmadığı bir hata *(ill-formed, no diagnostic required)* idi; artık geçerlidir. | Hafif: Kural C++23 öncesinde yalnızca "neither defaulted nor a template" olan fonksiyonlar içindi (N4861 [dcl.constexpr]/6). Bir constexpr şablonun, hiçbir argümanla derleme zamanında çalışamayan özelleştirmesi C++20'de de geçerliydi (/7: "that specialization is still a constexpr function"); hatalı olan, hiçbir özelleştirmesi koşulları sağlamayan şablondu. Cümle bütün constexpr fonksiyonlar için söylüyor. Test: t.g() (g constexpr değil) çağıran f<S> C++11-20'de iki derleyicide geçerli | eksik |
| e24eb51a | cümle | Sabit ifade gerektiren bir yerde çağrılırsa sentaks hatası olur. | [expr.const]/5.3; [dcl.constexpr]/6; test | doğru |
| d73e4b53 | cümle | Parametre ve dönüş türlerinin literal tür olma zorunluluğu da kalktı. | N4861 [dcl.constexpr]/3.1-3.2, N4950 [dcl.constexpr]/3'te yok; P2448R2; test ok18_1.cpp (ret) | doğru |
| 2069c0dc | cümle | Değişmeyen tek kural şudur: **`constexpr` fonksiyon, derleme zamanında çalışmak zorunda değildir.** | Hafif: "Değişmeyen tek kural" mutlak yazılmış, ama başka değişmeyen kurallar da var: sınıfının sanal taban sınıfı olan kurucu işlev constexpr olamaz (N3337 [dcl.constexpr]/4.1, N4950 [dcl.constexpr]/3.2), sabit ifadede constexpr olmayan fonksiyon çağrılamaz (N3337 [expr.const]/2.2, N4950 [expr.const]/5.3). Cümlenin kalın yazılı bölümü constexpr için doğru. | eksik |
| 97844556 | cümle | Argümanları sabit ifade değilse çalışma zamanında çalışır. | Yanlış genelleme: constexpr bir fonksiyonun içindeki çağrının argümanı sabit ifade olmasa da, dıştaki çağrı derleme zamanında değerlendiriliyorsa o da derleme zamanında çalışır. Bölümün kendi `faktoriyel(n - 1)` çağrısı böyledir; 18.6 da `f` örneğinde bu ayrıma dayanıyor. Belirleyici olan argüman değil, çağrının içinde bulunduğu ifadedir ([expr.const]/5.9.2, /5 örneği h(1), /19). Ayrıca C++11'e kadar geriye dönük kabul edilen P2280R4 ile sabit ifade olmayan referans argümanla yapılan çağrı da sabit ifade olabilir ([expr.const]/8, use_array örneği). | eksik |
| 80fff8f4 | cümle | Anahtar sözcük bir garanti değil, bir imkân bildirir. | [dcl.constexpr]/4 ve Note 5; 18.5'teki eleman(5) örneği | doğru |
| 374d538d | atıf | Cilt I, Kısım 6.6 | Cilt I 6.6 açıldı; konu orada | uygun |
| 5447f891 | atıf | Cilt II, Kısım 5.4 | 5.4 açıldı; konu orada | uygun |
| c5353f23 | atıf | Cilt II, Kısım 12.7 | 12.7 açıldı; örtülü constexpr ilk paragrafta | uygun |
| ede87548 | atıf | Cilt II, Kısım 18.2 | 18.2 açıldı; literal tür şartları orada | uygun |
| 158e61f6 | başlık | 18.1 `constexpr` fonksiyonların gevşeyen kısıtları | Hafif: "literal tür" terimi bu dosyada ilk kez Standart Notu kutusunda ("türü literal tür olmayan yerel değişken") tanıtılmadan geçiyor; kalın yazımı ve İngilizcesi bir sonraki paragrafta geliyor. Sözlük ilk geçiş yeri olarak 18.1'i gösteriyor ve ilk geçişte tanıtım istiyor. | biçim |

## 18.2 `constexpr` sınıflar ve kurucu işlevler

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-02-constexpr-siniflar-ve-kurucu-islevler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a3a0927b | cümle | Bir sınıf türünden nesnenin derleme zamanında oluşabilmesi için, onu oluşturan kurucu işlevin gövdesi kullanıcı tarafından yazılmışsa bu fonksiyon `constexpr` olmalıdır. | [expr.const]/5.3 (constexpr olmayan fonksiyon çağrısı), [expr.const]/2.2; test ok18_2.cpp | doğru |
| 8a3bfc2f | cümle | Bileşik türler (Cilt I, Kısım 3.10) ve örtülü tanımlanan kurucu işlevler bu şartı kendiliğinden karşılayabilir. | [class.default.ctor]/4 (constexpr-suitable ise örtülü tanımlanan kurucu constexpr), [basic.types.general]/10.5.3; test ok18_2.cpp (Agg, Def) | doğru |
| fbd09691 | kod | 8 satır, ilki: `class Nokta {` | Derlendi (g++-16, clang++) | uygun |
| 863dbe27 | cümle | `constexpr` sınıf diye ayrı bir kavram yoktur; ilgili kavram **literal tür**dür. | [dcl.constexpr]/1 (constexpr yalnızca değişken ve fonksiyona; "error: pixel is a type"), [basic.types.general]/10 | doğru |
| 96a822a3 | cümle | `constexpr` bir nesnenin türü literal tür olmalıdır. | [dcl.constexpr]/6 | doğru |
| 323f4f23 | cümle | Bunun için başka şartların yanı sıra sınıfın statik olmayan veri elemanları (`union` elemanları hariç) ve taban sınıfları da `volatile` olmayan literal türden, sonlandırıcı işlevi de `constexpr` olmalıdır. | N4950 [basic.types.general]/10.5.1-10.5.3 ("non-variant data members"; "başka şartların yanı sıra" 10.5.3'ü karşılıyor); N4861 [basic.types]/10.5; CWG2598 | doğru |
| 07c24d24 | cümle | Bu sonlandırıcı şartı C++20'den itibaren geçerlidir; öncesinde sonlandırıcının trivial olması gerekirdi. | N4861 [basic.types]/10.5.1 (constexpr destructor); N4659, N4140, N3337 [basic.types]/10 (trivial destructor) | doğru |
| 303eda7e | cümle | Artık sonlandırıcı işlev de `constexpr` olabilir; bu, derleme zamanında bellek ayıran türlerin çalışabilmesinin ön koşuludur. | N4861 [dcl.constexpr]/5; P0784R7; N4950 [basic.types.general]/10.5.1, [expr.const]/5.3 | doğru |
| f2817950 | cümle | Örtülü tanımlanan sonlandırıcı da şartı kendiliğinden karşılayabilir. | N4950 [class.dtor] "A defaulted destructor is a constexpr destructor if it is constexpr-suitable"; N4861 aynı yer | doğru |
| 09f40119 | cümle | Kurucu ve sonlandırıcı dışındaki üye fonksiyonların `constexpr` olması literal tür şartını karşılamaz; onlar sabit ifadede çağrılabilmek için `constexpr` yazılır. | [basic.types.general]/10.5 (öteki üye fonksiyonlardan söz etmiyor), [expr.const]/5.3; test ok18_2.cpp (Uy) | doğru |
| 4a28f34c | cümle | Bir `constexpr` nesne aynı zamanda `const`'tur; `mutable` veri elemanları dışında değiştirilemez. | [dcl.constexpr]/6, [dcl.type.cv]/4 ve X/Y örneği; test ok18_2.cpp (M) | doğru |
| c3f32e34 | atıf | Cilt I, Kısım 3.10 | Cilt I 3.10 açıldı; bileşik tür orada tanıtılıyor | uygun |
| d4da1e29 | başlık | 18.2 `constexpr` sınıflar ve kurucu işlevler | Terimler sözlüğe uyuyor | uygun |

## 18.3 `consteval`

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-03-consteval.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d0dc16ae | cümle | `constexpr` bir imkân bildirir; `consteval` bir **zorunluluk** bildirir. | Hafif: "constexpr bir imkân bildirir" fonksiyonla sınırlanmadan yazılmış; "Böyle bir fonksiyon" ancak sonraki cümlede geliyor. Değişkende constexpr imkân değil zorunluluktur: ilk değer sabit ifade olmalıdır ([dcl.constexpr]/6); aynı kısmın 18.4 tablosu constexpr'ın bunu garantilediğini, Cilt I 6.5 de değerin derleme zamanında bilindiğini söylüyor | eksik |
| 53729a5d | cümle | Böyle bir fonksiyon yalnızca derleme zamanında çağrılabilir. | [expr.const]/15-18, [dcl.constexpr]/2 | doğru |
| 92568366 | kod | 4 satır, ilki: `consteval int kare(int x) { return x * x; }` | a derleniyor, b iki derleyicide de hata (test c183.cpp -DB); [expr.const]/15-17 | uygun |
| 4a88925d | cümle | Bu tür fonksiyonlara **ivedi fonksiyon** *(immediate function)* denir. | [expr.const]/18.1, [dcl.constexpr]/2 Note 3 | doğru |
| 4cfadcc2 | cümle | Değerlendirilmeyen işlenenler (ör. `sizeof` ve `decltype` işlenenleri) dışında, böyle bir fonksiyonun **ivedi fonksiyon bağlamı** *(immediate function context)* dışındaki çağrısı derleme zamanında bir sabite dönüşmek zorundadır; aksi hâlde sentaks hatası olur. | [expr.const]/15 (potentially-evaluated, immediate function context), /16.2, /17; genişleyen fonksiyon istisnası iki cümle sonra yazılı; test c183.cpp (sizeof, decltype) | doğru |
| fc137d5a | cümle | Örneğin bir ivedi fonksiyonun gövdesi bu bağlamdadır; oradaki çağrı sabit ifade olmak zorunda değildir: parametresi `x` olan `consteval` bir fonksiyonun gövdesinde `kare(x)` geçerlidir. | [expr.const]/15.1; test c183.cpp (dort) | doğru |
| 57687acd | cümle | `constexpr` bir fonksiyonda böyle bir bağlam açmanın yolu Kısım 18.6'dadır. | [expr.const]/15.3; 18.6 açıldı | doğru |
| 914f96b3 | cümle | Ayrıca örneğin `constexpr` bir şablondan örneklenen fonksiyonda ya da bir lambdanın çağrı operatöründe, sabit ifade olmayan böyle bir çağrı sentaks hatası değildir; çağrıyı içeren fonksiyon ivedi fonksiyona dönüşür (C++20'ye de uygulanan bir kusur raporu). | [expr.const]/17.1, 17.3, 18.2; P2564R3 Kasım 2022'de "Accept as a Defect Report" oylandı (N4933 ve N4929, CWG poll 9); consteval C++20'yle geldiğinden C++20'ye uygulanır; test c183.cpp C++20 ve C++23 (sb, lambda), -DC, -DD | doğru |
| 9c3fd161 | cümle | Kullanım alanı, çalışma zamanında çalışmasını **istemediğiniz** hesaplamalardır. | Tasarım önerisi; iddia yok | uygun |
| 6afbe4f5 | cümle | Örneğin bir yapılandırma değerinin derleme zamanında doğrulanması: `constexpr` yazsaydınız, birileri onu çalışma zamanında çağırabilir ve maliyeti fark etmezdiniz. | Tasarım önerisi; iddia yok | uygun |
| 5c8f443d | atıf | Cilt II, Kısım 18.6 | 18.6 açıldı, "İvedi fonksiyon çağırmak" | uygun |
| 20b111ad | başlık | 18.3 `consteval` | Hafif: Dosyadaki "değerlendirilmeyen işlenenler" kitabın geri kalanıyla uyuşmuyor: aynı kavram 12.8'de "değerlendirilmeyen operand", 13.2 ve 5.5'te de operand sözcüğüyle geçiyor (kitapta operand elliyi aşkın kez, bu anlamda işlenen ise yalnızca birkaç kez). ivedi fonksiyon ve ivedi fonksiyon bağlamı doğru tanıtılmış. | biçim |

## 18.4 `constinit`

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-04-constinit.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 47a82995 | cümle | Statik ömürlü nesnelerin ilk değer almasında iki aşama vardır: statik ve dinamik ilk değer verme; ikisinin tanımı ve zamanlaması Kısım 17.5'tedir. | [basic.start.static]/2; 17.5 açıldı | doğru |
| 1de6447a | cümle | Dinamik ilk değer verme iki sorun doğurabilir. | Arkasından gelen iki cümleye giriş | uygun |
| 5540b046 | cümle | Farklı çeviri birimlerindeki blok dışı nesnelerin hangi sırayla hayata geleceği genel olarak **belirtilmemiştir** (Kısım 17.5). | [basic.start.dynamic]/3.3 (indeterminately sequenced), [intro.execution]/8 "it is unspecified which"; "genel olarak" kısmen sıralı inline değişkenleri karşılıyor | doğru |
| 7997d11c | cümle | Ayrıca program akışına gizli bir maliyet ekleyebilir. | Genel gözlem ("ekleyebilir"); normatif iddia yok | uygun |
| eb6365d9 | cümle | `constinit`, bir nesnenin **statik ilk değer verme ile** hayata geleceğini garantiler: | Hafif: "bir nesnenin" fazla geniş ve bölümde sınır hiç söylenmiyor: constinit yalnızca statik ya da iş parçacığı ömürlü değişkenin bildirimine yazılabilir ([dcl.constinit]/1). Bölüm onu const ve constexpr ile yan yana koyduğu için okur yerel değişkende de deneyebilir; `void f(){ constinit int y = 5; }` sentaks hatasıdır (test c184.cpp -DC). Sınır ancak 18.5'te geçerken anılıyor. Cümlenin geri kalanı doğru ([dcl.constinit]/2). | eksik |
| 7c9ff4a4 | kod | 3 satır, ilki: `constinit int genel = 42;              // statik ilk değer alır` | genel derleniyor, bozuk iki derleyicide de hata (test c184.cpp -DB); [dcl.constinit]/2 | uygun |
| 784355c1 | cümle | `constexpr` ile farkı şudur: `constexpr` nesne hem sabit ifadeyle ilk değer alır hem de `const`'tur. | [dcl.constexpr]/6, [dcl.constinit]/2 | doğru |
| f6485ddf | cümle | `constinit` yalnızca statik ilk değer vermeyi garantiler; nesneyi kendiliğinden `const` yapmaz. | [dcl.constinit]/2 ve Note 1; [dcl.constexpr]/6'daki "declares the object as const" constinit için yok; CWG2543 | doğru |
| 21cea972 | kod | 2 satır, ilki: `constexpr int a = 10;     // a değiştirilemez` | Derlendi; b'ye atama geçerli (test c184.cpp) | uygun |
| 056b82c9 | cümle | Üçünün karşılaştırması: | Tabloya giriş | uygun |
| 34361b34 | tablo | Anahtar sözcük: `const`; Ne garantiler: Değişmezlik (`mutable` hariç); Nesneyi `const` yapar mı: Evet | [dcl.type.cv]/4 (mutable istisnası örnekte) | doğru |
| 6eb82307 | tablo | Anahtar sözcük: `constexpr`; Ne garantiler: Sabit ifadeyle ilk değer + değişmezlik (`mutable` hariç); Nesneyi `const` yapar mı: Evet | [dcl.constexpr]/6, [dcl.type.cv]/4 | doğru |
| 2bb25c86 | tablo | Anahtar sözcük: `constinit`; Ne garantiler: Statik ilk değer; Nesneyi `const` yapar mı: **Hayır** | [dcl.constinit]/2; test c184.cpp | doğru |
| f59600fd | atıf | Cilt II, Kısım 17.5 | 17.5 açıldı; iki aşama ve sıra orada | uygun |
| 2715b787 | başlık | 18.4 `constinit`; tablo: Anahtar sözcük / Ne garantiler / Nesneyi `const` yapar mı | Terimler sözlüğe uyuyor | uygun |

## 18.5 Sabit ifadede tanımsız davranış

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-05-sabit-ifadede-tanimsiz-davranis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| aebb4b42 | cümle | Tanımsız davranışta standart, gerçeklemenin sizi uyarmasını istemez (Cilt I, Kısım 2.5). | [intro.compliance.general]/1, [defns.undefined]; Cilt I 2.5 | doğru |
| aedf7700 | cümle | Sabit ifadelerde durum değişir: değerlendirilmesi sırasında dilin tanımsız bıraktığı bir işlem yapılan ifade **sabit ifade değildir.** | Hafif: Kuralın iki istisnası var. C++23'te [expr.const]/5.8 "excluding [dcl.attr.assume]" diyor: tutmayan bir [[assume]] dilin tanımsız davranışıdır, ama ifadenin sabit ifade olup olmadığı belirtilmemiştir (/5.33). Kasım 2023'te kusur raporu olarak kabul edilen CWG2763 aynısını, dönen [[noreturn]] fonksiyon için de getirdi (CD7). Test attr.cpp: dönen [[noreturn]] constexpr fonksiyonu çağıran constexpr ilk değer iki derleyicide de hatasız derleniyor. N4861'de bu istisnalar yoktu. | eksik |
| 0818e5ba | cümle | Böyle bir ifadeyi sabit ifade gereken bir yerde kullanmak sentaks hatasıdır: | [dcl.constexpr]/6, [dcl.pre] (static_assert), [dcl.constinit]/2, [intro.compliance.general]/2.3; test c185.cpp -DH | doğru |
| 61322c40 | kod | 11 satır, ilki: `constexpr int eleman(int i)` | Dört static_assert yorumlardaki gibi davranıyor (test c185.cpp, -DH); [expr.shift]/1, [expr.pre]/4; INT_MAX için <climits> gerekir | uygun |
| b89acf12 | cümle | Sıfıra bölme, null gösterici üzerinden erişim, ömrü bitmiş bir nesneye erişim ve ilk değer almamış bir değişkeni okuma da böyledir. | İçerik doğru ([expr.const]/5.8, 5.9.2, 5.11; test c185.cpp H10-H13). "null gösterici" kitabın terimine uymuyor: kavram Cilt I 1.5 ve 23.8, Cilt II 1.2.5, 8.2, 11.2, 17.1 ve 17.9'da "boş gösterici" diye geçiyor, sözlükte de "boş gösterici sabiti" ve "boş referans" var (tek benzeri Cilt I 18.4'teki "null bir göstericiye"). | biçim |
| fb27ec8f | cümle | **Aynı çağrı, sabit ifade gerekmeyen yerde yine tanımsız davranıştır.** `constexpr` fonksiyonu kendiliğinden güvenli yapmaz; hata yalnızca sabit ifade gereken yerde ortaya çıkar: | [dcl.constexpr]/4, [expr.const]/5.8; test c185.cpp (a ve b derleniyor) | doğru |
| 5a77594b | kod | 3 satır, ilki: `int a = eleman(5);                     // derlenir: tanımsız davranış` | a ve b derleniyor, c iki derleyicide de hata (test c185.cpp H4); [dcl.constinit]/2 | uygun |
| d7c3b60f | cümle | `const` yetmez: ilk değeri sabit ifade olmayan `const` değişken geçerlidir, ilk değerini çalışma zamanında alır (Cilt I, Kısım 6.5). | [expr.const]/2-4, [basic.start.static]/2; Cilt I 6.5 | doğru |
| 2b1ce797 | cümle | Hatanın derlemede yakalanmasını istiyorsanız değişkeni `constexpr` ile, statik ya da iş parçacığı ömürlüyse isterseniz `constinit` (Kısım 18.4) ile bildirin. | [dcl.constexpr]/6, [dcl.constinit]/1-2 | doğru |
| ed82f34a | cümle | **`throw` ile bir ön koşul iki zamanda da denetlenebilir.** `constexpr` bir fonksiyonda `throw` ifadesi bulunabilir. | N3337 [dcl.constexpr]/5 örneği (b ? throw 0 : 0, OK), N4950 [dcl.constexpr]/3 | doğru |
| 8c4f21d6 | cümle | Çalışma zamanında hata gönderir; sabit ifadenin değerlendirilmesi sırasında ona gelinirse ifade sabit ifade olmaz, çevresinde bir `catch` bloğu bulunması bunu değiştirmez: | [expr.const]/5.25 (koşulsuz; yakalanma istisnası C++23'te yok); test c185.cpp H7 (try/catch içinde de hata) | doğru |
| 7b5983ce | kod | 14 satır, ilki: `constexpr int faktoriyel(int n)` | Yorumlar doğru (test c185.cpp, H5, H6); [expr.const]/5.25, 5.8 | uygun |
| 324d4839 | cümle | Buradaki `throw` denetimi yalnızca negatif değeri yakalar; çalışma zamanında büyük bir `n` ile çarpımın taşması tanımsız davranıştır. | [expr.pre]/4 (taşma), [expr.const]/5.8 | doğru |
| 1d737384 | cümle | **Bellek hataları da yakalanır.** C++20'den itibaren sabit ifadede bellek ayrılabilir, `std::vector` ile `<algorithm>` (Kısım 12.7) ve `<numeric>` içindeki algoritmaların çoğu kullanılabilir. | N4861 [expr.const]/5.17-5.20 (N4659 /2.19'da new-expression yasaktı); N4861 [vector.overview], [algorithm.syn] (ExecutionPolicy'liler, sample, shuffle, stable_sort, stable_partition, inplace_merge dışında constexpr), [numeric.ops.overview]; P0202R3, P1645R1 | doğru |
| 03b6ee88 | cümle | Sabit ifadede ayrılan bellek aynı değerlendirme içinde geri verilmelidir (Kısım 18.1). | [expr.const]/5.18, 5.20 | doğru |
| bce2b767 | cümle | Belleği geri vermeyi unutmak tanımsız davranış değildir, ama ifade yine sabit ifade olmaz; `new[]` ile ayrılan belleği `delete` ile geri vermek ise tanımsız davranıştır: | [expr.const]/5.18; [expr.delete]/2 (new[] ile ayrılana delete: "the behavior is undefined"); test c185.cpp H8, H9 | doğru |
| 8b64df58 | kod | 9 satır, ilki: `constexpr int toplam(int n)` | Derlendi, toplam(4)==10; delete[] çıkarılınca hata (test c185.cpp H8); [numeric.iota], [accumulate] | uygun |
| 3e2103ed | cümle | Bu özellik `static_assert`'i bir sınama aracı yapar. | Yargı cümlesi | uygun |
| 0bace1fc | cümle | Derlenen bir `static_assert` hem sonucu hem de o çağrıda yürütülen kodda dilin tanımsız bıraktığı bir işlem yapılmadığını doğrular: | Hafif: aedf7700 ile aynı kök. Derlenen bir static_assert, dönen [[noreturn]] fonksiyon (CWG2763, kusur raporu) ya da tutmayan [[assume]] ([expr.const]/5.33) bulunmadığını doğrulamaz; ikisi de dilin tanımsız bıraktığı işlemdir (test attr.cpp). Hemen ardından sayılan "iki sınır" arasında da yok. Tek düzeltme iki maddeye yeter. | eksik |
| cd1e1e44 | kod | 6 satır, ilki: `constexpr int ortanca(std::vector<int> v)` | Derlendi, sonuç 3 (g++-16, clang++); [vector.overview], [alg.sort] | uygun |
| edc751de | cümle | İki sınırı vardır. | Giriş cümlesi | uygun |
| 2bed242b | cümle | Birincisi, yalnızca verilen argümanlarla yürütülen yol denetlenir; `static_assert(eleman(4) == 11);` satırının derlenmesi, `eleman(5)` çağrısı hakkında bir şey söylemez. | [expr.const]/5 ("the evaluation of E ... would evaluate"); test c185.cpp | doğru |
| 6d2fd308 | cümle | İkincisi, güvence dilin kurallarıyla sınırlıdır: standart kütüphanenin tanımsız bıraktığı bir işlem (ör. `ortanca` boş bir `std::vector` ile çağrıldığında `v[0]` erişiminin ön koşulunun çiğnenmesi) yapılırsa ifadenin sabit ifade olup olmadığı belirtilmemiştir. | Kütüphane kısmı doğru ([expr.const]/5.31). Ama güvence dilin kurallarının tümünü kapsamıyor ve sınır iki değil: [[assume]] çiğnenmesi N4950 [expr.const]/5.8'de dışarıda bırakılmış, /5.33'te belirtilmemiş; [[noreturn]] fonksiyonun geri dönmesi de CWG2763 (DR, Kasım 2023) ile aynı duruma alındı. Cilt I 31.2 bunu tanımsız davranış diye anlatıyor. Test: oradaki dur, constexpr eklenip dur(0) diye çağrılınca static_assert iki derleyicide de derleniyor. Bölümün "dilin tanımsız bıraktığı bir işlem yapılmadığını doğrular" sözü de bu istisnayı söylemiyor | eksik |
| 54689d46 | atıf | Cilt I, Kısım 2.5 | Cilt I 2.5 açıldı; "uyarmasını istemez" orada | uygun |
| a538e40a | atıf | Cilt I, Kısım 6.5 | Cilt I 6.5 açıldı; `const int b = oku();` örneği orada | uygun |
| f597f43f | atıf | Cilt II, Kısım 18.4 | 18.4 açıldı; constinit orada | uygun |
| 95b37eb5 | atıf | Cilt II, Kısım 12.7 | 12.7 açıldı; <algorithm> cümlesi orada | uygun |
| ace8f2e4 | atıf | Cilt II, Kısım 18.1 | 18.1 açıldı; geçici bellek ayırma orada. "Aynı değerlendirme içinde" şartı orada eksik yazılmış (2b1466dd); o düzelince atıf tam olur | uygun |
| 64a3c11a | başlık | 18.5 Sabit ifadede tanımsız davranış | Yeni terim yok ("null gösterici" b89acf12'de) | uygun |

## 18.6 `if consteval`

`cilt-2-ileri/kisim-18-derleme-zamani-hesaplamanin-evrimi/18-06-if-consteval.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 304ad38e | cümle | `constexpr` bir fonksiyon derleme zamanında da çalışma zamanında da çağrılabilir. | [dcl.constexpr]/4 | doğru |
| 17c87510 | cümle | Bazen iki durumda ayrı kod istenir: çalışma zamanında `constexpr` olmayan bir kütüphane fonksiyonu, derleme zamanında aynı işi yapan bir döngü. | Gerekçe cümlesi; [cstring.syn]'te strlen constexpr değil | uygun |
| bd8a57dc | cümle | C++23'te gelen `if consteval` bu seçimi yapar: | N4950 [stmt.if]/4-5, N4861'de yok; P1938R3 (N4893, CWG poll 2) | doğru |
| b2b8f877 | kod | 13 satır, ilki: `constexpr std::size_t uzunluk(const char* s)` | Derlendi, uzunluk("merhaba")==7 (test c186.cpp); [cstring.syn] | uygun |
| 6be2e879 | cümle | Koşul yazılmaz, dalların küme parantezleri zorunludur. | [stmt.stmt] dilbilgisi (if !opt consteval compound-statement), [stmt.if]/4; test c186.cpp -DC, -DD | doğru |
| 7ff19568 | cümle | `else` dalı isteğe bağlıdır; yalnızca çalışma zamanında istenen kod için `if !consteval { ... }` yazılır. | [stmt.if]/5-6; test c186.cpp (sadece) | doğru |
| 56b1c827 | cümle | İki dal aynı sonucu vermelidir; yoksa fonksiyonun değeri çağrıldığı yere göre değişir. | Öneri; [stmt.if]/5 | uygun |
| d488a1d0 | cümle | `if constexpr`'den (Kısım 5.4) farklıdır. | Karşılaştırmaya giriş | uygun |
| 4fce1fb5 | cümle | `if constexpr` dalı derlenirken seçer; şablonda seçilmeyen dal örneklenmez. | [stmt.if]/2 (discarded statement, not instantiated); 5.4 | doğru |
| 90b153e6 | cümle | `if consteval`'in ise iki dalı da fonksiyonda kalır, şablonda ikisi de örneklenir; hangisinin çalışacağı çağrının yapıldığı yere bağlıdır. | [stmt.if]/5 (atılan dal yok); test c186.cpp -DE (seçilmeyen dal da örnekleniyor) | doğru |
| c49efbb7 | cümle | İlk dal, çağrı **derleme zamanında değerlendirildiği kesin olan** *(manifestly constant-evaluated)* bir ifadenin içindeyse çalışır. | [stmt.if]/5, [expr.const]/19 | doğru |
| a9937f42 | cümle | Sabit ifade gereken yerler böyledir: `constexpr` değişkenin ilk değeri, `static_assert` koşulu, dizi boyutu, şablon argümanı. | [expr.const]/19.1, 19.5; [dcl.constexpr]/6, [dcl.pre], [dcl.array], [expr.const]/12 | doğru |
| 5a53a58b | cümle | İvedi fonksiyon çağrısı da böyle bir ifadedir; `consteval` bir fonksiyon değerlendirilirken onun içinden yapılan çağrılar da ilk dalı seçer (Kısım 18.3). | [expr.const]/19.3, 15.1; test c186.cpp (cv) | doğru |
| bcdbccb2 | cümle | Sabit ifadelerde kullanılabilen ya da sabit ilk değer alan (Kısım 17.5) öteki değişkenlerin ilk değeri de böyledir. | [expr.const]/19.5, [basic.start.static]/2; 17.5 | doğru |
| 582ce289 | cümle | Aşağıdaki `dal`, seçilen dal görünsün diye bilerek farklı değerler döndürür: | Örneğe giriş | uygun |
| 3d386afe | kod | 12 satır, ilki: `constexpr int dal()` | Çalıştırıldı: 1 1 1 2 (g++-16, clang++); [expr.const]/19.5 | uygun |
| bf773c13 | cümle | Tek başına `const` yetmez: sabit olmayan bir `y` için `const int z = y + dal();` yazılırsa ilk değer sabit ifade değildir ve çağrı ikinci dalı seçer. | [expr.const]/19.5 ve Example 10; test c186.cpp (z = 12) | doğru |
| 96f32c77 | cümle | Derleyici `d`'nin değerini optimizasyonla önceden hesaplayabilir; bu sonucu değiştirmez. | [intro.abstract]/1 (gözlemlenebilir davranış), [stmt.if]/5; d için bağlam manifestly constant-evaluated değil ([expr.const]/19) | doğru |
| de5a49f1 | cümle | İvedi fonksiyon bağlamı dışında, `consteval` bir fonksiyonun çağrısı sabit ifade olmalıdır (Kısım 18.3). | 18.3'ün kuralı istisnasız yinelenmiş. Değerlendirilmeyen işlenende (sizeof, decltype) çağrı sabit ifade olmak zorunda değil ([expr.const]/15 "potentially-evaluated"); constexpr şablondan örneklenen fonksiyonda ve lambdanın çağrı operatöründe de sabit ifade olmayan çağrı sentaks hatası değil, içeren fonksiyon ivedi olur (/16-18, P2564R3). Test: decltype(kare(oku())), tf<int> ve lambda geçerli | eksik |
| 06644800 | cümle | `if consteval`'in ilk dalı ise ivedi fonksiyon bağlamıdır; orada bu koşul aranmaz: | [expr.const]/15.3, [stmt.if]/5 Note 2 | doğru |
| 19b1511e | kod | 10 satır, ilki: `consteval int kare(int x) { return x * x; }` | Derlendi, f(10)=100 (test c186.cpp); [expr.const]/15.3 | uygun |
| aeeae4fa | not | Standart Notu — C++23 | Sürüm: P1938R3 C++23 taslağına Haziran 2021'de olağan değişiklik olarak girdi (N4893, CWG poll 2); N4861'de yok, N4950 [stmt.if]/4-6. Gerekçe P1938R3 bölüm 3.1 ve 3.2'de yazıyor | doğru |
| 9f6aab7d | cümle | **C++23 öncesi:** Aynı soru, C++20'de gelen `std::is_constant_evaluated()` fonksiyonuyla (`<type_traits>`) sorulurdu: `if (std::is_constant_evaluated())`. | N4861 [meta.const.eval], N4659'da yok; P0595R2 | doğru |
| 4b353791 | cümle | Bu sıradan bir `if` olduğu için yukarıdaki `f`'te dalına `kare(x)` yazmak sentaks hatasıdır. | N4861 [expr.const]/13; P1938R3 3.1; test c186.cpp -DB (f şablon olmadığından P2564R3 değiştirmiyor) | doğru |
| 7e3efdde | cümle | Aynı koşul `if constexpr` ile yazılırsa her zaman ilk dal seçilir: `if constexpr` koşulunun kendisi derleme zamanında değerlendirilir. | [expr.const]/19.2; P1938R3 3.2; test c186.cpp (dal3 çalışma zamanında 1) | doğru |
| a7e3b653 | cümle | **C++23 ile:** `if consteval` yazılır. | N4950 [stmt.if]/4 | doğru |
| 2093135d | cümle | `std::is_constant_evaluated()` hâlâ geçerlidir ve sıradan bir `if`'te `if consteval` ile aynı dalı seçer. | N4950 [meta.const.eval]/1 (if consteval ile tanımlı); test c186.cpp (dal2) | doğru |
| 31b0aba2 | cümle | **Neden değişti:** `constexpr` bir fonksiyon, parametresinin değerini bir `consteval` fonksiyona veremiyordu; `if constexpr` ile yazılan koşul da derleniyor, ama çalışma zamanında yanlış dalı seçiyordu (P1938R3). | P1938R3 3.1 (g içindeki f(i)) ve 3.2 (if constexpr sorunu) | doğru |
| 48c7740d | atıf | Cilt II, Kısım 5.4 | 5.4 açıldı; konu orada | uygun |
| fc56df51 | atıf | Cilt II, Kısım 18.3 | 18.3 açıldı; konu orada | uygun |
| c2ea17e0 | atıf | Cilt II, Kısım 17.5 | 17.5 açıldı; sabit ilk değer verme orada tanımlı | uygun |
| 33f66dc1 | başlık | 18.6 `if consteval`; Hangi dal çalışır?; İvedi fonksiyon çağırmak | manifestly constant-evaluated tanıtılmış ve sözlükte var; öteki terimler 18.3'te tanıtıldı | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 5 — de5a49f1: sabit ifade olmayan `consteval` çağrısının geçerli olduğu yerler (P2564R3)

```cpp
consteval int kare(int x) { return x * x; }
template <typename T> constexpr int sablon(T x) { return kare(x); }   // ivedi fonksiyona dönüşür
static_assert(sablon(3) == 9);
int f(int n) { return sizeof(kare(n)); }   // değerlendirilmeyen işlenen
int g(int n) { return kare(n); }           // sentaks hatası
```

### Test 1 — 2b1466dd: bellek, onu ayıran ifadenin içinde geri verilmelidir

```cpp
#include <vector>

constexpr int topla()
{
    std::vector<int> v{1, 2, 3};
    return v[0] + v[1] + v[2];
}

static_assert(topla() == 6);

constexpr std::vector<int> v{1, 2, 3};      // sentaks hatası
```

### Test 2 — 97844556: sabit ifade olmayan argümanla çağrı da derleme zamanında çalışabilir

```cpp
constexpr int kare(int x) { return x * x; }

constexpr int dis(int n) { return kare(n) + 1; }      // n burada sabit ifade değildir

static_assert(dis(3) == 10);
```

### Test 3 — eb6365d9: `constinit` yerel değişkene yazılamaz

```cpp
constinit int a = 1;

void f()
{
    static constinit int b = 2;
    constinit int c = 3;      // sentaks hatası
}
```

### Test 4 — aedf7700, 0bace1fc, 6d2fd308: dönen `[[noreturn]]` fonksiyon sabit ifadede hata olmayabilir (CWG 2763)

```cpp
[[noreturn]] constexpr void f() { }

constexpr int g() { f(); return 1; }

static_assert(g() == 1);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| df9ccfe8 | **C++23.** Gövdeye yazılabilecekler yeniden genişledi. |  doğru |
| 0818e5ba | Böyle bir ifadeyi sabit ifade gereken bir yerde kullanmak sentaks hatasıdır: |  doğru |
| d7c3b60f | `const` yetmez: ilk değeri sabit ifade olmayan `const` değişken geçerlidir, ilk değerini çalışma zamanında alır (Cilt I, Kısım 6.5). |  doğru |
| 3e8f9b77 | `static` ve `thread_local` değişkenler, türü **literal tür** *(literal type)* olmayan yerel değişkenler ve `goto` artık gövdede yer alabilir (literal tür şartları için Kısım 18.2). |  doğru |
| 324d4839 | Buradaki `throw` denetimi yalnızca negatif değeri yakalar; çalışma zamanında büyük bir `n` ile çarpımın taşması tanımsız davranıştır. |  doğru |
| 57687acd | `constexpr` bir fonksiyonda böyle bir bağlam açmanın yolu Kısım 18.6'dadır. |  doğru |
| 7e3efdde | Aynı koşul `if constexpr` ile yazılırsa her zaman ilk dal seçilir: `if constexpr` koşulunun kendisi derleme zamanında değerlendirilir. |  doğru |
| bcdbccb2 | Sabit ifadelerde kullanılabilen ya da sabit ilk değer alan (Kısım 17.5) öteki değişkenlerin ilk değeri de böyledir. |  doğru |
| 6941ca1a | Türü literal tür olmayan yerel değişkende ise şart farklıdır: değişkeni oluşturan kurucu işlev ya da sonlandırıcı işlev `constexpr` değilse bildirimine gelindiğinde çağrı sabit ifade olmaz. |  doğru |
| f6485ddf | `constinit` yalnızca statik ilk değer vermeyi garantiler; nesneyi kendiliğinden `const` yapmaz. |  doğru |

İkinci göz temizdi, ama eski tabloyla karşılaştırma geçiş metnindeki 293520f3'ü düşürdü. Bu yüzden
kalan 70 "doğru" iddia yeniden denetlendi: 63'ü doğru, ikisi uygun, beşi eksik çıktı.

Verilmeyen cümlelerde gözlem: 18.5'in "dilin tanımsız bıraktığı bir işlem yapılan ifade sabit ifade
değildir" ve "derlenen bir `static_assert` … doğrular" cümleleri de 6d2fd308'deki istisnayı
söylemiyor. 18.1'deki "C++11'de tek yol" yorumu, hemen üstündeki "genellikle özyineleme" sözüyle
çelişiyor.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-2-kisim-18.md`'deki 29 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 3 ayrılık çıktı. 4 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, af164c86 (not; yeni denetim haklı): Eski tablonun giriş paragrafı
  P2647R1'in C++23'e kusur raporu olmadan girdiğini yazıyor (dayanağı cppreference). Yeni liste
  kusur raporu olarak kabul edildiğini söylüyor. Kitabın cümlesi bu konuda bir şey demediği için
  metin değişmez; yanlış olan eski tablonun kronoloji notudur.
- **Eski sorun duruyordu**, 293520f3 (satır 23; eski denetim haklı): Hafif. Eski tablo (23 ve 27;
  Kısım 17'nin 10. satırı da) statik ilk değer verme için "derleme zamanı" sözünü gerçekleme
  anlatımı saydı; 17.5 ve 18.4 "statik ilk değer verme" diye düzeltildi. Kısım 17-18 geçişi
  düzeltilmemiş: 17.5'te çözümün "ilk değeri derleme zamanına taşımak olduğu söylendi" diyor,
  oysa 17.5 artık "statik ilk değer verme aşamasına taşırsanız" diyor. Yeni liste cümleye "doğru"
  demiş.
- **Eski kararı etkiliyor**, eb6365d9 (satır 26; kuralda ayrılık yok, seçim): Eski satır,
  constinit'in yalnızca statik ya da iş parçacığı ömürlü değişkenlere uygulandığını not edip
  "metin bağlamında zaten bu" diyerek cümleyi doğru saymış. Yeni liste aynı sınırın
  söylenmemesini eksik sayıyor. Kural üzerinde ayrılık yok; ayrılık, bölümün "Statik ömürlü
  nesnelerin..." girişinin yetip yetmediğinde.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
