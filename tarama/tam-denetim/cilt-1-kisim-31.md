# Tam denetim — Cilt I Kısım 31

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-30-31)

`gecisler/cilt-1-temel/kisim-30-31.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ebe4fd11 | cümle | Önceki üç bölüm standart kütüphanenin araçlarını anlatıyordu. | 28, 29 ve 30 standart kütüphane kısımları | uygun |
| 7ad1f37e | cümle | Bu bölüm dile dönüyor: bir bildirime ya da deyime, derleyicinin ve kodu okuyanın anlayacağı ek bilgiler eklemeye. | [dcl.attr.grammar]/1 ile uyumlu geçiş cümlesi | uygun |
| b13f588c | cümle | Bu bilgilerin bir kısmı derleyiciye bir uyarı vermesini ya da vermemesini önerir; ötekiler programın akışı ya da nesnelerin bellekteki yerleşimi gibi konularda bilgi verir. | geçiş cümlesi; 31.1 ve 31.2'nin ayrımına uyuyor | uygun |

## Kısım 31 — *Attribute*'lar

`cilt-1-temel/kisim-31-attributelar/31-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6998f8b0 | atıf | Cilt I, Kısım 31 | Kısım 31 başlığı var | uygun |
| ab4f9577 | başlık | Kısım 31 — *Attribute*'lar | attribute sözlükte (çevrilmedi), italik | uygun |

## 31.1 Sözdizimi ve Uyarılarla İlgili *Attribute*'lar

