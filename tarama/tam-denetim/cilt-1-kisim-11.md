# Tam denetim — Cilt I Kısım 11

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-10-11)

`gecisler/cilt-1-temel/kisim-10-11.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 89499045 | cümle | Sınıflara geçmeden önce bir bağlayıcı meselesinin çözülmesi gerekiyor. | Geçiş cümlesi; iddia içermiyor. | uygun |
| 5d7d6052 | cümle | Sınıf tanımları başlık dosyalarına konur ve üye fonksiyonların gövdeleri sık sık sınıfın içinde yazılır. | Yaygın uygulamayı anlatıyor; [class.mfct]/1 sınıf içinde tanıma izin verir. Sınıflar bir sonraki kısımda. | uygun |
| fa235f7c | cümle | Böyle bir başlık birden fazla kaynak dosyaya dahil edildiğinde bağlayıcının hata vermemesini sağlayan araç, bu bölümün konusu olan `inline`'dır. | Hafif: Eski tablonun bulgusu (2026-11, Kısım 11 satır 2). `inline` olmadan bağlayıcının hata vereceğini düşündürüyor; oysa bu aykırılıkta tanı istenmez ([basic.def.odr]/10, n4861: "no diagnostic required"). 11.1 aynı düşünceyi düzeltmişti, geçiş metni eski kaldı. | eksik |

## Kısım 11 — `inline`

`cilt-1-temel/kisim-11-inline/11-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f0bcd44c | atıf | Cilt I, Kısım 11 | Kısmın kendi başlığı; hedef var. | uygun |
| f7327b25 | başlık | Kısım 11 — `inline` | Anahtar sözcük çevrilmemiş (sözlük, 1. bölüm). | uygun |

## 11.1 Çözdüğü problem

