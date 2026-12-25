# Tam denetim — Cilt I Kısım 0

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Kısım 0 — C++'a Giriş

`cilt-1-temel/kisim-00-cpp-a-giris/00-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 58de488a | atıf | Cilt I, Kısım 0 | Başlık dosyası Kısım 0'ın kendisi; hedef var. | uygun |
| e79f4ee3 | başlık | Kısım 0 — C++'a Giriş | Kısım başlığı içerikle (0.1–0.6) uyuşuyor; terim yok. | uygun |

## 0.1 Dil hakkında

`cilt-1-temel/kisim-00-cpp-a-giris/00-01-dil-hakkinda.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bb161219 | cümle | C++ çok paradigmalı bir dildir. | Genel tanıtım, normatif iddia değil; [intro.scope]/2 (n4861, n4950) 'general purpose' diline sınıf, şablon, overloading vb. sayar. | uygun |
| ba0a27e5 | cümle | Yordamsal, nesne yönelimli, jenerik ve fonksiyonel programlama tekniklerinin hepsini destekler. | Genel tanıtım. Dayandığı araçlar standartta: sınıf ve şablon [intro.scope]/2, lambda [expr.prim.lambda]; 'destekler' sözü bunu aşmıyor. | uygun |
| b3838a70 | cümle | Hangisini kullanacağınıza siz karar verirsiniz; dil bir tanesini dayatmaz. | Genel tanıtım; standartta bir biçimi zorunlu kılan kural yok. | uygun |
| afc9960f | cümle | Tasarımının iki temel ilkesi vardır ve dilin birçok kararını bu ikisi açıklar. | Tasarım anlatımı, normatif değil; sonraki cümle bunu söylüyor. cppreference iki maddeyi tek 'zero-overhead principle'ın iki yarısı sayar, çelişki değil. | uygun |
| 86cac2db | cümle | Bunlar standardın güvencesi değil, tasarım hedefleridir: | Standart yalnızca gerçeklemeden istenenleri belirler ([intro.scope]/1, [intro.compliance]); böyle bir verim güvencesi yok. İlke cppreference'ta 'design principle' diye geçer. | doğru |
| 2f092f46 | cümle | **Kullanmadığınız şeyin bedelini ödemezsiniz.** Bir özellik, onu kullanmayan koda ek maliyet getirmemelidir. | Tasarım ilkesi olarak: cppreference, Zero-overhead principle, 1. madde ('You don't pay for what you don't use'). Cümle güvence değil hedef dili kullanıyor. | doğru |
| 293a65e7 | cümle | Örneğin birçok **gerçekleme** *(implementation; derleyici, ona eşlik eden araçlar ve standart kütüphane)* sanal fonksiyonlar (bkz. Kısım 17.6) için nesneye `vptr` adlı bir gösterici ekler; sanal fonksiyonu olmayan bir sınıfta buna gerek yoktur. | Standart vptr'den söz etmez, cümle 'birçok gerçekleme' diyor; Itanium C++ ABI 'dynamic class' tanımı. Not: aynı ABI sanal tabanlı sınıfa da (sanal fonksiyon olmasa bile) tablo göstericisi koyar (test/vb.cpp: 8'e karşı 1 bayt); cümle yalnızca sanal fonksiyonlar için gereken göstericiyi anlattığından yanlış değil. | doğru |
| b8711de5 | cümle | **Soyutlama bedelsiz olmalıdır.** Bir soyutlama, elle yazacağınız düşük seviyeli koddan daha verimsiz olmamalıdır. | Tasarım ilkesi olarak: cppreference, Zero-overhead principle, 2. madde (elle yazılan kadar verimli). Hedef diliyle yazılmış. | doğru |
| bd8bfe58 | cümle | `std::vector<int>` bu ilkenin tipik örneğidir: elemanlarını elle yönetilen bir dizi gibi bitişik tutar ve onlara sabit zamanda erişir. | Bitişiklik: [vector.overview]/2 (bool dışındaki eleman türünde contiguous container), [vector.data]/1. Sabit zaman: [vector.data]/2 ve gösterici aritmetiği; operator[] için [sequence.reqmts] amortize sabit der. n4861 ve n4950'de aynı. | doğru |
| 3f198f0c | cümle | Bu iki ilke dilin karmaşıklığının da sebebidir. | Yazarın yorumu; normatif iddia değil. | uygun |
| 23680775 | cümle | Kolaylık uğruna performanstan feragat edilmediği için, kolaylığın maliyeti dilin kendisine yüklenmiştir. | Önceki cümlenin yorumu; normatif iddia değil. | uygun |
| 38bab900 | atıf | Cilt I, Kısım 17.6 | 17.6 sanal fonksiyonu tanımlıyor ve anlatıyor. | uygun |
| ec5b6c7d | başlık | 0.1 Dil hakkında | 'gerçekleme' İngilizcesiyle tanıtılmış, sözlükte Cilt I 0.1. vptr sözlükte (Cilt II 6.1), burada 'gösterici' diye açıklanıyor. | uygun |

