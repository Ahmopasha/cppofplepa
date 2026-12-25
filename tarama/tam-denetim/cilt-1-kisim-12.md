# Tam denetim — Cilt I Kısım 12

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-11-12)

`gecisler/cilt-1-temel/kisim-11-12.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 00c90ec3 | cümle | Buraya kadarki bölümler dilin temel kavramlarını ve C üzerine eklediği araçları tek tek tanıttı. | İddia yok; Kısım 0–11 başlıklarıyla uyumlu. | uygun |
| 39738a60 | cümle | Bu bölümle birlikte dilin merkezine, sınıflara geçiliyor. | Geçiş cümlesi; Kısım 12 başlığıyla uyumlu. | uygun |
| 2248f715 | cümle | Sonraki bölümlerin neredeyse tamamı — özel üye fonksiyonlar, *operator overloading*, kalıtım, hata yönetimi, standart kütüphane — sınıf kavramının üzerine kurulur. | Sayılanlar Kısım 13, 14, 17, 18 ve 20 sonrasındaki kısımlara karşılık geliyor. | uygun |

## Kısım 12 — Sınıflar

`cilt-1-temel/kisim-12-siniflar/12-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3a7bd4e5 | atıf | Cilt I, Kısım 12 | Kısım 12 başlığı var: Sınıflar. | uygun |
| f775bacf | başlık | Kısım 12 — Sınıflar | Başlık sorunsuz. | uygun |

## 12.1 Sınıf nedir

`cilt-1-temel/kisim-12-siniflar/12-01-sinif-nedir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2344fc1b | cümle | Sınıf, veriyi ve o veri üzerinde çalışan fonksiyonları tek bir tür altında toplamanın yoludur. | Betimleme; [class.pre]/1, [class.mem]/1 ile uyumlu. | uygun |
| 873907e1 | cümle | Kullanıcı tanımlı bir tür oluşturursunuz ve o türden nesneler, yerleşik türlerden nesneler gibi kullanılır. | Hafif: "kullanıcı tanımlı tür" sözlükte ilk geçtiği yer 14.2 diye kayıtlı; ilk kez burada, İngilizcesi (user-defined type) verilmeden geçiyor (14.2'de de verilmiyor). İçerikte sorun yok ([class.pre]/7). | biçim |
| 528e2491 | cümle | `class` ve `struct` anahtar sözcüklerinin tek farkı **varsayılan erişim belirleyicisidir:** | Hafif: "erişim belirleyicisi" terimi 12.3'te tanıtılıyor (sözlükte de 12.3); burada daha önce, tanıtılmadan ve 12.3'e ileri atıf verilmeden kullanılıyor. İçerik: [class.access]/3 (n4861, n4950). | biçim |
| 0556c049 | kod | 2 satır, ilki: `class  A { int x; };    // x private` | [class.access]/3; iki derleyicide C++20/23 ile derlendi. | uygun |
| d3bceb02 | cümle | Bunun dışında hiçbir farkları yoktur. | Hafif: "hiçbir farkları yoktur" fazla geniş. `class` şablon parametre listesinde tür parametresi bildirebilir, `struct` bildiremez ([temp.param]/1, type-parameter-key: class \| typename); kitabın kendisi 22.1'de `typename` yerine `class` yazılabildiğini söylüyor. Test: template<struct T> hata. Fark yoktur sözü ancak sınıf tanımı için ve varsayılan kalıtım biçimi (sonraki cümle) sayılınca doğru. | eksik |
| bf877eb8 | cümle | Kalıtımda da aynı ayrım geçerlidir; belirleyici olan türemiş sınıfın tanımında kullanılan anahtar sözcüktür (Kısım 17.2). | [class.access.base]/2: erişim belirleyicisi yazılmazsa struct ile tanımlanan türemiş sınıfta public, class ile tanımlananda private; n4861 ve n4950 aynı. | doğru |
| 2099389d | atıf | Cilt I, Kısım 17.2 | 17.2 varsayılan kalıtım biçimini class/struct için ayrı ayrı anlatıyor. | uygun |
| b16c8de8 | başlık | 12.1 Sınıf nedir | Başlık sorunsuz. | uygun |

## 12.2 Sınıf bloğunun öğeleri