`cilt-1-temel/kisim-11-inline/11-01-cozdugu-problem.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9aec6f0b | cümle | Kısım 2.7'deki ODR şunu söylüyordu: bütün programda, kullanılan her `inline` olmayan fonksiyonun **tam olarak bir** tanımı bulunmalıdır. | Hafif: 2.7'nin kuralı istisnaları düşürülerek aktarılmış. 2.7 "(yalnızca sizeof içinde geçmek gibi bazı kullanımlar bu sayıya girmez)" diyor; standartta da koşul odr-use'tur (N4861 [basic.def.odr]/10, N4950 /11). Ayrıca inline olmayan fonksiyon şablonları birden çok çeviri biriminde tanımlanabilir (N4861 /13.4; N4950 /14.1 "non-inline non-templated"); 2.7 bunu da söylüyor, 11.1 söylemiyor. Test: tanımsız fonksiyonu yalnız sizeof içinde kullanan ve aynı şablonu iki birimde tanımlayan programlar geçerli | eksik |
| 515b08cc | cümle | Bu kural, fonksiyon tanımlarını başlık dosyasına koymanızı engeller. | [basic.def.odr] n4861/10, /13; n4950/14.1. Özne önceki cümledeki inline olmayan sıradan fonksiyon; şablonlar 2.7 ve 0.4'te ayrılmış. İç bağlantılı (static) fonksiyon her birimde ayrı varlık olduğundan kuralın dışında ([basic.link]/3.1); okuru zarara götürmeyen sadeleştirme. | doğru |
| d84db717 | cümle | Başlık iki kaynak dosyaya dahil edilirse iki tanım oluşur ve program hatalıdır; standart, gerçeklemenin bunu bildirmesini istemez, ama bağlama adımı bunu bildirebilir (Kısım 0.3). | [basic.def.odr] n4950/14.1: inline ve şablon olmayan fonksiyonun birden çok birimde tanımı, kullanılmasa da hatalı (CWG2494); teşhis yalnızca adlandırılmış modüle bağlı varlıkta zorunlu; n4861/10, /15 NDR. Testte bağlayıcı iki derleyicide "duplicate symbol" verdi. | doğru |
| 3903a3f3 | kod | 5 satır, ilki: `// yardimci.h` | İki birimle derlenip bağlandı: yorumdaki gibi çift tanım; [basic.def.odr] n4950/14.1. | uygun |
| a86ddc19 | cümle | `inline` anahtar sözcüğü bu kısıtı kaldırır: | [basic.def.odr] n4861/10 ve n4950/14.1 yalnızca inline olmayanı kısıtlar; n4861/13.3 inline fonksiyona birden çok tanım izni verir. | doğru |
| 16bf38d7 | kod | 1 satır, ilki: `inline int kare(int x) { return x * x; }` | İki birimli testte bağlandı ve çalıştı (C++20, C++23; iki derleyici). | uygun |
| 81da3926 | cümle | Artık fonksiyon birden fazla çeviri biriminde tanımlanabilir. | Hafif: Adlandırılmış bir modüle bağlı inline fonksiyon birden fazla çeviri biriminde tanımlanamaz (N4861 [basic.def.odr]/13.7, N4950 /14.3: "shall not be attached to a named module"). 2.7 ve 11.3 modül istisnasını söylüyor, burada kural istisnasız. Test: modülün arayüz ve gerçekleme birimlerinde aynı inline tanım g++ ile yeniden tanımlama hatası | eksik |
| bb764749 | cümle | Karşılığında iki koşul gelir: **bütün tanımlar birbirinin aynısı olmak zorundadır** (Kısım 2.7), ve fonksiyonun tanımı onu kullanan her çeviri biriminde bulunmalıdır. | Hafif: Liste eksik ve ikinci koşul biraz dar. (1) Üçüncü koşul: bir birimde inline bildirilen fonksiyon, bildirildiği her birimde inline bildirilmiş olmalıdır; bildirim zorunluluğu yok (N4861 ve N4950 [dcl.inline]/5). Fonksiyonu kullanmadan inline'sız bildiren birim yalnız bunu çiğner. (2) Tanımın birimde bulunması değil erişilebilir olması istenir (N4861 [basic.def.odr]/11, N4950 /12 "reachable"); modülden içe aktarılan inline fonksiyonun tanımı kullanan birimde değildir (test: import m1; kare(3) geçerli) | eksik |
| e572a4b9 | cümle | Koşullardan biri sağlanmazsa program hatalıdır; tanımlar aynı değilse standart, gerçeklemenin bunu bildirmesini de istemez. | Aynı değilse: [basic.def.odr] n4861/15, n4950/14, ill-formed, teşhis zorunlu değil (genel modülde). Tanım eksikse: n4861/11, n4950/12, "shall" kuralı, NDR kaydı yok; cümle bildirmeme iznini yalnızca birinci koşula veriyor, doğru. | doğru |
| e84b55c9 | cümle | Aynı başlık dosyasını her yerde dahil ederek bu koşulları çoğunlukla sağlarsınız; yeter ki başlığın içeriği çeviri birimine göre değişmesin. | Hafif: "yeter ki başlığın içeriği çeviri birimine göre değişmesin" yeterli koşul gibi duruyor. [basic.def.odr] n4861/13.9, n4950/14.5: tanımlardaki isimler de aynı varlığı göstermelidir. Metni her birimde aynı olan bir başlıkta inline fonksiyon iç bağlantılı bir değişkeni odr-use ederse (static değişken; 6.5'in başlığa konabilir dediği const değişkene referans bağlamak) koşul bozulur ve program hatalıdır, bildirilmez. Test: "static int n; inline int artir(){return ++n;}" iki birimde uyarısız bağlandı, çıktı -O0 ve -O2'de farklı (iki derleyici, iki standart). | eksik |
| bd76831e | atıf | Cilt I, Kısım 2.7 | 2.7 ODR'nin iki kuralını ve "bütün tanımlar aynı" koşulunu anlatıyor. | uygun |
| ffbffc22 | atıf | Cilt I, Kısım 0.3 | 0.3 bağlayıcının çift tanımı bildirebileceğini, standardın istemediğini söylüyor. | uygun |
| 00c2333c | başlık | 11.1 Çözdüğü problem | ODR 2.7'de tanıtılmış; terimler sözlüğe uygun. | uygun |

## 11.2 Ne demek değil

`cilt-1-temel/kisim-11-inline/11-02-ne-demek-degil.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 53947c42 | cümle | `inline`'ın ismi yanıltıcıdır. | Yazarın yargısı; sonraki cümlelerle gerekçeleniyor. | uygun |
| d8c54ef5 | cümle | Standart, `inline`'ın gerçeklemeye "çağrı yerine fonksiyonun gövdesini yerleştirmek tercih edilir" dediğini söyler, ama gerçeklemeyi bu **satır içi yerleştirme** *(inline substitution)* işlemini yapmaya zorlamaz. | [dcl.inline]/2 (n4861, n4950 aynı): "inline substitution of the function body at the point of call is to be preferred to the usual function call mechanism"; "An implementation is not required to perform this inline substitution". Terim sözlükte (11.2). | doğru |
| b29851c6 | cümle | Anahtar sözcüğün yerleştirme yapılsa da yapılmasa da geçerli olan sonucu ise **ODR istisnası tanımasıdır** (Kısım 2.7). | [dcl.inline]/2: yerleştirme yapılmasa da inline fonksiyonların öteki kuralları geçerlidir; ODR istisnası [basic.def.odr] n4861/13.3, n4950/14.1. | doğru |
| f855e799 | cümle | Gövdenin yerleştirilmesi **bir talimat değil, bir imkândır.** | [dcl.inline]/2: "to be preferred" ve "not required". | doğru |
| 5af80bd1 | cümle | Gerçekleme, çağrı yerine gövdeyi yerleştirebilir. | [dcl.inline]/2; genel olarak [intro.abstract]/1 (yalnızca gözlemlenebilir davranış korunur). | doğru |
| 9af7de39 | cümle | Bunu yapıp yapmayacağına kendi karar verir: | [dcl.inline]/2 zorunlu kılmaz; [intro.abstract]/1 gerçeklemeyi serbest bırakır. | doğru |
| cf299aac | cümle | `inline` yazmadığınız bir fonksiyonu da yerleştirebilir | [intro.abstract]/1: gerçekleme soyut makinenin yapısını izlemek zorunda değildir; inline olmayan fonksiyonun yerleştirilmesini yasaklayan kural yok ([dcl.inline]/2). | doğru |
| 6832abb2 | cümle | `inline` yazdığınız bir fonksiyonu yerleştirmeyebilir | [dcl.inline]/2 "An implementation is not required to perform this inline substitution". | doğru |
| c7dde25c | cümle | Dolayısıyla `inline`'ı performans için yazmayın. | Öğüt; önceki cümlelerden çıkıyor, standardın hükmü gibi sunulmamış. | uygun |
| bed021d1 | cümle | Yazma sebebiniz, tanımı başlık dosyasına koymak olmalıdır. | Öğüt; [dcl.inline] ve [basic.def.odr] ile uyumlu. | uygun |
| e1826521 | atıf | Cilt I, Kısım 2.7 | 2.7 inline istisnasını ve koşulunu anlatıyor. | uygun |
| 14a5b509 | başlık | 11.2 Ne demek değil | "satır içi yerleştirme" (inline substitution) ilk geçtiği yerde İngilizcesiyle tanıtılmış, sözlükte 11.2 olarak kayıtlı. | uygun |

## 11.3 Örtülü olarak `inline` olanlar

`cilt-1-temel/kisim-11-inline/11-03-ortulu-olarak-inline-olanlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c067f0dd | cümle | Bazı durumlarda anahtar sözcüğü yazmanıza gerek kalmaz; başlıcaları şunlardır. | "Başlıcaları" dediği için liste eksiksizlik iddia etmiyor (friend tanımı [class.friend]/7 ve ilk bildirimde =default [dcl.fct.def.default]/3 dışarıda). | uygun |
| f3533bb4 | cümle | **Sınıf bloğu içinde tanımlanan üye fonksiyonlar.** Sınıflar Kısım 12'de anlatılır. | Öğe başlığı ve ileri atıf. | uygun |
| 257520fb | cümle | Sınıf tanımı genellikle başlık dosyasında durur ve her yere dahil edilir; sınıf bloğu içinde tanımlanan üye fonksiyonlar örtülü olarak `inline`'dır (adlandırılmış bir modüle bağlı sınıflar dışında). | [class.mfct]/1: n4861 "inline ... if it is attached to the global module"; n4950 aynı kural. Modül istisnası metinde var; [dcl.inline]/7 notu da böyle. İlk yarı yaygın uygulama. | doğru |
| 41c42a05 | kod | 6 satır, ilki: `class Myclass {` | [class.mfct]/1; iki birimli testte bağlandı, üye fonksiyonun adresi iki birimde aynı. | uygun |
| 52dc5599 | cümle | **Derleyicinin yazdığı özel üye fonksiyonlar.** Kısım 13'teki altı fonksiyonun örtülü olarak bildirilen hâlleri `inline`'dır. | "An implicitly-declared ... is an inline public member of its class": [class.default.ctor]/1, [class.copy.ctor]/10, [class.copy.assign]/6, [class.dtor]/2 (n4861 ve n4950). Altısı da kapsanıyor, modül kaydı yok; ilgili kusur raporları (CWG2799, 2809, 3148) bunu değiştirmiyor. | doğru |
| 6a3ee454 | cümle | **`constexpr` ve `consteval` fonksiyonlar.** Kısım 6.6'daki bu belirteçlerle bildirilen fonksiyonlar örtülü olarak `inline`'dır. | [dcl.constexpr]/1 (n4861, n4950): constexpr ya da consteval ile bildirilen fonksiyon örtülü inline; modül istisnası yok. CWG2531 (DR, Kasım 2023) "ilk bildirimde" ekliyor; fonksiyonlarda bütün bildirimler zaten aynı belirteci taşır, sonuç değişmiyor. | doğru |
| 714ab9c6 | atıf | Cilt I, Kısım 12 | Kısım 12 sınıfları anlatıyor; 12.5 bu kuralı yineliyor. | uygun |
| d6160f77 | atıf | Cilt I, Kısım 13 | 13.1 altı özel üye fonksiyonu ve örtülü bildirimi anlatıyor. | uygun |
| 60e9559a | atıf | Cilt I, Kısım 6.6 | 6.6 constexpr fonksiyonları anlatıyor ve inline olduklarını söylüyor; consteval orada adıyla geçip Cilt II Kısım 18'e gönderiliyor. | uygun |
| d6e3913b | başlık | 11.3 Örtülü olarak `inline` olanlar | Hafif: "belirteç" (specifier) kitapta ilk kez bu dosyada geçiyor ("Kısım 6.6'daki bu belirteçlerle"), İngilizcesiyle tanıtılmamış ve sözlükte yok; 11.4 ve sonrası da kullanıyor. Aynı İngilizce sözcük 12.3'te ve sözlükte "belirleyici" (access specifier, erişim belirleyicisi). | biçim |

## 11.4 `inline` değişkenler

`cilt-1-temel/kisim-11-inline/11-04-inline-degiskenler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 619ee52f | cümle | C++17'ye kadar `inline` belirteci yalnızca fonksiyonlar içindi. | n4140 [dcl.fct.spec]/1-2: inline bir function-specifier, "can be used only in function declarations"; n4659 [dcl.inline]/1 "variable or function". inline namespace bir belirteç kullanımı değildir (16.6). Derleme: C++14'te hata, C++17'de geçerli. | doğru |
| f2e3bbda | cümle | Değişkenler için doğrudan bir çözüm yoktu: başlık dosyasında, fonksiyon dışında tanımlanan sıradan bir değişkeni bütün çeviri birimlerinin paylaştığı tek değişken olarak tanımlayamazdınız. | n4140 [basic.def.odr]/4: inline olmayan değişkenin tek tanımı; /6 çoklu tanım listesinde değişkenlerden yalnızca sınıf şablonunun static veri elemanı var. "Doğrudan", "fonksiyon dışında" ve "sıradan" kayıtları dolaylı yolları ve const değişkenleri dışarıda bırakıyor. | doğru |
| 09530094 | cümle | Bildirim başlığa `extern` ile, tanım ise bir kaynak dosyaya konurdu. | n4140 [basic.def]/2, [basic.def.odr]/4: extern bildirim tanım değildir; tek tanım bir kaynak dosyada. Kitapta 2.1 aynı ayrımı anlatıyor. | doğru |
| d8eec826 | cümle | C++17 bunu değiştirdi: | n4659 [dcl.inline]/1, /3: inline değişken C++17'de; n4140'ta yok. | doğru |
| 6fc55115 | kod | 2 satır, ilki: `// ayarlar.h` | İki birimli testte iki birim aynı değişkeni artırdı, adresler eşit (C++20, C++23; iki derleyici). | uygun |
| cd5c057c | cümle | `inline` değişken de birden çok çeviri biriminde tanımlanabilir ve bütün çeviri birimleri aynı değişkeni kullanır; Kısım 11.1'deki iki koşul burada da geçerlidir. | Hafif: "bütün çeviri birimleri aynı değişkeni kullanır" yalnızca dış (ya da modül) bağlantılı inline değişken için doğru ([dcl.inline]/6 notu: "with external or module linkage"; [basic.link]/3.1). Ad alanı kapsamında "inline static int n = 0;" ya da isimsiz isim alanındaki inline değişken her birimde ayrı bir değişkendir; testte bir birimdeki artış ötekinde görünmedi, uyarı yok. Hemen aşağıdaki sınıf örneği aynı "inline static" yazımını kullandığı için okur bunu sınıf dışına taşıyabilir. İki koşulla ilgili yarısı doğru: [basic.def.odr] n4861/11, /13.3, n4950/12, /14. | eksik |
| 5fa4935f | cümle | En çok işe yaradığı yer sınıfların `static` veri elemanlarıdır. | Yazarın değerlendirmesi; "static veri elemanı"na sonraki cümlede 12.14 atfı var. | uygun |
| 29719ab8 | cümle | Kısım 12.14'te göreceğiniz gibi, `static` veri elemanı sınıf içinde bildirilir ve bir kaynak dosyada ayrıca tanımlanır. | [class.static.data]/3: inline olmayan static veri elemanının sınıf içindeki bildirimi tanım değildir, tanım ad alanı kapsamında yapılır. İstisnayı sonraki cümle (inline) ve kutu (constexpr) veriyor; 12.14 const tamsayıları da anlatıyor. | doğru |
| e457b5a4 | cümle | `inline` ile bu ikinci adım ortadan kalkar: | [class.static.data]/4: n4861 "An inline static data member may be defined in the class definition"; n4950 "(which is a definition)". | doğru |
| f4eb2d1d | kod | 4 satır, ilki: `class Myclass {` | [class.static.data]/4; ayrı tanım olmadan iki birimde bağlandı ve ortak değişken olarak çalıştı. | uygun |
| 6b97fe58 | not | Standart Notu — C++17 | Sürüm doğru: inline değişken n4659'da ([dcl.inline]/1, /3), n4140'ta yok ([dcl.fct.spec]/1). Kutu önerge numarası ya da "Neden değişti" satırı içermiyor. C++20 ve C++23'te geçerli. | doğru |
| 5b1fd542 | cümle | **C++17 öncesi:** `inline` belirteci yalnızca fonksiyonlara uygulanabilir. | n4140 [dcl.fct.spec]/1-2; n3337 aynı. C++14 kipinde iki derleyici de "inline int x" için sürüm uyarısı/hatası verdi. | doğru |
| bb74391d | cümle | `static` veri elemanları sınıf içinde bildirilir, bir kaynak dosyada ayrıca tanımlanır. | n4140 [class.static.data]/2-3: sınıf içindeki bildirim tanım değildir; sınıf içinde ilk değer verilen const tamsayı ve constexpr üyeler de odr-used ise ad alanı kapsamında tanımlanır. | doğru |
| 29d952da | cümle | **C++17 ile:** `inline` belirteci değişkenlere de uygulanabilir. | n4659, n4861, n4950 [dcl.inline]/1, /3. Blok kapsamı ve parametre yasağı (/4) var, ama cümle her değişken demiyor; 11.4 metni fonksiyon dışındaki değişkeni anlatıyor. | doğru |
| 85d2dd22 | cümle | `inline` ile bildirilen `static` veri elemanı sınıf içinde tanımlanabilir; ayrı tanım gerekmez. | n4659 [class.static.data]/3 "An inline static data member may be defined in the class definition"; n4861/4, n4950/4 aynı. | doğru |
| a3722b73 | cümle | `constexpr` `static` veri elemanları da örtülü olarak `inline`'dır. | Hafif: CWG2531 (DR, Kasım 2023) tam bu cümleyi daralttı: statik eleman yalnız ilk bildiriminde constexpr ise örtülü inline'dır ([dcl.constexpr]/1). Sınıfta "static const int x;", dışarıda "constexpr int X::x{};" yazılırsa inline değildir. N4861 ve N4950 metninde koşul yok. 12.14 de aynı istisnasız cümleyi yineliyor. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2531), işlenmeyecek. | kapatıldı |
| e7950d46 | atıf | Cilt I, Kısım 11.1 | 11.1 iki koşulu (aynı tanım, her birimde tanım) veriyor. | uygun |
| 3473dbb4 | atıf | Cilt I, Kısım 12.14 | 12.14 static veri elemanının bildirimini, kaynak dosyadaki tanımını ve inline istisnasını anlatıyor. | uygun |
| bb30a0d7 | başlık | 11.4 `inline` değişkenler | Anahtar sözcük + "değişken" yazımı 6.5'teki "constexpr değişkenler" ile aynı düzende; veri elemanı sözlüğe uygun. ("belirteç" için 11.3 maddesine bakın.) | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

