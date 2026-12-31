# Tam denetim — Cilt I Kısım 2

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-01-02)

`gecisler/cilt-1-temel/kisim-01-02.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fe775553 | cümle | Kısım 1, C++'ı C ile karşılaştırarak anlattı. | İddia yok; Kısım 1 gerçekten C ile karşılaştırmalı (1.1–1.10). | uygun |
| c3b03c6d | cümle | Buradan sonra dil kendi terimleriyle ele alınıyor; C ile farklar yalnızca yeri geldikçe anılıyor. | Geçiş cümlesi; Kısım 2'de C yalnızca yeri geldikçe (2.2, 2.4.4) anılıyor. | uygun |
| 0f288e69 | atıf | Cilt I, Kısım 1 | Kısım 1 var ve C–C++ karşılaştırmasını anlatıyor. | uygun |

## Kısım 2 — Temel Kavramlar

`cilt-1-temel/kisim-02-temel-kavramlar/02-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f9ee724d | cümle | Bu bölümdeki kavramlar tek başlarına bir işe yaramaz. | İddia yok. | uygun |
| 8c9a6d77 | cümle | Kitabın geri kalanı boyunca kullanılacak sözlüğü kurarlar. | İddia yok. | uygun |
| d2c4dd45 | cümle | Derleyicinin verdiği hata mesajlarını okuyabilmek de büyük ölçüde buradaki terimleri tanımaya bağlıdır. | Yazarın değerlendirmesi; dil iddiası yok. | uygun |
| 91b5f735 | atıf | Cilt I, Kısım 2 | Kısmın kendi başlığı; hedef var. | uygun |
| 9a999c3d | başlık | Kısım 2 — Temel Kavramlar | Terim sorunu yok. | uygun |

## 2.1 Bildirim ve tanım

`cilt-1-temel/kisim-02-temel-kavramlar/02-01-bildirim-ve-tanim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 97eac887 | cümle | **Bildirim** *(declaration)* derleyiciye bir ismi tanıtır: böyle bir varlık var, türü şu. | [basic.def]/1 (N4861, N4950): bildirim bir ya da daha çok ismi tanıtır, yorumunu ve özelliklerini belirler. "Türü şu" türü olan varlıklar için; yanıltmayan sadeleştirme. | doğru |
| 8a914d26 | cümle | **Tanım** *(definition)* ise varlığın kendisini oluşturur. | [basic.def]/2: bildirim, bildirdiği varlığı (sayılan durumlar dışında) tanımlar; örnekleri "defines a", "defines f". | doğru |
| ee0dc1f0 | cümle | Her tanım aynı zamanda bir bildirimdir; tersi doğru değildir. | [basic.def]/2: "A declaration is said to be a definition of each entity that it defines"; aynı paragrafta yalnızca bildirim olan örnekler (extern int a; struct S;). | doğru |
| 2f8695dd | kod | 10 satır, ilki: `extern int x;        // bildirim: "x adında bir int var, tanımı başka yerde"` | [basic.def]/2 örnekleriyle aynı; blok iki derleyicide C++20/23 ile derlendi. Yorumlar doğru. | uygun |
| 2d2a8f85 | cümle | Ayrımın pratik karşılığı şudur: bir ismi **kullanabilmek** için çoğu zaman bildirimini görmek yeterlidir, tanımını görmeniz gerekmez. | [basic.lookup.general]/1 (kullanım için bildirim bulunmalı), [basic.def.odr] (tanım programda bir yerde yeter; türün tamamlanmış olması yalnızca sayılan durumlarda gerekir). "Çoğu zaman" kaydı var. | doğru |
| 13ac02f7 | cümle | Bir sınıf türünden nesne oluşturmak ya da `sizeof` uygulamak ise sınıfın tanımını gerektirir (Kısım 2.6). | [basic.def]/5, [basic.def.odr]/13 (13.1 nesne tanımı, 13.8 sizeof), [expr.sizeof]/1. Test: struct S; S s; ve sizeof(S) iki derleyicide hata. | doğru |
| b1245fdf | cümle | Bu yüzden bildirimler ve sınıf tanımları başlık dosyalarına, `inline` olmayan fonksiyonların tanımları kaynak dosyalara konur (Kısım 0.4). | Yerleşik düzen anlatımı; [basic.def.odr] ile uyumlu, 0.4'teki listeyle aynı (şablonlar orada ayrıca sayılıyor). | uygun |
| 07b19c17 | atıf | Cilt I, Kısım 2.6 | 2.6 nesne oluşturma ve sizeof'un tamamlanmış tür istediğini anlatıyor. | uygun |
| c8cb6b12 | atıf | Cilt I, Kısım 0.4 | 0.4 başlık/kaynak dosya ayrımını anlatıyor. | uygun |
| 4d0fcfff | başlık | 2.1 Bildirim ve tanım | "Bildirim (declaration)" ve "tanım (definition)" ilk geçişte tanıtılmış, sözlükte var. | uygun |

## 2.2 Kapsam

