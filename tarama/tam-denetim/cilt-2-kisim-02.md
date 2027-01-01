# Tam denetim — Cilt II Kısım 2

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-01-02)

`gecisler/cilt-2-ileri/kisim-01-02.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ee13cf25 | cümle | Kısım 1, bir ifadenin kaynağının ne zaman devralınabileceğini değer kategorileri üzerinden tanımladı. | Kısım 1'in özetidir; 1.1.1-1.1.2 bunu anlatıyor | uygun |
| 517b12ef | cümle | Bu bölüm o tanımın sınıflar tarafındaki karşılığını ele alıyor: kaynağı devralan fonksiyonların ne zaman var olduğu, ne zaman bastırıldığı ve hangi koşullarda yerini sessizce kopyalamaya bıraktığı. | Bölüm tanıtımı; 2.1, 2.2 ve 2.7 bu konuları işliyor | uygun |
| 6f656d82 | atıf | Cilt II, Kısım 1 | Cilt II Kısım 1 değer kategorilerini anlatıyor | uygun |

## Kısım 2 — Taşıma Semantiği ve Bildirim Kuralları

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 09c1f6b4 | cümle | Cilt I, Kısım 13'ün devamıdır. | Cilt I Kısım 13: özel üye fonksiyonlar | uygun |
| d6e78ea2 | atıf | Cilt II, Kısım 2 | Kısmın kendi başlığı | uygun |
| bd75e620 | atıf | Cilt I, Kısım 13 | Cilt I Kısım 13 özel üye fonksiyonlar; konu örtüşüyor | uygun |
| 04084351 | başlık | Kısım 2 — Taşıma Semantiği ve Bildirim Kuralları | Başlık içerikle uyuşuyor | uygun |

## 2.1 Üç statü

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-01-uc-statu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f93cb6b3 | cümle | Altı özel üye fonksiyonun her biri, her sınıf için üç statüden **tam olarak birindedir.** | [special]/1: altı özel üye fonksiyon, bildirilmeyenler bazı sınıflar için örtülü bildirilir; [class.default.ctor]/1, [class.copy.ctor]/6, /8, [class.copy.assign]/2, /4, [class.dtor]/2: ya kullanıcı bildirir, ya örtülü bildirilir, ya hiç bildirilmez | doğru |
| 4ef81520 | cümle | **Not Declared.** Fonksiyon yoktur ve *overload resolution*'a hiç katılmaz. | [class.copy.ctor]/8 ve Note 3: bildirilmeyen taşıyan kurucu aday değildir; başka bir kurucu seçilebilir | doğru |
| a73f6414 | cümle | Çağrının sonucunu kalan *overload*'lar belirler: uygun *overload* yoksa, çift anlamlılık varsa ya da seçilen *overload* silinmiş veya erişilemezse çağrı sentaks hatasıdır. | [over.match.general]/3: en iyi uygun aday yoksa ya da tek değilse çağrı, erişilemiyorsa program hatalı biçimlidir; silinmiş fonksiyon için [dcl.fct.def.delete]/2. | doğru |
| e39dc97c | cümle | Örneğin taşıyan kurucu bildirilmemişse X-Value (ör. `std::move(x)`) bir argüman, daha iyi eşleşen başka bir *overload* yoksa, onu kabul eden, silinmemiş ve erişilebilir bir kopyalayan kurucuya gider. | [class.copy.ctor]/8 Note 3; [over.match.general]/3; test: bildirilmemiş taşıyan kurucuda std::move kopyalıyor | doğru |
| 31847ee6 | cümle | **Implicitly Declared.** Kullanıcı bildirmemiştir, derleyici durumdan vazife çıkarıp bildirmiştir. | [special]/1 ve Note 1 | doğru |
| 258be9e7 | cümle | İki alt hâli vardır: *implicitly defaulted* (derleyici gövdesini de yazar) ve *implicitly deleted* (bildirir ama silinmiş olarak; örneğin bir veri elemanı kopyalanamıyorsa). | [class.copy.ctor]/6, /10.1; [dcl.fct.def.default]/5 (tanım odr-use edilince üretilir; metindeki sadeleştirme yanıltmıyor) | doğru |
| cf2b8743 | cümle | **User Declared.** Kullanıcı bizzat bildirmiştir. | [dcl.fct.def.default]/5 'user-declared' kullanımı; CWG3148 tanımı da aynı | doğru |
| 025e3c20 | cümle | Üç alt hâli vardır: **kullanıcının sağladığı** *(user-provided)* (ilk bildiriminde `= default` ya da `= delete` yazılmamıştır), ilk bildiriminde *defaulted* (`= default`), ilk bildiriminde *deleted* (`= delete`). | [dcl.fct.def.default]/5: kullanıcının bildirdiği ve ilk bildiriminde default ya da delete yapılmamış fonksiyon user-provided sayılır; öteki iki hâl bunun tümleyenidir. | doğru |
| d77de35f | cümle | İlkinin gövdesini çoğu zaman kullanıcı yazar; istisnası Kısım 2.4'te. | [dcl.fct.def.default]/5: ilk bildiriminden sonra default yapılan fonksiyon da user-provided sayılır, gövdesini gerçekleme üretir; istisna 2.4'te anlatılıyor. | doğru |
| f3df3368 | cümle | Bu ayrım önemlidir çünkü **Not Declared ile Deleted aynı şey değildir.** | [class.copy.ctor]/8 Note 3 ile [dcl.fct.def.delete]/2 karşılaştırması | doğru |
| 612cb89d | cümle | Silinmiş fonksiyon *overload resolution*'a katılır ve seçilirse hata verir; bildirilmemiş fonksiyon ona hiç girmez, başka bir *overload* seçilebilir. | [dcl.fct.def.delete]/2 ve Note 1: silinmiş fonksiyon seçilirse ill-formed; bildirilmeyen fonksiyon aday değildir. Test: açıkça silinmiş taşıyan kurucu hata veriyor | doğru |
| 3c92088d | cümle | Bir istisna vardır: örtülü bildirilen ya da ilk bildiriminde `= default` yapılan bir taşıyan kurucu ya da taşıyan atama silinmiş olarak tanımlanırsa *overload resolution*'da yok sayılır. | [over.match.funcs.general]/9; [class.copy.ctor]/10 Note 4; [class.copy.assign]/7 Note 6; ilk bildirimden sonra default edilip silinmiş olan ill-formed ([dcl.fct.def.default]/5). Test: iki derleyicide de geçti | doğru |
| f1cfbddc | cümle | Böylece X-Value (ör. `std::move(x)`) argüman, bildirilmemiş durumdaki gibi, aynı koşulla kopyalayan fonksiyona gider. | [over.match.funcs.general]/9 Example 3; [class.copy.ctor]/10 Note 4 | doğru |
| a99d981b | atıf | Cilt II, Kısım 2.4 | 2.4, sınıf dışında default yapılan fonksiyonun kullanıcının sağladığı sayıldığını anlatıyor. | uygun |
| 789ccd5b | başlık | 2.1 Üç statü | Giderildi: 2.1'de "kullanıcının sağladığı (user-provided)" diye tanıtılıyor, 2.4 ve 16.6 aynı karşılığı kullanıyor, sözlükte ilk geçtiği yer Cilt II 2.1. | uygun |

## 2.2 Bildirim baskılama tablosu

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-02-bildirim-baskilama-tablosu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7c9fb4f1 | cümle | Bir özel üye fonksiyonu bildirmek, diğerlerinin statüsünü değiştirir. | Tabloya giriş cümlesi; varsayılan kurucunun ötekileri etkilemediği tablonun ikinci satırında görülüyor | uygun |
| aaa3cdd8 | cümle | Kural seti tek tablodur: | Tabloya giriş; kapsam tam: sütunlar [class.default.ctor]/1, [class.copy.ctor]/6-8, [class.copy.assign]/2-4 ile uyuşuyor | uygun |
| 1c59c557 | tablo | Kullanıcı şunu bildirirse: Hiçbir şey; Varsayılan ktor: implicit; Kopyalayan ktor: implicit; Kopyalayan atama: implicit; Taşıyan ktor: implicit; Taşıyan atama: implicit | [class.default.ctor]/1; [class.copy.ctor]/6, /8; [class.copy.assign]/2, /4 | doğru |
| f277ccdd | tablo | Kullanıcı şunu bildirirse: Varsayılan kurucu; Varsayılan ktor: user; Kopyalayan ktor: implicit; Kopyalayan atama: implicit; Taşıyan ktor: implicit; Taşıyan atama: implicit | [class.copy.ctor]/6, /8 ve [class.copy.assign]/2, /4 varsayılan kurucuyu koşul saymıyor | doğru |
| f99e61c2 | tablo | Kullanıcı şunu bildirirse: **Sonlandırıcı**; Varsayılan ktor: implicit; Kopyalayan ktor: implicit\*; Kopyalayan atama: implicit\*; Taşıyan ktor: **not declared**; Taşıyan atama: **not declared** | [class.copy.ctor]/6, /8.4; [class.copy.assign]/2, /4.4; [depr.impldec]/1 | doğru |
| 17ebc48f | tablo | Kullanıcı şunu bildirirse: **Kopyalayan kurucu**; Varsayılan ktor: **not declared**; Kopyalayan ktor: user; Kopyalayan atama: implicit\*; Taşıyan ktor: **not declared**; Taşıyan atama: **not declared** | [class.default.ctor]/1 (kopyalayan kurucu da kurucudur); [class.copy.ctor]/8.1; [class.copy.assign]/2, /4.1; [depr.impldec]/1; test edildi | doğru |
| 542e98ef | tablo | Kullanıcı şunu bildirirse: **Kopyalayan atama**; Varsayılan ktor: implicit; Kopyalayan ktor: implicit\*; Kopyalayan atama: user; Taşıyan ktor: **not declared**; Taşıyan atama: **not declared** | [class.copy.ctor]/6, /8.2; [class.copy.assign]/4.3; [depr.impldec]/1 | doğru |
| c78a0f9c | tablo | Kullanıcı şunu bildirirse: **Taşıyan kurucu**; Varsayılan ktor: **not declared**; Kopyalayan ktor: **deleted**; Kopyalayan atama: **deleted**; Taşıyan ktor: user; Taşıyan atama: **not declared** | [class.default.ctor]/1; [class.copy.ctor]/6; [class.copy.assign]/2, /4.2; test edildi | doğru |
| 858352b4 | tablo | Kullanıcı şunu bildirirse: **Taşıyan atama**; Varsayılan ktor: implicit; Kopyalayan ktor: **deleted**; Kopyalayan atama: **deleted**; Taşıyan ktor: **not declared**; Taşıyan atama: user | [class.default.ctor]/1; [class.copy.ctor]/6, /8.3; [class.copy.assign]/2; test edildi | doğru |
| a429e6ed | tablo | Kullanıcı şunu bildirirse: Herhangi bir kurucu; Varsayılan ktor: **not declared**; Kopyalayan ktor: —; Kopyalayan atama: —; Taşıyan ktor: —; Taşıyan atama: — | [class.default.ctor]/1; CWG2871 (DR, Haziran 2024) kurucu şablonlarını da sayar, satırla uyuşuyor | doğru |
| 6c7b12fe | cümle | \* Bildirilir ama bu kullanım artık önerilmiyor *(deprecated)*. | [class.copy.ctor]/6, [class.copy.assign]/2, [depr.impldec]/1 | doğru |
| 245f5b5e | cümle | Tablodan çıkan üç sonuç: | Üç sonuç sayılıyor | uygun |
| b3aaf32b | cümle | **Sonlandırıcı işlev yazmak taşımayı öldürür.** Sırf günlükleme eklemek için boş bir sonlandırıcı işlev yazdığınızda, taşıyan fonksiyonlar örtülü bildirilmez: sınıfınız kopyalanabiliyorsa taşınması beklenen yerlerde kopyalanmaya başlar, kopyalanamıyorsa (ör. `std::unique_ptr` üyesi varsa) `std::move` ile kurulması sentaks hatası olur (Kısım 2.1). | [class.copy.ctor]/8.4, [class.copy.assign]/4.4; Note 3; unique_ptr üyesinde kopyalayan kurucu /10.1 ile silinir. Test: sonlandırıcılı sınıf kopyalandı, unique_ptr'li olanda is_move_constructible yanlış | doğru |
| 8b7a48b2 | cümle | Kopyalamaya düşen kod geçerlidir; standart, gerçeklemenin bunu bildirmesini istemez; performans kaybı sessizce oluşabilir. | [intro.compliance.general]/1, /2.3: bildirim zorunluluğu yalnızca kural ihlalindedir; kod geçerli | doğru |
| 84a1aae2 | cümle | Bu, *Big-Five* kuralının asıl teknik gerekçesidir. | Yazar yorumu; Cilt I 13.8'deki 'teknik sebep' ile uyumlu, standarda mal edilmiyor | uygun |
| df3ac5d3 | cümle | **Taşıma fonksiyonu yazmak kopyalamayı siler.** Yalnızca taşıyan kurucu yazarsanız sınıf kopyalanamaz hâle gelir. | [class.copy.ctor]/6; [class.copy.assign]/2; test edildi | doğru |
| 93571b30 | cümle | Bunu isteyerek yapıyorsanız sorun yok; istemeden yaptıysanız sürpriz olur. | Öğüt | uygun |
| c1196bc9 | cümle | **Herhangi bir kurucu işlev yazmak varsayılan kurucu işlevi kaldırır.** Tek parametreli bir dönüştüren kurucu işlev yazmak bile yeterlidir. | [class.default.ctor]/1; test: D6(int) varsayılan kurulamıyor | doğru |
| 506d21f0 | atıf | Cilt II, Kısım 2.1 | 2.1 bildirilmemiş taşıyan kurucunun sonucunu anlatıyor | uygun |
| 082b6a5e | başlık | 2.2 Bildirim baskılama tablosu; tablo: Kullanıcı şunu bildirirse / Varsayılan ktor / Kopyalayan ktor / Kopyalayan atama / Taşıyan ktor / Taşıyan atama | Başlık ve sütunlar içerikle uyuşuyor | uygun |

## 2.3 Kopyalanabilirlik ve taşınabilirlik tasarımı

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-03-kopyalanabilirlik-ve-tasinabilirlik-tasarimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 84d860cc | cümle | Tablodan iki yaygın tasarım doğrudan okunur. | Giriş | uygun |
| e3ae5194 | cümle | **Ne kopyalanabilir ne taşınabilir:** | Ara başlık | uygun |
| aded9e6a | kod | 5 satır, ilki: `class Myclass {` | İki derleyiciyle derlendi; [class.copy.ctor]/8.1 ile ne kopyalanır ne taşınır | uygun |
| 0939eeea | cümle | Kopyalayan fonksiyonları bildirmek taşıyanları *not declared* yapar; ayrıca silmeye gerek yoktur. | [class.copy.ctor]/8.1-8.2; [class.copy.assign]/4.1, /4.3; test edildi | doğru |
| c56e9a13 | cümle | `std::mutex` bu gruptadır. | [thread.mutex.class] özeti: kopyalayan kurucu ve atama = delete, taşıyan yok | doğru |
| a810ff3f | cümle | **Kopyalanamaz ama taşınabilir.** Böyle türlere *move-only*, yani yalnızca taşınabilir tür denir. | [dcl.fct.def.delete]/3 Example 3 'move-only' terimini kullanıyor | doğru |
| e2525c08 | cümle | `std::unique_ptr`, `std::thread` ve `std::unique_lock` *move-only*'dir. | [unique.ptr.single.general], [thread.thread.class.general], [thread.lock.unique.general] özetleri; type_traits ile sınandı | doğru |
| 3fac07d9 | kod | 8 satır, ilki: `class Baglanti {` | İki derleyiciyle derlendi; [dcl.fct.def.delete]/3 Example 3'ün benzeri | uygun |
| 6e47b9bb | cümle | Taşıyan fonksiyonları bildirmek kopyalayanları zaten siler. | [class.copy.ctor]/6; [class.copy.assign]/2 | doğru |
| 42d5be4c | cümle | Yine de `= delete` satırlarını yazmak, kopyalamanın bilerek kapatıldığını okura gösterir. | Üslup öğüdü | uygun |
| c0d06636 | cümle | *Move-only* bir nesne, değerle alan bir fonksiyona ancak taşınarak ya da orada oluşturularak verilebilir: | [expr.call]/6, [dcl.init.general]/16.6.1-16.6.2 | doğru |
| 897d8675 | kod | 8 satır, ilki: `void kullan(Baglanti);` | Derlendi; tek hata beklendiği gibi kullan(b) satırında | uygun |
| ba6a536b | cümle | Kaplar *move-only* elemanlarla kullanılabilir; yalnızca kopyalama gerektiren işlemler yapılamaz. | [container.alloc.reqmts]: her işlem kendi MoveInsertable ya da CopyInsertable koşulunu koyar; [vector.capacity]/3, [vector.modifiers] | doğru |
| 12d85c48 | cümle | Bunlardan biri `std::initializer_list` ile kurmaktır: listedeki elemanlar `const` olduğu için kap onları taşıyamaz, kopyalaması gerekir. | [dcl.init.list]/5: dizi 'const E' elemanlıdır; [support.initlist]; [sequence.reqmts] X(il) | doğru |
| 8cc80d99 | cümle | Elemanlar tek tek eklenir: | Örneğe giriş | uygun |
| 2079aa73 | kod | 4 satır, ilki: `std::vector<std::unique_ptr<int>> v;  // v{std::make_unique<int>(1)} derlenemezdi` | İki derleyiciyle derlendi; taşınan unique_ptr boş kalır ([unique.ptr.single.ctor]) | uygun |
| ac43567d | cümle | `std::sort`, `std::unique`, `std::remove` ve `std::remove_if` elemanları taşıyarak çalışır, bu yüzden *move-only* elemanlarla da kullanılabilir. | [sort]/2: MoveConstructible, MoveAssignable, ValueSwappable; [alg.unique]/2, [alg.remove]/2: MoveAssignable. unique_ptr'li vector ile dördü de derlendi | doğru |
| 91d3f691 | cümle | Son üçünün aralığın sonunda bıraktığı elemanların kaynağı devralınmış olabilir (Kısım 2.5). | [alg.remove]/7 Note 1; [alg.unique]/2-3 yalnızca MoveAssignable istediği için aynısı geçerli | doğru |
| c84b27dd | atıf | Cilt II, Kısım 2.5 | 2.5 remove sonrası elemanlardan söz ediyor | uygun |
| 27426822 | başlık | 2.3 Kopyalanabilirlik ve taşınabilirlik tasarımı | move-only sözlükte; ilk geçtiği yerde açıklanmış | uygun |

## 2.4 `= default`'un yeri önemlidir

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-04-default-un-yeri-onemlidir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8d4551af | cümle | Özel üye fonksiyonların bazıları **trivial**'dır. | [class.default.ctor]/3, [class.copy.ctor]/11, [class.copy.assign]/9 ve [class.dtor]/8 trivial olma koşullarını ayrı ayrı tanımlar. | doğru |
| 54347992 | cümle | Bir fonksiyonun *trivial* olabilmesi için kendisi kullanıcının sağladığı bir fonksiyon olmamalı, taban sınıflar ve sınıf türünden (ya da böyle bir türün dizisi olan) statik olmayan veri elemanları için seçilen fonksiyonlar da *trivial* olmalıdır. | [class.default.ctor]/3, [class.copy.ctor]/11, [class.copy.assign]/9, [class.dtor]/8: user-provided olmama, taban sınıf ve sınıf türünden (ya da dizisi) eleman koşulları aynen var. Dizi elemanlı örnek iki derleyicide static_assert ile sınandı. | doğru |
| d7447340 | cümle | Başka koşullar da vardır; örneğin sanal fonksiyonu olan bir sınıfın kurucuları *trivial* olamaz. | [class.default.ctor]/3.1 ve [class.copy.ctor]/11.1: sınıfın sanal fonksiyonu olmamalıdır; iki derleyicide static_assert ile sınandı. | doğru |
| 5e4cf25e | cümle | `= default`'u sınıf tanımı içinde, fonksiyonun **ilk bildiriminde** yazarsanız fonksiyon kullanıcının sağladığı sayılmaz; öteki koşullar da sağlanıyorsa *trivial* olur. | [dcl.fct.def.default]/5 (ilk bildirimde default yapılan user-provided değildir) ve [class.default.ctor]/3, [class.copy.ctor]/11. | doğru |
| b5d2cdc6 | cümle | Sınıf dışında yazarsanız kullanıcının sağladığı sayılır ve *trivial* olamaz. | [dcl.fct.def.default]/5: ilk bildiriminden sonra default yapılan fonksiyon user-provided'dır; user-provided fonksiyon trivial olamaz. B örneği iki derleyicide sınandı. | doğru |
| db673721 | kod | 3 satır, ilki: `class A { public: A() = default; };        // trivial kalır` | static_assert ile iki derleyicide sınandı | uygun |
| 1078a0ca | cümle | Fark, özellik sorgularına ve dolayısıyla kütüphanelerin seçtiği kod yollarına yansır. | Genel gözlem | uygun |
| 149e5d13 | cümle | Örnekteki fark varsayılan kurucudadır: `std::is_trivially_default_constructible_v<A>` doğru, `std::is_trivially_default_constructible_v<B>` yanlıştır. | [meta.unary.prop], [class.default.ctor]/3; static_assert ile sınandı | doğru |
| 3c641ab2 | cümle | `std::is_trivially_copyable` ise varsayılan kurucuya bakmaz; kopyalayan ya da taşıyan fonksiyonlardan biri veya sonlandırıcı sınıf dışında `= default` yapıldığında yanlış olur. | [class.prop]/1; [class.copy.ctor]/11, [class.copy.assign]/9, [class.dtor]/8; static_assert ile sınandı | doğru |
| 0d0f95d5 | cümle | Görünürde aynı olan iki yazımın farklı sonuç vermesi, şablon kodu yazarken karşınıza çıkar. | Yorum | uygun |
| 6d44284b | başlık | 2.4 `= default`'un yeri önemlidir | Giderildi: trivial 2.4'ün ilk paragrafında koşullarıyla tanıtılıyor ve sözlükte var (Cilt II 2.4). Daha önce geçtiği 1.1.5'te 3.3'e ileri atıf var. | uygun |

## 2.5 Kaynağı devralınmış nesnenin durumu

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-05-kaynagi-devralinmis-nesnenin-durumu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6f5c9d8f | cümle | Standart kütüphane türleri için verilen garanti, aksi belirtilmedikçe, **geçerli ama belirtilmemiş bir durumdur.** | [lib.types.movedfrom]/1 | doğru |
| 9f54e0bc | cümle | Bazı türlerde durum belirtilmiştir; örneğin başka bir nesneye taşınmış `std::unique_ptr` boştur. | [unique.ptr.single.ctor] ve [unique.ptr.single.asgn]/4 son koşulu: u.get() == nullptr (kendisine atama dışında) | doğru |
| f2b357e2 | cümle | Geçerli ama belirtilmemiş durumun pratik karşılığı üç maddedir. | Listeye giriş | uygun |
| 49847f69 | cümle | Nesnenin sonlandırıcı işlevi güvenle çalışır. | [defns.valid]: değişmezler sağlanır, işlemler tür için belirtildiği gibi davranır; [utility.arg.requirements] Cpp17Destructible | doğru |
| 69c539a4 | cümle | Tür atamayı destekliyorsa nesneye yeni bir değer atayabilirsiniz. | [defns.valid]; [utility.arg.requirements] Tablo 31, 33 notları | doğru |
| 73d7bc8e | cümle | Ön koşulu olmayan işlemler (bir `std::vector` için `size()`, `empty()`, `clear()`) çağrılabilir ve türü için belirtildiği gibi davranır; ön koşulu nesnenin değerine bağlı işlemlerden (`front()`, `pop_back()`) önce ise bu koşul denetlenmelidir. | [defns.valid] Example 1 (vector: empty koşulsuz, front ancak boş değilse) | doğru |
| c5ac1ffe | kod | 5 satır, ilki: `std::string s(10000, 'A');` | [string.cons]/3: str geçerli ama belirtilmemiş durumda kalır; yorumlar doğru, derlendi | uygun |
| 98e3d97e | cümle | Aynı durum, elemanları taşıyarak kaydıran algoritmaların geride bıraktığı elemanlar için de geçerlidir; örneğin `std::remove` sonrasında aralığın sonundakiler (Cilt I Kısım 23.7). | [alg.remove]/7 Note 1 | doğru |
| 8eb00266 | cümle | Kendi sınıfınızı yazarken aynı garantiyi vermeniz beklenir. | Uzlaşı/öğüt; standart kullanıcı türünden yalnızca kullanan bileşenin koşullarını ister ([utility.arg.requirements] Tablo 31 Note 1), metin zorunluluk ileri sürmüyor | uygun |
| f60d2aeb | cümle | "Kaynağı bırak" adımını atlamak yalnızca çift serbest bırakma sorunu değil, bu sözleşmenin de ihlalidir. | Öğüt | uygun |
| 2eb75812 | cümle | Üçüncü parti kütüphaneler bu garantiyi vermek zorunda değildir. | [lib.types.movedfrom]/1 yalnızca standart kütüphane türlerini kapsar | doğru |
| f34fd54c | cümle | Bir nesneyi taşıyarak kendisine atamaya ***self-move assignment*** denir. | Terim tanımı; [lib.types.movedfrom]/2, LWG2839 aynı kavram | uygun |
| a7614466 | cümle | Açıkça `v = std::move(v);` yazılması enderdir; çoğu zaman iki indis ya da iki referans aynı nesneyi gösterdiğinde ortaya çıkar: | Gözlem | uygun |
| 8815cf31 | kod | 4 satır, ilki: `void tasi(std::vector<std::string>& v, std::size_t hedef, std::size_t kaynak)` | Derlendi; hedef == kaynak ise iki yan aynı nesne | uygun |
| 5123b0d2 | cümle | Standart kütüphane türlerinde sonuç yine, aksi belirtilmedikçe, geçerli ama belirtilmemiş bir durumdur: program bozulmaz, ama nesnenin eski değerini koruduğuna güvenilemez. | [lib.types.movedfrom]/2; [res.on.arguments]/1.3; [container.alloc.reqmts]/28: a = rv son koşulu aynı nesneyi dışlar | doğru |
| 0238a067 | cümle | `std::unique_ptr` için aksi belirtilmiştir; eski değerini korur. | [unique.ptr.single.asgn]/4 (LWG3455): kendisine atanırsa u.get() değişmez; test: değer korundu | doğru |
| 54c299ee | cümle | Kendi sınıfınızda bu durumu siz düşünmelisiniz. | Öğüt | uygun |
| c5414af5 | cümle | Taşıyan atama fonksiyonu önce kendi kaynağını geri verip sonra ötekininkini alıyorsa, iki nesne aynı olduğunda az önce geri verdiği kaynağı yeniden sahiplenir. | Mantıksal sonuç; aynı nesnede other.p, az önce silinmiş p'dir; yeniden silmek tanımsız ([expr.delete]/2) | doğru |
| af415f28 | cümle | Kısım 2.9'daki `if (this != &other)` denetimi bunu önler. | 2.9'daki örnek bu denetimi içeriyor | uygun |
| 78cc8ef9 | not | Standart Notu — C++23 | LWG2839 C++23'e girdi (Kasım 2020); N4861 [lib.types.movedfrom] tek paragraf, N4950'de /2 ve [res.on.arguments]/1.3 istisnası var; kutunun üç bölümü de denetlendi | doğru |
| 55c221ed | cümle | **C++23 öncesi:** Kütüphane, R-Value referansa bağlanan bir argümana başka yoldan erişilmediğini varsayabilirdi; taşıyan atama için bir istisna yazılmamıştı. | N4861 [res.on.arguments]/1.3: 'unique reference' varsayımı, istisnasız | doğru |
| 7b976780 | cümle | **C++23 ile:** Taşıyan atamaya verilen argümanın nesnenin kendisi olabileceği ve nesnenin, aksi belirtilmedikçe, geçerli ama belirtilmemiş bir durumda kalacağı açıkça söylenir. | N4950 [res.on.arguments]/1.3 ve [lib.types.movedfrom]/2 | doğru |
| 351b3af1 | cümle | **Neden değişti:** Daha önceki bir düzeltme bu durumu yalnızca taşınarak atanabilme koşulunu sağladığı belirtilen türler için çözmüştü; öteki kütüphane türleri açıkta kalmıştı (LWG 2839). | LWG2839 tartışması: LWG2468'in çözümü yalnızca MoveAssignable sağladığı açıkça belirtilen türlere yarıyordu | doğru |
| f3bd9422 | atıf | Cilt I, Kısım 23.7 | Cilt I 23.7 remove'un mantıksal sonunu anlatıyor ve buraya atıf veriyor | uygun |
| 68533efa | atıf | Cilt II, Kısım 2.9 | 2.9'daki örnekte this != &other denetimi var | uygun |
| dda1a06f | başlık | 2.5 Kaynağı devralınmış nesnenin durumu; *Self-move assignment* | Terimler sözlükle uyumlu | uygun |

## 2.6 `noexcept` ve taşıma

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-06-noexcept-ve-tasima.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4feb3ae4 | cümle | `std::vector` kapasitesini artırırken yeni bir alan ayırır ve mevcut öğeleri oraya aktarır. | [vector.capacity]/4, /7; [vector.modifiers]/2 | doğru |
| 629ee628 | cümle | Aktarım sırasında bir hata oluşursa vektörün eski hâlini bozmamış olması gerekir; bu **güçlü garanti** demektir (Kısım 13.1). | [vector.capacity]/4, /16; [vector.modifiers]/2. Kapsam (ortaya ekleme ve CopyInsertable olmayan türler dışarıda) aynı bölümde iki paragraf sonra daraltılıyor | doğru |
| 262aa822 | cümle | Kopyalama bu garantiyi sağlar: kaynak nesneler yerinde durur, kopya başarısız olursa eskisi hâlâ sağlamdır. | [vector.capacity]/4: CopyInsertable türde hata olursa etki yok | doğru |
| af106a05 | cümle | Taşıma sağlamaz: kaynak nesneler artık boşaltılmıştır, geri dönüş yoktur. | [vector.capacity]/4, [vector.modifiers]/2: kopyalanamayan türün taşıyan kurucusu hata gönderirse garanti yok | doğru |
| f77e120f | cümle | Bu yüzden `reserve` ve tek öğeyi sona ekleme (`push_back`, `emplace_back`) gibi güçlü garanti veren işlemlerde yer değiştirirken `std::vector`, tür kopyalanabiliyorsa taşıyan kurucuyu **yalnızca `noexcept` ise** kullanır; değilse kopyalar. | [vector.capacity]/4, [vector.modifiers]/2 garantisinin sonucu: kopyalanabilen türde hata gönderebilen taşıma kullanılamaz; [forward] move_if_noexcept; LWG2158 aynı seçim koşulunu anlatıyor. Test: reserve kopyaladı / taşıdı | doğru |
| 91f1d8c4 | cümle | Tür kopyalanamıyorsa hata gönderebilen taşıyan kurucuyu da kullanır, ama o durumda güçlü garanti yoktur (Kısım 13.1). | [vector.capacity]/4; [vector.modifiers]/2 son cümle: etkiler belirtilmemiş | doğru |
| 8fe47f88 | kod | 7 satır, ilki: `class Yazi {` | Derlendi; yorum f77e120f ile aynı dayanağa sahip | uygun |
| 89f3186f | cümle | **Taşıyan fonksiyonlarınızı `noexcept` yazın.** Taşıyan kurucu `noexcept` değilse, kopyalanabilen türlerde, güçlü garanti isteyen yerlerde (`std::vector`'ün `reserve`'ü ve tek öğeyi sona eklemesi gibi) yer değiştirirken var olan öğeler için taşıma kullanılmaz ve kazanç kaybolur; kod yine de geçerlidir ve standart, gerçeklemenin bunu bildirmesini istemez. | [vector.capacity]/4, [vector.modifiers]/2, [intro.compliance.general]/2; test edildi | doğru |
| 220440fd | cümle | `return`, atama ve `std::swap` ise taşıma yaptıklarında taşıyan fonksiyonu `noexcept`'ten bağımsız olarak kullanır. | [over.match.best.general] seçimde hata belirtimine bakmaz; [utility.swap]/1-4: noexcept yalnızca swap'ın kendi belirtimini etkiler | doğru |
| 471c0e02 | cümle | Örtülü bildirilen ya da ilk bildiriminde `= default` yapılan taşıyan fonksiyonlarda `noexcept` yazılmamışsa kendiliğinden belirlenir: fonksiyonun çağırdığı üye ve taban işlemleri `noexcept` ise fonksiyon da `noexcept`'tir. | [except.spec]/7 (kurucu) ve /9 (atama); [dcl.fct.def.default]; static_assert ile sınandı | doğru |
| 07ce30ff | cümle | Taşıyan fonksiyon çoğu zaman kaynak ayırmaz, yalnızca gösterici aktarır; böyle bir fonksiyonun `noexcept` olmaması için bir sebep yoktur. | Öğüt; 'çoğu zaman' kaydı var | uygun |
| 31cf55d6 | cümle | Bu her tür için geçerli değildir: standart kütüphanede bile `std::deque`'in taşıyan kurucusunun `noexcept` olması garanti edilmez. | [deque.overview] özeti: deque(deque&&); noexcept yok | doğru |
| f52ddc90 | atıf | Cilt II, Kısım 13.1 | 13.1 güçlü garantiyi tanımlıyor ve bu vector örneğine geri dönüyor | uygun |
| 1a75047a | başlık | 2.6 `noexcept` ve taşıma | Başlık içerikle uyuşuyor | uygun |

## 2.7 Ucuz yolun sessizce kapandığı iki senaryo

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-07-tasimanin-sessizce-devre-disi-kaldigi-iki-senaryo.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8ce39fce | cümle | Cilt I, Kısım 13.12'deki iki kuralın sebebi burada. | Cilt I 13.12'de iki kural da var (std::move ile dönüş, const dönüş türü) | uygun |
| 87531465 | cümle | İkisinde de daha ucuz bir yol kapanır: ilkinde *overload resolution* taşıyan fonksiyonu **seçemez** ve kopyalayan fonksiyona düşer; ikincisinde taşıyan kurucu çağrılır, ama eliminasyon yapılamaz. | [over.match.viable], [dcl.init.ref]/5: const R-Value T&&'ye bağlanamaz; [class.copy.elision]/1.1: operand bir ad olmalı | doğru |
| c3565602 | cümle | İlk durumda, argümanı kabul eden, silinmemiş ve erişilebilir bir kopyalayan fonksiyon varsa kod geçerlidir; aksi hâlde sentaks hatasıdır (Kısım 2.1). | [over.match.general]/3; [dcl.fct.def.delete]/2 | doğru |
| eeb5fe44 | cümle | Kod geçerliyse, iki durumda da standart, gerçeklemenin daha ucuz yolun kapandığını bildirmesini istemez. | [intro.compliance.general]/1-2 | doğru |
| 77e8e18c | cümle | **Geri dönüş türünün `const T` olması.** | Ara başlık | uygun |
| 9d6d7573 | kod | 3 satır, ilki: `const Myclass foo(int x);` | Derlendi; benzer sınıfla çalıştırıldı, kopyalayan atama çağrıldı | uygun |
| 60d92f92 | cümle | Taşıyan fonksiyonun parametresi `T&&`'dir ve `const T` bu türe bağlanamaz. | [dcl.init.ref]/5; [over.ics.ref]: niteliği düşüren bağlama yok (olağan T&& imzası için) | doğru |
| 89cc02bd | cümle | *Overload resolution* `const T&` parametreli kopyalayan fonksiyonu seçer. | [class.copy.assign]/1; [over.match.best]; test edildi | doğru |
| 0d6d6ad8 | cümle | Sınıf türünden geri dönüş değerlerini `const` yapmayın. | Öğüt | uygun |
| 7f29f595 | cümle | **`return` ifadesinde `std::move` çağırmak.** | Ara başlık | uygun |
| 21bd2018 | kod | 5 satır, ilki: `Myclass bar(int x)` | Derlendi; 'yapmayın' diye işaretli | uygun |
| bab63ac2 | cümle | Buna **pessimizing move** denir. | Kalıbın adı; sözlükle uyumlu (çevrilmedi, Cilt II 2.7), ilk geçtiği yerde kalın. | uygun |
| 0ad8f0cd | cümle | `std::move` olmasaydı derleyici kopyalamayı tamamen eleyebilirdi; `std::move` yazdığınız için eleme yapılamaz ve taşıyan kurucu işlev çağrılır. | [class.copy.elision]/1.1; [dcl.init.general]/16.6.2; test (eleme açık, iki derleyici): return x'te 0 taşıma, return std::move(x)'te 1 taşıma | doğru |
| 9f447db4 | cümle | Taşıma çoğu zaman kopyalamadan ucuzdur, ama **hiç işlem yapmamak** ikisinden de ucuzdur. | Genel maliyet yorumu, "çoğu zaman" ile sınırlı; standarda mal edilmiyor, Cilt I 13.12 ile tutarlı. | uygun |
| 1337eab0 | cümle | Eliminasyonun neden mümkün olduğu ve hangi durumlarda garanti edildiği Kısım 3'te. | Kısım 3 (3.2-3.5) bunları anlatıyor | uygun |
| 927611f5 | atıf | Cilt I, Kısım 13.12 | Cilt I 13.12'de iki kural da anlatılıyor | uygun |
| 4e153407 | atıf | Cilt II, Kısım 2.1 | 2.1 kopyalayana düşme koşullarını anlatıyor | uygun |
| 7d414b72 | atıf | Cilt II, Kısım 3 | Kısım 3 eliminasyonu anlatıyor | uygun |
| 5b83ccee | başlık | 2.7 Ucuz yolun sessizce kapandığı iki senaryo | Başlık iki senaryoyu da kapsıyor (const dönüşte taşıma, return std::move ile eliminasyon kapanır); terimler sözlükle uyumlu, eski başlığa kalan atıf yok. | uygun |

## 2.8 Copy-and-Swap deyimi

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-08-copy-and-swap-deyimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fa3326ea | cümle | Kopyalayan atama fonksiyonunun iki zor tarafı vardır: *self-assignment* denetimi ve işlem ortasında hata oluşursa nesnenin tutarsız kalması. | Tasarım gözlemi | uygun |
| 0634234f | cümle | Deyim ikisini birden çözer. | Giriş | uygun |
| 57211594 | cümle | Atama fonksiyonu parametresini **değerle** alır, böylece kopya zaten oluşmuştur; sonra `swap` ile içerikler değiştirilir. | [expr.call]/6: parametre çağrıda argümandan ilk değer alır; [class.copy.assign]/1 (X türünden parametre de olur) | doğru |
| 310cd507 | kod | 13 satır, ilki: `class Yazi {` | İki derleyiciyle derlendi; benzeri çalıştırıldı, kendine atama ve taşıma doğru | uygun |
| dd37655f | cümle | Kazançları: *self-assignment* denetimi gerekmez, çünkü işlem ayrı bir parametre nesnesi üzerinden yürür. | Parametre ayrı nesnedir ([expr.call]/6); test: q = q sorunsuz | doğru |
| c459d2c5 | cümle | Güçlü garanti sağlanır, çünkü kopyalama sırasında hata olursa `*this`'e henüz dokunulmamıştır. | [expr.call]/6-7: parametre gövdeye girilmeden kurulur; swap noexcept | doğru |
| 44c04cb4 | cümle | Ve tek bir fonksiyon hem kopyalayan hem taşıyan atama görevini görür; argüman L-Value ise parametre kopyalayan, const olmayan bir X-Value ise (ör. `std::move(t)`) taşıyan kurucuyla kurulur; PR-Value'da parametre doğrudan kurulur (Kısım 3.3). | [dcl.init.general]/16.6.1-16.6.2; [over.match.ctor]; test edildi | doğru |
| dd2605f5 | cümle | X-Value'nun taşınabilmesi için taşıyan kurucu ayrıca yazılmalıdır: `operator=(Yazi)` standarda göre bir kopyalayan atama fonksiyonudur ve kullanıcı bildirdiği için taşıyan kurucu örtülü olarak bildirilmez (Kısım 2.2). | [class.copy.assign]/1: X türünden parametre alan operator= kopyalayan atamadır; [class.copy.ctor]/8.2 | doğru |
| 69a3d24f | cümle | Bedeli, taşıyan atamanın elle yazılmış hâline göre bir miktar daha pahalı olmasıdır. | Başarım yorumu; standart iddiası değil | uygun |
| 3c8998eb | cümle | Sıcak yollarda ikisini ayrı yazmak tercih edilebilir. | Öğüt | uygun |
| 0bfe19f7 | atıf | Cilt II, Kısım 3.3 | 3.3 PR-Value'nun parametreyi doğrudan kurmasını anlatıyor | uygun |
| 45feb195 | atıf | Cilt II, Kısım 2.2 | 2.2 tablosunda kopyalayan atama satırı bunu gösteriyor | uygun |
| a10be1ba | başlık | 2.8 Copy-and-Swap deyimi | Deyimin adı; Cilt II 14.1 tablosunda da aynı | uygun |

## 2.9 `std::exchange`

`cilt-2-ileri/kisim-02-tasima-semantigi-ve-bildirim-kurallari/02-09-std-exchange.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 011abfed | cümle | **`std::exchange(x, yeni)`, `x`'e yeni değeri atar ve `x`'in eski değerini döndürür** (`<utility>`, C++14). | [utility.exchange]/1; N4140'ta var, N3337 [utility]'de yok | doğru |
| f9cde20a | cümle | Eski değer `x`'ten `std::move` ile alınır; türün taşıyan kurucu işlevi varsa eski değer kopyalanmaz. | [utility.exchange]/1: T old_val = std::move(obj); dönüşte örtülü taşıma ya da NRVO | doğru |
| 2225ef18 | cümle | Asıl kullanım yeri taşıyan fonksiyonlardır. | Gözlem | uygun |
| fe4dc045 | cümle | Taşımanın iki adımı, kaynağı almak ve kaynağı devralınmış nesneyi güvenli bir duruma getirmek (Cilt I, Kısım 13.7), tek ifadede birleşir: | Cilt I 13.7'deki iki adım; [utility.exchange]/1 | doğru |
| 09f92988 | kod | 15 satır, ilki: `class Yazi {` | İki derleyiciyle derlendi; mantığı doğru | uygun |
| 626eaa81 | cümle | `if (this != &other)` denetimi *self-move assignment* içindir (Kısım 2.5). | 2.5 bu durumu anlatıyor | uygun |
| e924837d | cümle | `p{std::move(other.p)}` aynı işi görmez: göstericiler ve aritmetik türler için taşıma kopyalamadır, `other.p` eski değerinde kalır ve bellek iki kez serbest bırakılır. | [dcl.init.general]/16.9: skalerde değer kopyalanır; ikinci delete tanımsız davranış ([expr.delete]/2) | doğru |
| 62be7d03 | cümle | Eski değer hem okunacak hem değiştirilecekse geçici bir değişken yazmaktan kurtarır: | Örneğe giriş | uygun |
| 8bff1377 | kod | 10 satır, ilki: `bool degisti = true;` | Çalıştırıldı: 'kaydedildi', eski 3 elemanlı, v boş, 0 1 1 2 3 5 8 13 | uygun |
| a3caaf94 | cümle | İkinci argümana `{}` yazılabilir, çünkü bu parametrenin türü çıkarılamadığında varsayılan olarak birinci argümanın türü kullanılır. | [utility.exchange]: template<class T, class U = T>; [temp.deduct.call]/1: {} çıkarım yapmaz | doğru |
| cc5ad7bb | cümle | C++20'den itibaren `constexpr`'dır. | N4861'de constexpr var, N4659'da yok | doğru |
| 048b7e93 | cümle | C++23'ten itibaren, türün taşınarak kurulması ve yeni değerin atanması hata göndermiyorsa `noexcept`'tir. | N4950 [utility.exchange]/2; N4861'de noexcept yok (P2401R0) | doğru |
| 3c4be6da | cümle | `std::exchange` atomik değildir; aynı değişkene birden çok iş parçacığı erişiyorsa `std::atomic`'in `exchange` üye fonksiyonu kullanılır (Kısım 15.8). | [utility.exchange]/1 düz okuma ve yazmadır; [intro.races]; [atomics.types.operations] exchange | doğru |
| 2408e640 | atıf | Cilt I, Kısım 13.7 | Cilt I 13.7 iki adımı anlatıyor ve buraya atıf veriyor | uygun |
| 1dba0667 | atıf | Cilt II, Kısım 2.5 | 2.5'te self-move assignment alt başlığı var | uygun |
| 4eb326b5 | atıf | Cilt II, Kısım 15.8 | 15.8 exchange'i std::atomic'in temel işlemleri arasında sayıyor | uygun |
| 77a1dbc0 | başlık | 2.9 `std::exchange`; Başka kullanımlar | Başlıklar içerikle uyuşuyor | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 75886ff7: sınıf dışındaki `= default` da user-provided'dır

```cpp
#include <type_traits>

struct Icte { Icte() = default; };
struct Dista { Dista(); };
Dista::Dista() = default;

static_assert(std::is_trivially_default_constructible_v<Icte>);
static_assert(!std::is_trivially_default_constructible_v<Dista>);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| f99e61c2 | Kullanıcı şunu bildirirse: **Sonlandırıcı**; Varsayılan ktor: implicit; Kopyalayan ktor: implicit\*; Kopyalayan atama: implicit\*; Taşıyan ktor: **not declared**; Taşıyan atama: **not declared** |  doğru |
| dd37655f | Kazançları: *self-assignment* denetimi gerekmez, çünkü işlem ayrı bir parametre nesnesi üzerinden yürür. |  doğru |
| c459d2c5 | Güçlü garanti sağlanır, çünkü kopyalama sırasında hata olursa `*this`'e henüz dokunulmamıştır. |  doğru |
| 149e5d13 | Örnekteki fark varsayılan kurucudadır: `std::is_trivially_default_constructible_v<A>` doğru, `std::is_trivially_default_constructible_v<B>` yanlıştır. |  doğru |
| 0238a067 | `std::unique_ptr` için aksi belirtilmiştir; eski değerini korur. |  doğru |
| 011abfed | **`std::exchange(x, yeni)`, `x`'e yeni değeri atar ve `x`'in eski değerini döndürür** (`<utility>`, C++14). |  doğru |
| 44c04cb4 | Ve tek bir fonksiyon hem kopyalayan hem taşıyan atama görevini görür; argüman L-Value ise parametre kopyalayan, const olmayan bir X-Value ise (ör. `std::move(t)`) taşıyan kurucuyla kurulur; PR-Value'da parametre doğrudan kurulur (Kısım 3.3). |  doğru |
| 629ee628 | Aktarım sırasında bir hata oluşursa vektörün eski hâlini bozmamış olması gerekir; bu **güçlü garanti** demektir (Kısım 13.1). |  doğru |
| 69c539a4 | Tür atamayı destekliyorsa nesneye yeni bir değer atayabilirsiniz. |  doğru |
| 351b3af1 | **Neden değişti:** Daha önceki bir düzeltme bu durumu yalnızca taşınarak atanabilme koşulunu sağladığı belirtilen türler için çözmüştü; öteki kütüphane türleri açıkta kalmıştı (LWG 2839). |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-2-kisim-02.md`'deki 21 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