e84b55c9 ve cd5c057c birden çok çeviri birimi istediği için blok olarak yazılmadı. cd5c057c
elle denendi: iki kaynak dosyanın dahil ettiği başlıktaki `inline static int n = 0;`
değişkeni birinde artırıldı, öteki 0 okudu (iki derleyicide, C++20).

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| cf299aac | `inline` yazmadığınız bir fonksiyonu da yerleştirebilir |  doğru |
| 5af80bd1 | Gerçekleme, çağrı yerine gövdeyi yerleştirebilir. |  doğru |
| 6b97fe58 | Standart Notu — C++17 |  doğru |
| e572a4b9 | Koşullardan biri sağlanmazsa program hatalıdır; tanımlar aynı değilse standart, gerçeklemenin bunu bildirmesini de istemez. |  doğru |
| 29719ab8 | Kısım 12.14'te göreceğiniz gibi, `static` veri elemanı sınıf içinde bildirilir ve bir kaynak dosyada ayrıca tanımlanır. |  doğru |
| 257520fb | Sınıf tanımı genellikle başlık dosyasında durur ve her yere dahil edilir; sınıf bloğu içinde tanımlanan üye fonksiyonlar örtülü olarak `inline`'dır (adlandırılmış bir modüle bağlı sınıflar dışında). |  doğru |
| 85d2dd22 | `inline` ile bildirilen `static` veri elemanı sınıf içinde tanımlanabilir; ayrı tanım gerekmez. |  doğru |
| 6a3ee454 | **`constexpr` ve `consteval` fonksiyonlar.** Kısım 6.6'daki bu belirteçlerle bildirilen fonksiyonlar örtülü olarak `inline`'dır. |  doğru |
| 515b08cc | Bu kural, fonksiyon tanımlarını başlık dosyasına koymanızı engeller. |  doğru |
| bb74391d | `static` veri elemanları sınıf içinde bildirilir, bir kaynak dosyada ayrıca tanımlanır. |  doğru |

İkinci göz temizdi, ama eski tabloyla karşılaştırma geçiş metnindeki fa235f7c'yi düşürdü. Bu yüzden
kalan 19 "doğru" iddia yeniden denetlendi: 15'i doğru, dördü hafif eksik çıktı.

Verilmeyen bir cümlede gözlem (11.1): "Bu kural, fonksiyon tanımlarını başlık dosyasına koymanızı
engeller" cümlesi de `static` fonksiyon ve şablon istisnası olmadan yazılmış.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-11.md`'deki 14 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 1 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski sorun duruyordu**, fa235f7c (satır 2; eski denetim haklı): Eski tablo 11.1'deki
  "bağlayıcı hata verir" sözünü "gerçekleme" saymış ve 11.1 düzeltilmiş; aynı düşünce kısım
  geçişinde duruyor ("bağlayıcının hata vermemesini sağlayan araç … `inline`'dır"), yeni liste o
  cümleye "doğru" demiş. Cümle, `inline` olmasa bağlayıcının hata vereceğini varsayıyor; standart
  bunu istemez. Hafif ve sınırda: cümle bunu açıkça söylemiyor, ima ediyor. Yer:
  gecisler/cilt-1-temel/kisim-10-11.md.

## Akıcılık notları
