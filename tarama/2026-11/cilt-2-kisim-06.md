# Tarama — Cilt II Kısım 6 (Kasım 2026)

Kısım 6'daki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf). Kaynaklar C++23 (N4950) bölüm adlarıyla. 6.0 ve 6.12 normatif iddia
içermiyor. *vtable*, *vptr*, *empty base optimization* ve *is-a* terimleri sözlükte yok
(biçim).

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün iddialar
düzeltildi; metinler AI hakem panelinden geçti (`~/ai-panel/calismalar/2026-11-24_c2-06-tarama`,
üç hakem, beş hakem turu; tur sınırında bitti; uzunluk 820 → 1120 brief v2–v4; tur 2'de bir
hakem raporu şema hatasıyla eksik). Yazar kararlarıyla vtable/`vptr` anlatımı yaygın
gerçekleme olarak korundu ve 6.8'e Standart Notu — C++20 kutusu açıldı. Panel ayrıca
şunları düzeltti: covariance'ta aynı sınıf seçeneği ve iki ayrı cv koşulu, kurucu
belirleyici kısıtının kapsamı, geçersiz kılmanın erişimden bağımsızlığının dayanağı
([class.virtual]/2), `private` taban dönüşümünün gösterici/referans ve `friend` sınıfları,
"farklı nesnelerin farklı adresi" genellemesi, sıfır boyut koşulları ([intro.object]/8)
ve "standart düzenli" açıklaması, `protected` sınırının statik türe bağlanması, yerleşim
sırası için "belirtilmemiş", sanal tabanların kurulma sırası, devreden kurucu işlev
istisnası, "son geçersiz kılan" tanımı. Son turda uygulanan tanım (I-031) hakem turunda
sınanmadı.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 6.1 | "Sanal işlevi olan her sınıf için derleyici bir işlev adresi tablosu üretir … her nesneye … gizli bir gösterici eklenir" | [class.virtual]/2, /10 (not 3): yalnızca çağrılacak son geçersiz kılanın dinamik türe göre seçildiği belirtilir; tablo ve gizli gösterici standartta yok | gerçekleme |
| 2 | 6.1 | Nesneler "bir gösterici boyutu kadar daha büyüktür"; sanal çağrı "`inline` edilemez"; dinamik tür "`vptr`'den okunur" | Boyut ve çağrı maliyeti standartta yok; [dcl.inline]: sanal işlev `inline` bildirilebilir, satır içi yerleştirme gerçeklemeye kalmış | gerçekleme |
| 3 | 6.2 | Nesnenin kendisi üzerinden çağrıda "derleyici doğrudan çağrı üretir" | [class.virtual]/10 (not 3): çağrının yorumu, nesne ifadesinin dinamik türündeki son geçersiz kılan; nesne değişkeninde dinamik ve statik tür aynı. "Doğrudan çağrı" gerçekleme | gerçekleme |
| 4 | 6.2 | Nitelenmiş çağrı sanal gönderimi atlar | [class.virtual]/16: "Explicit qualification with the scope operator suppresses the virtual call mechanism." | doğru |
| 5 | 6.2 | Kurucu/sonlandırıcı içinde: "`vptr`, kurucu işlevlerin çalışma sırasına göre kademeli olarak kurulur" | [class.cdtor]/4: kurulmakta ya da yıkılmakta olan nesne üzerinden sanal çağrıda çağrılan, kurucu/sonlandırıcının sınıfındaki son geçersiz kılandır. `vptr` açıklaması gerçekleme. Test: `B`'nin kurucu ve sonlandırıcısında `B::f` | gerçekleme |
| 6 | 6.3 | İsim arama, erişim kontrolü, varsayılan argüman statik türe; gövde dinamik türe göre | [class.member.lookup]; [class.access.virt]/1–2; [dcl.fct.default]/10; [class.virtual] | doğru |
| 7 | 6.3 | `public` sanal işlev türemişte `private` geçersiz kılınabilir, taban göstericisiyle çağrılır | [class.access.virt]/1, Örnek 1; test | doğru |
| 8 | 6.4 | Covariance: `B*` yerine `D*`; referanslar için de | [class.virtual]/8: ikisi de gösterici ya da ikisi de aynı türden referans; dönüş türündeki taban sınıf belirsiz olmayan ve erişilebilir taban olmalı; türemiş dönüş türü daha çok cv-nitelemeli olamaz. Test: `private` tabanla sentaks hatası | eksik |
| 9 | 6.5 | "kurucu işlevler `virtual` olamaz; nesne henüz yokken hangi tablonun kullanılacağı bilinemez" | [class.ctor.general]/1: kurucu bildiriminde yalnızca `friend`, `inline`, `constexpr`, `consteval`, *explicit-specifier* yazılabilir. Gerekçe tablo modeline dayanıyor | doğru; gerçekleme (gerekçe) |
| 10 | 6.6 | "`private` bir sanal işlevin türemiş sınıfta geçersiz kılınabilmesi, Kısım 6.3'teki 'erişim kontrolü statik türe bakar' kuralının sonucudur" | Geçersiz kılma erişimden bağımsızdır ([class.virtual]/2: ad, parametre listesi … aynıysa geçersiz kılar); [class.access.virt]/1: erişim kuralları işlevin bildirimiyle belirlenir. NVI'daki çağrının çalışması 6.3'ün sonucu, geçersiz kılınabilmesi değil. Test | düzeltilmeli |
| 11 | 6.7 | `private` kalıtımda `public`/`protected` üyeler `private` olur; "türemiş sınıf türünden nesne, taban sınıf türüne örtülü olarak dönüşmez" | [class.access.base]/1; /5: dönüşüm, tabanın erişilebilir olduğu yerde geçerli (türemişin üyeleri ve arkadaşları içinde dönüşür). Test | eksik |
| 12 | 6.8 | Boş sınıfın `sizeof`'u sıfır olamaz; farklı nesneler farklı adres | [intro.object]/8–9; [expr.sizeof] | doğru |
| 13 | 6.8 | Boş taban sınıfa "derleyicinin ona yer ayırmama izni vardır" | [intro.object]/8: standart düzenli (*standard-layout*) ve statik olmayan veri elemanı olmayan sınıfın taban alt nesnesi sıfır boyutludur (zorunlu); öteki durumlarda gerçeklemeye bağlı | eksik |
| 14 | 6.8 | `sizeof` "genellikle 8" ve "genellikle 4" | Boyutlar standartta yok; gerçeklemeye bağlı | gerçekleme |
| 15 | 6.8 | "Standart kütüphanenin birçok yerinde … bu teknik kullanılır" | Standart bunu istemez; kütüphane gerçeklemelerinin tercihi | gerçekleme |
| 16 | 6.8 | Boş taban sınıf iyileştirmesi yalnızca kalıtımla | C++20 [dcl.attr.nouniqueaddr]/1: `[[no_unique_address]]` veri elemanını olası örtüşen alt nesne yapar; P0840R0 gerekçesi. Metin anmıyor | eksik |
| 17 | 6.9 | `protected` sanal işlev "hiyerarşiye açık" | [class.protected]/1: türemiş sınıf `protected` üyeye yalnızca kendi türünden (ya da ondan türeyen) nesne ifadesi üzerinden erişir; taban türünden başka bir nesne üzerinden erişemez. Test | eksik |
| 18 | 6.10 | `class AB : public A, B` → `B`'den `private` | [class.access.base]/2: `class` ile varsayılan `private`, `struct` ile `public` | eksik |
| 19 | 6.10 | İsim arama tabanlarda aynı anda; birden fazla tabanda bulunursa çift anlamlılık, yükleme devreye girmez | [class.member.lookup]/5–6; test | doğru |
| 20 | 6.10 | "Taban sınıfların yazılma sırası nesne yerleşimini ve `upcasting` sonucu elde edilen adresi etkiler"; `A*` ve `B*` aynı adresi vermez | [class.derived.general]/5: taban alt nesnelerinin yerleşim sırası belirtilmemiş; yazılma sırası kurulma sırasını belirler ([class.base.init]/13). Adreslerin farklı olması [intro.object]/9 (sıfır boyutlu değillerse). Test | gerçekleme; doğru |
| 21 | 6.11 | Elmas: iki `Device` alt nesnesi; çift anlamlılık; sanal kalıtımla tek alt nesne | [class.mi]/4–6; test | doğru |
| 22 | 6.11 | `sizeof Device : 4`, `Fax : 8`, `FaxModem : 16` | Gerçeklemeye özgü çıktı. Test: sanal kalıtımlı karşılığı daha büyük (24) | gerçekleme |
| 23 | 6.11 | Paylaşılan tabanı en alttaki sınıf kurar; ara sınıfların ilk değer listesindeki çağrılar yok sayılır | [class.base.init]/7, /13.1 | doğru |
| 24 | 6.11 | "derleyici o sınıfın varsayılan kurucu işlevini `delete` eder"; derleyici hata metinleri (`error: use of deleted function …`, `error: no matching function …`) | [class.default.ctor]/2.7: örtülü varsayılan kurucu silinmiş tanımlanır. Tanı metinleri derleyici çıktısı (kitapta yer almaz). Kullanıcı kurucusunda `Device` ilk değer verilmezse sentaks hatası ([class.base.init]/9). Test | doğru; gerçekleme (tanı metinleri) |
| 25 | 6.13 | CRTP: "`vptr` yoktur, çağrılar `inline` edilebilir" | Gerçekleme dili; standardın söylediği: sanal işlev yok, çağrı statik türe göre çözülür | gerçekleme |
| 26 | 6.13 | `std::variant` "Dinamik bellek kullanılmaz" | [variant.variant.general]/1: "Implementations are not permitted to use additional storage, such as dynamic memory" | doğru |
| 27 | 6.13 | "Bu üçü Kısım 14'te ayrıntılı olarak ele alınıyor" | Type erasure Kısım 14.3, CRTP Kısım 14.8, `std::variant` Kısım 11.5 | biçim (atıf) |

Testler (Apple clang 21, `-std=c++23 -pedantic-errors`): bölümdeki kod örnekleri geçerli;
`B`'nin kurucu ve sonlandırıcısında sanal çağrı `B::f`; `public` sanal işlevi `private`
geçersiz kılan sınıf taban referansıyla çağrılıyor; `private` sanal işlev türemişte
geçersiz kılınıyor (NVI); `private` kalıtımda türemiş sınıfın üyesi içinde taban
göstericisine dönüşüm geçerli, dışarıda sentaks hatası; `protected` üyeye taban türünden
nesne üzerinden erişim sentaks hatası; `virtual` kurucu sentaks hatası; `private` tabanla
covariant dönüş sentaks hatası; iki tabanda bulunan `func` ve elmasta `v` çift anlamlılık;
`AB`'de `A*` ve `B*` adresleri farklı; örtülü varsayılan kurucusu silinmiş `FaxModem`'den
nesne sentaks hatası; `Device`'ı kurmayan kullanıcı kurucusu sentaks hatası.
