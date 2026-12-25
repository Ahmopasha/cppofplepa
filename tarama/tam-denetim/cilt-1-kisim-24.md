# Tam denetim — Cilt I Kısım 24

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-23-24)

`gecisler/cilt-1-temel/kisim-23-24.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cacea9ef | cümle | Algoritmaların önemli bir kısmı, ne yapacağını bir koşul ya da karşılaştırma olarak dışarıdan alır. | Giriş cümlesi; yanıltmıyor | uygun |
| 687ea396 | cümle | Bu davranışı ayrı bir fonksiyon ya da sınıf yazarak vermek mümkündür, ama o kod kullanıldığı yerden uzakta durur. | Tasarım değerlendirmesi; yanıltmıyor | uygun |
| f5da0ae1 | cümle | Lambda ifadeleri onu tam ihtiyaç duyulduğu yerde yazmayı sağlar. | [expr.prim.lambda.general]/1: "a concise way to create a simple function object" | doğru |

## Kısım 24 — Lambda İfadeleri

`cilt-1-temel/kisim-24-lambda-ifadeleri/24-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8d9e779d | atıf | Cilt I, Kısım 24 | Kısım başlığının kendisi | uygun |
| 49edbf64 | başlık | Kısım 24 — Lambda İfadeleri | Kısım başlığı; dosyada başka metin yok | uygun |

## 24.1 Ne olduğu

`cilt-1-temel/kisim-24-lambda-ifadeleri/24-01-ne-oldugu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ab059aef | cümle | Lambda ifadesi, derleyiciye **isimsiz bir sınıf yazdırır** ve ondan bir nesne üretir; bunlara **kapanış türü** *(closure type)* ve **kapanış nesnesi** *(closure object)* denir. | [expr.prim.lambda.closure]/1 (adsız, kendine özgü, union olmayan sınıf türü), [expr.prim.lambda.general]/2 (closure object); n4861 aynı | doğru |
| 59138ed7 | cümle | Kapanış türünün çağrı operatörünün (`operator()`, Kısım 14.2) gövdesi, lambdanın gövdesidir. | n4950 [expr.prim.lambda.closure]/13 (n4861 /12): compound-statement, çağrı operatörünün function-body'sidir | doğru |
| 3f2dba14 | kod | 2 satır, ilki: `auto f = [](int x) { return x * 2; };` | Derlenip çalıştırıldı (Clang, GCC; C++20 ve C++23): f(5) == 10 | uygun |
| 18b4b688 | cümle | Her lambda ifadesinin kapanış türü kendine özgü ve adsızdır; adıyla yazılamaz, bu yüzden `auto` kullanılır (Kısım 4.4). | [expr.prim.lambda.closure]/1 "unique, unnamed non-union class type"; Kısım 4.4 aynı şeyi söylüyor | doğru |
| 3a7b244a | cümle | Asıl kullanım yeri, algoritmalara koşul ve karşılaştırma geçirmektir: | Kullanım yargısı; standardın örneği de (abssort) algoritmaya geçirilen lambda; yanıltmıyor | uygun |
| 45f1d72f | kod | 2 satır, ilki: `std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });` | Derlenip çalıştırıldı | uygun |
| d1545d4e | atıf | Cilt I, Kısım 14.2 | Kısım 14.2 çağrı operatörünü anlatmıyor: yalnızca `()` operatörünün üye olması gerektiğini ve C++23'te `static` olabildiğini söylüyor. Bir nesnenin fonksiyon gibi çağrılmasının `operator()` demek olduğu Cilt I'de Kısım 24'ten önce hiçbir yerde anlatılmıyor (14.5'te de yok; ilk örnek 32.1'de), okur atfı izleyince açıklamayı bulamıyor. | sorun |
| 2423bd19 | atıf | Cilt I, Kısım 4.4 | 4.4: "Adıyla yazılamayan türler (lambda ifadelerinin türü, Kısım 24)" | uygun |
| 1b0df3ff | başlık | 24.1 Ne olduğu | Hafif: Sözlük "function call operator — çağrı operatörü" teriminin ilk geçtiği yeri 24.1 olarak veriyor, ama terim burada kalın yazım ve İngilizcesiyle tanıtılmıyor. | biçim |

## 24.2 Sözdizimi

`cilt-1-temel/kisim-24-lambda-ifadeleri/24-02-sozdizimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| eb755ff9 | kod | 1 satır, ilki: `[yakalama](parametreler) -> geri_dönüş { gövde }` | [expr.prim.lambda.general] dilbilgisinin sade biçimi; `mutable` hemen altında anılıyor | uygun |
| 2376f40b | cümle | Parametre yoksa parantezler yazılmayabilir; geri dönüş türü yazılmazsa `return` deyimlerinden çıkarılır; birden çok `return` varsa hepsinden aynı tür çıkarılmalıdır (Kısım 4.6). | n4861 [expr.prim.lambda]/4, n4950 [expr.prim.lambda.general]/5; birden çok `return`: [dcl.spec.auto.general] (int/double testi iki derleyicide de hata); atılan dallar istisnası atıf verilen 4.6'da | doğru |
| d0b4d2e8 | cümle | C++20'de geri dönüş türü ya da `mutable` (Kısım 24.4) yazılacaksa parantezler zorunludur: `[] -> int { return 1; }` sentaks hatasıdır, `[]() -> int { return 1; }` geçerlidir. | n4861 [expr.prim.lambda] dilbilgisi: lambda-declarator `( parameter-declaration-clause )` ile başlar; `[] -> int {}` ve `[a] mutable {}` testi C++20'de hata. `noexcept`, `constexpr` için de aynısı geçerli, ama cümle "yalnızca" demiyor ve bunlar bu kısımda lambdayla anlatılmıyor | doğru |
| b735f4a4 | not | Standart Notu — C++23 | C++23: P1102R2 (CWG 2121, Şubat 2021), n4950 [expr.prim.lambda.general]/5; not gerekçe vermiyor | doğru |
| 835dabf1 | cümle | **C++23 öncesi:** Geri dönüş türü ya da `mutable` yazılacaksa parantezler zorunludur. | n4861 [expr.prim.lambda] dilbilgisi; C++20 testinde iki yazım da hata | doğru |
| 384a506a | cümle | **C++23 ile:** Parametre yoksa parantezler bu durumda da yazılmayabilir: `[] -> int { return 1; }` geçerlidir. | n4950 [expr.prim.lambda.general]/5: parameter-declaration-clause yoksa `()` eklenmiş sayılır; C++23 testinde geçerli | doğru |
| d63658e8 | kod | 3 satır, ilki: `[]{ return 42; }                        // en kısa biçim` | Üçü de iki standartla derlendi; 3 / 2.0 == 1.5 sınandı | uygun |
| bcaa3bef | atıf | Cilt I, Kısım 4.6 | 4.6 dönüş türü çıkarımını ve birden çok `return` kuralını anlatıyor, 24.2'ye de geri atıf veriyor | uygun |
| 182deb69 | atıf | Cilt I, Kısım 24.4 | 24.4 `mutable`ı anlatıyor | uygun |
| ce26fe5d | başlık | 24.2 Sözdizimi | Terimler sözlüğe uyuyor | uygun |