## 0.2 Standartlar

`cilt-1-temel/kisim-00-cpp-a-giris/00-02-standartlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fcd4b095 | cümle | C++ bir şirketin ürünü değil, ISO tarafından standartlaştırılan bir dildir. | ISO/IEC 14882; isocpp.org/std/the-standard, cppreference History of C++. | doğru |
| 1535b767 | cümle | Standart 2011'den beri üç yılda bir yenilenir. | Sürümler 2011, 2014, 2017, 2020, 2023: __cplusplus 201103L (n3337), 201402L (n4140), 201703L (n4659), 202002L (n4861), 202302L (n4950) [cpp.predefined]/1. (C++23'ün ISO yayını 2024; teknik tamamlanma 2023.) | doğru |
| f63233a9 | tablo | Standart: C++98 / C++03; Öne çıkanlar: İlk standart; STL, şablonlar, exception | İlk standart ISO/IEC 14882:1998, 2003 düzeltme sürümü; şablon, exception, STL C++98'de (cppreference History of C++). | doğru |
| d264b696 | tablo | Standart: **C++11**; Öne çıkanlar: `auto`, lambda, taşıma semantiği, akıllı göstericiler, `nullptr`, `enum class` | n3337: [dcl.spec.auto], [expr.prim.lambda], [class.copy] (move), [unique.ptr], [lex.nullptr], [dcl.enum] (enum class). | doğru |
| 42573002 | tablo | Standart: C++14; Öne çıkanlar: Küçük düzeltmeler, `decltype(auto)`, genelleştirilmiş lambda | n4140: [dcl.spec.auto] decltype(auto), [expr.prim.lambda] generic lambda; n3337'de generic lambda yok. | doğru |
| 57010dc7 | tablo | Standart: **C++17**; Öne çıkanlar: Zorunlu kopyalama eliminasyonu, `optional`, `variant`, `string_view`, yapısal bağlama | İçerik doğru (n4659 [dcl.init]/17.6.1, [optional], [variant], [string.view], [dcl.struct.bind]; n4140'ta bu bölümler yok). Hafif: kütüphane adları `optional`, `variant`, `string_view` std:: önekisiz; BAKIM.md 'Kütüphane adları' tablo hücrelerinde de öneki ister, bir alt satırda `std::format` önekli. | biçim |
| 78edf809 | tablo | Standart: C++20; Öne çıkanlar: Concepts, ranges, coroutines, modüller, `std::format` | n4861: [temp.concept], [ranges], [dcl.fct.def.coroutine], [module], [format] var; n4659'da hiçbiri yok. | doğru |
| 442cd209 | tablo | Standart: C++23; Öne çıkanlar: Küçük eklemeler, kütüphane genişlemeleri | Ad vermeyen genel niteleme; C++23'ün eklerinin çoğu kütüphanede ([diff.cpp20], [expected] gibi yeni bölümler). | uygun |
| a50f2521 | cümle | C++11 ve C++17 kalın yazıldı, çünkü dilin yazılma biçimini en çok değiştiren ikisi onlardır. | Yazarın değerlendirmesi, normatif değil. 'En çok değiştiren ikisi' bir kaynağa dayanmıyor, tartışılabilir; kalın yazımın gerekçesi olarak yanıltmıyor. | uygun |
| 3f3a1608 | cümle | "Modern C++" ifadesi genellikle C++11 ve sonrasını kasteder. | Yerleşik kullanım, 'genellikle' ile sınırlı; C++ Core Guidelines da ifadeyi C++11'e kadar uzatıyor. | uygun |
| 3a514909 | cümle | Bu kitapta, davranışın bir standartla değiştiği ya da eski yöntemin hâlâ yaygın olduğu yerler ile C++23 ile gelen özelliklerin ilk geçtiği yerler **Standart Notu** kutusuyla belirtilir. | Kitabın kendi kuralı; BAKIM.md 'Standart Notu kutusu' ile aynı ölçütler, kitapta C++11–C++23 kutuları var. | uygun |
| eb3e757c | başlık | 0.2 Standartlar; tablo: Standart / Öne çıkanlar | Hafif: tablo özellikleri kitapta ilk kez anıyor; 'taşıma semantiği', 'akıllı göstericiler', 'genelleştirilmiş lambda', 'kopyalama eliminasyonu', 'yapısal bağlama' ne İngilizcesiyle ne de anlatıldığı yere atıfla veriliyor (C++20 satırı ise İngilizce adları kullanıyor). İlk ikisi ile 'modül' sözlükte de yok. | biçim |

## 0.3 Derleme süreci

`cilt-1-temel/kisim-00-cpp-a-giris/00-03-derleme-sureci.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6e90787b | cümle | Standart, derleme sürecini dokuz **çeviri aşaması** *(phases of translation)* olarak tanımlar ve gerçeklemelerin bunları birleştirmesine izin verir. | [lex.phases]/1: n4861 ve n4950'de 1–9; birleştirme izni aynı bölümün dipnotunda ('different phases can be folded together'). CWG 2937, 3094 aşama sayısını değiştirmiyor. | doğru |
| 928a86a0 | cümle | Uygulamada bir C++ programı üç adımdan geçer. | 'Uygulamada' diye sınırlı pratik anlatım; [lex.phases]/1'deki 4., 7. ve 9. aşamalara karşılık geliyor. | uygun |
| a442cbd1 | cümle | **Önişlemci** *(preprocessor)* `#include`, `#define` gibi yönergeleri işler. | [lex.phases]/1 aşama 4, [cpp.pre]/6 (n4861, n4950). | doğru |
| c955d193 | cümle | `#include`, adı geçen dosyanın içeriğini o satıra kopyalar. | [cpp.include]/2-3: yönerge, başlığın/dosyanın bütün içeriğiyle değiştirilir. Not: C++20'den beri [cpp.include]/7, içe aktarılabilir başlıkta gerçeklemenin bunun yerine import kullanmasına izin verir; kitap modülleri anlatmadığı için sadeleştirme sayıldı. | doğru |
| 783a7207 | cümle | Sonuç, tek bir uzun metin gibi düşünülebilir. | Benzetme, 'düşünülebilir' ile sınırlı; [lex.phases]/1 aşama 4 sonrası. | uygun |
| 25e4da6f | cümle | **Derleyici** *(compiler)* bu metni işler ve nesne dosyası *(object file)* üretir. | 'Uygulamada' çerçevesindeki pratik anlatım; standart nesne dosyasından söz etmez ([lex.phases]/1 aşama 7 'translated'). | uygun |
| d6ebd372 | cümle | Bir kaynak dosya, `#include` ile dahil ettiği her şeyle birlikte (`#ifndef` gibi yönergelerle atlanan satırlar hariç; bkz. Kısım 0.4) bir **çeviri birimi** *(translation unit)* oluşturur; bu terim kitapta sık geçer. | [lex.separate]/1: kaynak dosya + #include edilenler − koşullu yönergelerle atlanan satırlar. C++23'te bu metin 'preprocessing translation unit', ondan çıkan belirteçler 'translation unit' ([lex.phases]/1 aşama 7); ayrım okuru yanıltmıyor. | doğru |
| 7e2e78b1 | cümle | **Bağlayıcı** *(linker)* nesne dosyalarını ve kütüphaneleri birleştirip çalıştırılabilir dosyayı üretir. | [lex.phases]/1 aşama 8–9 (program image), [lex.separate]/2 not: 'linked to produce an executable program'. | doğru |
| 1141aaad | cümle | Programın tamamına ilişkin **One Definition Rule** *(ODR)* ihlallerinin (Kısım 2.7) bir kısmını, örneğin eksik ya da çift tanımı, bu adım bildirebilir; ama standart, gerçeklemenin bunları bildirmesini istemez ve program yine de hatalıdır. | Hafif: genel kural doğru (n4861 [basic.def.odr]/10; n4950 /11: no diagnostic required), ama n4950 [basic.def.odr]/14 çift tanım için istisna getirir: tanım adlandırılmış bir modüle bağlıysa ve önceki tanım sonrakinin yerinden erişilebilirse bildirim zorunludur. Cümle bu istisnayı anmadan 'standart ... istemez' diyor (kitap 2.7, 11.3 ve 12.5'te modül istisnasını parantezle söylüyor). | eksik |
| 9f9bcf66 | cümle | Bu üç adımın ayrı olması, hata mesajlarını okumanın anahtarıdır. | Pratik öğüt; iddia yok. | uygun |
| 57ce98dc | cümle | Kullanılan bir fonksiyonun bildirimi olup tanımı yoksa, bağlayıcı genellikle "tanımlanmamış başvuru" *(undefined reference)* benzeri bir hata verir. | Tanımsız odr-kullanım n4950 [basic.def.odr]/11'e aykırı, NDR; 'genellikle' ve 'benzeri' ile sınırlı. test/eksik.cpp: iki derleyicide bağlama hatası ('Undefined symbols'). | doğru |
| 53a15ee9 | cümle | Sentaks hatalarını ise çoğunlukla derleyici bildirir. | 'Çoğunlukla' ile sınırlı pratik bilgi; teşhis edilebilir kurallar [intro.compliance.general]/1-2, çoğu [lex.phases] aşama 7'de. | uygun |
| 46114374 | atıf | Cilt I, Kısım 0.4 | Hafif: atıf `#ifndef` ile satırların atlanmasını gösteriyor, ama 0.4 yalnızca korumayı yazıyor ve yönergeler için 0.6'ya gönderiyor; satır atlama 0.6'da ('Koşullu derleme') anlatılıyor. | sorun |
| 0f62d08f | atıf | Cilt I, Kısım 2.7 | 2.7 ODR'yi, eksik/çift tanımı ve bildirim zorunluluğu olmadığını anlatıyor. | uygun |
| bd3e5687 | başlık | 0.3 Derleme süreci | Hafif: önişlemci yönergesi anlamındaki 'yönerge' ilk kez burada geçiyor, İngilizcesi (directive) verilmemiş, sözlükte yok (sözlükte `using` directive için 'direktif' var). Öteki terimler İngilizcesiyle tanıtılmış ve sözlükte. | biçim |

## 0.4 Başlık ve kaynak dosya ayrımı

`cilt-1-temel/kisim-00-cpp-a-giris/00-04-baslik-ve-kaynak-dosya-ayrimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8bf52e2d | cümle | Kısım 2.1'deki bildirim/tanım ayrımının pratik karşılığı budur. | 2.1 aynı ayrımı ve aynı sonucu anlatıp buraya atıf yapıyor. | uygun |
| e322cf53 | cümle | **Başlık dosyasına** konanlar: bildirimler, sınıf tanımları, `inline` fonksiyonlar, şablonlar, `constexpr` fonksiyonlar. | Sayılanların hepsi birden çok çeviri biriminde bulunabilir: n4950 [basic.def.odr]/14, [dcl.inline]; constexpr fonksiyon örtük inline [dcl.constexpr]/1. Liste örnek niteliğinde (enum, inline değişken anılmıyor), yanlış sonuca götürmüyor. | doğru |
| 08d714ec | cümle | **Kaynak dosyaya** konanlar: `inline` olmayan fonksiyon tanımları, `inline` olmayan `static` veri elemanlarının tanımları (Kısım 12.14), yalnızca o dosyaya ait yardımcılar (bkz. Kısım 16.4). | Hafif: kural sayılan iki tanım için doğru ([class.static.data]/3, [basic.def.odr]/11, 14), ama değişkenlerden yalnızca `static` veri elemanları anılıyor. Aynı kural inline olmayan, dış bağlantılı bütün değişken tanımları için geçerli (ör. isim alanındaki `int sayac = 0;`); listeye bakan okur bunların başlığa konabileceğini sanabilir (2.1 ve 2.7 kuralı söylüyor). | eksik |
| 6b5371f2 | cümle | Başlık dosyalarının birden fazla kez dahil edilmesini engellemek için koruma kullanılır (yönergeler Kısım 0.6'da anlatılıyor): | Hafif: koruma bir dosyanın yalnızca aynı çeviri biriminde ikinci kez işlenmesini önler; makro tanımı çeviri birimiyle sınırlıdır ([lex.separate]/1, [cpp.cond]/13-14, [cpp.scope]). 'Birden fazla kez dahil edilmesini engellemek' bu kapsamı söylemiyor: iki kaynak dosyadan dahil edilen korumalı başlıktaki inline olmayan fonksiyon yine çift tanım olur (test/k1.cpp + k2.cpp: iki derleyicide 'duplicate symbol'). | eksik |
| dedd94ee | kod | 4 satır, ilki: `#ifndef MYCLASS_H` | Yerleşik #ifndef/#define/#endif koruması; test/koruma.h iki derleyicide, C++20 ve C++23'te çalışıyor. | uygun |
| 96cdf9cf | cümle | Standartta tanımlı olmasa da yaygın olarak desteklenen kısa yazım (`#pragma`'nın etkisi gerçeklemeye bağlıdır): | [cpp.pragma]/1: etkisi implementation-defined, tanınmayan pragma yok sayılır; `once` standartta geçmez. n4861 ile n4950 aynı. | doğru |
| 14a123ee | kod | 1 satır, ilki: `#pragma once` | Söylenen yazım; iki derleyici kabul ediyor. | uygun |
| e1f86fbb | atıf | Cilt I, Kısım 2.1 | 2.1 bildirim/tanım ayrımını anlatıyor. | uygun |
| db0c07df | atıf | Cilt I, Kısım 12.14 | 12.14 inline olmayan static veri elemanının tanımını kaynak dosyada gösteriyor. | uygun |
| 2cdf48cf | atıf | Cilt I, Kısım 16.4 | 16.4 kaynak dosyaya ait yardımcıları (isimsiz isim alanı) anlatıyor. | uygun |
| 0d9f8879 | atıf | Cilt I, Kısım 0.6 | 0.6 #ifndef ve #endif'i anlatıyor ve başlık korumasına bağlıyor. (#define'ın ne yaptığı orada da söylenmiyor; bkz. f2ff1526.) | uygun |
| fb3cf8da | başlık | 0.4 Başlık ve kaynak dosya ayrımı | Hafif: 'koruma' (include guard), 'başlık dosyası' (header) ve 'kaynak dosya' (source file) İngilizcesi verilmeden kullanılıyor, sözlükte yok; aynı şey 0.6'da 'başlık koruması' adıyla geçiyor. | biçim |

## 0.5 İlk program

`cilt-1-temel/kisim-00-cpp-a-giris/00-05-ilk-program.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 445a3d00 | kod | 5 satır, ilki: `#include <iostream>` | test/ilk.cpp: iki derleyicide, C++20 ve C++23'te uyarısız; çıktı 'Merhaba'. | uygun |
| 82faf0a3 | cümle | `main` fonksiyonunun geri dönüş türü `int` olmak zorundadır ve `void` olamaz. | [basic.start.main]/2: bildirilen dönüş türü int olmalı (n4861, n4950). `void main` iki derleyicide de hata. | doğru |
| a0adbcec | cümle | `main`'in sonuna `return`'e rastlamadan ulaşılması `return 0;` ile aynı etkiyi yapar; değer döndüren sıradan fonksiyonlar arasında bu ayrıcalık yalnızca `main`'indir. | [basic.start.main]/5 (return 0 ile eşdeğer), [stmt.return] (n4861 /2, n4950 /4): main ve coroutine dışında, değer döndüren fonksiyonda tanımsız davranış; 'sıradan' coroutine'i dışarıda bırakıyor. İşleyici sonu için [except.handle] aynı sonucu verir. | doğru |
| 47c6df8a | cümle | `main` iki parametreyle de tanımlanabilir: `int main(int argc, char* argv[])`. | [basic.start.main]/2 (2.2); `char* argv[]` parametresi göstericiye göstericidir ([dcl.fct]/5). CWG 2811, 3060 bunu değiştirmiyor. | doğru |
| a030406f | cümle | Bu biçimde program, başlatılırken verilen komut satırı argümanlarını alır (Cilt II, Kısım 11.2). | [basic.start.main]/2: argc/argv, programın çalıştığı ortamdan geçirilen argümanlar. Ayrıntı (argv[0]) Cilt II 11.2'de. | doğru |
| 01285ae0 | cümle | `std::cout` ve akım mekanizması Kısım 26'nın konusudur; buradaki kullanım yeterlidir. | İleri atıf; 26.1 std::cout'u tanıtıyor. | uygun |
| 24245318 | atıf | Cilt II, Kısım 11.2 | 11.2'nin 'Komut satırı argümanları' alt başlığı argc/argv'yi anlatıyor. | uygun |
| 39d17687 | atıf | Cilt I, Kısım 26 | Kısım 26 akımların konusu; std::cout 26.1'de. | uygun |
| e2207550 | başlık | 0.5 İlk program | 'akım' sözlükte (Cilt I 26.1), burada Kısım 26'ya atıfla geçiyor; öteki sözcükler sözlüğe aykırı değil. | uygun |

## 0.6 Koşullu derleme

`cilt-1-temel/kisim-00-cpp-a-giris/00-06-kosullu-derleme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 90205344 | cümle | Önişlemci (Kısım 0.3), kaynak dosyanın bazı satırlarını bir koşula göre atlayabilir. | [cpp.cond]/9, 14; [cpp.pre]/6. | doğru |
| 7f2196de | cümle | Buna **koşullu derleme** *(conditional compilation)* denir; Kısım 0.4'teki başlık koruması da bir koşullu derlemedir. | Adlandırma; standardın bölüm adı 'conditional inclusion' ([cpp.cond]), 'conditional compilation' yaygın ad ve sözlükte. 0.4'teki koruma #ifndef ile koşullu. | uygun |
| aa356a6b | cümle | Koşul `#if`, `#elif` ve `#else` ile yazılır, `#endif` ile biter: | [cpp.pre] sözdizimi: if-group, elif-groups, else-group, endif-line; #ifdef/#ifndef aynı bölümde ayrıca anlatılıyor. C++23 #elifdef/#elifndef ekler, cümleyi yanlış kılmaz. | doğru |
| 029bd654 | kod | 8 satır, ilki: `#define SURUM 2` | test/kosul.cpp: sinir() 1000 döndürüyor, iki derleyici ve iki standartta. | uygun |
| 6a1978db | cümle | Koşullar sırayla sınanır; yalnızca ilk doğru koşulun altındaki satırlar işlenir, ötekiler atlanır. | [cpp.cond]/14: koşullar sırayla denetlenir, yalnızca ilk doğru grup işlenir (n4861, n4950). | doğru |
| f50dfd0e | cümle | Doğru koşul yoksa varsa `#else`'in altındakiler işlenir. | [cpp.cond]/14: hiçbiri doğru değilse #else grubu, #else yoksa hiçbiri. | doğru |
| 54b98b60 | cümle | Atlanan bildirimler çeviri birimine girmez: yukarıda üç tanım yazılıdır, ama programda tek bir `sinir` fonksiyonu vardır. | [lex.separate]/1 ve [cpp.cond]/14: atlanan satırlar çeviri birimine girmez; test/kosul.cpp tek tanımla derleniyor. | doğru |
| 84e7b7da | cümle | **`#ifdef` ve `#ifndef` yalnızca bir makronun tanımlı olup olmadığına bakar.** `#ifdef AD`, `#if defined(AD)` demektir; `#ifndef AD` ise `#if !defined(AD)`. | [cpp.cond]/13 (n4861, n4950): #if defined / #if !defined ile eşdeğer; __has_include gibi adların tanımlı sayılması (/7) ayrıntı. | doğru |
| c7d4876d | cümle | Makronun değeri olması gerekmez; değeri `0` olan bir makro da tanımlıdır. | [cpp.cond]/2: tanımlı olması #define edilip #undef edilmemesidir; değiştirme listesi boş olabilir ([cpp.pre] sözdizimi). test/kosul.cpp: SIFIR ve BOS. | doğru |
| b531b8e7 | cümle | Yalnızca geliştirirken istenen kod böyle açılıp kapatılabilir: | Örneği tanıtıyor; iddia yok. | uygun |
| dea49e95 | kod | 8 satır, ilki: `#define HATA_AYIKLAMA      // bu satır silinirse topla hiçbir şey yazmaz` | test/kosul.cpp: tanımlıyken yazıyor; satır silinince #ifdef grubu atlanır ([cpp.cond]/13-14). <iostream> 0.5'te gösterilmişti, parça örnek. | uygun |
| fbbeca04 | cümle | **Koşulu derleyici değil önişlemci hesaplar.** Önişlemci makroları bilir; değişkenleri ve türleri bilmez. | [lex.phases]/1 aşama 4; [cpp.cond] dipnotu: 4. aşamada adlar ya makrodur ya değildir, anahtar sözcük bile yoktur. | doğru |
| 8150ab1e | cümle | Koşulda makro olmayan bir ad kalırsa, `true` ve `false` dışında, `0` sayılır ve bu bir hata olarak bildirilmez: | [cpp.cond]/11: makro açılımından sonra kalan ad ve anahtar sözcükler, true/false dışında 0 olur; kural olduğu için teşhis gerekmez. n4861 ile n4950 aynı; CWG 3125 değiştirmiyor. test/kosul.cpp: baska_ad. | doğru |
| 1243f6d8 | kod | 4 satır, ilki: `const int surum = 2;` | test/kosul.cpp: grup içindeki #error tetiklenmedi, yorum doğru. | uygun |
| 23f1bb29 | cümle | **C++ derlemesinde `__cplusplus` makrosu önceden tanımlıdır.** C derlemesinde tanımlı değildir; bu yüzden iki dilin ortak kullandığı bir başlık dosyasında C++'a özgü satırlar `#ifdef __cplusplus` ile ayrılır (örneği Kısım 9.9'da). | [cpp.predefined]/1 (1.1). C: N1570 6.10.8/3 gerçekleme __cplusplus'ı önceden tanımlayamaz; test/c.c iki derleyicide. Örnek 9.9'da. | doğru |
| 9c9ab446 | cümle | Değeri kullanılan C++ sürümünü bildirir: C++17'de `201703L`, C++20'de `202002L`; sonraki sürümlerde daha büyüktür. | [cpp.predefined]/1: n4659 201703L, n4861 202002L, n4950 202302L; not: sonraki sürümlerde daha büyük. | doğru |
| 16dc311c | cümle | `#if __cplusplus >= 202002L` altındaki satırlar C++20'den önceki sürümlerde atlanır. | Önceki değerler (201103L, 201402L, 201703L) 202002L'den küçük, koşul yanlış olur; [cpp.predefined]/1, [cpp.cond]/14. | doğru |
| 24f1ab26 | atıf | Cilt I, Kısım 0.3 | 0.3 önişlemciyi tanıtıyor. | uygun |
| 2fed7164 | atıf | Cilt I, Kısım 0.4 | 0.4 başlık korumasını gösteriyor. | uygun |
| 1f964468 | atıf | Cilt I, Kısım 9.9 | 9.9'da #ifdef __cplusplus ile extern "C" örneği var. | uygun |
| f2ff1526 | başlık | 0.6 Koşullu derleme | 'makro' kitapta ilk kez burada geçiyor; İngilizcesiyle (macro) tanıtılmamış, sözlükte yok. `#define`'ın bir makro tanımladığı ve adın yerine değerini koyduğu da Kısım 0'ın hiçbir yerinde söylenmiyor (0.3 yalnızca adını anıyor); oysa bölümün bütün anlatımı (#ifdef, 'makronun değeri', '0 sayılır') buna dayanıyor. 'koşullu derleme' doğru tanıtılmış. | biçim |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 23f1bb29 | **C++ derlemesinde `__cplusplus` makrosu önceden tanımlıdır.** C derlemesinde tanımlı değildir; bu yüzden iki dilin ortak kullandığı bir başlık dosyasında C++'a özgü satırlar `#ifdef __cplusplus` ile ayrılır (örneği Kısım 9.9'da). |  doğru |
| 82faf0a3 | `main` fonksiyonunun geri dönüş türü `int` olmak zorundadır ve `void` olamaz. |  doğru |
| 6a1978db | Koşullar sırayla sınanır; yalnızca ilk doğru koşulun altındaki satırlar işlenir, ötekiler atlanır. |  doğru |
| d264b696 | Standart: **C++11**; Öne çıkanlar: `auto`, lambda, taşıma semantiği, akıllı göstericiler, `nullptr`, `enum class` |  doğru |
| 86cac2db | Bunlar standardın güvencesi değil, tasarım hedefleridir: |  doğru |
| 16dc311c | `#if __cplusplus >= 202002L` altındaki satırlar C++20'den önceki sürümlerde atlanır. |  doğru |
| f63233a9 | Standart: C++98 / C++03; Öne çıkanlar: İlk standart; STL, şablonlar, exception |  doğru |
| a030406f | Bu biçimde program, başlatılırken verilen komut satırı argümanlarını alır (Cilt II, Kısım 11.2). |  doğru |
| c955d193 | `#include`, adı geçen dosyanın içeriğini o satıra kopyalar. |  doğru |
| 9c9ab446 | Değeri kullanılan C++ sürümünü bildirir: C++17'de `201703L`, C++20'de `202002L`; sonraki sürümlerde daha büyüktür. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-00.md`'deki 20 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 3 ayrılık çıktı.

- **Eski kararı etkiliyor**, 46114374 ("İşlem" paragrafı; yeni denetim haklı): Eski tablonun
  'İşlem' paragrafı 0.3'teki koşullu derleme atfını panelin eklediğini yazar; hedef o gün 0.4'tü,
  çünkü 0.6 'Koşullu derleme' yoktu (2026-12-23'te eklendi). Yeni liste atfın bugün 0.6'yı
  göstermesi gerektiğini söylüyor; kararın gerekçesi ortadan kalktığı için geri alınabilir.
- **Eski kararı etkiliyor**, 08d714ec (satır 15-16; kuralda ayrılık yok, seçim): Yeni liste,
  'kaynak dosyaya konanlar' listesinde inline olmayan değişkenlerin (ör. isim alanındaki `int
  sayac = 0;`) eksik olduğunu söylüyor. Panel bu eklemeyi iki turda bilerek reddetmişti ('liste
  bir yerleştirme önerisidir ve eksiksizlik iddiası taşımaz'). Bilgi doğru, cümle yanlış değil;
  karar yazım tercihi.
- **Eski kararı etkiliyor**, 1141aaad (satır 13; yeni denetim haklı): Yeni liste 0.3'ün
  'standart, bunları bildirmesini istemez' cümlesine modül istisnasını eksik sayıyor; Kasım'da
  panel özeti modülleri 0.3 için 'metinde yer almayacaklar' arasına koymuştu. İstisna C++23'te
  gerçekten var ve kitap onu sonradan 2.7, 11.3 ve 12.5'te andı. Yeni liste aynı hükmü 2.7'de
  (3883621b) 'doğru' saymış; iki madde birlikte karara bağlanmalı.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