`cilt-1-temel/kisim-31-attributelar/31-01-sozdizimi-ve-uyarilarla-ilgili-attributelar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2265ae02 | cümle | **Bir *attribute*, bir bildirime ya da deyime derleyici ve okur için ek bilgi ekler; `[[...]]` biçiminde yazılır.** | [dcl.attr.grammar]/1 (attribute-specifier dilbilgisi) | doğru |
| f5c3f4bb | cümle | Terim çevrilmeden kullanılıyor. | sözlükle uyumlu | uygun |
| 37545c2a | cümle | `[[` ile `]]` arasına bir *attribute* ya da virgülle ayrılmış birden çok *attribute* yazılır; bazıları parantez içinde bir yazı alır (`[[deprecated("gerekçe")]]`). | [dcl.attr.grammar]/1 (attribute-list, attribute-argument-clause); [dcl.attr.deprecated]/1, [dcl.attr.nodiscard]/1 | doğru |
| 8cc10628 | cümle | *Attribute* nitelediği şeyin yanına yazılır: bir bildirimin başına, `class`, `struct`, `union`, `enum` ya da `namespace` (C++17'den itibaren) sözcüğü ile adın arasına (`enum class`'ta `class`'tan sonra), bazı bildirimlerde adın ardına, ya da bir deyimin önüne: | [dcl.pre]/3, [class.pre]/1, [dcl.enum]/1, [namespace.def] (n4140'ta yok, n4659'da var), [dcl.meaning]/1, [stmt.pre]/1, [stmt.label]/1 | doğru |
| 16308ced | kod | 3 satır, ilki: `[[nodiscard]] int hesapla();                         // fonksiyon bildiriminin başında` | iki derleyicide C++20/23 derlendi; yerler [dcl.pre], [class.pre], alias-declaration dilbilgisine uyuyor | uygun |
| 68d83ec2 | cümle | Bir sınıfı, `enum`'u ya da isim alanını nitelemek için *attribute* anahtar sözcükten sonra; `using` ile yazılan tür eş isminde ve C++17'den itibaren numaralandırıcıda adın ardına yazılır. | [class.pre], [dcl.enum]/1-2, [namespace.def], alias-declaration dilbilgisi ([dcl.pre]); numaralandırıcı n4659'da var, n4140'ta yok | doğru |
| 204e584f | cümle | Bildirimin başına yazılan *attribute* türü değil, o bildirimle tanıtılan adları (değişken, fonksiyon, veri elemanı …) niteler. | [dcl.pre]/3 ("appertains to each of the entities declared by the declarators") | doğru |
| 4069f358 | cümle | *Attribute* adları anahtar sözcük değildir; `nodiscard` adlı bir değişken tanımlanabilir. | [lex.key] tablosunda yok; [dcl.attr.grammar]/4; testte nodiscard ve likely adlı değişkenler derlendi | doğru |
| b390abe9 | cümle | Her standart *attribute*'un hangi bildirime ya da deyime uygulanabileceği bellidir; başka bir yere yazılması sentaks hatasıdır: | [dcl.attr.grammar]/5, /6 Not 4 (CWG 2538) | doğru |
| d2aa4a42 | kod | 1 satır, ilki: `[[fallthrough]] int sayac = 0;                       // sentaks hatası` | [dcl.attr.fallthrough]/1 (yalnız boş deyim), [dcl.attr.grammar]/5; iki derleyici de -pedantic-errors ile reddetti | uygun |
| 2034c05a | cümle | Standardın tanımlamadığı *attribute*'ların davranışı gerçeklemeye bağlıdır (Kısım 2.5). | [dcl.attr.grammar]/6 | doğru |
| 68aec814 | cümle | C++17'den itibaren gerçeklemenin tanımadığı bir *attribute* yok sayılır. | Hafif: "gerçeklemenin tanımadığı bir attribute" öznesi fazla geniş. CWG 2538 (DR, 2022-11) metni "any such attribute-token" yaptı: yok sayma yalnızca standardın tanımlamadığı attribute'lar içindir; standart bir attribute'un yeri ve yazılışı, gerçekleme onu tanımasa da denetlenir ([dcl.attr.grammar]/6 ve Not 4). Sürüm (C++17) doğru: n4659'da var, n4140'ta yok | eksik |
| e140b494 | cümle | C++20'nin standart *attribute*'ları şunlardır: | n4861 [dcl.attr] alt bölümleri ve [cpp.cond] tablosu: dokuz attribute, tabloda hepsi var (C++23'te assume eklendi; cümle "C++20'nin" diyor) | doğru |
| 7b843192 | tablo | *Attribute*: `noreturn`; Sürüm: C++11; Ne söyler: Fonksiyon çağırana geri dönmez | n3337 [dcl.attr.noreturn]; [dcl.attr.noreturn]/1 | doğru |
| d5bcc3f9 | tablo | *Attribute*: `carries_dependency`; Sürüm: C++11; Ne söyler: *Concurrent* programlamada parametre ya da geri dönüş değeri bir bağımlılık zinciri taşır | Hafif: sürüm ve içerik doğru (n3337 [dcl.attr.depend]; [dcl.attr.depend]/1), ama "bağımlılık zinciri" terimi ne burada ne 31.2'de ne de Cilt II 15.8'de açıklanıyor, sözlükte de yok; Kısım 2.6 aynı öbeği başlık dosyası bağımlılıkları için kullanıyor | biçim |
| 9d3d0b3f | tablo | *Attribute*: `deprecated`; Sürüm: C++14; Ne söyler: Adın kullanılması artık önerilmiyor | n4140 [dcl.attr.deprecated] (n3337'de yok); [dcl.attr.deprecated]/1 | doğru |
| b337c43d | tablo | *Attribute*: `fallthrough`; Sürüm: C++17; Ne söyler: `case`/`default` bilerek sonrakine geçiyor | n4659 [dcl.attr.fallthrough] (n4140'ta yok); [dcl.attr.fallthrough]/1-2 | doğru |
| 35add929 | tablo | *Attribute*: `maybe_unused`; Sürüm: C++17; Ne söyler: Ad bilerek kullanılmamış olabilir | n4659 [dcl.attr.unused] (n4140'ta yok); [dcl.attr.unused]/1 | doğru |
| d69a009c | tablo | *Attribute*: `nodiscard`; Sürüm: C++17; Ne söyler: Geri dönüş değeri göz ardı edilmemeli | n4659 [dcl.attr.nodiscard] (n4140'ta yok); [dcl.attr.nodiscard]/4 | doğru |
| c0df9fe9 | tablo | *Attribute*: `likely`, `unlikely`; Sürüm: C++20; Ne söyler: Bu yol daha olası ya da daha az olası | n4861 [dcl.attr.likelihood] (n4659'da yok); /2 | doğru |
| d8256ba2 | tablo | *Attribute*: `no_unique_address`; Sürüm: C++20; Ne söyler: Veri elemanı ayrı bir adres gerektirmeyebilir | n4861 [dcl.attr.nouniqueaddr] (n4659'da yok); /1-2, [intro.object]/7-9 | doğru |
| 93b241aa | cümle | Bu alt bölüm uyarılarla ilgili dört *attribute*'u anlatıyor; ötekiler Kısım 31.2'de. | yol gösterici cümle; dağılım doğru | uygun |
| e4054744 | cümle | **Uyarılarla ilgili *attribute*'lar derleyiciye bir uyarı vermesini ya da vermemesini önerir; uyarı zorunlu değildir.** | [dcl.attr.nodiscard]/4, [dcl.attr.unused]/4, [dcl.attr.deprecated]/4, [dcl.attr.fallthrough]/2: hepsi "Recommended practice" | doğru |
| 431f7b09 | cümle | Standart bu dört *attribute* için derleyiciye bir uyarı zorunluluğu getirmez; yazılış kurallarının dışında yalnızca önerilen bir uygulama tarif eder. | aynı paragraflar (n4861 ve n4950) | doğru |
| d948b02d | cümle | **`[[nodiscard]]`, geri dönüş değerinin göz ardı edilmemesi gerektiğini söyler.** Bir fonksiyon bildirimine, bir sınıf ya da `enum` bildirimine yazılabilir. | [dcl.attr.nodiscard]/1; C++23'te lambda çağrı operatörü eklendi, o da bir üye fonksiyon | doğru |
| c66a7ab7 | cümle | Böyle bir fonksiyonun, ya da geri dönüş türü böyle bir sınıf veya `enum` olan bir fonksiyonun çağrısı, değeri kullanılmadan atılırsa (örneğin tek başına bir deyim olarak yazılırsa) derleyicinin uyarması önerilir. | [dcl.attr.nodiscard]/3.1, 4; CWG 2943 (DR, 2025-02) void sonucu dışarıda bırakıyor, cümle "değeri" dediği için uyuyor | doğru |
| b5955046 | cümle | Değer bilerek atılıyorsa çağrının sonucu `static_cast` ile `void`'e dönüştürülür (Kısım 10.2); bu durumda uyarı önerilmez. | [dcl.attr.nodiscard]/4 ("unless explicitly cast to void"), [expr.static.cast]/6 | doğru |
| dbecc221 | cümle | C++20'den itibaren parantez içinde bir gerekçe yazılabilir; gerekçenin uyarı iletisinde geçmesi önerilir. | n4659 [dcl.attr.nodiscard]/1 parantezi yasaklıyor, n4861 /1 ve /4 izin veriyor ve öneriyor | doğru |
| cddfb09a | cümle | `[[nodiscard]]` bir sınıfa ya da `enum`'a yazıldığında, o türe referans ya da gösterici döndüren fonksiyon için, geri dönüş türü `[[nodiscard]]` yazılmış türün kendisi olmadığından uyarı önerilmez; uyarı isteniyorsa fonksiyonun kendisine de `[[nodiscard]]` yazılır. | [dcl.attr.nodiscard]/3.1 ve /5 örneği (error_info& foo()); gösterici türü de sınıf ya da enum türü değil | doğru |
| ee383ef2 | cümle | Ayrıca `[[nodiscard]]` yazılmış bir türden ya da `[[nodiscard]]` yazılmış bir kurucu işlevle açıkça kurulup hemen atılan nesne için de uyarı önerilir: | [dcl.attr.nodiscard]/3.2, 4 ve /5 örneği | doğru |
| d2db9774 | kod | 14 satır, ilki: `[[nodiscard]] bool kaydet(int deger);` | yorumlar [dcl.attr.nodiscard]/3-5 ile uyuyor; iki derleyicide C++20/23 derlendi | uygun |
| 2a9196cd | cümle | Değerin göz ardı edilmesi bir mantık hatası ya da ciddi bir risk demekse fonksiyona ya da türe `[[nodiscard]]` yazılmalı; C++20'den itibaren gerekçesi de parantez içinde verilebilir. | yazarın önerisi; sürüm bilgisi doğru (n4861 [dcl.attr.nodiscard]/1) | uygun |
| fdb481d1 | cümle | **`[[maybe_unused]]`, bir adın bilerek kullanılmamış olabileceğini söyler.** Bir sınıfa, tür eş ismine, değişkene, yapısal bağlamaya (Kısım 4.7), veri elemanına, fonksiyona, `enum`'a ya da numaralandırıcıya yazılabilir. | Listede tanımlayıcılı etiket (goto etiketi) yok: CWG 2733 (DR, 2023-11) [dcl.attr.unused]/2'ye "or to an identifier label" ekledi. 31.1 "başka bir yere yazılması sentaks hatasıdır" dediği için okur etikete yazmayı hata sanabilir. Listenin kalanı doğru (n4861 ve n4950 /2). Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2733), işlenmeyecek. | kapatıldı |
| 79105b61 | cümle | Derleyicinin o adın kullanılıp kullanılmadığına ilişkin bir uyarı vermemesi önerilir: | [dcl.attr.unused]/4 | doğru |
| a5ef9ada | kod | 6 satır, ilki: `struct Kisi { const char* ad; int yas; };` | [dcl.attr.unused]/2, 4; iki derleyicide -Wall ile uyarısız derlendi | uygun |
| fb2d3923 | cümle | `[[maybe_unused]]` yazılmamış bir yapısal bağlamada da, bağlanan adlardan en az biri kullanıldıysa uyarı verilmemesi önerilir. | [dcl.attr.unused]/4 (n4861'de de var, CWG 2360) | doğru |
| 8338555a | cümle | **`[[deprecated]]`, bir adın kullanılmasının artık önerilmediğini söyler.** Kısım 5.2'deki "artık önerilmiyor" standardın kendi olanakları içindi; bu *attribute* ile programcı kendi adlarını işaretler. | [dcl.attr.deprecated]/1; 5.2 standardın deprecated özelliklerini anlatıyor | doğru |
| 5ad89b38 | cümle | Bir sınıfa, tür eş ismine, değişkene, veri elemanına, fonksiyona, isim alanına (C++17'den itibaren), `enum`'a, numaralandırıcıya (C++17'den itibaren) ya da bir şablon özelleştirmesine (Cilt II, Kısım 4.3–4.4) yazılabilir. | Listede concept yok: CWG 2428 (DR, 2022-11) ile [dcl.attr.deprecated]/2'de "a concept" var (n4950); C++20'nin concept'lerine de uygulanıyor. 31.1 "başka bir yere yazılması sentaks hatasıdır" dediği için liste eksiksiz sanılır. Kalanı ve sürümler doğru (n4140, n4659 /2) | eksik |
| be0ff881 | cümle | Ad, `[[deprecated]]` yazılmış bildiriminden sonra, yeniden bildirilmek ya da tanımlanmak dışında bir amaçla kullanıldığında derleyicinin bir ileti (örneğin bir uyarı) vermesi, parantez içinde bir gerekçe varsa onu iletiye katması önerilir: | [dcl.attr.deprecated]/4 | doğru |
| 141c0165 | kod | 6 satır, ilki: `[[deprecated("yerine yeni_topla kullanılmalı")]] int topla(int a, int b);` | iki derleyicide derlendi; üç satırda da ileti çıktı | uygun |
| 52819b26 | cümle | **`[[fallthrough]];`, bir `case` ya da `default` bölümünün bilerek sonrakine geçtiğini söyler.** `switch` deyiminde bir `case` ya da `default` bölümünün sonunda `break` yoksa akış sonraki bölüme geçer; bu bir unutkanlık da olabilir, bilerek de yapılmış olabilir. | [stmt.switch]/6, [dcl.attr.fallthrough]/2; "break yoksa" sadeleştirme (return, throw, continue da bölümden çıkar) | doğru |
| 1f8587b6 | cümle | `[[fallthrough]]` boş bir deyime (`;`) yazılır; derleyicinin bu geçiş için uyarı vermemesi önerilir: | [dcl.attr.fallthrough]/1-2, [stmt.expr]/1 | doğru |
| fcca1fba | kod | 13 satır, ilki: `void hazirla();` | iki derleyicide derlendi; yorum doğru | uygun |
| f7c9a6ec | cümle | `[[fallthrough]];` yalnızca bir `switch` içinde yazılabilir ve ardından çalışacak deyim aynı `switch`'in bir `case` ya da `default` etiketini taşıyan bir deyim olmalıdır; değilse sentaks hatasıdır. | Hafif: [dcl.attr.fallthrough]/1'in ikinci koşulu söylenmiyor (CWG 2406, n4861'de de var): fallthrough deyimi bir döngünün içindeyse sonraki deyim, en içteki döngü gövdesinin aynı çalıştırılışının parçası olmalıdır. Yazılan koşula göre "while (n--) { [[fallthrough]]; } case 2:" geçerli sanılabilir; standart bunu hata sayıyor | eksik |
| 2c8a1fd8 | cümle | Örneğin `switch`'in son deyimi olarak yazılamaz. | [dcl.attr.fallthrough]/1 ve /3 örneğinin son satırı | doğru |
| 543588ec | atıf | Cilt I, Kısım 2.5 | 2.5 gerçeklemeye bağlı davranışı anlatıyor | uygun |
| 5fd49ebc | atıf | Cilt I, Kısım 31.2 | 31.2 kalan beş attribute'u anlatıyor | uygun |
| 36ed268b | atıf | Cilt I, Kısım 10.2 | Hafif: 10.2 static_cast'i anlatıyor ama void'e dönüşümü (değerin bilerek atılması) hiç söylemiyor; dönüşümleri "örtülü yapılabilenler ya da ilişkili türler" diye tanımladığı için okur aradığını bulamaz. Kitapta bu kullanımın geçtiği tek yer 31.1 | sorun |
| 452703f4 | atıf | Cilt I, Kısım 4.7 | 4.7 yapısal bağlamayı anlatıyor | uygun |
| 1482e79f | atıf | Cilt I, Kısım 5.2 | 5.2 "artık önerilmiyor (deprecated)" kavramını tanıtıyor | uygun |
| 719cba31 | atıf | Cilt II, Kısım 4.3 | Cilt II 4.3 tam, 4.4 kısmi özelleştirme | uygun |
| 25fef388 | başlık | 31.1 Sözdizimi ve Uyarılarla İlgili *Attribute*'lar; tablo: *Attribute* / Sürüm / Ne söyler | terimler sözlükte; sütun adları içeriğe uyuyor | uygun |

## 31.2 Akış ve Yerleşimle İlgili *Attribute*'lar

`cilt-1-temel/kisim-31-attributelar/31-02-akis-ve-yerlesimle-ilgili-attributelar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ca27e3b0 | cümle | Bu alt bölümdeki *attribute*'lar uyarılardan çok üretilen kodu ve nesnelerin yerleşimini ilgilendirir: `noreturn`, `likely` ve `unlikely` programın akışı, `no_unique_address` nesnelerin bellekteki yerleşimi, `carries_dependency` *concurrent* programlama için bilgi verir. | [dcl.attr.noreturn], [dcl.attr.likelihood], [dcl.attr.nouniqueaddr], [dcl.attr.depend] /1 | doğru |
| a64613b3 | cümle | **`[[noreturn]]`, fonksiyonun kendisini çağırana geri dönmeyeceğini söyler.** Bir fonksiyon bildirimine yazılır. | [dcl.attr.noreturn]/1 | doğru |
| 90275a29 | cümle | Geri dönüş türünün `void` olmasıyla karıştırılmamalıdır: `void` döndüren sıradan bir fonksiyon değer vermez, ama işi bitince çağırana döner. | [stmt.return]/2 ve 4, [dcl.attr.noreturn]/1 | doğru |
| 5b03a03d | cümle | `[[noreturn]]` yazılmış fonksiyonda ise çağrının ardındaki koda geçilmez; fonksiyon örneğin bir hata gönderir ya da programı sonlandırır. | [dcl.attr.noreturn]/1-2 ve Not 1 | doğru |
| 5ae877f8 | cümle | Standart kütüphanenin programı sonlandıran `std::terminate`, `std::abort` (Kısım 18.10) ve `std::exit` fonksiyonları böyle bildirilmiştir: | [exception.terminate], [support.start.term]: üçü de [[noreturn]] (n4861, n4950) | doğru |
| 5aebe330 | kod | 10 satır, ilki: `[[noreturn]] void hata_bildir(const std::string& ileti)` | iki derleyicide derlendi; [stmt.return]/4: akış sona ulaşmıyor | uygun |
| dbc2f6c2 | cümle | `hata_bildir`'in geri dönmediği, gövdesine bakmadan, bildirimindeki `[[noreturn]]`'den anlaşılır. | [dcl.attr.noreturn]/1; açıklama cümlesi | uygun |
| 4961ac19 | cümle | Gönderilen hata çağıranda yakalanabilir; hata göndererek çıkmak geri dönüş sayılmaz. | [dcl.attr.noreturn]/2 Not 1 | doğru |
| fe62c964 | cümle | `[[noreturn]]` fonksiyonun geri dönmesini engellemez; programcının verdiği bir sözdür. | [dcl.attr.noreturn]/2-3 | doğru |
| 3d406040 | cümle | Bu *attribute* ile bildirilmiş bir fonksiyon çağrılır ve geri dönerse tanımsız davranış oluşur. | [dcl.attr.noreturn]/2; CWG 2763 yalnız sabit ifade değerlendirmesini etkiliyor | doğru |
| 1d6a432c | cümle | Derleyicinin, geri dönebilecek böyle bir fonksiyon için uyarı vermesi önerilir: | [dcl.attr.noreturn]/3 | doğru |
| 4c7e3c54 | kod | 5 satır, ilki: `[[noreturn]] void dur(int kod)` | [dcl.attr.noreturn]/4 örneğiyle aynı durum; iki derleyicide derlendi, uyarı verdi | uygun |
| da4f5e20 | cümle | Bir çeviri biriminde bir fonksiyonun herhangi bir bildirimine `[[noreturn]]` yazılıyorsa, o birimdeki ilk bildirimine de yazılmalıdır; yazılmazsa sentaks hatasıdır: | [dcl.attr.noreturn]/1 | doğru |
| aa730c53 | kod | 2 satır, ilki: `void kapat();` | iki derleyici de reddetti; [dcl.attr.noreturn]/1 | uygun |
| d5bdef49 | cümle | Fonksiyon bir çeviri biriminde `[[noreturn]]` ile, bir başkasında onsuz bildirilirse bu, derleyicinin bildirmek zorunda olmadığı bir hatadır: program geçersizdir, ama derleyici bunu bildirmeyebilir. | [dcl.attr.noreturn]/1 (ill-formed, no diagnostic required) | doğru |
| eb2377fa | cümle | **`[[likely]]` ve `[[unlikely]]`, programın akışının bir yoldan geçmesinin öteki yollara göre daha olası ya da daha az olası olduğunu söyler (C++20'den itibaren).** Bildirim deyimi dışındaki bir deyime ya da bir etikete (örneğin `case`, `default`) yazılır; bir bildirimin başına yazılırsa bildirilen adı niteler (Kısım 31.1), bu da sentaks hatasıdır. | [dcl.attr.likelihood]/1-2, [stmt.pre]/1 (declaration-statement önünde attribute yok), [stmt.label]/1, [dcl.pre]/3, [dcl.attr.grammar]/5 | doğru |
| 6941ffdc | cümle | Derleyici bu bilgiyle olası yolu hızlandırabilir, ama bunu yapmak zorunda değildir; programın sonucu değişmez: | [dcl.attr.likelihood]/2; [dcl.attr.grammar]/6 Not 5 (CWG 2695) | doğru |
| b6100dfe | kod | 24 satır, ilki: `enum class Durum { hazir, mesgul, bozuk };` | iki derleyicide derlendi; yorumlar [dcl.attr.likelihood]/2-3 ile uyuyor | uygun |
| b51eba2d | cümle | `else`'in ardındaki deyime ve bir döngünün gövdesine de aynı biçimde yazılabilir. | [stmt.pre]/1, [stmt.select], [stmt.iter] dilbilgisi; derlendi | doğru |
| 0ca4fc49 | cümle | Etikete yazıldığında yalnızca o etikete atlanması hesaba katılır; akışın önceki `case`'ten geçerek gelmesi sayılmaz. | [dcl.attr.likelihood]/2 ("includes a label if and only if it contains a jump to that label") | doğru |
| 4fd4f5ca | cümle | İkisi aynı deyime ya da aynı etikete birlikte yazılamaz; yazılırsa sentaks hatasıdır. | [dcl.attr.likelihood]/1 | doğru |
| f70f41fe | cümle | `[[likely]]` ve `[[unlikely]]` yalnızca bir yolun olasılığı gerçekten biliniyorsa yazılmalı. | öneri cümlesi | uygun |
| 007c2c73 | cümle | Standart bir notta, bunların aşırı kullanılmasının programı yavaşlatabileceğini söyler. | [dcl.attr.likelihood]/2 Not 1 | doğru |
| 6074dd4a | cümle | **`[[no_unique_address]]`, bir veri elemanının kendine ait bir adrese gereksinimi olmadığını söyler (C++20'den itibaren).** Statik olmayan bir veri elemanına yazılır. | Hafif: [dcl.attr.nouniqueaddr]/1 "other than a bit-field" istisnası yok; bit alanı da statik olmayan bir veri elemanıdır (Kısım 12.11) ve ona yazmak sentaks hatasıdır ([dcl.attr.grammar]/5). Kalanı doğru | eksik |
| 96820651 | cümle | Boş bir sınıf türünden (örneğin statik olmayan veri elemanı, sanal fonksiyonu ve taban sınıfı olmayan bir sınıftan) veri elemanı da olağan durumda en az bir bayt yer kaplar; çünkü sınıfın öteki elemanlarından ayrı bir adresi olmalıdır. | [intro.object]/8 (sıradan elemanın boyutu sıfır olamaz, en az bir bayt), /9 (ayrı adres); boş sınıf örneği [meta.unary.prop] is_empty ile uyuyor | doğru |
| c7d5ca7a | cümle | `[[no_unique_address]]` bu zorunluluğu kaldırır: | [dcl.attr.nouniqueaddr]/1, [intro.object]/7-8 | doğru |
| edec1c5a | kod | 3 satır, ilki: `struct Bos { };` | iki derleyicide derlendi; sizeof(Sade) > sizeof(int) sınandı | uygun |
| 933b0327 | cümle | `Sade`'nin boyutu `int`'in boyutundan büyüktür; `Sikisik`'in boyutu ise `int`'inkine eşit olabilir. | [intro.object]/8-9; sizeof(Sade) > sizeof(int) static_assert ile sınandı | doğru |
| 71b4d69b | cümle | `Sikisik`'teki boş elemanın yer kaplayıp kaplamadığı gerçeklemeye bağlıdır (Kısım 2.5). | [intro.object]/8 ("implementation-defined") | doğru |
| 3084f953 | cümle | Yer kaplamayan eleman, türü farklı başka bir elemanla aynı adreste bulunabilir. | Hafif: "türü farklı" fazla geniş. CWG 2795 (DR, 2023-11) [intro.object]/9'daki "different types"ı "not of similar types" yaptı: Bos ile const Bos farklı türlerdir ama benzer oldukları için aynı adreste bulunamazlar. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2795), işlenmeyecek. | kapatıldı |
| 5245cf1a | cümle | Aynı türden iki eleman, ikisine de `[[no_unique_address]]` yazılsa bile aynı adreste bulunamaz. | [intro.object]/9; CWG 2795 ve CWG 2744 (DR, 2026-03) sonrasında da geçerli | doğru |
| 9ce7d6ce | cümle | Aynı işi kalıtımla yapan eski yol ve ikisinin farkı Cilt II'de anlatılıyor (Cilt II, Kısım 6.8). | 6.8 taban sınıf yolunu ve no_unique_address farkını anlatıyor | uygun |
| a40a184a | cümle | **`[[carries_dependency]]`, *concurrent* programlamada alt düzey kod içindir ve ender kullanılır.** | [dcl.attr.depend]/1; "ender kullanılır" yazarın gözlemi, [atomics.order]/1 Not 1 ile uyumlu | uygun |
| f5c74708 | cümle | Bir fonksiyona ya da fonksiyon parametresine yazılır; atomik işlemlerin `std::memory_order::consume` sıralamasıyla (Cilt II, Kısım 15.8) birlikte kullanılır. | [dcl.attr.depend]/1, 4 (örnek memory_order::consume); [intro.races] dependency-ordered before | doğru |
| 9fdc4596 | cümle | Programın anlamını değiştirmez, derleyicinin daha verimli kod üretmesini sağlayabilir. | [dcl.attr.depend]/3 Not 1 | doğru |
| b6104878 | atıf | Cilt I, Kısım 18.10 | 18.10 std::terminate ve std::abort'u anlatıyor | uygun |
| f7242372 | atıf | Cilt I, Kısım 31.1 | 31.1 bildirimin başındaki attribute'un bildirilen adı nitelediğini söylüyor | uygun |
| af456504 | atıf | Cilt I, Kısım 2.5 | 2.5 gerçeklemeye bağlı davranışı anlatıyor | uygun |
| 3afcf369 | atıf | Cilt II, Kısım 6.8 | Cilt II 6.8 empty base optimization ve C++20 kutusu | uygun |
| 1fa00ac7 | atıf | Cilt II, Kısım 15.8 | Cilt II 15.8 std::memory_order::consume'dan söz ediyor | uygun |
| 02b47eba | başlık | 31.2 Akış ve Yerleşimle İlgili *Attribute*'lar | terimler sözlüğe uyuyor | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 5ad89b38, fdb481d1: concept ve etiket de attribute alır (CWG 2428, CWG 2733)

```cpp
template <typename T>
concept Eski [[deprecated]] = true;

void f()
{
    goto son;
    [[maybe_unused]] son: return;
}
```

### Test 2 — 6074dd4a: `[[no_unique_address]]` bit alanına yazılamaz

```cpp
struct S {
    int a;
    [[no_unique_address]] int b : 3;      // sentaks hatası
};
```

Bu satırı `clang++` reddeder, `g++-16` yalnızca uyarı verir; dayanak standart metnidir
([dcl.attr.nouniqueaddr]/1).

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| b337c43d | *Attribute*: `fallthrough`; Sürüm: C++17; Ne söyler: `case`/`default` bilerek sonrakine geçiyor |  doğru |
| 6941ffdc | Derleyici bu bilgiyle olası yolu hızlandırabilir, ama bunu yapmak zorunda değildir; programın sonucu değişmez: |  doğru |
| 5ae877f8 | Standart kütüphanenin programı sonlandıran `std::terminate`, `std::abort` (Kısım 18.10) ve `std::exit` fonksiyonları böyle bildirilmiştir: |  doğru |
| d948b02d | **`[[nodiscard]]`, geri dönüş değerinin göz ardı edilmemesi gerektiğini söyler.** Bir fonksiyon bildirimine, bir sınıf ya da `enum` bildirimine yazılabilir. |  doğru |
| 0ca4fc49 | Etikete yazıldığında yalnızca o etikete atlanması hesaba katılır; akışın önceki `case`'ten geçerek gelmesi sayılmaz. |  doğru |
| 4961ac19 | Gönderilen hata çağıranda yakalanabilir; hata göndererek çıkmak geri dönüş sayılmaz. |  doğru |
| b390abe9 | Her standart *attribute*'un hangi bildirime ya da deyime uygulanabileceği bellidir; başka bir yere yazılması sentaks hatasıdır: |  doğru |
| f5c74708 | Bir fonksiyona ya da fonksiyon parametresine yazılır; atomik işlemlerin `std::memory_order::consume` sıralamasıyla (Cilt II, Kısım 15.8) birlikte kullanılır. |  doğru |
| 71b4d69b | `Sikisik`'teki boş elemanın yer kaplayıp kaplamadığı gerçeklemeye bağlıdır (Kısım 2.5). |  doğru |
| c0df9fe9 | *Attribute*: `likely`, `unlikely`; Sürüm: C++20; Ne söyler: Bu yol daha olası ya da daha az olası |  doğru |

## Akıcılık notları