## 24.3 Yakalama

`cilt-1-temel/kisim-24-lambda-ifadeleri/24-03-yakalama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 82f7cff3 | cümle | Köşeli parantez, lambdanın gövdesinde kullanacağı dış değişkenleri belirler. | Yalnızca otomatik ömürlü yerel değişkenler, yapısal bağlamalar ve `*this` yakalanır ([basic.pre]/7 local entity, [expr.prim.lambda.capture]/1, /4). Global ve `static` değişkenler yakalanmadan kullanılır; listeye yazılmaları sentaks hatasıdır, `[=]` de onları kopyalamaz (test: `[=] { ++s; }` dışarıdaki `static` değişkeni değiştiriyor). Kısımda bu hiç söylenmiyor; bu cümle ve örnekteki "kullanılan her şey kopyalanarak" yorumu okuru tersine götürüyor. | eksik |
| 3ec3d440 | cümle | Buna **yakalama** *(capture)* denir. | Terim tanıtımı; sözlükte capture — yakalama, Cilt I 24.3 | uygun |
| fb85b8de | kod | 9 satır, ilki: `int a = 10, b = 20;` | Sekiz yazım da iki standartla derlendi; buradaki yerel değişkenler için yorumlar doğru ([expr.prim.lambda.capture]/2, /10, /12). Global ve `static` değişkenlerdeki eksik 82f7cff3'e yazıldı | uygun |
| 05778591 | cümle | Yakalama listesinin başında tek başına duran `=` ya da `&` simgesine (`[=]`, `[&]`, `[&, x]` gibi) **varsayılan yakalama** *(capture default)* denir. | [expr.prim.lambda.capture] dilbilgisi: capture-default `&` ya da `=`, varsa listenin başında | doğru |
| d9aa474c | cümle | Varsayılan yakalamada yalnızca gövdede gerçekten kullanılan değişkenler örtülü olarak yakalanır. | Hafif: Örtülü yakalama yalnızca yerel varlıklar içindir: [expr.prim.lambda.capture]/7, "local entity" = otomatik ömürlü değişken, böyle bir değişkenin yapısal bağlaması ya da *this ([basic.pre]/7, N4861 ve N4950). Cümle koşulu "gövdede kullanılan değişkenler" diye veriyor; hemen üstündeki tablo da `[=]` için "kullanılan her şey kopyalanarak" diyor. Kullanılan static yerel ve global değişkenler yakalanmaz, `[=]` onları kopyalamaz; Cilt I'de bu hiç söylenmiyor (yalnızca Cilt II 4.14'te, yapısal bağlama için geçiyor). Okur `[=]` ile static değişkenin değerinin saklandığını sanır. Test (iki derleyici, c++20/23): static ve global sonradan 2 yapılınca `[=]` lambdası 2'yi, yerel değişken için eski değer 1'i verir; `[g]` (global) sentaks hatası. | eksik |
| 671ac1b4 | cümle | Seçim kuralı şudur: | Geçiş cümlesi | uygun |
| 681c6a0e | cümle | **Lambda, yakaladığı referansların hayatından daha uzun yaşayacaksa referansla yakalamayın.** Referansla yakalanan yerel bir değişken, lambda çalıştığında çoktan yok olmuş olabilir; sonuç bir *dangling reference*'tır. | Hafif: Ölçüt, yakalanan referansın değil gösterilen nesnenin ömrüdür: [expr.prim.lambda.capture]/13 ve notu, `[&]` ile yakalanan bir referansın ömrü bitse de bağlı olduğu nesne yaşadıkça lambdanın geçerli kaldığını söyler ("not by the lifetime of the reference itself"). Kalın kural "referansların hayatından" diyor; Kısım 8.2'deki dangling reference tanımıyla ve Cilt II 12.1'deki "belirleyici olan o nesnenin ömrüdür" cümlesiyle de çelişiyor. | düzeltilmeli |
| e011d23f | kod | 5 satır, ilki: `auto olustur()` | [expr.prim.lambda.capture]/16, [basic.life]/7: ömrü bitmiş `x`'e erişmek tanımsız davranış; bildirim geçerli | uygun |
| c8cf6e80 | cümle | Lambda, tanımlandığı ifadenin içinde hemen kullanılıyorsa referansla yakalamak güvenlidir ve kopyalamadan ucuzdur. | Hafif: "kopyalamadan ucuzdur" standardın söylediği bir şey değil ve genel olarak doğru da değil: referansla yakalama için veri elemanı bildirilip bildirilmediği bile belirtilmemiştir ([expr.prim.lambda.capture]/12); `int` gibi küçük türlerde kopya daha pahalı değildir (testte `[&a]` nesnesi 8, `[a]` nesnesi 4 bayt). Güvenlik kısmı doğru. | gerçekleme |
| 40586302 | cümle | Saklanacak, döndürülecek veya başka bir iş parçacığına geçirilecekse kopyalayarak yakalayın. | Tavsiye; referansla yakalamanın ömür riskiyle tutarlı | uygun |
| 3bcb7fa4 | cümle | Sınıf üye fonksiyonunun içinde `[=]` yazmak, veri elemanlarını **kopyalamaz**: gövdede `static` olmayan bir üye (veri elemanı ya da üye fonksiyon) kullanılınca nesnenin kendisi (`*this`) referansla yakalanır ve bu üyeye o nesne üzerinden erişilir. | [expr.prim.lambda.capture]/7.1 (statik olmayan üye adı `*this`'i anar), /10.1 ve /12 (`[=]` ile `*this` referansla yakalanır); test: `[=] { x = 7; }` asıl nesneyi değiştiriyor | doğru |
| 17693f1e | cümle | Veri elemanı lambdanın kopyası değil asıl nesnenin elemanı olduğu için Kısım 24.4'teki kopya kısıtı ona uygulanmaz. | [expr.prim.lambda.capture]/11 yalnızca kopyalanarak yakalananı dönüştürür; [expr.prim.id.unqual]/3; `[=] { x = 7; }` testi derleniyor | doğru |
| 8165503f | cümle | Nesne yok olduktan sonra lambda çağrılırsa tanımsız davranıştır (*dangling reference*). | [basic.life]/6.2, /7.1, /7.2; [expr.prim.lambda.capture]/16; cümle, üyeye erişen lambdadan söz ediyor | doğru |
| 5e2dd1d8 | cümle | `[*this]` ise C++17'den itibaren nesneyi kopyalar. | n4659 [expr.prim.lambda.capture] `* this`; n4140'ta yok; P0018R3 | doğru |
| 7a2fbfe2 | not | Standart Notu — C++20 | C++20: P0409R2 (`[=, this]`), P0806R2 (önerilmeme); n4861 [depr.capture.this] | doğru |
| 78ec205d | cümle | **C++20 öncesi:** `[=]`, gövdede `static` olmayan bir üye (veri elemanı ya da üye fonksiyon) kullanılınca `*this`'i örtülü olarak referansla yakalardı; `[=, this]` yazımı sentaks hatasıydı. | n4659 [expr.prim.lambda.capture]/2 (örnekte `[=, this]` "error: this when = is the default") ve /7; n4140 [expr.prim.lambda]/8; C++17 testinde hata | doğru |
| b62f471d | cümle | **C++20 ile:** `*this`'in `[=]` ile örtülü olarak yakalanması hâlâ geçerlidir ama artık önerilmiyor (Kısım 5.2); aynı anlam için C++20'den itibaren `[=, this]` yazılır. | n4861 ve n4950 [depr.capture.this]/1, [expr.prim.lambda.capture]/2 ve /7; `[=, this]` "equivalent to [=]" | doğru |
| a6387ef7 | atıf | Cilt I, Kısım 24.4 | 24.4 kopyanın değiştirilememesini anlatıyor | uygun |
| 404d2240 | atıf | Cilt I, Kısım 5.2 | 5.2 "artık önerilmiyor (deprecated)" terimini tanıtıyor | uygun |
| df3fe61b | başlık | 24.3 Yakalama | yakalama ve varsayılan yakalama İngilizceleriyle tanıtılmış, sözlükte 24.3 olarak var | uygun |

## 24.4 Yakalanan değişkeni değiştirmek

`cilt-1-temel/kisim-24-lambda-ifadeleri/24-04-yakalanan-degiskeni-degistirmek.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7f5c9849 | cümle | Kopyalayarak yakaladığınız bir değişkeni lambda gövdesinde değiştiremezsiniz: | [expr.prim.id.unqual]/3 ve Not 3; istisna (`mutable`) hemen ardından veriliyor | doğru |
| e0c9b473 | kod | 2 satır, ilki: `int a = 10;` | [expr.prim.id.unqual]/3: `a` const L-Value; iki derleyicide iki standartla hata | uygun |
| fe6bb299 | cümle | Sebebi, kopyanın kapanış nesnesinin bir veri elemanı olması ve kapanış türünün çağrı operatörünün `const` olmasıdır; kısıtı `mutable` kaldırır: | [expr.prim.lambda.capture]/10 (veri elemanı), n4861 [expr.prim.lambda.closure]/4 ve n4950 /5 (`mutable` yoksa const); C++23'ün açık nesne parametresi istisnası yazılan lambdalara uygulanmaz ve Cilt II 12.1'de | doğru |
| 54832422 | kod | 1 satır, ilki: `auto f = [a]() mutable { ++a; return a; };` | Derlendi; m() == 11, dışarıdaki a == 10 | uygun |
| 8e219524 | cümle | Değişiklik **yalnızca kapanış nesnesindeki kopyayı** etkiler; dışarıdaki `a` değişmez. | [expr.prim.lambda.capture]/11: gövdedeki ad kapanış nesnesinin elemanıdır; test: dışarıdaki `a` değişmedi | doğru |
| 0ee038ad | cümle | Referansla yakalamada `mutable` gerekmez: gövdedeki ad bir kopyayı değil, dışarıdaki değişkenin kendisini gösterir. | [expr.prim.lambda.capture]/11-13: dönüşüm yalnızca kopyalanarak yakalanan için; test: `[&a] { ++a; }` derleniyor | doğru |
| e235a945 | cümle | Mekanizmanın tamamı ve kapanış türünün yapısı: **Cilt II, Kısım 12.1–12.2.** | Yönlendirme; 12.1 anatomi, 12.2 `mutable` ve const | uygun |
| 64a184d0 | atıf | Cilt II, Kısım 12.1 | 12.1 kapanış türünün anatomisi, 12.2 `mutable`; ikisi de konuyu anlatıyor | uygun |
| 011b66e6 | başlık | 24.4 Yakalanan değişkeni değiştirmek | Terimler sözlüğe uyuyor | uygun |