`cilt-1-temel/kisim-12-siniflar/12-02-sinif-blogunun-ogeleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 21cd7dcf | cümle | Bir sınıf bloğunun başlıca üç tür öğesi vardır: | [class.mem]/1: veri elemanları, üye fonksiyonlar, içsel türler, numaralandırıcılar, üye şablonlar; "başlıca" sözü kalanları dışarıda bırakmıyor. | doğru |
| b1104575 | cümle | **Veri elemanları** *(data members)* — sınıf bloğunda bildirilen değişkenler. | [class.mem]/3–4. Standart, statik olmayan veri elemanına "variable" demez ([basic.pre]); burada yanıltmayan bir sadeleştirme. | doğru |
| 400040e4 | cümle | `static` olan ve olmayan diye ikiye ayrılır. | [class.mem]/4. | doğru |
| f13f2495 | cümle | **Üye fonksiyonlar** *(member functions)* — sınıf bloğunda bildirilen fonksiyonlar. | [class.mem]/3. Sınıf bloğunda friend ile bildirilen fonksiyon üye değildir ([class.mem]/2.1); 12.16 bunları "global fonksiyona" diye ayırdığı için yanıltmıyor. | doğru |
| 88857d8e | cümle | Yine `static` olan ve olmayan diye ikiye ayrılır. | [class.mem]/4. | doğru |
| 5ea8f66b | cümle | **Tür üyeleri** *(type members)* — sınıf bloğu içindeki tür eş isimleri, başka sınıf bildirimleri, `enum` türleri. | Hafif: "tür eş ismi" 16.1'de tanıtılıyor; burada ve hemen altındaki `using` örneğinde açıklama ya da ileri atıf yok (öteki kısımlarda 16.1'e atıf veriliyor). İçerik doğru: [class.mem]/3. | biçim |
| 31c40bdd | kod | 8 satır, ilki: `class Myclass {` | Yorumlar [class.mem]/3–4 ile uyumlu; derlendi. | uygun |
| 75919823 | başlık | 12.2 Sınıf bloğunun öğeleri | Terimler (data/member function/type member) maddelerde tanıtılıyor, sözlükte var. | uygun |

## 12.3 Erişim kontrolü

`cilt-1-temel/kisim-12-siniflar/12-03-erisim-kontrolu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| daddae1d | cümle | Üç **erişim belirleyicisi** *(access specifier)* vardır: `public`, `private`, `protected`. | [class.access]/1, [class.access.spec]/1; terim İngilizcesiyle tanıtılmış. | doğru |
| 7bf30012 | cümle | `private` öğelere sınıf dışından erişilemez; erişmeye çalışmak sentaks hatasıdır. | [class.access]/1.1 ve /5 (erişilemeyen üyeyi kullanan yapı ill-formed); friend istisnası iki cümle sonra veriliyor. Test: iki derleyicide hata. | doğru |
| b05ae72a | cümle | `protected` öğelere de sınıf dışından erişilemez; farkı kalıtımda ortaya çıkar: türemiş sınıflar `protected` öğelere erişebilir (Kısım 17). | Türemiş sınıf, taban sınıfın statik olmayan protected üyesine yalnızca kendi (ya da kendinden türeyen) sınıfının nesnesi üzerinden erişebilir ([class.protected]/1); `void Der::f(Base& b) { b.x = 1; }` sentaks hatasıdır (iki derleyicide sınandı). Cümle koşulsuz yazılmış; sınır Cilt I'de hiç söylenmiyor, gösterilen Kısım 17'de de yok, yalnızca Cilt II 6.9'da var. Ayrıca türemiş sınıfın friend'leri de erişebilir ([class.access]/1.2). | eksik |
| effc0a60 | cümle | İki durumda da istisna, sınıfın `friend` olarak bildirdiği fonksiyon ve sınıflardır (Kısım 12.16). | [class.access]/1.1–1.2, [class.friend]/1–2. protected için türemiş sınıfın friend'leri de sayılabilirdi; bkz. b05ae72a. | doğru |
| b0c0a38c | cümle | Sınıf tasarımının temel kuralı şudur: **veri elemanları `private`, arayüz `public` olmalıdır.** | Tasarım önerisi; dil iddiası yok. | uygun |
| 032b4c49 | cümle | Veri elemanını `public` yaparsanız, sınıfın iç yapısını değiştirdiğinizde onu kullanan bütün kodu da değiştirmek zorunda kalırsınız. | Tasarım gerekçesi; yanıltmıyor. | uygun |
| 69e03972 | atıf | Cilt I, Kısım 17 | Hafif: Kısım 17 kalıtımı anlatıyor, ama protected öğelere erişim kuralını hiçbir başlığında anlatmıyor (17.2 protected kalıtımı yalnızca adıyla anıyor, 17.12'de protected bir örnekte geçiyor). Kuralın sınırı Cilt II 6.9'da. | sorun |
| e209ea4a | atıf | Cilt I, Kısım 12.16 | 12.16 friend bildirimlerini anlatıyor. | uygun |
| 4d990a33 | başlık | 12.3 Erişim kontrolü | Başlık sorunsuz; "erişim kontrolü" 2.3'te geçmişti. | uygun |

## 12.4 Sınıf kapsamı ve isim arama

`cilt-1-temel/kisim-12-siniflar/12-04-sinif-kapsami-ve-isim-arama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c6d732c1 | cümle | Sınıf bloğu ayrı bir kapsamdır. | [basic.scope.class] (n4861 ve n4950 6.4.7). | doğru |
| 18141eb9 | cümle | Sınıfın dışından bir ismin sınıf kapsamında aranmasını sağlayan üç operatör vardır: `.`, `->` ve `::`. | [basic.scope.class]/6 (n4861): sınıf kapsamı ve türemiş sınıf dışında üye adı `.`, `->` ve `::` ardından kullanılır; [basic.lookup.classref]/2, [basic.lookup.qual]; n4950 [basic.lookup.qual.general]/2. | doğru |
| 3d162f5e | cümle | Üye fonksiyonların gövdesinde de Kısım 2.3'teki sıra geçerlidir: | [basic.lookup]/1 (n4861), [basic.lookup.general]/1 (n4950): erişim, isim arama ve overload resolution başarılı olduktan sonra; 2.3 aynı sırayı veriyor. | doğru |
| d0575461 | cümle | **İsim arama** — isim önce fonksiyonun kendi kapsamında (yerel değişkenler ve parametreler), sonra sınıf kapsamında (taban sınıflar dahil, Kısım 17.5), bulunamazsa dış kapsamlarda aranır | [basic.lookup.unqual]/8 (n4861): blok ve kapsayan bloklar, sınıf ve tabanları, kapsayan sınıf/isim alanları; parametreler [basic.scope.param]. ADL istisnası 2.3'te söylenmiş. | doğru |
| 1a4b119b | cümle | ***Overload resolution*** — isim bir fonksiyonsa, bulunan adaylar arasından seçim yapılır (Kısım 9.3) | [basic.lookup]/1, [over.match]; 9.3 ile uyumlu. | doğru |
| aaf6a2eb | cümle | **Erişim kontrolü** — seçilen öğeye erişim hakkı var mı bakılır | [basic.lookup]/1; [class.access]/4 (overload kümesinde yalnızca seçilen fonksiyona). | doğru |
| 7532052d | cümle | Sıranın önemi şuradadır. | İddia yok. | uygun |
| 99e787ec | cümle | Sınıfın kendi üye fonksiyonunda kendi `private` öğelerine erişim geçerlidir. | [class.access]/1.1. | doğru |
| 389e9fee | cümle | Türemiş sınıfın üye fonksiyonunda ise taban sınıfın `private` bir öğesi isim aramada **bulunur** ve dıştaki aynı adlı ismi gölgeler; seçilen öğe (isim bir fonksiyonsa *overload resolution*'ın seçtiği öğe) bu `private` öğeyse erişim kontrolünde reddedilir. | [class.access]/4–5 (n4950; n4861'de not: erişim denetlenir, görünürlük değil), [class.member.lookup]. Test: Base'in private g/v'si global g/v'yi gölgeledi, iki derleyicide de erişim hatası. | doğru |
| 9610671e | cümle | Bu durumda dıştaki isim kullanılmaz; hata isim aramadan değil erişim kontrolünden doğar ve sonuç sentaks hatasıdır. | [class.access]/5, [basic.lookup.unqual]/1 (arama ilk bildirimde biter); aynı test. | doğru |
| c1183273 | cümle | Üye fonksiyonlar yeniden bildirilemez: sınıf bloğu içinde bir kez bildirilir, sınıf dışında tanımı yazılabilir (Kısım 12.5); global fonksiyonlardan farkı budur. | [class.mfct]/2 (n4861), [class.mem]/5–6 (n4950). Test: sınıf içinde ikinci bildirim ve sınıf dışında tanımsız `void M::f();` hata. Açık özelleştirme/örnekleme ve friend bildiriminde adının geçmesi dışarıda; yanıltmıyor. | doğru |
| 3e80eb5e | atıf | Cilt I, Kısım 2.3 | 2.3 isim aramayı ve üç adımın sırasını anlatıyor. | uygun |
| 6d2aacf7 | atıf | Cilt I, Kısım 17.5 | 17.5 türemiş/taban sınıfta isim aramayı anlatıyor. | uygun |
| e549e402 | atıf | Cilt I, Kısım 9.3 | 9.3 üç aşamayı anlatıyor. | uygun |
| 33882ddc | atıf | Cilt I, Kısım 12.5 | 12.5 sınıf dışında tanımı anlatıyor. | uygun |
| 9ffacd33 | başlık | 12.4 Sınıf kapsamı ve isim arama | "isim arama" 2.3'te, sınıf kapsamı 2.2'de tanıtılmış. | uygun |

## 12.5 Üye fonksiyonların tanımlanması

`cilt-1-temel/kisim-12-siniflar/12-05-uye-fonksiyonlarin-tanimlanmasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 12901f8d | cümle | Üye fonksiyon iki yerde tanımlanabilir. | [class.mfct]/1 (n4861); yerel sınıf istisnası ([class.mfct]/6) yanıltmıyor. | doğru |
| 993a5387 | cümle | Sınıf bloğu içinde tanımlanırsa **örtülü olarak `inline`** olur (adlandırılmış bir modüle bağlı sınıflar dışında, Kısım 11.3). | [class.mfct]/1: global modüle bağlıysa inline (n4861 ve n4950). | doğru |
| 1e29b320 | kod | 6 satır, ilki: `class Myclass {` | Derlendi; yorumlar [class.mfct]/1 ile uyumlu. | uygun |
| 9038a745 | cümle | Sınıf bloğunda bildirimi yapılmamış bir fonksiyonun tanımını yapamazsınız. | [class.mem]/1 "no member can be added elsewhere", [class.mfct]/1. Test: bildirimsiz `void M::g(){}` hata. | doğru |
| e55ed239 | cümle | Genel uygulama, bildirimlerin başlık dosyasında, tanımların kaynak dosyada olmasıdır. | Genel uygulama diye verilmiş; inline istisnası 2.1 ve 11.1'de. | uygun |
| 2ff396aa | atıf | Cilt I, Kısım 11.3 | 11.3 sınıf içinde tanımlanan üye fonksiyonları ve modül istisnasını anlatıyor. | uygun |
| 21310564 | başlık | 12.5 Üye fonksiyonların tanımlanması | Başlık sorunsuz. | uygun |

## 12.6 `this` göstericisi

`cilt-1-temel/kisim-12-siniflar/12-06-this-gostericisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e0ff4590 | cümle | Her `static` (Kısım 12.14) olmayan üye fonksiyonun gövdesinde `this` anahtar sözcüğü, fonksiyonun çağrıldığı nesnenin adresini verir. | C++20'de doğru ([class.this]/1, n4861). C++23'te "her" yanlış: açık nesne parametreli fonksiyon da static olmayan üye fonksiyondur ([dcl.fct]/7) ama gövdesinde `this` kullanılamaz ([expr.prim.this]/1 ve /3, n4950); Cilt II 16.3 de bunu söylüyor. Test: C++23'te iki derleyicide hata. Cilt I cümlesi Cilt II ufkunda geri alınıyor. | eksik |
| 860c4d6e | cümle | Gerçeklemeler bunu çoğunlukla nesnenin adresini fonksiyona gizli bir argüman olarak geçirerek sağlar. | Gerçekleme davranışı olduğu açıkça söylenmiş ve gerçekten böyle: Itanium C++ ABI 3.1.2.1 ("implicit this parameter… as if it were the first parameter"), MSVC __thiscall belgesi. Standart şart koşmaz; modeli [over.match.funcs]/2. | doğru |
| be8ff745 | kod | 8 satır, ilki: `class Myclass {` | [basic.scope.class]/3: üye fonksiyonda bildirilen isim üyeyi gizler; derlendi. | uygun |
| 4a1f4263 | cümle | `this`'in türü, `const` olmayan üye fonksiyonlarda `Myclass*`, `const` üye fonksiyonlarda `const Myclass*`'tır. | [class.this]/1 (n4861), [expr.prim.this]/3 (n4950); static_assert ile sınandı. volatile nitelikli üye fonksiyonlar kitapta anlatılmıyor, sadeleştirme. | doğru |
| 0b953dfc | atıf | Cilt I, Kısım 12.14 | 12.14 static üyeleri ve `this`'in olmadığını anlatıyor. | uygun |
| d030a196 | başlık | 12.6 `this` göstericisi | Başlık sorunsuz. | uygun |

## 12.7 `const` üye fonksiyonlar

`cilt-1-temel/kisim-12-siniflar/12-07-const-uye-fonksiyonlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 912fda44 | cümle | Bildiriminin sonuna `const` yazılan üye fonksiyon, çağrıldığı nesnenin **problem alanındaki değerini değiştirmeyeceğini** taahhüt eder. | Hafif: `const` bildirimin sonuna değil, parametre listesinin hemen ardına yazılır; noexcept, sondaki dönüş türü, override/final ve `= 0` ondan sonra gelir ([dcl.fct]/1–2, [class.mem] dilbilgisi). `int f() noexcept const;`, `void f() override const;`, `= 0 const` iki derleyicide de sentaks hatası; kitabın 17.6 ve 17.8 örnekleri doğru sırayı kullanıyor. Taahhüt kısmı uygun. | eksik |
| 9554edc8 | kod | 6 satır, ilki: `class Myclass {` | Derlendi; yorum doğru. | uygun |
| 0984be08 | cümle | İki sonucu vardır. | İddia yok. | uygun |
| 0d0ffc82 | cümle | Gövdesinde, fonksiyonun çağrıldığı nesnenin veri elemanlarını doğrudan ya da `this` üzerinden değiştiremezsiniz (`mutable` olanlar dışında, Kısım 12.15). | [class.this]/1 ve not (n4861), [dcl.type.cv]/4, mutable için [dcl.stc]. Test: `x=1` hata; static eleman ve referansın gösterdiği nesne değiştirilebilir, ama bunlar "nesnenin veri elemanı" değil. | doğru |
| ee890faa | cümle | Ve **`const` bir nesne ya da `const` nesneye bağlı referans veya `const` nesneyi gösteren gösterici (`const Myclass&`, `const Myclass*`) üzerinden, `static` olmayan üye fonksiyonlardan yalnızca `const` olanlar çağrılabilir** (sonlandırıcı işlev bunun dışındadır, Kısım 12.9). | C++20'de doğru ([class.this]/3–4, n4861: sonlandırıcı const nesnede çağrılabilir). C++23'te açık nesne parametreli fonksiyon static değildir, const da yazılamaz ([dcl.fct]/6–7), yine de const nesneyle çağrılabilir (`int f(this const S&)`, `int g(this S)`; C++23'te iki derleyicide sınandı). "static olmayan üye fonksiyonlardan yalnızca const olanlar" Cilt II ufkunda (16.3) geçerli değil; kural örtülü nesne parametreli fonksiyonlar içindir ([over.match.funcs]/4). | eksik |
| d663a831 | kod | 7 satır, ilki: `/*` | Derlendi; const ilk değer zorunluluğu [dcl.init]/7 (const-default-constructible değil), {} → [dcl.init.list] ve [dcl.init]/8.1.2 ile x sıfırlanır (assert ile sınandı), cm.set hata. 3.3 yalnızca yerleşik türleri anlatıyor; yorum bu sınıf için doğru. | uygun |
| 3a4baf1c | cümle | **Nesnenin durumunu değiştirmeyen her üye fonksiyonu `const` yapın.** Bunu ihmal ederseniz sınıfınız `const` nesnelerle ve `const` referanslarla kullanılamaz hâle gelir. | Öneri; sonucu [class.this]/3 (n4861), [over.match.funcs]/4: const olmayan üye fonksiyon const nesne/referansla çağrılamaz. | doğru |
| 3b755807 | cümle | Sonradan eklemek, o sınıfı kullanan bütün kodu gözden geçirmeyi gerektirir. | Fazla geniş: üye fonksiyona sonradan `const` eklemek onu const olmayan nesnelerle çağıran kodu bozmaz; const üye fonksiyon const olmayan nesneyle de çağrılır ([class.this]/3 n4861, [over.match.funcs]/4). Test: const eklenince nesne, referans, gösterici ve geçici nesneyle yapılan çağrılar değişmeden derlendi; yalnızca üye göstericisi (`int (S::*)()`) bozuldu. Etkilenen yerler üye göstericileri, türemiş sınıfta geçersiz kılanlar ve fonksiyonun kendi çağırdığı const olmayan üyeler; "bütün kodu gözden geçirmeyi gerektirir" sözünün dayanağı yok. | eksik |
| 0b32a7e1 | cümle | `const` ve `const` olmayan iki sürüm aynı anda bildirilebilir; `const`luk *function overloading*'de ayırt edici bir özelliktir. | [over.load]/2.2 ve örneği (n4861; const'luk fonksiyon türünün parçası, [dcl.fct]/8), [basic.scope.scope]/3–4 (n4950). Test: f() ve f() const birlikte. | doğru |
| 05173071 | atıf | Cilt I, Kısım 12.15 | 12.15 mutable'ı anlatıyor. | uygun |
| 1a41eb13 | atıf | Cilt I, Kısım 12.9 | 12.9 sonlandırıcı işlevi anlatıyor; const nesnede çağrılabildiği orada ayrıca söylenmiyor, ama cümle bunu kendisi veriyor. | uygun |
| 2caf3c5f | başlık | 12.7 `const` üye fonksiyonlar | Başlık sorunsuz. | uygun |

## 12.8 Kurucu işlev

`cilt-1-temel/kisim-12-siniflar/12-08-kurucu-islev.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ad1fe7b3 | cümle | Nesneyi hayata getiren üye fonksiyondur. | [class.ctor]/2 (nesneye ilk değer verir), [basic.life]/1. | doğru |
| 3ad6aa0d | cümle | Üç özelliği vardır: ismi sınıfın ismiyle aynıdır, geri dönüş türü **yoktur** (`void` de değil), ve `static` olamaz. | [class.ctor]/1: bildiriminde sınıfın adı kullanılır (standart "adı yoktur" der, sadeleştirme), izin verilen belirteçler friend, inline, constexpr, consteval, explicit; dönüş türü ve static yok. Test: `static M(){}` ve `void M(){}` hata. | doğru |
| a0e09e94 | kod | 6 satır, ilki: `class Myclass {` | [class.default.ctor]/1; derlenir. | uygun |
| 951b59b9 | cümle | Kurucu işlev doğrudan çağrılamaz; nesne oluşturulurken çağrılır. | [class.ctor]/2 ve notu: adı yoktur, isim aramayla bulunmaz. Test: `m.M()` ve `m.M::M()` hata. | doğru |
| f6c11129 | cümle | **En az bir kurucu işlev bildirdiğinizde, varsayılan kurucu işlev artık örtülü olarak bildirilmez.** İhtiyacınız varsa açıkça bildirmeniz gerekir; bunun bir yolu `= default`'tur (Kısım 13.10): | [class.default.ctor]/1 (n4861, n4950); CWG2871 (kurucu işlev şablonu da sayılır) cümleyi bozmuyor. Test: `M(int)` ya da şablon kurucu varken `M m;` hata. "bir yolu" sözü öteki yolları açık bırakıyor. | doğru |
| 15eb98d6 | kod | 5 satır, ilki: `class Myclass {` | Derlendi; default satırı yokken `Myclass m;` hata. | uygun |
| 233dab40 | atıf | Cilt I, Kısım 13.10 | 13.10 `= default`'u anlatıyor. | uygun |
| 76a9f212 | başlık | 12.8 Kurucu işlev | "kurucu işlev" sözlükte 12.8'de tanıtılmış görünüyor, ama bölümde ve Cilt I'in başka bir yerinde İngilizcesi (constructor) tek başına verilmiyor; yalnızca move/converting/delegating constructor gibi bileşik adlarda geçiyor. "varsayılan kurucu işlev" (default constructor) de ne burada İngilizcesiyle tanıtılıyor ne sözlükte var. | biçim |

## 12.9 Sonlandırıcı işlev

`cilt-1-temel/kisim-12-siniflar/12-09-sonlandirici-islev.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d1fc24a8 | cümle | Nesnenin hayatını bitiren üye fonksiyondur. | [basic.life]/1.4 (sınıf türünde ömür sonlandırıcı çağrısı başlayınca biter), [class.dtor]. | doğru |
| 7f3ece20 | cümle | İsmi `~` ile başlar, parametre almaz, geri dönüş türü yoktur, `static` olamaz ve bir sınıfta yalnızca bir tane bulunabilir. | [class.dtor]/1 (~ adı, parametre yok, izin verilen belirteçlerde static ve tür yok), /4: birden çok aday bildirilebilse de (kısıtlı üyelerle sınıf şablonunda) seçilen sonlandırıcı tektir. Test: ikinci ~M, static, parametreli, void hata. | doğru |
| 6c69650d | kod | 4 satır, ilki: `class Myclass {` | Sorunsuz. | uygun |
| 3adb59b2 | cümle | Kurucu işlevden farklı olarak `.` ya da `->` operatörüyle **çağrılabilir**, ama bu kötü bir alışkanlıktır: açık çağrı nesnenin ömrünü bitirir; nesne kapsamdan çıkarken sonlandırıcı işlev yeniden çağrılır ve ömrü bitmiş nesne için yapılan bu çağrı tanımsız davranıştır. | [class.dtor]/16–18 (n4950; n4861 /17, /19 ve örneği): açık çağrıdan sonra bloktan çıkışta örtülü çağrı tanımsız davranış; [basic.life]/9'daki aynı yere yeni nesne kurma istisnası cümlenin anlattığı durumun dışında. | doğru |
| ad68b14f | cümle | Açık çağrının başlıca meşru kullanımı, `placement new` ile yerinde oluşturulan nesnelerdir (Cilt II, Kısım 17.3). | [class.dtor] notu (n4950 /17, n4861 /18): placement new ile yerleştirilen nesneler; "başlıca" sözü yeterli. | doğru |
| f5a9e0e2 | cümle | Sonlandırıcı işlev yazmanız gereken başlıca durum, sınıfın bir kaynak yönetmesidir; o durumda Big-Five kuralı (Kısım 13.8) devreye girer. | Tasarım önerisi; 13.8 ile uyumlu. | uygun |
| 406b45f2 | cümle | Türemiş sınıf nesneleri taban sınıf göstericisiyle siliniyorsa taban sınıfın sonlandırıcı işlevi `virtual` olmalıdır (Kısım 17.7). | [expr.delete]/3: statik tür dinamik türden farklıysa statik türün sanal sonlandırıcısı olmalı, yoksa tanımsız davranış (n4861, n4950). Tek istisna yok eden operator delete; kitapta anlatılmıyor, yanıltmıyor. | doğru |
| ec536352 | atıf | Cilt II, Kısım 17.3 | Cilt II 17.3 placement new'ü ve elle yıkımı anlatıyor. | uygun |
| 4601bb15 | atıf | Cilt I, Kısım 13.8 | 13.8 Big-Five'ı anlatıyor. | uygun |
| 5a0ccf7b | atıf | Cilt I, Kısım 17.7 | 17.7 sanal sonlandırıcı işlevi anlatıyor. | uygun |
| 778fa261 | başlık | 12.9 Sonlandırıcı işlev | "sonlandırıcı işlev" sözlükte 12.9'da tanıtılmış görünüyor, ama bölümde ve Cilt I'in hiçbir yerinde İngilizcesi (destructor) verilmiyor. | biçim |

## 12.10 Kurucu işlev ilk değer verme listesi

`cilt-1-temel/kisim-12-siniflar/12-10-kurucu-islev-ilk-deger-verme-listesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 24a08122 | cümle | Veri elemanlarına ilk değer vermenin doğru yolu, kurucu işlevin gövdesi değil **ilk değer verme listesidir.** | [class.base.init]/7, /9, /13.4: elemanlar gövdeden önce ilk değer alır, gövdedeki atama ilk değer verme değildir; sınıf içi ilk değer 12.11'de ayrıca anlatılıyor. | doğru |
| d0f070ef | kod | 6 satır, ilki: `class Myclass {` | Derlendi; sorunsuz. | uygun |
| fd008f7b | cümle | Üç kural: | İddia yok; altında üç kural var. | uygun |
| 3b73950a | cümle | **Veri elemanları, sınıf tanımındaki bildirim sırasına göre ilk değer alır.** Listedeki yazım sırası bu sırayı değiştirmez. | [class.base.init]/13.3 (n4861, n4950). | doğru |
| 132ce91e | cümle | **Listede yer almayan bir veri elemanı, sınıf içi ilk değeri (Kısım 12.11) varsa onunla, yoksa default-initialization ile (Kısım 3.2) ilk değer alır.** Yerleşik türlerde default-initialization değer vermez; örneğin otomatik ömürlü bir nesnede eleman belirsiz (çöp) değer tutabilir; gövdede yapılan atama ilk değer verme sayılmaz. | [class.base.init]/9.1, /9.3; [dcl.init]/7.3 (yerleşik türde ilk değer verilmez); belirsiz değer [class.base.init]/9 notu. Referans eleman sonraki kuralda; union varyant elemanı istisnası (/9.2) kitapta anlatılmıyor. | doğru |
| a5e58bc2 | cümle | **Referans veri elemanları gövdede bağlanamaz, `const` veri elemanlarına gövdede değer atanamaz;** referanslar ve kendiliğinden değer almayan türden (örneğin yerleşik türden) `const` elemanlar ilk değerlerini bu listeden ya da sınıf içi ilk değerden almak zorundadır. | [class.base.init]/9.3 ile [dcl.init]/7–9 (const için const-default-constructible şartı, referansta default-initialization ill-formed), [dcl.type.cv]/4. Test: gövdede atama ve hiç vermeme hata; `const std::string s;` varsayılan kurucuyla geçerli. | doğru |
| 2f322bd1 | cümle | Gövdeye gelindiğinde onlar çoktan ilk değer almıştır. | [class.base.init]/13.3–13.4. | doğru |
| ef0c2630 | cümle | C++11'den itibaren `()` yerine `{}` kullanılabilir ve tercih edilmelidir; daraltıcı dönüşümleri engeller (Kısım 3.7); istisnaları: Kısım 3.9. | [class.base.init]/1: C++11 (n3337) dilbilgisinde braced-init-list var; daraltma [dcl.init.list]/3, /7. Test: double → int `x{d}` hata. İstisnalar 3.9'da. | doğru |
| e2c2b612 | atıf | Cilt I, Kısım 12.11 | 12.11 sınıf içi ilk değeri anlatıyor. | uygun |
| c2dfb231 | atıf | Cilt I, Kısım 3.2 | 3.2 default-initialization'ı anlatıyor. | uygun |
| b6a88a85 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşümü anlatıyor. | uygun |
| 8ccf756c | atıf | Cilt I, Kısım 3.9 | 3.9 küme parantezinin istisnalarını veriyor. | uygun |
| 11d6ebc0 | başlık | 12.10 Kurucu işlev ilk değer verme listesi | "kurucu işlev ilk değer verme listesi" ilk kez burada tanıtılıyor, ama İngilizcesi (member initializer list; standartta mem-initializer-list) verilmiyor ve terim sözlükte yok; 12.12, 17.3, 17.11 ve 21.2 bu terimi kullanıyor. | biçim |

## 12.11 Sınıf içi ilk değer verme

`cilt-1-temel/kisim-12-siniflar/12-11-sinif-ici-ilk-deger-verme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65384486 | cümle | `static` olmayan bir veri elemanına, bildirildiği yerde varsayılan bir değer verilebilir (`static` veri elemanları için Kısım 12.14). | [class.mem]/11 (n4950), [class.base.init]/9.1; static için 12.14 atfı var. | doğru |
| 59192b7b | cümle | Buna sınıf içi ilk değer denir (Kısım 3.10). | Terim 3.10'da İngilizcesiyle tanıtılmış, sözlükte var. | uygun |
| 4d1be9c2 | kod | 7 satır, ilki: `class Myclass {` | Derlendi; yorumlardaki değerler assert ile doğrulandı. | uygun |
| 25c54fdd | cümle | Kurucu işlev ilk değer verme listesinde aynı elemana değer verilirse, **listedeki kazanır.** | [class.base.init]/10 ve örneği. | doğru |
| aa9cebc0 | cümle | Sınıf içi değer yalnızca liste sessiz kaldığında devreye girer. | [class.base.init]/9.1, /10; kurucu işlev bağlamında doğru, bileşik türlerdeki hâli 3.10'da. | doğru |
| 9774693a | cümle | Bu, birden fazla kurucu işlevi olan sınıflarda tekrarı ortadan kaldırır. | Kullanım gerekçesi. | uygun |
| aad6b88e | cümle | Bir veri elemanının kaç bit tutacağı, isminin ardına iki nokta ve bir genişlik yazılarak belirtilebilir. | [class.bit]/1. Genişlik türden büyükse fazlası dolgu bitidir; yanıltmayan ayrıntı. | doğru |
| 2920068a | cümle | Böyle bir elemana **bit alanı** *(bit-field)* denir; küçük değerleri bir arada, az yer kaplayacak biçimde tutmak için kullanılır. | [class.bit]/1 ("packed into some addressable allocation unit"); terim İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| be44567b | cümle | C++20'den itibaren bit alanlarına da sınıf içi ilk değer verilebilir: | P0683R1; [class.bit]/1 ve [class.mem] dilbilgisi: n4659'da brace-or-equal-initializer yok, n4861'de var. | doğru |
| 61c7afdb | kod | 5 satır, ilki: `struct Ayarlar {` | [class.mem]/10 (n4950) örneğiyle aynı biçim; derlendi, 5, 1 ve ({} ile) 0 değerleri doğrulandı. | uygun |
| fa81840d | cümle | Bit alanı `static` (Kısım 12.14) olamaz; türü bir tamsayı türü (`bool` ve karakter türleri dahil) ya da bir `enum` türü olmalıdır. | [class.bit]/1 (n4861, n4950): static üye olamaz, integral ya da numaralandırma türü; integral bool ve karakter türlerini kapsar ([basic.fundamental]). Test: static ve double bit alanı hata. | doğru |
| fcbe4e0a | cümle | Bit alanına sığmayan bir değer verilirse alacağı değer gerçeklemeye bağlıdır. | [expr.ass]/4, [expr.post.incr]/1 ve [dcl.init] ("When initializing a bit-field with a value that it cannot represent… implementation-defined"); n4861 ve n4950 aynı. | doğru |
| 5a1ad753 | cümle | **Bit alanının adresi alınamaz ve ona `const` olmayan bir referans bağlanamaz.** Bit alanlarının nesne içindeki yerleşimi de gerçeklemeye bağlıdır; bu yüzden bir dosya ya da ağ biçimini bit alanlarıyla tarif etmek taşınabilir değildir. | [class.bit]/3 (adres alınamaz, const olmayan referans bağlanmaz), /1 (yerleşim ve hizalama gerçeklemeye bağlı). const referans bit alanının kendisine değil geçici kopyasına bağlanır (/3 notu, sınandı); cümle aksini söylemiyor. | doğru |
| 08b52421 | atıf | Cilt I, Kısım 12.14 | 12.14 static veri elemanlarını anlatıyor. | uygun |
| 120c5299 | atıf | Cilt I, Kısım 3.10 | 3.10 sınıf içi ilk değer terimini tanıtıyor. | uygun |
| 465ce9ec | başlık | 12.11 Sınıf içi ilk değer verme; Bit alanları | İki başlığın terimleri sözlükte; bit-field metinde tanıtılmış. | uygun |

## 12.12 Devreden kurucu işlevler

`cilt-1-temel/kisim-12-siniflar/12-12-devreden-kurucu-islevler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 14c4fcf8 | cümle | Birden fazla kurucu işlevi olan sınıflarda aynı ilk değer verme kodu tekrarlanır: | Örneği tanıtan cümle; iddia yok. | uygun |
| c49d772b | kod | 9 satır, ilki: `class Baglanti {` | Derlendi (Clang/GCC, C++20 ve C++23, -pedantic-errors); tekrarı gösteriyor. | uygun |
| a3546b2f | cümle | C++11'den itibaren bir kurucu işlev, ilk değer verme listesinde **aynı sınıfın başka bir kurucu işlevini** çağırabilir. | [class.base.init]/6 (N3337, N4861, N4950); C++11 öncesinde olmadığı ve gerekçe: N1986 §1.1. | doğru |
| 497c5a6c | cümle | Buna **devretme** *(delegation)*, böyle bir kurucu işleve **devreden kurucu işlev** *(delegating constructor)*, çağrılan fonksiyona da **hedef kurucu işlev** *(target constructor)* denir. | [class.base.init]/6: "delegating constructor", "target constructor"; terimler sözlükte. | doğru |
| 5a9a1abf | kod | 11 satır, ilki: `class Baglanti {` | Derlenip çalıştırıldı; elemanlar beklenen değerleri aldı. | uygun |
| 5eee5291 | cümle | Veri elemanlarına gerçekten değer veren tek bir kurucu işlev kalır; diğerleri ona devreder. | Örnekteki durumu anlatıyor; kodla uyuşuyor. | uygun |
| 3cdaeff9 | cümle | **Devretme, listenin tek öğesi olmak zorundadır.** Aynı listede hem devredip hem veri elemanına değer veremezsiniz: | [class.base.init]/6: "it shall be the only mem-initializer"; iki sürümde aynı. | doğru |
| c425d992 | kod | 1 satır, ilki: `Baglanti(std::string a) : Baglanti{std::move(a), 80, 30}, port{8080} { }   // sentaks hatası` | İki derleyici de yalnızca bu satırda hata verdi; yorum doğru ([class.base.init]/6). | uygun |
| 9e0715eb | cümle | Sebebi şudur: hedef kurucu işlev bittiğinde nesne **tamamen hayata gelmiş** sayılır. | [class.base.init]/6-7 (hedef işlev nesnenin tamamına ilk değer verir), [basic.life]/1.2, CWG 2756 (DR, 2026-06); N1986 §2.1. Zincirde ömür devretmeyen hedef bitince başlar; bölüm bunu sonra açıkça söylüyor. | doğru |
| 26411a72 | cümle | O noktadan sonra ilk değer verme aşaması bitmiştir; yapılabilecek şey atamadır, ilk değer verme değil. | [class.base.init]/6-7: ilk değer hedef işlevde verilir, devredenin gövdesi ondan sonra çalışır. | doğru |
| 88cac133 | cümle | Farklı bir değer istiyorsanız devreden kurucu işlevin **gövdesinde** atarsınız. | Öneri; bir sonraki kodla uyuşuyor. | uygun |
| a2a2ec18 | kod | 1 satır, ilki: `Baglanti(std::string a) : Baglanti{std::move(a), 80, 30} { port = 8080; }   // geçerli` | Derlenip çalıştırıldı; port 8080 oldu. | uygun |
| e07973a6 | cümle | **Nesne, devretmeyen hedef kurucu işlev bitince hayata gelmiş sayılır.** Bunun doğrudan sonucu şudur: devreden kurucu işlevin gövdesinden bir hata gönderilerek (Kısım 18) çıkılırsa, **sonlandırıcı işlev çağrılır.** | CWG 2756 (DR, 2026-06; [class.base.init]/9, [basic.life]/1.2) ve [except.ctor]/4 (N4861, N4950); testte devreden gövdeden hata çıkınca sonlandırıcı işlev bir kez çalıştı. | doğru |
| 987c4ed2 | cümle | Devretmeyen bir kurucu işlevde durum böyle değildir (Kısım 18.9); orada gövdeden hata gönderilerek çıkılması nesnenin hiç hayata gelmediği anlamına gelir. | [except.ctor]/3 (yalnızca ilk değeri tamamlanmış alt nesneler yok edilir), [basic.life]/1.2; testte sonlandırıcı işlev çağrılmadı. | doğru |
| 27d28690 | cümle | **Devretme döngüsü kurmayın.** Bir kurucu işlev doğrudan ya da dolaylı olarak kendine devrederse (örneğin iki kurucu işlevin birbirine devretmesi), program hatalıdır; standart, gerçeklemenin bunu bildirmesini istemez. | [class.base.init]/6: "directly or indirectly ... ill-formed, no diagnostic required". | doğru |
| 7eced0b9 | kod | 5 satır, ilki: `class Bozuk {` | Döngü gerçek: {1.0} double, {1} int parametreliyi seçer; [class.base.init]/6 örneğindeki durum. Bir derleyici hata verdi, öteki vermedi; "tanı istenmez" ile uyumlu. | uygun |
| a32acad6 | cümle | Kısım 12.11'deki sınıf içi ilk değer verme de tekrarı azaltır. | 12.11'deki anlatımla uyuşuyor. | uygun |
| 041e7fc0 | cümle | İkisi arasındaki seçim şuna bakar: **verilecek değer sabit mi, yoksa hesaplanıyor mu?** | Seçim önerisi; dil kuralı gibi sunulmuyor. | uygun |
| 957c80a8 | cümle | Sabit varsayılan değerler için sınıf içi ilk değer verme daha kısadır: | Tavsiye; iddia yok. | uygun |
| 5dc1228e | kod | 8 satır, ilki: `class Baglanti {` | Derlenip çalıştırıldı; varsayılan ve listeden gelen değerler doğru. | uygun |
| 09d17873 | cümle | Ortak **iş** yapılması gerekiyorsa — doğrulama, dönüştürme, kaynak edinme — devretme daha uygundur: sınıf içi ilk değer her elemana ayrı ayrı ilk değer verir ve kurucu işlevin argümanlarını göremez. | [class.base.init]/9.1 (eleman eleman uygulanır), [basic.scope.param]/1 (parametre kapsamı sınıf içi ilk değeri içermez); testte parametre adı orada bulunamadı. | doğru |
| ac4bfa3a | cümle | İkisi birlikte de kullanılabilir ve çoğu sınıfta doğru çözüm budur: varsayılan değerler sınıf içinde, ortak mantık hedef kurucu işlevde. | Tavsiye; birlikte kullanım testte çalıştı ([class.base.init]/9.1). | uygun |
| 810839ac | cümle | C++11 öncesinde ortak kod, `private` bir `init()` fonksiyonunda toplanırdı. | N1986 §1.2: o günkü yaygın çözüm private bir ortak ilk değer verme fonksiyonuydu (CommonInit). | doğru |
| fc44d9c8 | cümle | Devretme bunun yerini alır ve iki üstünlüğü vardır. | Geçiş cümlesi. | uygun |
| aea952ed | cümle | `init()` fonksiyonu **atama yapar, ilk değer vermez.** | [class.base.init]/13: elemanlar gövde çalışmadan önce ilk değer alır; N1986 §1.2. | doğru |
| 0eda01d4 | cümle | Dolayısıyla `const` ve referans türünden veri elemanlarına dokunamaz (bkz. Kısım 12.10); devretme dokunabilir. | [dcl.type.cv]/4 (const nesne değiştirilemez), [dcl.init.ref]/2 (referans yeniden bağlanamaz), [class.base.init]/7; testte const ve referans eleman devretmeyle ilk değer aldı. | doğru |
| 80c6cbc5 | cümle | Ve `init()` çağrılmadan önce veri elemanları bir kez varsayılan olarak hayata gelir; iki aşamalı bir kuruluş oluşur. | [class.base.init]/9.3 ve /13: listede yer almayan eleman gövdeden önce default-initialize edilir; N1986 §1.2. | doğru |
| 0e472547 | cümle | Devretmede tek aşama vardır. | [class.base.init]/6-7: elemanlara yalnızca hedef işlevde, bir kez ilk değer verilir. | doğru |
| ab7c12ab | atıf | Cilt I, Kısım 18 | Kısım 18, hata göndermeyi anlatıyor (18.1, 18.2). | uygun |
| 292f03a6 | atıf | Cilt I, Kısım 18.9 | 18.9, kurucu işlevde hatayı anlatıyor ve 12.12'ye geri atıf veriyor. | uygun |
| 5e67b8f1 | atıf | Cilt I, Kısım 12.11 | 12.11, sınıf içi ilk değer vermeyi anlatıyor. | uygun |
| 4f1c6d1e | atıf | Cilt I, Kısım 12.10 | 12.10, const ve referans elemanların gövdede değer alamayacağını anlatıyor. | uygun |
| 99d627ab | başlık | 12.12 Devreden kurucu işlevler; Üç kural; Sınıf içi ilk değer verme ile karşılaştırma; `init()` yardımcı fonksiyonuyla karşılaştırma | Hafif: Sözlük "ill-formed, no diagnostic required" terimini "derleyicinin bildirmek zorunda olmadığı hata" karşılığıyla ilk geçtiği yer olarak 12.12'ye bağlıyor; dosyada ne bu karşılık ne İngilizcesi geçiyor ("standart, gerçeklemenin bunu bildirmesini istemez", "tanı istenmez" yazıyor). Karşılık bu terim anlamıyla Cilt I'de ilk kez 31.2'de, İngilizcesiyle Cilt II 18.1'de geçiyor. Devretmeyle ilgili üç terim uygun. | sorun |

## 12.13 Dönüştüren kurucu işlev ve `explicit`

`cilt-1-temel/kisim-12-siniflar/12-13-donusturen-kurucu-islev-ve-explicit.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9d590cfa | cümle | Tek argümanla çağrılabilen ve `explicit` olmayan kurucu işlevler, başka türden bir değerin bu sınıfın türüne **örtülü olarak dönüşmesini** sağlar. | [class.conv.ctor]/1 (N4861, N4950). | doğru |
| a8d490d4 | cümle | `explicit` olmayan kurucu işlevlere **dönüştüren kurucu işlev** *(converting constructor)* denir. | [class.conv.ctor]/1 ve /3; parametre sayısı koşulu yok (C++11'den beri, N3337 [class.conv.ctor]/1). | doğru |
| e1d1ab63 | kod | 7 satır, ilki: `class Myclass {` | Derlendi; iki satır da örtülü dönüşüm ([class.conv.ctor]/1 örneği). | uygun |
| 15df1e24 | cümle | Bu dönüşüm bazen istenir, çoğu zaman istenmez. | Değerlendirme; iddia yok. | uygun |
| 9b6d7a7e | cümle | İstenmediğinde `explicit` kullanılır: | Tanıtım cümlesi. | uygun |
| c2e16e4d | kod | 7 satır, ilki: `class Myclass {` | İki derleyicide de yalnızca "sentaks hatası" yazan iki satır hata verdi; m2{20} geçerli ([class.conv.ctor]/2). | uygun |
| f44918c7 | cümle | **Tek parametreli kurucu işlevlerinizi `explicit` yapın** (kopyalayan ve taşıyan kurucu işlevler bunun dışındadır, Kısım 13). | Hafif: Kural "tek parametreli" kurucu işlevlerle sınırlanmış. Bölümün ilk cümlesinin de dediği gibi ölçüt tek argümanla çağrılabilmek: ilk parametresi dışındakiler varsayılan argümanlı bir kurucu işlev de (standardın örneğinde X(const char*, int = 0)) örtülü dönüşüm sağlar ([class.conv.ctor]/1; testle doğrulandı). Okur böyle bir kurucu işlevde explicit gerekmediğini sanabilir. | eksik |
| 7e4cd3b3 | cümle | Örtülü dönüşümü bilinçli olarak isteyene kadar varsayılan bu olmalıdır. | Tavsiye. | uygun |
| 51ef6689 | cümle | `explicit` olmayan bir kurucu işlev, yanlışlıkla yazılmış bir çağrının sessizce geçerli olmasına yol açar. | Tavsiyenin gerekçesi; [class.conv.ctor]/1 ile uyumlu. | uygun |
| d69d5463 | cümle | Parametre türünün `int` olması şart değildir; `double`, `const char*` ve diğer türler de aynı sonucu doğurur. | [class.conv.ctor]/1: dönüşüm parametrelerin türlerinden yapılır, tür kısıtı yok; örnekte const char* da var. | doğru |
| 8a9aaa12 | cümle | C++20'den itibaren `explicit` bir koşula da bağlanabilir (Cilt II, Kısım 16.7). | [dcl.fct.spec]/3-4 (N4861, N4950); N4659'da yok; P0892R2. | doğru |
| fc740e7a | atıf | Cilt I, Kısım 13 | Kısım 13, kopyalayan ve taşıyan kurucu işlevleri anlatıyor. | uygun |
| f8f7dad5 | atıf | Cilt II, Kısım 16.7 | Cilt II 16.7, koşullu explicit'i anlatıyor. | uygun |
| fd43029c | başlık | 12.13 Dönüştüren kurucu işlev ve `explicit` | "dönüştüren kurucu işlev" İngilizcesiyle tanıtılmış, sözlükte var. | uygun |

## 12.14 `static` üyeler

`cilt-1-temel/kisim-12-siniflar/12-14-static-uyeler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2b6dd8dd | cümle | **`static` veri elemanları** sınıfın tamamına aittir, nesnelere değil. | [class.static.data]/1: "not part of the subobjects of a class". | doğru |
| 3140476b | cümle | Bütün nesneler aynı değişkeni paylaşır. | [class.static.data]/1. Tek istisna ayrıca thread_local yazılan static eleman (iş parçacığı başına bir tane); ayrı bir belirteç gerektirdiği ve Cilt II 15.13'te anlatıldığı için sadeleştirme yanıltmıyor. | doğru |
| e563337c | kod | 5 satır, ilki: `class Myclass {` | Derlenip çalıştırıldı; bildirim/tanım yorumları doğru ([class.static.data]/3). | uygun |
| 819bdbd9 | cümle | Sınıf tanımı içinde ilk değer veremezsiniz; istisnası `const` tamsayı ya da numaralandırma türünden olanlar (ilk değer sabit bir ifade olmalıdır) ile `constexpr` `static` veri elemanlarıdır. | Hafif: Yazılan istisnalar doğru ([class.static.data]/4), ama sınıf içinde ilk değer verilen const tamsayı ya da numaralandırma türünden elemanın yine tanımlanmamış olduğu söylenmiyor: bu satır tanım değildir ([class.static.data]/3), eleman ODR kullanılıyorsa isim alanı kapsamında ilk değersiz bir tanım yine gerekir (/4). Okur örnekteki "tanım — kaynak dosyada" adımının kalktığını sanır; testte böyle bir eleman const int& parametreye geçirilince iki derleyicide de bağlama başarısız oldu, constexpr olanda olmadı. | eksik |
| 2822e500 | cümle | C++17'den itibaren `inline` yazarak sınıf içinde tanımlayabilir ve ilk değer verebilirsiniz; `constexpr` `static` veri elemanları da örtülü olarak `inline`'dır (Kısım 11.4). | [class.static.data]/4 (N4659, N4861, N4950; N4140'ta inline yok), [dcl.constexpr]/1; P0386R2. İki standartta derlendi. | doğru |
| 9600cd73 | cümle | **`static` üye fonksiyonların** `this` göstericisi yoktur (Kısım 12.6). | [class.static.mfct]/2 (N4861, N4950). | doğru |
| 502a4136 | cümle | Sonuçları: | Liste girişi. | uygun |
| c0e7e2de | cümle | `const` üye fonksiyon yapılamazlar (`const`luk `this`'in özelliğidir) | N4861 [class.static.mfct]/2, N4950 [class.static.mfct]/2 ve [dcl.fct]; const, this'in türünü belirler ([class.this]/1). Test: hata. | doğru |
| cda69461 | cümle | Bir nesne belirtmeden `static` olmayan veri elemanlarına erişemezler | [expr.prim.id]/2 (N4861), [expr.prim.id.general]/3 (N4950). sizeof içindeki gibi değerlendirilmeyen kullanım erişim sayılmaz; test: hata. | doğru |
| 96af5a86 | cümle | Bir nesne belirtmeden `static` olmayan üye fonksiyon çağıramazlar | [expr.prim.id]/2 (N4861), [expr.prim.id.general]/3 (N4950); test: hata. | doğru |
| 2e2f8005 | cümle | `static` veri elemanlarına ve `private` bölüme erişebilirler, çünkü sınıfın üyesidirler | [class.static.general]/1, [class.access.general]/1-2: üye, sınıfın private öğelerini adlandırabilir. | doğru |
| 5c3fd5ea | cümle | Nesne üzerinden de çağrılabilirler, ama doğru yazım `Myclass::yardimci()` biçimidir. | [class.static]/1: üye erişim söz dizimiyle de kullanılabilir, gerekli değildir. İkinci yarı üslup tavsiyesi. | doğru |
| 1141967c | cümle | Aynı parametre yapısına sahip `static` ve `static` olmayan iki üye fonksiyon bir arada bildirilemez. | Hafif: "Aynı isimli" koşulu yazılmamış; harfiyen okununca f(int) static iken g(int) static olmayan bildirilemezmiş gibi. Kural yalnızca aynı isimli fonksiyonlar içindir (N4861 [over.load]/2.2 ve [class.static.mfct]/2; N4950 [basic.scope.scope]/4-5). C++20'den beri sondaki requires cümleleri farklıysa da kısıt uygulanmaz (testte derlendi). | eksik |
| 8226ded4 | atıf | Cilt I, Kısım 11.4 | 11.4, inline ve örtülü inline olan constexpr static elemanları anlatıyor. | uygun |
| f55943b8 | atıf | Cilt I, Kısım 12.6 | 12.6, this'in yalnızca static olmayan üye fonksiyonlarda olduğunu anlatıyor. | uygun |
| df7a2ba3 | başlık | 12.14 `static` üyeler | static veri elemanı ve static üye fonksiyon 12.2'de tanıtılmış; yeni terim yok. | uygun |

## 12.15 `mutable`

`cilt-1-temel/kisim-12-siniflar/12-15-mutable.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dd184311 | cümle | `const` üye fonksiyonların bile değiştirebileceği bir veri elemanı tanımlamak için kullanılır. | [dcl.stc]/8-9 (N4861, N4950). | doğru |
| 716bbaa1 | kod | 10 satır, ilki: `class Myclass {` | Derlendi; const nesnede get() çağrısı geçerli, yorum doğru. | uygun |
| 9483a165 | cümle | Meşru kullanımı, nesnenin **problem alanındaki değerine dahil olmayan** öğelerdir: önbellek, erişim sayacı, kilit. | Tasarım tavsiyesi; standart iddiası yok. | uygun |
| 42c6b1d6 | cümle | Veri elemanının kendisi için kullanmak, `const`luğun anlamını boşa çıkarır. | Hafif: "Veri elemanının kendisi için kullanmak" ifadesi belirsiz. mutable yalnızca static olmayan veri elemanlarına yazılabildiği için ([dcl.stc]/8) cümle her kullanımı kötülüyor gibi okunuyor; kastedilen, nesnenin problem alanındaki değerini oluşturan veri elemanları. | biçim |
| a8e77a6f | başlık | 12.15 `mutable` | Yeni terim yok; mutable anahtar sözcük. | uygun |

## 12.16 `friend` bildirimleri

`cilt-1-temel/kisim-12-siniflar/12-16-friend-bildirimleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c491c358 | cümle | Bir sınıf, `private` ve `protected` bölümüne erişim hakkını başka bir varlığa verebilir. | [class.friend]/1: fonksiyona ya da sınıfa, private ve protected üyeleri adlandırma izni. | doğru |
| a273de7e | kod | 6 satır, ilki: `class Myclass {` | İşaretteki bağlamla derlendi; üç friend da private elemana erişebildi. Yorumlar doğru. | uygun |
| 385415ab | cümle | `friend` bildirimi sınıfın neresinde yapıldığının önemi yoktur; erişim belirleyicileri onu etkilemez. | Hafif: Yazım: "`friend` bildirimi sınıfın neresinde yapıldığının önemi yoktur" cümlesinde tamlama bozuk ("bildiriminin" olmalı). İddia doğru: [class.friend]/9 (N4861, N4950). | biçim |
| 19b3f166 | cümle | Yalnızca sınıf içinde `friend` olarak bildirilen bir fonksiyonun ismi sıradan isim aramayla bulunmaz; yalnızca argümana bağlı isim arama (Kısım 16.5) ile, örneğin argümanlardan biri bu sınıf türündeyse, bulunabilir. | N4861 [namespace.memdef]/3 ve [basic.lookup.argdep]; N4950 [dcl.meaning.general]/2.1, [class.friend]/11 (Not 4), [basic.lookup.argdep]/4.2. Testte sıradan ve nitelenmiş arama bulmadı, ADL buldu. | doğru |
| 21a866d0 | cümle | Fonksiyon, sınıfın bulunduğu isim alanında (Kısım 16.2) ayrıca bildirilirse sıradan aramayla da bulunur. | N4861 [namespace.memdef]/3 (en içteki isim alanında, sınıftan önce ya da sonra eşleşen bildirim); N4950 [class.friend]/11 Örnek 8; testte derlendi. | doğru |
| f2137012 | cümle | `friend`, kapsüllemeyi delen bir araçtır; ihtiyaç duyulan en dar biçimi tercih edin. | Tasarım tavsiyesi. | uygun |
| c3cdce7f | cümle | Bütün bir sınıfa `friend` vermek yerine, yalnızca erişmesi gereken üye fonksiyona verin. | Tasarım tavsiyesi; üye fonksiyona friend verilebilir ([class.friend]/5). | uygun |
| 016e9bd9 | cümle | Sınıf şablonlarında `friend` bildirimi: **Cilt II, Kısım 4.16.** | Yönlendirme cümlesi. | uygun |
| f3799d18 | atıf | Cilt I, Kısım 16.5 | 16.5, ADL'i ve friend fonksiyonların ADL ile bulunmasını anlatıyor. | uygun |
| cf909478 | atıf | Cilt I, Kısım 16.2 | 16.2, isim alanlarını ve global isim alanını anlatıyor. | uygun |
| beabea78 | atıf | Cilt II, Kısım 4.16 | Cilt II 4.16, şablonlarda friend bildirimini anlatıyor. | uygun |
| 6d03c6d1 | başlık | 12.16 `friend` bildirimleri | Hafif: "kapsülleme" terimi kitapta ilk kez bu dosyada geçiyor; İngilizcesiyle (encapsulation) tanıtılmamış, sözlükte de yok. Cilt II 14.2'de başlık olarak yeniden kullanılıyor. | sorun |

## 12.17 Geçici nesneler

`cilt-1-temel/kisim-12-siniflar/12-17-gecici-nesneler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 86e937cb | cümle | **İsimlendirilmiş bir nesne asla geçici nesne değildir.** Geçici nesneler iki şekilde oluşur: dilin kurallarıyla örtülü olarak (örneğin `const` bir referans farklı türden bir değere bağlanırken, Kısım 2.4.5) ya da programcının açıkça yazdığı bir ifadeyle. | [class.temporary]/1-2, [dcl.init.ref]/5.4 (farklı türde geçici nesne oluşur), [expr.type.conv]; parametre nesneleri de geçici değildir (CWG 2849). | doğru |
| b0221d65 | kod | 1 satır, ilki: `Myclass{12}.func();   // programcının oluşturduğu geçici nesne` | Derlendi; üye erişimi geçici nesneyi oluşturur ([class.temporary]/2.2). | uygun |
| eda286f0 | cümle | Geçici nesnelerin ömrü, **içinde bulundukları tam ifadenin sonunda** biter. | [class.temporary]/4; istisnalara sonraki cümle değiniyor. | doğru |
| cf137c7c | cümle | Başlıca istisnası Kısım 8.3'teki *life extension*'dır. | [class.temporary]/5-6: referansa bağlanma. Öteki bağlamlar (dizi kurulumunda varsayılan argümanlar; C++23'te aralık tabanlı for, N4950 /7) "başlıca" ile dışarıda bırakılmış. | doğru |
| 64db6cc9 | cümle | `Myclass{12}` ya da referans döndürmeyen bir fonksiyonun çağrısı gibi ifadeler PR-Value (Kısım 2.4.3) kategorisindedir; PR-Value'lar `const` olmayan L-Value referanslarına bağlanamaz. | [expr.type.conv]/2, [expr.call] (referans döndürmeyen çağrı prvalue), [dcl.init.ref]/5.2. Sınıfın T& dönüşüm operatörü varsa referans PR-Value'ya değil operatörün sonucuna bağlanır (/5.1.2). Test: iki satır da hata. | doğru |
| 7206ee17 | cümle | C++17'den beri bir PR-Value, ancak gerektiğinde bir geçici nesneye dönüşür (Cilt II, Kısım 1.1.5). | [conv.rval]/1 (N4659'dan beri; N4140'ta yok), [class.temporary]/2. | doğru |
| 58ab341b | cümle | Bir defaya mahsus kullanılacak bir nesne için isim uydurmak yerine geçici nesne kullanmak kodu kısaltır; C++17'den itibaren bir nesneye `=` ile aynı türden bir PR-Value'dan ilk değer verildiğinde (`Myclass m = Myclass{12};`) ne geçici nesne ne de kopya oluşur (Kısım 13.12). | Hafif: Yazılan örnek için doğru ([dcl.init]/17.6.1; N4950 [dcl.init.general]/16.6.1), ama cümle aynı türden her PR-Value için kesin konuşuyor. PR-Value bir fonksiyon çağrısıysa ve sınıfın uygun kopyalayan/taşıyan kurucu işlevleri trivial, sonlandırıcısı trivial ya da silinmişse, gerçekleme dönüş değerini tutmak için geçici nesne oluşturup ondan trivial kopya yapabilir ([class.temporary]/3, iki sürümde de). Testte P q = f(2); için kurulan nesnenin adresi q'nunkinden farklı çıktı, P p = P{1}; için aynıydı. Atfın gösterdiği 13.12 tam da çağrı durumunu anlatıyor. | eksik |
| b7883d31 | atıf | Cilt I, Kısım 2.4.5 | 2.4.5, const T&'nin farklı türden değere geçici nesne üzerinden bağlanmasını anlatıyor. | uygun |
| 272df5ce | atıf | Cilt I, Kısım 8.3 | 8.3, life extension'ı ve istisnalarını anlatıyor. | uygun |
| 6a790a2d | atıf | Cilt I, Kısım 2.4.3 | 2.4.3, PR-Value'yu tanıtıyor. | uygun |
| c6733137 | atıf | Cilt II, Kısım 1.1.5 | Cilt II 1.1.5, PR-Value'nun gerektiğinde geçici nesneye dönüşmesini anlatıyor. | uygun |
| c7badd28 | atıf | Cilt I, Kısım 13.12 | 13.12, dönüş değerinden ilk değer verilirken kopya olmadığını anlatıyor. | uygun |
| 36e4e52d | başlık | 12.17 Geçici nesneler | Hafif: "geçici nesne" bölümün asıl terimi, ama ne burada ne daha önce geçtiği yerlerde (2.4.5, 8.3) İngilizcesiyle (temporary object) tanıtılmış; sözlükte de yok. | sorun |

## 12.18 İçsel türler

`cilt-1-temel/kisim-12-siniflar/12-18-icsel-turler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f22aa0c6 | cümle | Sınıf bloğu içinde başka bir sınıf, `enum` türü veya tür eş ismi tanımlanabilir. | [class.mem]/1 ve /3 (N4861; N4950 [class.mem.general]), [class.nest]/1. | doğru |
| c0dc803a | cümle | Bunlara **içsel tür** *(nested type)* ya da tür üyesi (Kısım 12.2) denir. | N4861 [class.mem]/3: "nested types" iç sınıfları, numaralandırmaları ve typedef/tür eş ismi üyelerini kapsar. Terim sözlükte. | doğru |
| 41e962af | kod | 6 satır, ilki: `class Liste {` | Derlendi; Liste::Dugum dışarıdan nitelenerek kullanılıyor. | uygun |
| 9c0262d1 | cümle | İçsel tür de erişim kontrolüne tabidir; `private` bölümde tanımlanırsa dışarıdan kullanılamaz. | Hafif: Denetlenen, türün kendisi değil ismidir. private bölümdeki içsel türün ismi dışarıda yazılamaz, ama tür public bir tür eş ismiyle ya da public bir fonksiyonun döndürdüğü değer auto ile alınarak dışarıdan kullanılabilir ([class.access]/4 Notu ve A::BB örneği, N4861 ve N4950; testte derlendi). "Dışarıdan kullanılamaz" bu yüzden geniş. | eksik |
| 024cceb2 | cümle | Standart kütüphane kaplarının `iterator`, `value_type`, `size_type` gibi isimleri bu mekanizmayla tanımlanmıştır. | N4861 ve N4950 [vector.overview], [container.requirements.general]: value_type, size_type, iterator üye türlerdir. "kap" ve iteratör daha önce ileri atıfla anılmış (3.9, 4.4). | doğru |
| 6ca74df5 | atıf | Cilt I, Kısım 12.2 | 12.2, tür üyelerini tanıtıyor. | uygun |
| 173d52bf | başlık | 12.18 İçsel türler | "içsel tür" İngilizcesiyle tanıtılmış, sözlükte var. | uygun |

## Geçiş (12.99)

`cilt-1-temel/kisim-12-siniflar/12-99-cilt-ii-ye-gecis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0a80bd6f | cümle | **Cilt II'ye geçiş** Sınıfların ileri araçları — tür dönüştürme operatör fonksiyonları, referans niteleyicili üye fonksiyonlar, bileşik türlerin tam koşulları — için: **Cilt II, Kısım 16.** | Sayılan üç konu Cilt II 16.1, 16.2 ve 16.6'da. | uygun |
| bf4eb7df | cümle | Kapsüllemeyi daraltan Pimpl ve Attorney-Client deyimleri için: **Cilt II, Kısım 14.** | Hafif: "Kapsüllemeyi daraltan" ters anlam veriyor: Pimpl ve Attorney-Client kapsüllemeyi değil, dışarıya açılan ayrıntıyı ve erişimi daraltır, yani kapsüllemeyi güçlendirir. Cilt II 14.2 de "bu erişimi daraltır" diyor. | biçim |
| d6625b55 | atıf | Cilt II, Kısım 16 | Cilt II Kısım 16 var ve sayılan konuları içeriyor. | uygun |
| 23bbe36e | atıf | Cilt II, Kısım 14 | Pimpl ve Attorney-Client Cilt II 14.2'de. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — f44918c7: iki parametreli kurucu işlev de örtülü dönüşüm sağlayabilir

```cpp
struct Metin { Metin(const char*, int = 0); };
void yaz(Metin);
void dene() { yaz("merhaba"); }
```

### Test 2 — 1141967c: isim farklıysa parametre listesi aynı olabilir

```cpp
struct A {
    static void f(int);
    void g(int);
    void f(int);      // sentaks hatası
};
```

### Test 3 — 9c0262d1: `private` içsel tür, ismi yazılmadan dışarıda kullanılabilir

```cpp
class Dis {
    struct Ic { int deger = 7; };
public:
    using Tur = Ic;
    static Ic ver() { return {}; }
};

int dene()
{
    auto a = Dis::ver();
    Dis::Tur b;
    Dis::Ic c;      // sentaks hatası
    return a.deger + b.deger;
}
```

### Test 4 — b05ae72a: `protected` üyeye taban sınıf nesnesi üzerinden erişilemez

```cpp
class Taban { protected: int x = 0; };
class Turemis : public Taban {
    void f(Turemis& t, Taban& b)
    {
        t.x = 1;
        b.x = 1;      // sentaks hatası
    }
};
```

### Test 5 — 912fda44: `const` parametre listesinin hemen ardına yazılır

```cpp
struct A {
    int f() const noexcept;
    int g() noexcept const;      // sentaks hatası
};
```

### Test 6 — 3b755807: `const` sonradan eklenince eski çağrılar geçerli kalır

```cpp
struct Sayac { int oku() const { return 1; } };
int dene(Sayac s, Sayac& r, Sayac* p) { return s.oku() + r.oku() + p->oku() + Sayac{}.oku(); }
```

819bdbd9 bağlama adımında ortaya çıktığı için blok olarak yazılmadı; elle denendi.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 400040e4 | `static` olan ve olmayan diye ikiye ayrılır. |  doğru |
| 0eda01d4 | Dolayısıyla `const` ve referans türünden veri elemanlarına dokunamaz (bkz. Kısım 12.10); devretme dokunabilir. |  doğru |
| c0dc803a | Bunlara **içsel tür** *(nested type)* ya da tür üyesi (Kısım 12.2) denir. |  doğru |
| a8d490d4 | `explicit` olmayan kurucu işlevlere **dönüştüren kurucu işlev** *(converting constructor)* denir. |  doğru |
| 5a1ad753 | **Bit alanının adresi alınamaz ve ona `const` olmayan bir referans bağlanamaz.** Bit alanlarının nesne içindeki yerleşimi de gerçeklemeye bağlıdır; bu yüzden bir dosya ya da ağ biçimini bit alanlarıyla tarif etmek taşınabilir değildir. |  doğru |
| 9038a745 | Sınıf bloğunda bildirimi yapılmamış bir fonksiyonun tanımını yapamazsınız. |  doğru |
| 80c6cbc5 | Ve `init()` çağrılmadan önce veri elemanları bir kez varsayılan olarak hayata gelir; iki aşamalı bir kuruluş oluşur. |  doğru |
| c0e7e2de | `const` üye fonksiyon yapılamazlar (`const`luk `this`'in özelliğidir) |  doğru |
| 21a866d0 | Fonksiyon, sınıfın bulunduğu isim alanında (Kısım 16.2) ayrıca bildirilirse sıradan aramayla da bulunur. |  doğru |
| 4a1f4263 | `this`'in türü, `const` olmayan üye fonksiyonlarda `Myclass*`, `const` üye fonksiyonlarda `const Myclass*`'tır. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-12.md`'deki 50 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 8 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

Dikkat, 99d627ab (12.12): 2026-11'deki düzeltme (satır 33) metinden bu karşılığı çıkarmıştı.
Düzeltilecek yer metin değil, sözlük.

## Akıcılık notları