`cilt-1-temel/kisim-02-temel-kavramlar/02-02-kapsam.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 553988f3 | cümle | **Kapsam** *(scope)*, bir ismin görünür olduğu program bölgesidir. | N4861 [basic.scope.declarative]/1 (ismin geçerli olduğu, parçalı olabilen program bölgesi), [basic.scope.hiding]/5 (görünürlük); N4950 [basic.scope.scope]/1 ile de uyumlu. | doğru |
| 79b3c769 | cümle | C dilinde dört kapsam vardır: dosya, blok, fonksiyon ve fonksiyon prototip kapsamı. | C11/C17 6.2.1/2 (N1570): "four kinds of scopes: function, file, block, and function prototype". | doğru |
| 3015ed22 | cümle | C++ sınıflar, isim alanları, numaralandırmalar ve şablonlarla birlikte bunu genişletir. | [basic.scope.class], [basic.scope.namespace], [basic.scope.enum], [basic.scope.temp] (iki sürümde de). | doğru |
| f3616cc0 | cümle | Başlıca kapsamlar: | "Başlıca" diyor; eksiksizlik iddiası yok. | uygun |
| c690f5f9 | tablo | Kapsam: İsim alanı kapsamı; Nerede: `namespace` bloğu içinde ve bütün blokların dışında, yani **global isim alanında** *(global namespace)* (Kısım 16) | [basic.scope.namespace]/1 (N4950: global kapsam, global isim alanının isim alanı kapsamıdır). | doğru |
| 6d599830 | tablo | Kapsam: Sınıf kapsamı; Nerede: Sınıf bloğu içinde ve sınıf dışında yazılan üye tanımlarının, üyenin adından (`Myclass::f`) sonraki bölümünde (Kısım 12) | N4861 [basic.scope.class]/4 ve N4950 /1: sınıf dışındaki üye tanımının declarator-id'den sonraki bölümü sınıf kapsamındadır. | doğru |
| e1ec9342 | tablo | Kapsam: Numaralandırma kapsamı; Nerede: `enum` bloğu içinde; `enum class` olmayan bir `enum`'un numaralandırıcıları dıştaki kapsamda da görünür (Kısım 5) | [basic.scope.enum]/1; kapsamlandırılmamış numaralandırıcı enum'u içeren kapsamda da bağlıdır: N4861 [dcl.enum]/11, N4950 /12. | doğru |
| 4be8876c | tablo | Kapsam: Blok kapsamı; Nerede: Süslü parantezler arasında; `if`, `switch`, `while` ve `for` başlığında bildirilen isimler için deyimin sonuna kadar | [basic.scope.block]/1 (N4950), N4861 [basic.scope.block]/1 ve /3, N4861 [stmt.pre]/5. "Başlıca kapsamlar" tablosu; catch işleyicisi listede yok ama eksiksizlik iddiası da yok. | doğru |
| 749aae2f | tablo | Kapsam: Fonksiyon parametre kapsamı; Nerede: Parametrenin bildirildiği yerden fonksiyon bildiriminin, tanımda ise gövdenin sonuna kadar | N4861 [basic.scope.param]/1 (tanımda en dış bloğun sonuna kadar), N4950 /1.1 (bildirimin ya da fonksiyon tanımının sonuna kadar). | doğru |
| 25fdb251 | tablo | Kapsam: Şablon parametre kapsamı; Nerede: Şablon parametre listesinde; şablon bildiriminin ya da tanımının sonuna kadar (Kısım 22) | N4861 [basic.scope.temp]/2–3; N4950 [basic.scope.temp]/2 (template-declaration'ın sonuna kadar). | doğru |
| 9a956af4 | cümle | Etiketler (`goto` hedefleri) ise fonksiyonun bütün gövdesinde geçerlidir. | N4861 [basic.funscope]/1: "Labels have function scope and may be used anywhere in the function in which they are declared"; N4950 [stmt.label]/1. Kayıt: if constexpr'ın alt deyimindeki etikete dışarıdan goto yapılamaz (N4861 [stmt.if]/2, N4950 [stmt.label]/3); if constexpr bu ciltte anlatılmadığından yanıltıcı görülmedi. | doğru |
| 0eadcd28 | cümle | İç kapsamda dıştakiyle aynı isim bildirilirse, dıştaki isim **gölgelenir** *(name hiding; shadowing da denir)*. | N4861 [basic.scope.hiding]/1. Giderildi: catch parametresi istisnası artık sonraki cümlede sayılıyor ([basic.scope.block]/2). | doğru |
| 0a945c2f | cümle | **Ancak bir parametreyi fonksiyon gövdesinin en dış bloğunda yeniden bildirmek gölgeleme değil, sentaks hatasıdır.** **`if`, `switch`, `while` ya da `for` başlığında bildirilen bir ismi denetlenen deyimin en dış bloğunda, `catch` parametresinin ismini `catch` bloğunun en dış bloğunda (Kısım 18.2) yeniden bildirmek de sentaks hatasıdır.** | N4861 [basic.scope.param]/1, [basic.scope.block]/2-3; N4950 [basic.scope.block]/1-2. Parametre, if, else, switch, while, for, aralık tabanlı for ve catch iki derleyicide hata verdi. | doğru |
| a3f46501 | cümle | Şablon parametreleri ise kendi kapsamlarındaki hiçbir iç kapsamda yeniden bildirilemez (Kısım 22). | [temp.local]/6: N4861 "shall not be redeclared within its scope (including nested scopes)"; N4950 "shall not be bound to any following declaration whose locus is contained by the scope". Test: iç blokta ve üye fonksiyonda hata. | doğru |
| 1df3fa81 | cümle | Gölgelenen global bir isme `::x`, bir isim alanı üyesine isim alanının adıyla (`N::x`) erişilebilir; gölgelenen yerel bir değişkene ise iç kapsamda kendi adıyla erişilemez: | N4861 [basic.lookup.qual]/1 ve /4: :: ile gizlenmiş global isme, N:: ile isim alanı üyesine erişilir; yerel değişken için nitelenmiş yazım yoktur. | doğru |
| a5c3fe02 | kod | 7 satır, ilki: `int x = 10;          // global` | Derlendi ve çalıştırıldı: 20 ve 10. Yorumlar doğru. | uygun |
| 69e354aa | cümle | Bir değişken yalnızca bir `if` ya da `switch` deyiminde kullanılıyorsa, onu deyimden önce bildirmek ismi deyimden sonraki kodda da görünür bırakır: isim, ihtiyaç duyulan kapsamın dışına taşar. | P0305R1 "Motivation"daki "leaked into the ambient scope" saptamasıyla aynı. | uygun |
| 5aa82199 | cümle | Koşul değişkenin kendisi değilse, C++17 öncesinde bunu önlemenin yaygın yolu, bildirimi ve deyimi fazladan bir bloğa almaktı: | P0305R1 Motivation: "Currently, the initializer is either declared before the statement and leaked into the ambient scope, or an explicit scope is used". N4140 [stmt.select]/1'de başlangıç deyimi yok. | doğru |
| 9a3dd444 | kod | 7 satır, ilki: `std::string s{"merhaba dunya"};` | Bağlamıyla derlendi; find/npos yorumu doğru, 20.3 konuyu anlatıyor. | uygun |
| 8196a23e | cümle | C++17 ile `if` ve `switch` başlığına, koşuldan önce noktalı virgülle biten bir **başlangıç deyimi** *(init-statement)* yazılabilir: | N4659 [stmt.select]/1 dilbilgisi ve notu ("An init-statement ends with a semicolon"); N4140'ta yok; N4950 [stmt.select.general]/1. | doğru |
| 387e8dad | kod | 10 satır, ilki: `std::string s{"merhaba dunya"};` | Derlendi, çalıştırıldı (merh@ba dunya; 13). idx ve n deyimlerden sonra görünmez. | uygun |
| 78e98d55 | cümle | Standart bu biçimi, başlangıç deyimini ve ardından gelen deyimi bir bloğa almakla tek bir farkla eşdeğer tanımlar: `if (bildirim; koşul) ...` yazımı `{ bildirim; if (koşul) ... }` gibi davranır; `switch` için de aynısı geçerlidir. | N4861/N4950 [stmt.if]/3 ve [stmt.switch]/7: "is equivalent to { init-statement if (condition) ... } except that the init-statement is in the same scope as the condition". | doğru |
| a39ebd13 | cümle | Bu yüzden başlangıç deyiminde bildirilen isim `else` dalında da görünür, deyim bitince kapsamdan çıkar. | [stmt.if]/3 (else'li biçimin eşdeğeri), N4861 [basic.scope.block]/3, N4950 [basic.scope.block]/1. | doğru |
| 49c4cacc | cümle | Tek fark şu: fazladan blokta aynı ismi koşulda ya da iç blokta yeniden bildirmek gölgeleme olurdu; başlangıç deyiminde bildirilen isim ise koşulda ve, başlıkta bildirilen her isim gibi, denetlenen deyimin en dış bloğunda (`if` için `else` dalının en dış bloğu da dahil) yeniden bildirilemez. | [stmt.if]/3 istisnası; N4861 [basic.scope.block]/3 (sonraki koşulda ve en dış bloklarda yeniden bildirilemez), N4950 [basic.scope.scope]/5 ve [basic.scope.block]/2. Testler: if(int x=f(); int x=3) hata, en dış blokta int x hata, içteki ikinci blokta geçerli, fazladan bloklu biçimde koşulda gölgeleme geçerli. | doğru |
| 960f6a34 | not | Standart Notu — C++17 | C++17'de geldi: N4659 [stmt.select]/1'de var, N4140'ta yok; önerge P0305R1. Kutunun üç parçası ayrıca denetlendi. | doğru |
| b4693a2c | cümle | **C++17 öncesi:** Yalnızca bir `if` ya da `switch` deyiminde kullanılan ve koşulda doğrudan sınanmayan değişken genellikle ya deyimden önce bildirilip dıştaki kapsamda bırakılır ya da deyimle birlikte fazladan bir bloğa alınırdı. | P0305R1 Motivation (iki yol: dıştaki kapsamda bırakma ya da açık blok); N4140 [stmt.select]. | doğru |
| c432486c | cümle | **C++17 ile:** Değişken, deyimin başlığındaki başlangıç deyiminde bildirilebilir. | N4659 [stmt.select]/1; P0305R1. | doğru |
| df351a12 | cümle | **Neden değişti:** Sık yazılan kalıpları basitleştirmek ve isimlerin kapsamını dar tutmak için; fazladan blok kırılgandır, kod yeniden düzenlenirken kaybolabilir (P0305R1). | P0305R1: "These statements simplify common code patterns and help users keep scopes tight"; "the explicit additional scope is brittle and may get lost during refactoring". Gerekçe önergede yazıyor. | doğru |
| e4fd31b1 | cümle | Başlangıç deyimini, C++17 öncesinde de geçerli olan koşulda bildirimle karıştırmayın. | Koşulda bildirim N3337/N4140 [stmt.select]/1'de de var (condition: ... declarator = initializer-clause). | doğru |
| b18fb974 | cümle | `if (int x = foo())` yazımında koşulun kendisi bir bildirimdir ve sınanan, `x`'in `bool`'a dönüştürülmüş değeridir; `switch`'te ise `x`'in kendi değeri kullanılır. | N4950 [stmt.pre]/5 (switch dışında bildirilen değişkenin bool'a bağlamsal dönüştürülmüş değeri), [stmt.switch]/2; N4861 [stmt.pre]/6. Sınıf türündeki switch koşulu ayrıca tamsayıya/enum'a dönüştürülür; int örneğini etkilemez. | doğru |
| 572c3a19 | cümle | Başlangıç deyimi koşuldan ayrıdır: değişkeni bildirdikten sonra koşul olarak ayrı bir ifade yazmanıza olanak verir (yukarıda `idx == std::string::npos`). | N4950 [stmt.select.general]/1: if ( init-statement(opt) condition ); koşul ayrı bir ifade olabilir ([stmt.pre]/1). | doğru |
| 503fa417 | atıf | Cilt I, Kısım 16 | Kısım 16 (16.2) isim alanlarını ve global isim alanını anlatıyor. | uygun |
| dc56f590 | atıf | Cilt I, Kısım 12 | Sınıf kapsamı 12.4'te, sınıf dışı tanım 12.5'te anlatılıyor. | uygun |
| 2d82a6a2 | atıf | Cilt I, Kısım 5 | enum sabitlerinin kapsamı 5.2 ve 5.3'te anlatılıyor. | uygun |
| 6025edfa | atıf | Cilt I, Kısım 22 | Kısım 22 şablonları ve şablon parametrelerini (22.3) tanıtıyor; kavrama ileri atıf olarak yeterli. Not: parametrenin kapsamı ve yeniden bildirilememesi orada ayrıca anlatılmıyor. | uygun |
| 937e527a | atıf | Cilt I, Kısım 18.2 | Kısım 18.2 catch bloğunu, parametresini ve blok kapsamına tabi olduğunu anlatıyor. | uygun |
| 4c9cef1b | başlık | 2.2 Kapsam; tablo: Kapsam / Nerede; İlk değer vermeli `if` ve `switch` | Giderildi: tabloda global isim alanı (global namespace) İngilizcesi ve Kısım 16 atfıyla veriliyor; sözlükte ilk geçtiği yer Cilt I 2.2. | uygun |

## 2.3 İsim arama

`cilt-1-temel/kisim-02-temel-kavramlar/02-03-isim-arama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2bac5ade | cümle | Derleyici bir isim gördüğünde onu bir varlıkla eşleştirmek zorundadır. | N4861 [basic.lookup]/1, N4950 [basic.lookup.general]/1: ismin kullanımı bildirimlerle eşleştirilir, bildirim bulunamazsa program hatalıdır. | doğru |
| 94637547 | cümle | Bu işleme **isim arama** *(name lookup)* denir. | [basic.pre] (N4950 /8) ve [basic.lookup]: "name lookup". | doğru |
| 48f59564 | cümle | Kuralın tek cümlelik hâli şudur: **arama, ismin bulunduğu ilk kapsamda durur.** | N4861 [basic.lookup.unqual]/1: "name lookup ends as soon as a declaration is found for the name"; N4950 [basic.lookup.unqual]/2 (bulunamazsa üst kapsam). Özet olarak doğru; süzülen aramalar için aaa1ab77'ye bakın. | doğru |
| aaa1ab77 | cümle | Bulunan ismin işe yarayıp yaramadığına bakılmaz; arama orada biter. | [basic.lookup.unqual]: arama bildirimin bulunduğu ilk kapsamda biter. Giderildi: :: öncesindeki isim istisnası hemen sonraki cümlede. | doğru |
| dc43c232 | cümle | Bunun bir istisnası, ardından `::` gelen isimdir: `Renk::Kirmizi` yazımındaki `Renk` aranırken yalnızca isim alanlarına, türlere ve sınıf şablonları gibi tür üreten şablonlara bakılır, aynı adlı bir değişken atlanır. | N4861 [basic.lookup.qual]/1, N4950 [basic.lookup.qual.general]/1: yalnızca isim alanları, türler ve özelleştirmeleri tür olan şablonlar. Renk adlı yerel değişkenle iki derleyicide derlendi. | doğru |
| c50ac56f | cümle | Fonksiyon çağrılarında, argümanın türüne bağlı ek bir arama da yapılabilir (Kısım 16.5). | [basic.lookup.argdep]/1–4; "yapılabilir" kaydı doğru (blok içinde fonksiyon bildirimi ya da sınıf üyesi bulunursa yapılmaz). | doğru |
| c27c9b88 | kod | 6 satır, ilki: `void func(int);` | Çalıştırıldı: func(double) çağrılıyor. N4861 [basic.scope.hiding]/1; blok içi bildirim olduğu için ADL de yok. | uygun |
| fcecd9a3 | cümle | Bu davranış ilk bakışta hatalı görünür ama kasıtlıdır. | Yazarın değerlendirmesi; ardındaki sıra standartta ([basic.lookup.general]/1). | uygun |
| bf4be24c | cümle | İsim arama, aynı isimli fonksiyonlardan hangisinin çağrılacağının seçilmesinden, yani *function overload resolution*'dan (Kısım 9.3), **önce** ve ondan bağımsız yapılır. | N4861 [basic.lookup]/1, N4950 [basic.lookup.general]/1: overload resolution, isim arama başarıyla bittikten sonra yapılır. | doğru |
| 2eee669a | cümle | Sıra şudur: | Liste girişi. | uygun |
| 7df66b14 | cümle | **İsim arama** — ismin hangi kapsamda olduğu bulunur | [basic.lookup.general]/1, [basic.lookup.unqual]. | doğru |
| 5d10acc8 | cümle | ***Overload resolution*** — o kapsamdaki adaylar arasından uygun olan seçilir | [over.match]/1–2, [basic.lookup.general]/1 (bulunan bildirimler aday kümesini oluşturur). ADL'nin başka isim alanlarından aday getirmesi hemen yukarıda (c50ac56f) söylenmiş. | doğru |
| 17651c2d | cümle | **Erişim kontrolü** — seçilen adaya erişim hakkı var mı diye bakılır | [class.access.general]/4 ("access control is applied only to the function selected by overload resolution"), [basic.lookup.general]/1. | doğru |
| daccdec6 | cümle | Üçünün bu sırada ve birbirinden bağımsız işlemesi, C++'ta şaşırtıcı görünen birçok durumun tek açıklamasıdır. | Yazarın değerlendirmesi; sıra ve ayrıklık [basic.lookup.general]/1 ve [class.access.general]/5 ile uyumlu. | uygun |
| e772f28a | cümle | Sınıflarda ve kalıtımda tekrar karşınıza çıkacak (Kısım 12 ve 17). | 12.4 ve 17.5 konuyu yeniden ele alıyor. | uygun |
| a831aa61 | atıf | Cilt I, Kısım 16.5 | 16.5 argümana bağlı isim aramayı anlatıyor. | uygun |
| 203c055a | atıf | Cilt I, Kısım 9.3 | Kısım 9.3 üç aşamayı ve overload resolution'ın yerini anlatıyor. | uygun |
| 011596b8 | atıf | Cilt I, Kısım 12 | 12.4 aynı üç adımı sınıf kapsamı için anlatıyor. | uygun |
| ecb3a297 | atıf | Cilt I, Kısım 17 | 17.5 türemiş sınıftaki ismin tabandakini gölgelemesini anlatıyor. | uygun |
| 6fa3357d | başlık | 2.3 İsim arama | Giderildi: overload resolution'ın ne olduğu bir sözle açıklanıyor ve Kısım 9.3'e atıf veriliyor. | uygun |

## 2.4 L-Value ve R-Value

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-00-l-value-ve-r-value.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 15d78029 | başlık | 2.4 L-Value ve R-Value | Yalnızca başlık; terimler sözlükte. | uygun |

## 2.4.1 Bu konuyu neden okuyorsunuz

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-01-bu-konuyu-neden-okuyorsunuz.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4ecc4a0a | cümle | Aşağıda dört **referans** *(reference)* bildirimi var. | Kodda dört referans bildirimi var; terim İngilizcesiyle tanıtılıyor, sözlükte Cilt I 2.4.1. | uygun |
| c25d6d01 | cümle | Referans, bir nesneye bağlanan bir isimdir, çoğu zaman var olan bir nesnenin ikinci adıdır; türün ardından `&` ya da `&&` yazılarak bildirilir (Kısım 8). | [dcl.ref]/1 notu: referans bir nesnenin adı gibi düşünülebilir; & ve && ile bildirilir ([dcl.ref]/2). Geçici nesne durumu 'çoğu zaman' ile ayrılmış. | doğru |
| ae65bfec | cümle | Dört satırın ikisi derlenir, ikisi derlenmez: | [dcl.init.ref]/5: a ve c geçerli, b ve d hatalı; iki derleyicide böyle çıktı. | doğru |
| 886c057d | kod | 5 satır, ilki: `int x = 10;` | [dcl.init.ref]/5; dört satırın sonucu iki derleyicide, C++20/23'te yorumlardaki gibi. | uygun |
| 2c3623df | cümle | Aradaki farkı açıklayan şeye ifadenin **değer kategorisi** *(value category)* denir. | [basic.lval]/1 ve [dcl.init.ref]/5: bağlanmayı ifadenin L-Value ya da R-Value olması belirler; terim value category. | doğru |
| ee6a8b68 | cümle | Bu konuyu bilmeden yazılan kodda, derleyicinin neden şikâyet ettiği anlaşılmaz. | Yazarın değerlendirmesi. | uygun |
| 53813272 | cümle | Fonksiyon parametrelerini doğru seçmek de buna bağlıdır. | 2.4.6 bunu işliyor; iddia yanıltmıyor. | uygun |
| 8e1f92f4 | atıf | Cilt I, Kısım 8 | Kısım 8 referansları anlatıyor (8.1, 8.2). | uygun |
| e9ae5a11 | başlık | 2.4.1 Bu konuyu neden okuyorsunuz | Giderildi: 'değer kategorisi' (value category) 2.4.1'de tanıtılıyor; sözlükte Cilt I 2.4.1. | uygun |

## 2.4.2 İki temel kategori

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-02-iki-temel-kategori.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5d77215c | cümle | Bir ifade ya **L-Value**'dur ya **R-Value**. | [basic.lval]/1–2: her ifade lvalue, xvalue ya da prvalue'dur; rvalue = xvalue ya da prvalue. | doğru |
| b8745db6 | cümle | **L-Value**, kabaca bellekte kalıcı bir yeri olan şeydir. | [basic.lval]/1.1 ve /1.4 (bir nesnenin ya da fonksiyonun kimliğini belirler). "Kabaca" kaydı var; Cilt II 1.1.1 kesinleştiriyor. | doğru |
| ed2b0c67 | cümle | Çoğunun adresini alabilirsiniz; çoğuna, `const` değilse, atama yapabilirsiniz (diziler bunun dışındadır). | [expr.unary.op]/3 ve /5 (bit alanının adresi alınamaz), [basic.lval]/10 ve [expr.ass]/1 (değiştirilebilir lvalue), dizilere yerleşik atama yok. "Çoğu" kaydı doğru. | doğru |
| 2808f5a4 | kod | 4 satır, ilki: `int x = 10;` | Yorumlar doğru; derlendi. | uygun |
| 3a86ce7e | cümle | **R-Value**, kabaca geçici olan şeydir. | [basic.lval]/1.2, /1.5; "kabaca" kaydı var, Cilt II 1.1.1 tarifin PR-Value'nun kaba karşılığı olduğunu söylüyor. | doğru |
| c1f072d9 | cümle | Çoğu, kullanıldığı ifadenin sonunda ortadan kalkar (bir istisnası Kısım 8.3'te). | [class.temporary]/4 (tam ifadenin sonunda yok edilir); "çoğu" kaydı doğru. "Bir istisnası" tek istisna demiyor; C++23'te aralık tabanlı for da eklendi (N4950 [class.temporary]/7). 8.3 tam ifadeyi ayrıca açıklıyor. | doğru |
| c0ab5ad1 | kod | 3 satır, ilki: `10          // R-Value` | [expr.prim.literal]/1, [expr.add], [expr.call]/13; decltype testiyle doğrulandı. | uygun |
| 2c6c5ff4 | cümle | Pratik ayırt etme yöntemi: **adresini alabiliyorsanız L-Value'dur.** | [expr.unary.op]/3: yerleşik &'nin operandı lvalue olmalıdır. "Pratik yöntem" deniyor, tersi (her L-Value'nun adresi alınır) iddia edilmiyor. | doğru |
| a84454be | kod | 2 satır, ilki: `&x          // geçerli          → x bir L-Value` | [expr.unary.op]/3; &(x + 5) iki derleyicide hata. | uygun |
| 507d5866 | cümle | C++'ta üçüncü bir kategori daha vardır. | [basic.lval]/1: xvalue. İkiliyle ilişkisi hemen sonraki 2.4.3'te (R-Value'nun alt kategorisi) açıklanıyor. | doğru |
| b8a8ad9f | cümle | Taşıma semantiğiyle birlikte gelmiştir; C dilinde karşılığı yoktur. | xvalue ilk kez C++11 metninde (N3337 [basic.lval]/1), R-Value referanslarla birlikte var. C yalnızca lvalue ayrımını yapar (N1570 6.3.2.1). | doğru |
| e14e4ef1 | atıf | Cilt I, Kısım 8.3 | 8.3 geçici nesnenin ömrünün uzatılmasını anlatıyor. | uygun |
| f3d5d7ef | başlık | 2.4.2 İki temel kategori | Terimler sözlükte. Standardın "fundamental classifications"ı lvalue/xvalue/prvalue'dur; başlıktaki "temel" gündelik anlamda, 2.4.3 tamamlıyor. | uygun |

## 2.4.3 Üçüncü kategori: X-Value

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-03-ucuncu-kategori-x-value.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 009377bb | cümle | Bazı durumlarda elimizde bellekte yeri olan ama artık kullanılmayacağını bildiğimiz bir nesne olur. | Giriş cümlesi; [basic.lval]/1.3 ile uyumlu. | uygun |
| b4735ed2 | cümle | Böyle bir nesnenin kaynaklarını kopyalamak yerine devralmak isteriz. | Amaç cümlesi; normatif iddia yok. | uygun |
| 7b2427f2 | cümle | `std::move` bunu işaretlemeye yarar: | [forward] std::move: Returns static_cast<remove_reference_t<T>&&>(t). | doğru |
| 50d50bef | kod | 2 satır, ilki: `std::string s1(10000, 'A');` | std::move(s1) X-Value olduğundan taşıyan kurucu işlev seçilir; yorumdaki 'devralınabilir' doğru, kod derlendi. | uygun |
| 64e9683a | cümle | `std::move(s1)` ifadesinin kategorisi **X-Value**'dur. | [forward], [expr.call]/13, [basic.lval]/4: nesne türüne rvalue referans döndüren çağrı xvalue. | doğru |
| 2d96f3b2 | cümle | Hem bellekte bir yeri vardır (`s1` orada duruyor), hem de kaynağı devralınabilir. | [basic.lval]/1.3: xvalue, kaynağı yeniden kullanılabilecek bir nesneyi gösteren glvalue. | doğru |
| 69880b46 | cümle | Üç kategori arasındaki ilişki şudur: X-Value, R-Value'ların bir alt kategorisidir. | [basic.lval]/1.5 ve şekil: rvalue = prvalue ya da xvalue. | doğru |
| 884ad3d0 | cümle | Bir R-Value ya geçici bir şeydir ya da kaynağının devralınabileceği bilinen bir nesnedir; bunu çoğu zaman `std::move` gibi bir araçla siz bildirirsiniz. | [basic.lval]/1.3 ve /1.5: R-Value, PR-Value ya da kaynakları yeniden kullanılabilen nesneyi gösteren X-Value'dur. | doğru |
| e0a92c30 | cümle | X-Value olmayan R-Value'lara **PR-Value** *(pure R-Value)* denir. | [basic.lval]/1.5 ve /3: prvalues are "pure" rvalues. | doğru |
| 987a14b3 | cümle | Kısım 2.4.2'deki `10`, `x + 5` ve değer döndüren `foo()` birer PR-Value'dur. | [expr.prim.literal]/1, [expr.add], [expr.call]/13; decltype testiyle üçü de prvalue. | doğru |
| 1fabb5c0 | cümle | Böylece her ifade L-Value, X-Value ya da PR-Value'dur; R-Value, son ikisinin ortak adıdır. | [basic.lval]/2 ve /1.5. | doğru |
| 4a30885e | cümle | L-Value ile X-Value'yu birlikte anan **GL-Value** *(generalized L-Value)* adı da vardır. | [basic.lval]/1.1, /1.3, /1.4, /3: "generalized" lvalues. | doğru |
| 7f7128ba | cümle | Günlük kod yazarken gerekmez; kategorilerin tam modeli Cilt II, Kısım 1.1'de ele alınıyor. | Yazarın değerlendirmesi; atıf hedefi doğru. | uygun |
| 2ba1ba9f | atıf | Cilt I, Kısım 2.4.2 | 2.4.2'deki blokta 10, x + 5 ve foo() var. | uygun |
| 5d99d747 | atıf | Cilt II, Kısım 1.1 | Cilt II 1.1 "Değer Kategorilerinin Tam Modeli". | uygun |
| f183bb72 | başlık | 2.4.3 Üçüncü kategori: X-Value | X-Value, PR-Value ve GL-Value sözlükte, ilk geçiş 2.4.3. | uygun |

## 2.4.4 Sık karşılaşılan ifadelerin kategorileri

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-04-sik-karsilasilan-ifadelerin-kategorileri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7c297085 | kod | 19 satır, ilki: `int x = 100;` | Bütün kategoriler decltype((e)) ile iki derleyicide doğrulandı; yazı sabiti L-Value'dur ([expr.prim.literal]/1). | uygun |
| b1751079 | cümle | Fonksiyon çağrısı ifadesinin kategorisi, geri dönüş türüne bakılarak belirlenir. | N4950 [expr.call]/13 (N4861'de /14, aynı metin). | doğru |
| f77769bb | cümle | Referans döndürmeyen çağrı PR-Value, L-Value referans döndüren çağrı L-Value, bir nesneye R-Value referans (`T&&`) döndüren çağrı X-Value'dur (Kısım 8.6): | [expr.call]/13. Fonksiyon türüne rvalue referans döndüren çağrı lvalue'dur; cümledeki "bir nesneye" kaydı bunu dışarıda bırakıyor. | doğru |
| 37e0ed17 | kod | 3 satır, ilki: `int  foo();    foo()   // PR-Value — referans döndürmeyenler` | [expr.call]/13; üç kategori de testle doğrulandı. | uygun |
| a6b1eb49 | cümle | `bar()` bir L-Value olduğu için atamanın solunda durabilir: | [expr.ass]/1 (sol operand değiştirilebilir lvalue), [expr.call]/13; bar() int& döndürüyor. | doğru |
| 0af6e5da | kod | 1 satır, ilki: `bar() = 42;    // geçerlidir` | Derlendi. | uygun |
| ccd21681 | cümle | Aşağıdaki farklar `int` gibi yerleşik türler içindir. | [basic.lval]/2 not: kullanıcı tanımlı operatörlerde kategori parametre ve geri dönüş türüne bağlıdır. | doğru |
| d605deef | cümle | `++x` ve `--x` **ön ek** *(prefix)* biçimleri C dilinde R-Value üretir, C++'ta L-Value üretir. | [expr.pre.incr]/1-2: sonuç L-Value'dur; C11/C17 6.5.3.1 ile 6.5.16: ++E, E+=1 ile eşdeğerdir ve atama ifadesi L-Value değildir. Test: &++x C17'de hata, C++'ta geçerli. | doğru |
| f6c8e2fb | cümle | Atama ifadesi de C'de R-Value, C++'ta L-Value üretir. | C: 6.5.16/3; C++: [expr.ass]/1 (sonuç sol operandı gösteren lvalue). | doğru |
| 0e6a4f32 | cümle | Koşul operatörü (`?:`) C'de R-Value üretir; C++'ta ise, örneğin iki seçeneği de aynı türden L-Value ise, L-Value üretir. | C: 6.5.15, dipnot 110 ("does not yield an lvalue"); C++: [expr.cond]/5. "Örneğin" kaydı öteki durumları dışlamıyor (CWG 2865/2906 bu durumu değiştirmiyor). | doğru |
| 00b81d9c | cümle | Virgül operatörü de C'de R-Value üretirken C++'ta sağ operandın kategorisini üretir. | C: 6.5.17, dipnot 114; C++: [expr.comma]/1 ("the same value category as its right operand"). | doğru |
| b2da72af | cümle | `x + 5` gibi aritmetik ifadeler her iki dilde de R-Value'dur. | [expr.add], [basic.lval]; C 6.5.6. x + 5 testte prvalue. | doğru |
| a82f18f9 | cümle | C ile ortak kullanılacak kodda (ör. başlık dosyalarında) bu ifadelerin L-Value olmasına dayanmayın. | Öneri; önceki cümlelerdeki farklarla tutarlı. | uygun |
| 7173cfae | atıf | Cilt I, Kısım 8.6 | 8.6 referans döndüren çağrıların kategorisini anlatıyor. | uygun |
| 14732f4f | başlık | 2.4.4 Sık karşılaşılan ifadelerin kategorileri | Terim sorunu yok. | uygun |

## 2.4.5 Referans bağlama kuralları

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-05-referans-baglama-kurallari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 00c5db60 | cümle | Bölümün asıl işe yarar kısmı burasıdır. |  | uygun |
| c723f352 | cümle | Dilde iki çeşit referans vardır: L-Value referans (`&`) ve R-Value referans (`&&`). | [dcl.ref]/2: lvalue reference ve rvalue reference iki ayrı türdür. | doğru |
| 947a65e9 | cümle | `const T&` üçüncü bir çeşit değil, `const` bir türe L-Value referanstır; bağlayabildikleri farklı olduğu için tabloda ayrı satırı var: | [dcl.ref]/1-2 ve [dcl.init.ref]/5.2-5.4: const T& bir L-Value referanstır, yalnızca bağlayabildikleri genişler. | doğru |
| c8c052e6 | tablo | Referans: `T&`; Neyi bağlar: const olmayan L-Value; Neyi bağlamaz: R-Value, const L-Value | [dcl.init.ref]/5.1, 5.2 (N4861 ve N4950 aynı): const olmayan L-Value referansa R-Value ve const L-Value bağlanamaz; iki derleyicide sınandı | doğru |
| 263b3f56 | tablo | Referans: `const T&`; Neyi bağlar: **her şeyi**; Neyi bağlamaz: — | [dcl.init.ref]/5.1, 5.3, 5.4: aynı türden L/R-Value, const olsun olmasın bağlanır. Tek dış istisna volatile nesnedir (5.4.3; `const int& r = v;` hata); volatile bu noktada anlatılmadığından sadeleştirme sayıldı, dönüştürülebilirlik koşulu aynı bölümün metninde var | doğru |
| a731658d | tablo | Referans: `T&&`; Neyi bağlar: const olmayan R-Value; Neyi bağlamaz: L-Value | [dcl.init.ref]/5.3, 5.4.4 (N4861, N4950): aynı ya da türemiş türden L-Value bağlanamaz. const R-Value da bağlanmaz (5.4.3), hücrede yazmıyor; ilk sütundan ve bölümün son cümlesinden anlaşılıyor. Farklı türden L-Value'nun geçici nesneyle bağlandığı da aşağıda söyleniyor | doğru |
| bef0f6ce | cümle | Başlangıçtaki dört satır artık açıklanabilir: |  | uygun |
| d82c929b | kod | 5 satır, ilki: `int x = 10;` | Dört satır iki derleyicide, C++20 ve C++23 ile yorumlardaki gibi sonuç verdi; [dcl.init.ref]/5 | uygun |
| ceb6f50f | cümle | `const T&` bir R-Value'ya şöyle bağlanır: gerekiyorsa bir **geçici nesne** *(temporary object)* oluşturulur ve referans ona bağlanır. | [dcl.init.ref]/5.3-5.4: PR-Value ya da tür dönüşümünde geçici nesne oluşur, uyumlu X-Value'ya doğrudan bağlanılır. Gerekiyorsa kaydı bunu karşılıyor. | doğru |
| 0d97f132 | cümle | Geçici nesnenin ömrü, referansın ömrü kadar uzar. | [class.temporary]/6; istisnaları izleyen cümlede Kısım 8.3'e bırakılıyor | doğru |
| 752c9da1 | cümle | Bu mekanizma ve istisnaları Kısım 8.3'te ayrıntılandırılıyor. | Kısım 8.3 açıldı; mekanizma ve istisnalar orada | uygun |
| b0877db6 | cümle | Referans, türü kendisiyle uyumlu bir nesneye bağlanır: aynı türden ya da (Kısım 17.4'te göreceğiniz gibi) türemiş sınıftan bir nesneye. | [dcl.init.ref]/4 (reference-related, reference-compatible): benzer tür ya da taban sınıf; erişilebilirlik koşulu Kısım 17.4'te | doğru |
| 6f766a11 | cümle | Referans, bağlandığı nesneden daha `const` olabilir, daha az olamaz: `const int&` bir `int`'e doğrudan bağlanır, `int&` bir `const int`'e bağlanamaz. | [dcl.init.ref]/4, 5.1, 5.2; adres eşitliğiyle doğrudan bağlanma sınandı | doğru |
| 13a2118a | cümle | Nesnenin türü, `const` farkı bir yana, referansın türüyle aynı ya da ondan türemiş değilse (ör. `int` ile `double`), `T&` bağlanamaz; `const T&` ve `T&&` ise, değer o türe dönüştürülebiliyorsa, dönüştürülmüş değeri tutan geçici bir nesneye bağlanır (sınıf türlerinde **tür dönüştürme operatör fonksiyonları** *(conversion function)* bu kuralı değiştirebilir; Cilt II, Kısım 16.1): | [dcl.init.ref]/4, /5.2 ve /5.4; dönüşüm fonksiyonu istisnası /5.1.2 ve /5.3.2. int ile double iki derleyicide söylenen sonucu verdi. | doğru |
| 4d2c18e3 | kod | 3 satır, ilki: `int ival = 100;` | [dcl.init.ref]/5.2 ve 5.4.2; iki derleyicide sınandı | uygun |
| 35522fc7 | cümle | Tür aynı ya da türemişse ama referans daha az `const` ise ya da bir `T&&` bir L-Value'ya bağlanmak isteniyorsa, geçici nesne oluşmaz ve bağlama sentaks hatasıdır. | [dcl.init.ref]/5.2, 5.4.3, 5.4.4; CWG 2801 (DR, Kasım 2023) reference-related türlerde geçici nesne yolunu tümüyle kapatır, cümleyle uyumlu | doğru |
| 0f10a26d | cümle | Örneğin `const int` bir nesneyi `int&&`'ye bağlamak da, türemiş sınıftan bir L-Value'yu taban sınıfın `T&&` referansına bağlamak da sentaks hatasıdır. | [dcl.init.ref]/5.4.3, 5.4.4; `int&& r = cx;` ve `Taban&& r = t;` iki derleyicide, iki standartta hata | doğru |
| 7220e431 | atıf | Cilt I, Kısım 8.3 | 08-03 açıldı: life extension ve iki istisnası anlatılıyor | uygun |
| 5ed9c6e7 | atıf | Cilt I, Kısım 17.4 | 17-04 açıldı: türemiş nesnenin taban sınıf referansına bağlanması anlatılıyor | uygun |
| 984d8bec | atıf | Cilt II, Kısım 16.1 | Giderildi: Cilt II 16.1'e referans hedef türü ve int& referansın doğrudan bağlanması eklendi. | uygun |
| b83afc4d | başlık | 2.4.5 Referans bağlama kuralları; tablo: Referans / Neyi bağlar / Neyi bağlamaz | Yeni terim yok; "değer kategorisi", L/R-Value önceden tanıtılmış | uygun |

## 2.4.6 Fonksiyon parametresini nasıl seçersiniz

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-06-fonksiyon-parametresini-nasil-secersiniz.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fc29b140 | cümle | Yukarıdaki tablonun doğrudan sonucu, günlük olarak vereceğiniz bir karardır. |  | uygun |
| 8970c988 | cümle | **Okumak için alıyorsanız `const T&` kullanın.** L-Value'ları da R-Value'ları da bağlar; çağıran kodu bir değişken vermeye zorlamaz. | [dcl.init.ref]/5.1, /5.3 ve /5.4: const L-Value referans L-Value'ya da R-Value'ya da bağlanır. | doğru |
| 904ad995 | cümle | Argüman aynı ya da türemiş türdense kopyalama maliyeti de yoktur; başka türdense genellikle dönüştürülmüş değeri tutan geçici bir nesne oluşturulur (Kısım 2.4.5). | [dcl.init.ref]/5.1.1 ve /5.3.1 doğrudan bağlanma, /5.4 geçici nesne; 'genellikle' dönüşüm fonksiyonu istisnasını karşılıyor. | doğru |
| b18e9273 | kod | 1 satır, ilki: `void yazdir(const std::string& s);   // hem değişkenle hem geçici yazıyla çağrılabilir` | [dcl.init.ref]/5; derlendi | uygun |
| d82cb0ad | cümle | `yazdir("merhaba")` çağrısında argüman bir `std::string` değildir; yeni bir `std::string` nesnesi oluşturulur ve karakterler ona kopyalanır. | [dcl.init.ref]/5.4.1: const char dizisinden std::string'e kullanıcı tanımlı dönüşümle geçici nesne; [string.cons] karakterleri kopyalayarak kurar. | doğru |
| 8b9d0e99 | cümle | **Değiştirmek için alıyorsanız `T&` kullanın.** Çağıran kod bir değişken vermek zorunda kalır, ki zaten istenen budur. | [dcl.init.ref]/5.1, 5.2: argüman const olmayan bir L-Value olmalı; "değişken" yeterli bir sadeleştirme | doğru |
| 1bb818cd | kod | 1 satır, ilki: `void buyut(std::string& s);` |  | uygun |
| e90d00ab | cümle | **Kaynağını devralacaksanız `T&&` kullanın.** Bu, "bu nesneyi bana bırak, artık senin değil" demenin dildeki karşılığıdır. | Tavsiye; [dcl.init.ref]/5.3, 5.4.4 ile uyumlu | uygun |
| 11c70f85 | cümle | Kopyalanması pahalı bir sınıf türünü değerle geçmek, argüman bir L-Value ise kopyalama maliyeti getirir. | [expr.call]/7 (N4861), parametre argümanla ilk değer alır; [class.copy.ctor]: L-Value argümanda kopyalayan kurucu işlev seçilir | doğru |
| ab4c1bb2 | cümle | Yerleşik türlerde (`int`, `double`, gösterici) salt okunacak bir parametreyi değerle geçmek doğru tercihtir; `const` referans kullanmanın genellikle bir kazancı yoktur. | Tavsiye; "genellikle" ile sınırlanmış, normatif iddia yok | uygun |
| 4a4207a0 | atıf | Cilt I, Kısım 2.4.5 | Kısım 2.4.5 türü farklı nesnede geçici nesne oluşmasını anlatıyor. | uygun |
| edc9fab2 | başlık | 2.4.6 Fonksiyon parametresini nasıl seçersiniz | Yeni terim yok | uygun |

## 2.4.7 `std::move` hakkında bilinmesi gereken iki şey

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-07-std-move-hakkinda-bilinmesi-gereken-iki-sey.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e3cdd4bb | cümle | **Birincisi: `std::move` taşıma yapmaz.** Yalnızca bir nesne ifadesini X-Value olarak işaretler. | [forward]: std::move, static_cast<remove_reference_t<T>&&>(t) döndürür; nesne için sonuç X-Value ([basic.lval], [expr.static.cast]). N4861 ve N4950 aynı | doğru |
| 83a84c87 | cümle | Taşımayı yapan, o işaretlenmiş ifadeyi alan **taşıyan kurucu işlev** *(move constructor)* veya **taşıyan atama fonksiyonu** *(move assignment operator)* olur (Kısım 13.7). | [class.copy.ctor], [class.copy.assign]; Kısım 13.7 açıldı, uyuşuyor | doğru |
| 44933d97 | cümle | İngilizcede bunu şöyle söylerler: *"move does not move."* |  | uygun |
| fd1d968f | cümle | **İkincisi: kaynağı devralınmış nesneyi *(moved-from object)* kendi değeriyle kullanmayın.** | Tavsiye; dayandığı kural [lib.types.movedfrom]/1 | uygun |
| 847b0e85 | kod | 3 satır, ilki: `std::string str(10000, 'A');` | [string.cons]/3: "str is left in a valid but unspecified state" (N4861, N4950); [defns.valid]: size() çağrılabilir, değeri belirtilmemiş | uygun |
| e1ec712b | cümle | Aksi belirtilmedikçe standart kütüphane türleri için verilen garanti şudur: kaynağı devralınmış nesne **geçerli ama belirtilmemiş** *(valid but unspecified)* bir durumdadır (Kısım 2.5; ayrıntısı Cilt II, Kısım 2.5). | [lib.types.movedfrom]/1 (N4861 16.5.5.16, N4950 16.4.6.15), [defns.valid]. C++23'ün eklediği /2 yalnızca kendine taşıyarak atamayla ilgili | doğru |
| 8bb1a5d5 | cümle | Yani nesneyi yok saymanız gerekmez; ona yeni bir değer atayıp kullanmaya devam edebilirsiniz. | [defns.valid]: değişmezler korunur, işlemler türü için belirtildiği gibi davranır; [string.cons] atama sonrası değer belirli | doğru |
| 4ac1b5db | cümle | Yapmamanız gereken, mevcut değerine güvenmektir. | Tavsiye; [lib.types.movedfrom]/1 | uygun |
| 9010a472 | kod | 3 satır, ilki: `auto s = std::move(str);` | Derlendi, çalıştırıldı. `str` önceki bloktan geliyor, `auto s = std::move(str);` satırı ise yineleniyor; ayrı bir örnek olarak okununca sorunsuz | uygun |
| dc21bd43 | cümle | Üçüncü parti kütüphaneler bu garantiyi vermek zorunda değildir; belgelerine bakın. | [lib.types.movedfrom]/1 yalnızca "types defined in the C++ standard library" için konuşur | doğru |
| 3c88a325 | atıf | Cilt I, Kısım 13.7 | 13-07 açıldı: taşıyan kurucu işlev ve atama anlatılıyor | uygun |
| 35325009 | atıf | Cilt I, Kısım 2.5 | 02-05 açıldı: belirtilmemiş davranış orada | uygun |
| 2f3b31a8 | atıf | Cilt II, Kısım 2.5 | Cilt II 02-05 açıldı: geçerli ama belirtilmemiş durum ayrıntılı anlatılıyor | uygun |
| d142a4b8 | başlık | 2.4.7 `std::move` hakkında bilinmesi gereken iki şey | Terimler İngilizceleriyle tanıtılmış, sözlükte var | uygun |

## Geçiş (2.4.99)

`cilt-1-temel/kisim-02-temel-kavramlar/02-04-99-cilt-ii-ye-gecis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0494e3a3 | cümle | **Cilt II'ye geçiş** Buraya kadarki bilgi, değer kategorilerini doğru kullanarak kod yazmaya yeter. |  | uygun |
| f7de0936 | cümle | Kategorilerin arkasındaki model, `decltype` ile ilişkisi, C++17'nin getirdiği tanım değişikliği ve *function overload resolution*'daki rolü için: **Cilt II, Kısım 1.1**. | Cilt II 1.1.1 (model), 1.1.4 (decltype), 1.1.5 (C++17 tanım değişikliği), 1.1.6 (overload resolution) açıldı; C++17 değişikliği için [basic.lval]/1 (N4659 sonrası) | doğru |
| 6e59c8c6 | atıf | Cilt II, Kısım 1.1 | Sayılan dört konunun dördü de 1.1'in alt başlıklarında | uygun |

## 2.5 Tanımsız davranış ve akrabaları

`cilt-1-temel/kisim-02-temel-kavramlar/02-05-tanimsiz-davranis-ve-akrabalari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 631d9d55 | cümle | Standart, bazı durumlarda gerçeklemeye ne yapması gerektiğini söylemez. | [intro.abstract]/2-4 ile uyumlu giriş cümlesi | uygun |
| 7b8178e3 | cümle | Bunun üç ayrı derecesi vardır ve karıştırılmamaları gerekir. | [intro.abstract]/2-4 üç türü ayrı ayrı sayar | uygun |
| 3fd8ed31 | cümle | **Tanımsız davranış** *(undefined behavior)*. | Terim tanıtımı; sözlükte var | uygun |
| d2b6d666 | cümle | Standart hiçbir şey garanti etmez. | [defns.undefined]: "behavior for which this document imposes no requirements"; [intro.abstract]/5 | doğru |
| 5003414b | cümle | Program çökebilir, yanlış sonuç verebilir, doğru çalışıyormuş gibi görünebilir. | [defns.undefined] Not: "ignoring the situation completely with unpredictable results ... terminating" | doğru |
| c022e410 | cümle | Standart, gerçeklemenin sizi uyarmasını istemez; dahası gerçekleme, tanımsız davranışın gerçekleşmeyeceğini varsayarak optimizasyon yapabilir. | [intro.compliance]/1 (N4950 [intro.compliance.general]/1): tanımsız davranış tanı istenen kuralların dışındadır; optimizasyon serbestliği [intro.abstract]/5'ten çıkar. Sabit ifadelerde tanımsız işlem ifadeyi sabit ifade olmaktan çıkarır ([defns.undefined] Not), cümleyi bozmaz | doğru |
| 39137ed3 | kod | 6 satır, ilki: `int a[5];` | [expr.add]/4 (dizi dışı gösterici), [expr.pre]/4 (taşma), [basic.indet]/2 (belirsiz değer); N4861 ve N4950 aynı. Bloktaki deyimler yerel kapsamı belli ediyor | uygun |
| 6307d673 | cümle | **Belirtilmemiş davranış** *(unspecified behavior)*. | Terim tanıtımı; sözlükte var | uygun |
| 750a7b21 | cümle | Gerçekleme birkaç geçerli seçenek arasından birini seçer. | [defns.unspecified], [intro.abstract]/3: "Where possible, this document defines a set of allowable behaviors"; "usually delineated" kaydı sadeleştirilmiş | doğru |
| e4289f1f | cümle | Hangisini seçtiğini **belgelemek zorunda değildir** ve aynı programın farklı yerlerinde farklı seçim yapabilir. | [defns.unspecified] Not (belgelemek gerekmez); [intro.abstract]/3 (aynı program ve girdi için birden çok olası çalışma), [intro.execution]/10 Not | doğru |
| c9ee3524 | kod | 3 satır, ilki: `int f1();` | Derlenebilir; [intro.execution]/10 | uygun |
| 0dcf266c | cümle | `f1` mi önce çağrılır `f2` mi, garanti edilmez. | [intro.execution]/8, 10: operandların sırası belirlenmemiş, "it is unspecified which"; [expr.add] ve [expr.mul] sıra koymaz | doğru |
| 7dcfefe2 | cümle | Fonksiyonların yan etkisi varsa sonuç, aynı gerçeklemede bile, değişebilir. | [intro.execution]/10 Not: "need not be performed consistently in different evaluations" | doğru |
| eaf538b2 | cümle | (Çarpmanın önceliği ayrı bir konudur; o garantilidir.) | [expr.mul]/1, [expr.add]/1 dilbilgisi: çarpma ifadesi toplamanın operandıdır | doğru |
| 33b555fa | cümle | **Gerçeklemeye bağlı davranış** *(implementation-defined behavior)*. | Terim tanıtımı; sözlükte var | uygun |
| 17d05625 | cümle | Gerçekleme yine seçim yapar, ama seçimini **belgelemek zorundadır.** | [defns.impl.defined]: "each implementation documents"; [intro.abstract]/2 | doğru |
| ccc21a1e | kod | 1 satır, ilki: `sizeof(int)     // kaç bayt olduğu gerçeklemeye bağlı, ama belgelenmiş` | [expr.sizeof]/1: temel türlerde sonuç implementation-defined; [intro.abstract]/2 örneği de sizeof(int) | uygun |
| 4d151354 | cümle | Farkı tek tabloda: |  | uygun |
| 54a1418e | tablo | Tanımsız; Standart garanti veriyor mu: hayır, hiçbir şey; Gerçekleme belgelemek zorunda mı: — | [defns.undefined], [intro.abstract]/4-5 | doğru |
| 3e2a310c | tablo | Belirtilmemiş; Standart garanti veriyor mu: geçerli seçenekler kümesi var; Gerçekleme belgelemek zorunda mı: hayır | [defns.unspecified] Not, [intro.abstract]/3 ("where possible" kaydı sadeleştirilmiş) | doğru |
| f9ceff2b | tablo | Gerçeklemeye bağlı; Standart garanti veriyor mu: geçerli seçenekler kümesi var; Gerçekleme belgelemek zorunda mı: **evet** | [defns.impl.defined], [intro.abstract]/2 | doğru |
| c8af062d | cümle | **Tanımsız davranışın bazen doğru sonuç vermesi onu geçerli kılmaz.** Standart, tanımsız bir işlemin yapıldığı çalıştırma için hiçbir şey garanti etmez. | [intro.abstract]/5: tanımsız işlem içeren çalıştırma için standart, ilk tanımsız işlemden öncesi dahil hiçbir şey istemez. | doğru |
| 41cdecba | cümle | Programın test ortamında doğru sonuç vermesi, kodun doğru olduğunu göstermez. | [intro.abstract]/5 ile uyumlu; yanıltmıyor. | uygun |
| d6a72d0c | cümle | Bu, C++'ta hata ayıklamanın en zor tarafıdır ve tanımsız davranıştan kaçınmayı bir alışkanlık hâline getirmenin sebebidir. | Yazarın değerlendirmesi | uygun |
| 7ab29949 | başlık | 2.5 Tanımsız davranış ve akrabaları; tablo:  / Standart garanti veriyor mu / Gerçekleme belgelemek zorunda mı | Üç terim de İngilizcesiyle tanıtılmış, sözlükte var | uygun |

## 2.6 Tamamlanmış ve tamamlanmamış türler

`cilt-1-temel/kisim-02-temel-kavramlar/02-06-tamamlanmis-ve-tamamlanmamis-turler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d4696f86 | cümle | Derleyici bir türün **boyutunu ve yapısını** biliyorsa o tür **tamamlanmış** *(complete type)* bir türdür. | N4861 [basic.types]/5, N4950 [basic.types.general]/5 ve dipnotu: tamamlanmamış nesne türünün boyutu ve yerleşimi bilinmez. | doğru |
| b714f634 | cümle | Bir sınıfın yalnızca bildirimini gördüyse o sınıf **tamamlanmamış** *(incomplete type)* bir türdür. | N4861 [basic.types]/5, N4950 [basic.types.general]/5: bildirilmiş ama tanımlanmamış sınıf tamamlanmamış türdür. | doğru |
| cb357480 | cümle | (Temel türü belli olan bir `enum` ise yalnızca bildirimiyle de tamamlanmıştır; Kısım 5.2.) | [dcl.enum]/3 notu ve /6: opaque-enum-declaration ile bildirilen enum'un temel türü bellidir ve tür tamamlanmıştır. | doğru |
| 6717d298 | kod | 1 satır, ilki: `class Myclass;         // Myclass artık tamamlanmamış bir türdür` | [basic.types.general]/5-6 | uygun |
| 9e3b67c7 | cümle | Tamamlanmamış bir türle **yapabilecekleriniz**: |  | uygun |
| bfe01f30 | kod | 4 satır, ilki: `Myclass* p;                    // gösterici tanımlama` | Dört satır derlendi; [basic.def.odr]/12 (N4861) ve [basic.types]/6 örneği. Değerle parametre/dönüş bildirimi de geçerlidir, liste bunu dışlamıyor | uygun |
| 75a59521 | cümle | Göstericiler çalışır, çünkü tamamlanmamış bir türü gösteren gösterici türünün kendisi tamamlanmış bir türdür. | [basic.types.general]/5 (tamamlanmamış türler listesinde gösterici yok), /6 örneği: "arrpp++; // OK, sizeof UNKA* is known"; [basic.compound]/3 | doğru |
| 7bdd3506 | cümle | Referanslar da çalışır, çünkü bir referans bildirmek, bağlanacağı türün tanımını gerektirmez. | [basic.def.odr] tamamlanmış tür isteyen bağlamlar notunda (N4861 /12, N4950 /13) referans bildirmek yok; [dcl.ref] | doğru |
| 3eb94c1e | cümle | **Yapamayacaklarınız**: |  | uygun |
| e9e5851d | kod | 3 satır, ilki: `Myclass m;                     // nesne oluşturma` | [basic.def]/5, [expr.sizeof]/1, [class.derived.general]/2; üç satır da iki derleyicide hata | uygun |
| 06091136 | cümle | Tamamlanmamış tür, başlık dosyaları arasındaki bağımlılığı azaltmak için kullanılır. | Kullanım amacı, normatif iddia yok | uygun |
| eff643ad | cümle | Kendi yazdığınız bir sınıfın yalnızca göstericisini ya da referansını bildirecekseniz, o sınıfın başlık dosyasını dahil etmek yerine **ileri bildirim** *(forward declaration)* yapmanız yeterlidir; derleme süreniz kısalabilir ve bağımlılık zinciri kırılır. | [basic.def.odr] örneği (N4861 /12, N4950 /13): gösterici için sınıf bildirimi yeter; referans bildirimi de tanım istemez. Terim sözlükte Cilt I 2.6. | doğru |
| 0c4999bf | cümle | İleri bildirimle çalışırken şu noktalara dikkat edin: | Giriş cümlesi; ardından iki madde geliyor. | uygun |
| b6cbb295 | cümle | **Gösterici ya da referans üzerinden bir üyeye erişen veya göstericiye `delete` uygulayan kod sınıfın tanımını görmelidir.** Tanım görülmeden bir üyeye erişmek sentaks hatasıdır. | [expr.ref]/4: sınıf türü tamamlanmış olmalıdır; iki derleyicide hata. delete için gereklilik sonraki cümlelerde gerekçeleniyor. | doğru |
| 0f8c4851 | cümle | Göstericiye `delete` uygulamak ise derlenir, ama pek çok sınıfta davranış tanımsızdır; sınıf için yazılmış, gövdesi boş bir sonlandırıcı işlev (Kısım 12.9) bile buna yeter. | [expr.delete]/5: önemsiz olmayan sonlandırıcı işlev ya da deallocation fonksiyonu varsa tanımsız; yazılmış sonlandırıcı işlev önemsiz değildir ([class.dtor]/8). İki derleyici yalnızca uyarıyla derledi. | doğru |
| 663b69b6 | cümle | Tanımını görmediğiniz bir sınıfın göstericisine `delete` uygulamayın. | [expr.delete]/5'e dayanan tavsiye. | uygun |
| b1ad79ea | cümle | **Standart kütüphanenin sınıflarını kendiniz ileri bildirmeyin.** `std` isim alanına bildirim eklemek, standardın izin verdiği birkaç durum dışında, tanımsız davranıştır; ilgili başlığı dahil edin. | [namespace.std]/1: aksi belirtilmedikçe std'ye bildirim ya da tanım eklemek tanımsız davranıştır. | doğru |
| 34ef5a71 | cümle | Gereksiz başlık dosyası eklemekten kaçının. | Tavsiye | uygun |
| 964d4fa6 | cümle | İleri bildirimle çözülebilecek bir bağımlılığı `#include` ile çözmek, projenin derleme süresini gereksiz yere uzatabilir. | Olasılık bildiren tavsiye; dil iddiası yok. | uygun |
| 9a1658e4 | cümle | `void` türü de tamamlanmamış bir türdür ve tamamlanması mümkün değildir. | [basic.fundamental]/13 (N4861), /14 (N4950): "an incomplete type that cannot be completed" | doğru |
| a7d84b97 | atıf | Cilt I, Kısım 5.2 | Kısım 5.2 temel türü belirtilen enum'un yalnızca bildirilebildiğini örnekle anlatıyor. | uygun |
| 542702cb | atıf | Cilt I, Kısım 12.9 | Kısım 12.9 sonlandırıcı işlevi anlatıyor. | uygun |
| 63fbf06d | başlık | 2.6 Tamamlanmış ve tamamlanmamış türler | Giderildi: complete type ve incomplete type 2.6'da İngilizcesiyle veriliyor; sözlükle uyumlu. | uygun |

## 2.7 One Definition Rule

`cilt-1-temel/kisim-02-temel-kavramlar/02-07-one-definition-rule.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 90313983 | cümle | Kısaca **ODR** denir ve iki kuraldan oluşur. | Özet cümlesi; standart daha çok paragraf ayırır ([basic.def.odr]), izleyen iki kural esasını veriyor | uygun |
| 9edd2b86 | cümle | **Birincisi:** Bir çeviri biriminde, herhangi bir değişken, fonksiyon, sınıf, numaralandırma veya şablonun **en fazla bir** tanımı bulunabilir. | N4861 [basic.def.odr]/1, N4950 /1-2. | doğru |
| 0d7de068 | cümle | **İkincisi:** Bütün programda, `inline` olmayan bir fonksiyonun ya da değişkenin **birden fazla** tanımı bulunamaz; kullanılıyorsa **tam olarak bir** tanımı bulunmalıdır (yalnızca `sizeof` içinde geçmek gibi bazı durumlar kullanım sayılmaz). | N4861 [basic.def.odr]/10, N4950 /11 ve /14.1; sizeof operandı değerlendirilmez, odr-use sayılmaz (N4950 /3). | doğru |
| 29e8b6cc | cümle | Tanım eksikse ya da farklı çeviri birimlerinde birden fazla tanım varsa program hatalıdır; standart, Kısım 0.3'te anılan modül istisnası dışında, gerçeklemenin bunu bildirmesini istemez; bağlama adımı bir kısmını bildirebilir. | N4861 [basic.def.odr]/10 ve /15, N4950 /11 ve /14: bildirim yalnızca adlandırılmış modüle bağlı ve önceki tanımı erişilebilir öğede gerekir. | doğru |
| 2c55080d | cümle | Sınıflar, numaralandırmalar, `inline` fonksiyonlar (`constexpr` fonksiyonlar da örtülü olarak `inline`'dır), C++17'den itibaren `inline` değişkenler ve şablonlar ise bu kurala bağlı değildir: birden fazla çeviri biriminde tanımlanabilirler (C++20'nin adlandırılmış modüllerine bağlı tanımlar bunun dışındadır; kitap modülleri anlatmıyor). | N4861 [basic.def.odr]/13, N4950 /14; modüle bağlı tanımlar hariç (/13.7, /14.3). constexpr fonksiyon örtülü inline'dır ([dcl.constexpr]/1). | doğru |
| 6fcff6e0 | cümle | Karşılığında bir koşul gelir: **bütün tanımlar birbirinin aynısı olmak zorundadır.** | N4861 [basic.def.odr]/13.8-13.9, N4950 /14.4-14.5: aynı sözcük dizisi ve aynı varlıkları gösteren isimler. | doğru |
| 27a636e4 | cümle | `inline` fonksiyon ve değişkenlerde ikinci bir koşul daha vardır: tanım, onu kullanan her çeviri biriminde bulunmalıdır (Kısım 11.1). | N4861 [basic.def.odr]/11, N4950 /12: tanım, odr-use edildiği her tanım alanından erişilebilir olmalıdır. | doğru |
| 85d35de8 | cümle | Tanımlar aynı olmazsa program hatalıdır, ama standart bunun bildirilmesini istemez; program sessizce yanlış çalışabilir. | N4861 [basic.def.odr]/15, N4950 /14: hatalı, bildirim yalnızca adlandırılmış modüle bağlı öğede gerekir; metin o tanımları önceki cümlede dışarıda bırakıyor. | doğru |
| 908d2bea | cümle | Bu yüzden sınıf tanımları başlık dosyasına konur ve o başlık her yerde aynı şekilde dahil edilir. |  | uygun |
| 11063e5f | cümle | `inline` anahtar sözcüğünün ODR ile ilişkisi Kısım 11'de. | Kısım 11.1 ve 11.2 ODR ilişkisini anlatıyor | uygun |
| 9546f2dc | atıf | Cilt I, Kısım 0.3 | 00-03 açıldı: bağlayıcının ODR ihlallerinin bir kısmını bildirebileceği yazıyor | uygun |
| 7ba875c2 | atıf | Cilt I, Kısım 11.1 | Kısım 11.1 inline fonksiyonun üç koşulunu ve her çeviri biriminde tanım gereğini anlatıyor. | uygun |
| 63f9986c | atıf | Cilt I, Kısım 11 | Kısım 11 açıldı: 11.1, 11.2 ve 11.4 | uygun |
| beae194d | başlık | 2.7 One Definition Rule | ODR açılımı Kısım 0.3'te ve burada verilmiş; sözlüğe göre çevrilmez | uygun |

## 2.8 Sabitlerin yazımı

`cilt-1-temel/kisim-02-temel-kavramlar/02-08-sabitlerin-yazimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a927ff21 | cümle | C++11 ve C++14, sabitlerin okunabilirliğini artıran birkaç yazım ekledi. | [lex.string] N3337'de ham yazı sabiti var; ikilik sabit ve basamak ayırıcı N3337 [lex.icon]'da yok, N4140'ta var | doğru |
| 859f2b90 | cümle | **İkilik sabitler** *(binary literals)* (C++14). | N3337 [lex.icon]'da binary-literal yok, N4140 [lex.icon]'da var | doğru |
| f7cd8bc9 | cümle | `0b` veya `0B` ön ekiyle yazılır. | [lex.icon] dilbilgisi: binary-literal: 0b ya da 0B | doğru |
| 4ba83554 | cümle | Bit maskeleri ve donanım kayıtlarında, onaltılık yazımdan daha açıktır. | Yazarın değerlendirmesi | uygun |
| a29ea905 | kod | 2 satır, ilki: `int a = 0b1010;          // 10` | 0b1010 iki derleyicide 10 verdi; ikinci satır geçerli ([lex.icon]). | uygun |
| 6cf76794 | cümle | Sekizlik sabitler `0` ön ekiyle, onaltılık sabitler `0x` ile yazılır. | [lex.icon] dilbilgisi: octal-literal 0 ile, hexadecimal-prefix 0x ya da 0X | doğru |
| f81dabb5 | cümle | Sekizlik yazım bir tuzaktır: başına sıfır koyduğunuz bir tamsayı, içinde `8` ya da `9` yoksa sessizce sekizlik okunur (`09` ise sentaks hatasıdır). | [lex.icon]: 0 ile başlayan rakam dizisi sekizlik sabittir; 09 hiçbir literal biçimine uymaz ([lex.pptoken]), iki derleyicide hata. | doğru |
| 6a19c840 | cümle | `010.5` gibi gerçek sayı sabitlerinde baştaki sıfırın etkisi yoktur. | [lex.fcon]/2: ondalık gerçek sayı sabitinin rakamları 10 tabanında okunur; 010.5 ve 09.5 testte 10.5 ve 9.5 verdi. | doğru |
| e278cba2 | kod | 1 satır, ilki: `int x = 010;             // 8, 10 değil` | [lex.icon] Tablo 7; 010 == 8 sınandı | uygun |
| fdeab648 | cümle | **Basamak ayırıcı** *(digit separator)* (C++14). | N3337 [lex.icon] ve [lex.fcon]'da ayırıcı yok, N4140'ta var | doğru |
| 5d3725ea | cümle | Tek tırnak, iki basamak arasına konabilir ve değeri etkilemez. | [lex.icon] dilbilgisi ve /1 Not ("ignored when determining the value"), [lex.fcon]; `1''0` ve `0x'FF` hata (test) | doğru |
| 080e1e13 | cümle | Gruplama kuralı yoktur; nereye koyacağınıza siz karar verirsiniz. | [lex.icon], [lex.fcon]: gruplama koşulu yok; yalnızca iki basamak arası koşulu var, önceki cümlede söylenmiş | doğru |
| e42b8415 | kod | 4 satır, ilki: `long      nufus  = 85'000'000;` | Dört satır derlendi, değerler doğrulandı ([lex.icon], [lex.fcon]) | uygun |
| 7a5814d7 | cümle | **Ham yazı sabitleri** *(raw string literals)* (C++11). | N3337 [lex.string]: raw string literal C++11'de var | doğru |
| 7cf2b6b2 | cümle | `R"(...)"` biçiminde yazılır; içinde ters bölü kaçış dizisi başlatmaz, tırnak karakteri de yazıyı bitirmez; yazı `)"` ile biter (içerikte `)"` geçecekse kullanılan ayırıcılı biçim aşağıda). | [lex.string]/2-4, r-char tanımı; [lex.pptoken]/3.1 (satır birleştirme ve \u dönüşümü geri alınır). Örnekler sınandı | doğru |
| e54f0d8b | cümle | Dosya yolları ve düzenli ifadeler için kullanılır. | Kullanım amacı | uygun |
| 95b76ef0 | kod | 3 satır, ilki: `const char* yol   = "C:\\Users\\ahmet\\veri.txt";       // kaçış dizileriyle` | yol == yol2 ve desen değeri sınandı; [lex.string] | uygun |
| fc60d21e | cümle | Yazının içinde `)"` dizisi geçiyorsa, araya bir ayırıcı konur: | [lex.string]/2 (d-char-sequence ayırıcı görevi görür, en çok 16 karakter), r-char tanımı | doğru |
| 37668d16 | kod | 1 satır, ilki: `const char* s = R"AYIR(burada )" geçiyor)AYIR";` | Derlendi; değer `burada )" geçiyor`. AYIR geçerli bir d-char-sequence | uygun |
| f9a0bd03 | cümle | Ham yazı sabitleri satır sonlarını da olduğu gibi korur; çok satırlı metin gömmek için elverişlidir. | [lex.string]/3 Not (N4861), /4 Not (N4950): kaynaktaki yeni satır sonuçta yeni satır olur; ters bölülü satır sonu da korunur ([lex.pptoken]/3.1; test) | doğru |
| 95fdb88e | başlık | 2.8 Sabitlerin yazımı | Üç terim İngilizcesiyle tanıtılmış, sözlükte var | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 08433920: C++23'te işaretlenmeden X-Value olan isim

Liste C++20 ile derlenir. Aynı satır C++23'te geçerlidir ([expr.prim.id.unqual]/4, P2266R3);
iki derleyicide ayrıca denendi.

```cpp
int&& f(int&& r) { return r; }      // sentaks hatası
```

### Test 2 — aaa1ab77: `::`'den önceki isim aranırken değişkenler atlanır

```cpp
enum Renk { Kirmizi = 3 };

int dene()
{
    int Renk = 0;
    return Renk + Renk::Kirmizi;
}
```

### Test 3 — 0ca9b442: değişkenin gizlediği yerel sınıf adına erişmek

```cpp
void dene()
{
    struct S { int n; };
    int S = 1;
    struct S nesne{S};
    (void)nesne;
}
```

### Test 4 — 930ca699: bildirimiyle tamamlanan numaralandırma

```cpp
enum class Renk;
enum Boyut : short;
static_assert(sizeof(Renk) == sizeof(int));
static_assert(sizeof(Boyut) == sizeof(short));
```

### Test 5 — cc105757: tamamlanmamış türde `delete`

`sil` derlenir. `Kaynak`'ın sonlandırıcı işlevi trivial olmadığı için çağrılması tanımsız
davranıştır ([expr.delete]/5); bu yüzden örnek çalıştırılmaz.

```cpp
class Kaynak;
void sil(Kaynak* p) { delete p; }

class Kaynak { public: ~Kaynak() { } };
```

### Test 6 — f1bf05cc: baştaki sıfır

```cpp
static_assert(010 == 8);
static_assert(010.5 == 10.5);      // ondalıklı sabitte sekizlik yazım yoktur
int x = 09;                        // sentaks hatası
```

### Test 7 — 87fc92b3: `const T&` parametresi geçici nesneye bağlanabilir

```cpp
#include <cstdlib>
#include <string>

const char* gelen = nullptr;
void yazdir(const std::string& s) { gelen = s.data(); }

int main()
{
    const char* yazi = "yazi sabiti";
    yazdir(yazi);
    if (gelen == yazi)      // karakterler geçici bir std::string'e kopyalandı
        std::abort();
}
```

### Test 8 — 0eadcd28: `catch` parametresi handler'ın en dış bloğunda yeniden bildirilemez

```cpp
void dene()
{
    try { }
    catch (int e) {
        int e = 0;      // sentaks hatası
    }
}
```

### Test 9 — a0ea84d0: başa yazılan geri dönüş türü sınıf kapsamında aranmaz

```cpp
struct S { using Tur = int; Tur g(); Tur h(); };

auto S::h() -> Tur { return 0; }
Tur S::g() { return 0; }      // sentaks hatası
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 9a1658e4 | `void` türü de tamamlanmamış bir türdür ve tamamlanması mümkün değildir. |  doğru |
| 1c278e37 | Aradaki farkı açıklayan şeye ifadenin **değer kategorisi** denir. |  doğru |
| 2d96f3b2 | Hem bellekte bir yeri vardır (`s1` orada duruyor), hem de kaynağı devralınabilir. |  doğru |
| a6b1eb49 | `bar()` bir L-Value olduğu için atamanın solunda durabilir: |  doğru |
| eaf538b2 | (Çarpmanın önceliği ayrı bir konudur; o garantilidir.) |  doğru |
| df351a12 | **Neden değişti:** Sık yazılan kalıpları basitleştirmek ve isimlerin kapsamını dar tutmak için; fazladan blok kırılgandır, kod yeniden düzenlenirken kaybolabilir (P0305R1). |  doğru |
| 8b9d0e99 | **Değiştirmek için alıyorsanız `T&` kullanın.** Çağıran kod bir değişken vermek zorunda kalır, ki zaten istenen budur. |  doğru |
| 0eadcd28 | İç kapsamda dıştakiyle aynı isim bildirilirse, dıştaki isim **gölgelenir** *(name hiding; shadowing da denir)*. |  eksik |
| ee0dc1f0 | Her tanım aynı zamanda bir bildirimdir; tersi doğru değildir. |  doğru |
| 960f6a34 | Standart Notu — C++17 |  doğru |
| a3f46501 | Şablon parametreleri ise kendi kapsamlarındaki hiçbir iç kapsamda yeniden bildirilemez (Kısım 22). |  doğru |
| b8745db6 | **L-Value**, kabaca bellekte kalıcı bir yeri olan şeydir. |  doğru |

12 iddiadan birinde hafif eksik çıktı (0eadcd28). Kural gereği kalan 100 "doğru" yeniden
denetlendi: yanlış yok, 4 hafif eksik daha var (a0ea84d0, 5095c980, c7ff00b4, aafed113).
Beşi de tabloda `eksik` olarak işaretlidir.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-02.md`'deki 48 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 6 ayrılık çıktı. 10 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **İki denetim çelişiyor**, 0ca9b442 (satır 7; yeni denetim haklı): Eski tablo 'gölgelenen yerel
  isme erişim yolu yoktur' kuralını koydu ve kitap cümlesi buradan yazıldı; yeni liste bir
  değişkenin gizlediği yerel sınıf ya da enum adına `struct S` / `enum E` yazımıyla erişildiğini
  söylüyor. Kural yalnızca yerel değişken ve fonksiyonlar için doğru; istisna dar.
- **İki denetim çelişiyor**, c565ccee (satır 16; yeni denetim haklı): Eski tablo 'C'de iki
  kategori' iddiasını 6.3.2.1'e dayanarak 'doğru' saydı; yeni liste aynı maddeden C'nin böyle
  kapalı bir ikili tanımlamadığını çıkarıyor. C'de L-Value yalnızca nesne türündeki ifadedir,
  fonksiyon türündeki ifade ayrıca 'function designator'dır; 'bu ikisi dışında kategori yoktur'
  desteklenmiyor. Önemi düşük.
- **Eski kararı etkiliyor**, aaa1ab77 (satır 8; yeni denetim haklı): Yeni liste 'bulunan ismin
  işe yarayıp yaramadığına bakılmaz' cümlesinde `::`'den önceki ismin aranmasını (arada bulunan
  değişken atlanır) istisna sayıyor. Panel aynı bulguyu, aynı kaynakla iki kez reddetmişti:
  'tespit teknik olarak doğru', ama amaç dışı ayrıntı, cümle 'kuralın tek cümlelik hâli'. Teknik
  olarak yeni liste haklı; eklemek o kararı geri almaktır.
- **Eski kararı etkiliyor**, 53b17cc0 (satır 6; yeni denetim haklı): Yeni liste, tanım olmayan
  bildirimde parametre kapsamının parametre listesinde bitmediğini (sondan yazılan geri dönüş
  türünü de içerdiğini) eksik sayıyor. Panel aynı örneği (`auto f(int n) -> decltype(n);`) 'amaç
  dışı ayrıntı, okur sondaki dönüş türünü görmedi' diye reddetmişti. Teknik olarak yeni liste
  haklı; 4.6 bu yazımı ve parametrelere başvurulabildiğini anlatıyor.
- **Eski kararı etkiliyor**, 984d8bec ("İşlem" paragrafı; yeni denetim haklı): Eski 'İşlem'
  paragrafı 2.4.5'e 'dönüşüm işlevleri kaydı (Cilt II 16.1)' eklendiğini yazar; yeni liste
  hedefin bu konuyu anlatmadığını söylüyor. Doğru: Cilt II 16.1'de referans türüne dönüşüm hiç
  geçmiyor, örnekler yalnızca `double` ve `bool`. Kaydın içeriği doğru; ya atıf kalkacak ya
  16.1'e bir cümle eklenecek.
- **Eski sorun duruyordu**, d267de2a (satır 38; eski denetim haklı): Eski tablo 'ileri bildirim
  derleme süresini kısaltır' iddiasını 'gerçekleme' saydı; paragraf 'kısalabilir' oldu, ama hemen
  altındaki kutu hâlâ kesin konuşuyor: '`#include` ile çözmek, projenin derleme süresini gereksiz
  yere büyütür'. Düzeltme yarım kalmış (kutu panele gitmemişti); yeni liste bu cümleye 'uygun'
  demiş.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

Gözlem, 3883621b (2.7): Kısım 0'daki 1141aaad ile aynı hüküm; modül istisnası düzeltilirken
ikisine birlikte bakılmalı.

## Akıcılık notları