## 24.5 Nereye kadar

`cilt-1-temel/kisim-24-lambda-ifadeleri/24-05-nereye-kadar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d2dd796c | cümle | Bu bölüm lambdayı **kullanmaya** yetecek kadarını verdi. | Kapanış cümlesi | uygun |
| 4d5df1f4 | cümle | Kapanış türünün anatomisi, `operator()`'ın nitelikleri, ilk değerli yakalama (`[x = ifade]`), genelleştirilmiş lambda (`auto` parametreli), özyinelemeli lambda, hemen çağrılan lambda ve `constexpr` lambda: **Cilt II, Kısım 12.** | Sayılan konuların hepsi Cilt II 12.1-12.7'de başlık olarak var | uygun |
| dfadeee5 | atıf | Cilt II, Kısım 12 | Cilt II Kısım 12: 12.1-12.9 listelenen konuları kapsıyor | uygun |
| c1bf23bd | başlık | 24.5 Nereye kadar | Terimler ileri atıfla ve sözlükteki karşılıklarıyla kullanılmış | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 82f7cff3: `static` ve global değişkenler yakalanmaz, doğrudan kullanılır

```cpp
int g = 0;

void dene()
{
    static int s = 0;
    auto f = [=] { ++s; ++g; };      // kopya değil, asıl değişkenler artar
    auto h = [] { ++s; ++g; };
    f(); h();
    auto k = [s] { };      // sentaks hatası
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| d9aa474c | Varsayılan yakalamada yalnızca gövdede gerçekten kullanılan değişkenler örtülü olarak yakalanır. |  eksik |
| b62f471d | **C++20 ile:** `*this`'in `[=]` ile örtülü olarak yakalanması hâlâ geçerlidir ama artık önerilmiyor (Kısım 5.2); aynı anlam için C++20'den itibaren `[=, this]` yazılır. |  doğru |
| f5da0ae1 | Lambda ifadeleri onu tam ihtiyaç duyulduğu yerde yazmayı sağlar. |  uygun |
| 8165503f | Nesne yok olduktan sonra lambda çağrılırsa tanımsız davranıştır (*dangling reference*). |  doğru |
| d0b4d2e8 | C++20'de geri dönüş türü ya da `mutable` (Kısım 24.4) yazılacaksa parantezler zorunludur: `[] -> int { return 1; }` sentaks hatasıdır, `[]() -> int { return 1; }` geçerlidir. |  doğru |
| ab059aef | Lambda ifadesi, derleyiciye **isimsiz bir sınıf yazdırır** ve ondan bir nesne üretir; bunlara **kapanış türü** *(closure type)* ve **kapanış nesnesi** *(closure object)* denir. |  doğru |
| 7a2fbfe2 | Standart Notu — C++20 |  doğru |
| 8e219524 | Değişiklik **yalnızca kapanış nesnesindeki kopyayı** etkiler; dışarıdaki `a` değişmez. |  doğru |
| fe6bb299 | Sebebi, kopyanın kapanış nesnesinin bir veri elemanı olması ve kapanış türünün çağrı operatörünün `const` olmasıdır; kısıtı `mutable` kaldırır: |  doğru |
| 835dabf1 | **C++23 öncesi:** Geri dönüş türü ya da `mutable` yazılacaksa parantezler zorunludur. |  doğru |

10 iddianın 9'unda sorun çıkmadı. d9aa474c eksik: `static` ve global değişkenlerin
yakalanmadığını söylemiyor; ilk denetim aynı eksiği 82f7cff3'e yazmıştı. Kural gereği kalan
12 "doğru" yeniden denetlendi; hepsi doğru çıktı.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-24.md`'deki 13 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
