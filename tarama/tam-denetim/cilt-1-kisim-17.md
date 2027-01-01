# Tam denetim — Cilt I Kısım 17

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-16-17)

`gecisler/cilt-1-temel/kisim-16-17.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cfa29474 | cümle | Kısım 12'den bu yana her sınıf kendi başına tasarlandı. | Kısım 12–16 yalnızca tek başına sınıfları işliyor; iddia yok. | uygun |
| 855e4ada | cümle | Bu bölüm sınıflar arasındaki ilişkilerin ilkini, kalıtımı ele alıyor; çalışma zamanında, nesnenin gerçek türüne göre davranış seçebilmenin yolu da buradan geçer. | İçerikle uyuşuyor: kalıtım 17.1, has-a Kısım 21'de; dinamik davranış 17.6'da. | uygun |
| 9f8ffa86 | atıf | Cilt I, Kısım 12 | Kısım 12 sınıfları anlatıyor. | uygun |

## Kısım 17 — Kalıtım

`cilt-1-temel/kisim-17-kalitim/17-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7ee90547 | atıf | Cilt I, Kısım 17 | İddia yok; yanıltmıyor. | uygun |
| e3d91c4a | başlık | Kısım 17 — Kalıtım | 'kalıtım' sözlükte var. | uygun |

## 17.1 Kalıtım ne işe yarar

`cilt-1-temel/kisim-17-kalitim/17-01-kalitim-ne-ise-yarar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6a73a34d | cümle | **Kalıtım** *(inheritance)*, yeni bir sınıfın başka bir sınıfın üyelerini devralarak tanımlanmasıdır. | [class.derived]/2 (n4861: kurucular dışındaki üyeler devralınır; n4950: tabanın üyeleri türemiş sınıfın da üyesidir). Kurucular 17.12'de ayrıca ele alınıyor. | doğru |
| f484b9cf | cümle | Devralınan sınıfa **taban sınıf** *(base class)*, devralan sınıfa **türemiş sınıf** *(derived class)* denir. | [class.derived]/2: base class, derived. | doğru |
| 778a7885 | cümle | `public` kalıtımla kurulan ilişkiye **is-a** ilişkisi denir: her türemiş sınıf nesnesi, aynı zamanda bir taban sınıf nesnesidir. | [class.access.base]/1, /4 ve [conv.ptr]/3: public tabana dönüşüm her yerde erişilebilir; türemiş nesne taban alt nesnesi içerir ([class.derived]/3). is-a tasarım terimidir. | doğru |
| 3809bc95 | cümle | Bunun karşısında **has-a** ilişkisi vardır ve buna **composition** denir. | has-a ve composition sözlükte (Cilt I 17.1), tanıtıldıkları yerde kalın; sonraki cümle ilişkiyi veri elemanı barındırmakla tanımlıyor. | uygun |
| 16a46ded | cümle | Bir sınıf, başka bir sınıf türünden veri elemanı barındırıyorsa ilişki has-a'dır. | Tanım; Kısım 21.1 ile aynı. | uygun |
| c23c8940 | kod | 6 satır, ilki: `class Motor { /* ... */ };` | Arac yer tutucu; yorumlar doğru. | uygun |
| ca63fc82 | cümle | Bu ayrım kalıtımı doğru kullanmanın temelidir. | İddia yok; yanıltmıyor. | uygun |
| c210884b | cümle | Kod paylaşmak için kalıtım kurmayın; sorulacak soru "B, bir A mıdır?" sorusudur. | Tasarım öğüdü. | uygun |
| fa98ba31 | cümle | Cevap hayırsa *composition* kullanın. | Tasarım önerisi; terim önceden tanıtılmış. | uygun |
| 382b6466 | cümle | Taban sınıf **tamamlanmış tür** olmak zorundadır. | [class.derived]/2: taban, 'incompletely defined class' olamaz (n4861 ve n4950). Test: iki derleyici de reddetti. | doğru |
| 2ca71ac3 | cümle | Yalnızca bildirimi görülmüş bir sınıftan kalıtım yapılamaz. | [class.derived]/2; test: struct F; struct D : F {}; sentaks hatası. | doğru |
| 0e9b3e11 | başlık | 17.1 Kalıtım ne işe yarar | Giderildi: is-a relationship ve has-a relationship sözlüğe Cilt I 17.1 ile eklendi; dosyadaki öteki terimler de kayıtlı. | uygun |

## 17.2 Sözdizimi ve varsayılan kalıtım biçimi

`cilt-1-temel/kisim-17-kalitim/17-02-sozdizimi-ve-varsayilan-kalitim-bicimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| def7adc8 | cümle | C++'ta üç kalıtım biçimi vardır: `public`, `protected`, `private`. | [class.derived]/1 access-specifier: private, protected, public. | doğru |
| 672ce3eb | cümle | İlk yıl boyunca kullanacağınız `public` kalıtımdır; is-a ilişkisini kuran tek biçim odur. | [class.access.base]/1, /4: yalnızca public tabana her yerden erişilir. 'İlk yıl' öğüttür. | doğru |
| 1f7db063 | cümle | Diğer ikisi başka bir amaca hizmet eder ve Cilt II, Kısım 6.7'de ele alınıyor. | Cilt II 6.7 ikisini de anlatıyor. | uygun |
| fdc9c9b7 | kod | 1 satır, ilki: `class Der : public Base { };` | İddia yok; yanıltmıyor. | uygun |
| 405ada9e | cümle | **Kalıtım biçimini yazmayı unutursanız varsayılan uygulanır ve varsayılan `class` ile `struct` için farklıdır:** | [class.access.base]/2 (n4861 = n4950). | doğru |
| 6fb27353 | kod | 2 satır, ilki: `class  D1 : Base { };   // private kalıtım — muhtemelen istediğiniz bu değil` | [class.access.base]/2 Örnek 1 (D3, D6) ile aynı; test edildi. | uygun |
| afe14eca | cümle | Bu, yeni başlayanların düzenli olarak düştüğü bir tuzaktır. | İddia yok; yanıltmıyor. | uygun |
| 2ee38121 | cümle | `public` anahtar sözcüğünü her zaman yazın. | Öğüt. | uygun |
| 7e36c405 | atıf | Cilt II, Kısım 6.7 | 6.7 'private ve protected kalıtım'. | uygun |
| 4574a255 | başlık | 17.2 Sözdizimi ve varsayılan kalıtım biçimi | İddia yok; yanıltmıyor. | uygun |

## 17.3 Türemiş nesne nasıl hayata gelir

`cilt-1-temel/kisim-17-kalitim/17-03-turemis-nesne-nasil-hayata-gelir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 020baae5 | cümle | Bir türemiş sınıf nesnesi hayata gelirken sıra şudur: | Listeye giriş; sanal taban sınıflar Cilt II 6.11'de. | uygun |
| 03ced239 | cümle | Taban sınıfın kurucu işlevi | [class.base.init]/13.2; test: sıra 1. | doğru |
| dcf92c48 | cümle | Veri elemanları, **bildirim sırasına göre** | [class.base.init]/13.3: listedeki yazım sırasından bağımsız; test edildi. | doğru |
| a5eb1483 | cümle | Türemiş sınıfın kurucu işlevinin gövdesi | [class.base.init]/13.4. | doğru |
| 4b73ac8f | cümle | Nesnenin hayatı biterken sıra tam tersidir: önce türemiş sınıfın sonlandırıcı işlevi, sonra veri elemanları, en son taban sınıfın sonlandırıcı işlevi. | [class.dtor]/13 (n4861 /14): gövde, sonra elemanlar, sonra tabanlar, kuruluşun tersi sırada; test edildi. | doğru |
| e8d9096b | cümle | Taban sınıfın kurucu işlevine argüman geçmek isterseniz, bunu türemiş sınıfın kurucu işlev ilk değer verme listesinde yaparsınız: | [class.base.init]/1, /7. | doğru |
| a13319d9 | kod | 8 satır, ilki: `class Base {` | Derlendi; yorum doğru. | uygun |
| 5a11d218 | cümle | Taban sınıfın varsayılan kurucu işlevi yoksa ve siz de listede çağrı yapmazsanız sentaks hatası alırsınız. | [class.base.init]/9.3 + [dcl.init] default-initialize; test: sentaks hatası. Kurucu yazılan durum için; kalıtımla alınan kurucular sonraki cümlede anılıyor. | doğru |
| 9978dd40 | cümle | Taban sınıfın kurucu işlevlerini tek bildirimle kullanmanın yolu Kısım 17.12'dedir. | 17.12 bunu anlatıyor. | uygun |
| bc6be13b | atıf | Cilt I, Kısım 17.12 | 17.12 'Kalıtımla alınan kurucu işlevler'. | uygun |
| aff6055d | başlık | 17.3 Türemiş nesne nasıl hayata gelir | İddia yok; yanıltmıyor. | uygun |

## 17.4 Upcasting

`cilt-1-temel/kisim-17-kalitim/17-04-upcasting.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dc78cff0 | cümle | Türemiş sınıf göstericisi taban sınıf göstericisine, türemiş sınıf nesnesi de taban sınıf referansına örtülü olarak dönüşür (değerle kopyalama için bkz. Kısım 17.9). | [conv.ptr]/3; [dcl.init.ref]/5 (reference-compatible). Erişim koşulu aynı paragrafta veriliyor. | doğru |
| f287cde1 | cümle | Buna **upcasting** denir. | upcasting sözlükte çevrilmedi diye kayıtlı (Cilt I 17.4), tanıtıldığı yerde kalın. | uygun |
| 85f185e2 | cümle | `public` kalıtımda her türemiş nesne zaten bir taban sınıf nesnesi olduğu için dönüşüm her yerde yapılabilir (istisnası, aynı taban sınıfın nesnede birden çok kez bulunabildiği çoklu kalıtımdır; Cilt II, Kısım 6.11). | [conv.ptr]/3 ve [class.access.base]/4-5 (iki sürüm): dönüşümü yalnızca erişilemeyen ya da çift anlamlı taban engeller; public kalıtımda erişim her yerde vardır. Yinelenen tabanda iki derleyici çift anlamlılık hatası verdi. | doğru |
| 5c6c8a68 | cümle | `private` ya da `protected` kalıtımda taban sınıfa her yerden erişilemez; erişilemeyen yerde (ör. sınıfı yalnızca kullanan kodda) bu örtülü dönüşüm sentaks hatasıdır. | [class.access.base]/4–5, [conv.ptr]/3; test: private tabana dönüşüm sentaks hatası. | doğru |
| 26cfd077 | cümle | Nerelerde geçerli olduğu Cilt II, Kısım 6.7'dedir. | 6.7 dönüşümün üyelerde ve friend'lerde yapılabildiğini söylüyor. | uygun |
| 9c85a7c1 | kod | 4 satır, ilki: `Der d{5};` | Bağlamıyla iki derleyicide C++20 ve C++23 ile derlendi; üç dönüşüm de geçerli ([conv.ptr]/3, [dcl.init.ref]), son satır 17.9daki dilimlenmeye atıf veriyor. | uygun |
| 90074326 | cümle | Çok biçimliliğin (Kısım 17.6) tamamı bu dönüşümün üzerine kuruludur: taban sınıf göstericisi veya referansı tutarsınız, ardındaki gerçek nesnenin ne olduğunu bilmeden çalışırsınız. | [class.virtual]/10 (Note 3) ile uyumlu; çok biçimlilik için 17.6'ya atıf var. | uygun |
| f4169d72 | atıf | Cilt I, Kısım 17.9 | 17.9 değerle kopyalamayı anlatıyor. | uygun |
| deb8af96 | atıf | Cilt II, Kısım 6.11 | Cilt II, Kısım 6.11 aynı taban sınıfın nesnede iki kez bulunduğu çoklu kalıtımı ve doğan çift anlamlılığı anlatıyor. | uygun |
| 153629fc | atıf | Cilt II, Kısım 6.7 | 6.7 erişilebilir olduğu yerleri veriyor. | uygun |
| 120503b3 | atıf | Cilt I, Kısım 17.6 | İddia yok; yanıltmıyor. | uygun |
| 0ba7786c | başlık | 17.4 Upcasting | Başlıktaki terim sözlükte (Cilt I 17.4), çevrilmeme gerekçesi 3. bölümde. | uygun |

## 17.5 İsim arama: türemiş sınıf taban sınıftaki ismi gölgeler

`cilt-1-temel/kisim-17-kalitim/17-05-isim-arama-turemis-sinif-taban-sinifi-gizler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 87e44f72 | cümle | Kalıtımda sık düşülen bir tuzaktır: kod çoğu zaman derlenir, ama beklediğiniz fonksiyon çağrılmaz. | Tuzağın tanıtımı; ayrıntı aynı başlıkta: ad türemiş sınıfta bulununca tabana bakılmaz ([class.member.lookup]). Yanıltmıyor. | uygun |
| b66c2a1f | kod | 13 satır, ilki: `class Base {` | [class.member.lookup]; test: Der::func(double) çağrıldı. | uygun |
| 281de093 | cümle | Üye ismi aranırken arama, ismi bulduğu ilk sınıfta durur. | [class.member.lookup]/4 (n4861), /3 (n4950): C'de bildirim bulunursa tabanlara bakılmaz. | doğru |
| f957bc17 | cümle | `func` ismi `Der` içinde bulunduğu için taban sınıfa hiç bakılmaz. | Aynı paragraf; test edildi. | doğru |
| 4bf31957 | cümle | **Taban sınıf ile türemiş sınıfın fonksiyonları arasında kendiliğinden *function overloading* olmaz**, çünkü farklı kapsamlardadırlar; `using` bildirimiyle (Kısım 16.3) aynı kapsama taşınabilirler. | [over.dcl]/1 (n4861): türemiş sınıfın üyesi tabandaki aynı adlı üyeyle aynı kapsamda değildir; n4950 [class.member.lookup]/3–4 aynı sonuç. using: [namespace.udecl]/15 (n4861), /12 (n4950). | doğru |
| aeddfa18 | cümle | Bunu istemiyorsanız taban sınıftaki ismi türemiş sınıf kapsamına taşıyın: | İddia yok; yanıltmıyor. | uygun |
| 398656ea | kod | 11 satır, ilki: `class Der : public Base {` | Test: func(12) → Base, func(1.5) → Der, iki derleyici, C++20/23. | uygun |
| e3218fe8 | cümle | İmzalar birebir aynı olursa çift anlamlılık hatası **oluşmaz**; türemiş sınıftaki fonksiyon seçilir. | [namespace.udecl]/14 (n4861), /11 (n4950): türemiş sınıftaki gizler/geçersiz kılar; test edildi. CWG2555 bunu değiştirmiyor. | doğru |
| 3630c2ea | cümle | `using` bildirimini taban sınıfın `private` bölümündeki bir fonksiyon için yaparsanız, bildirimin kendisi sentaks hatası olur. | [namespace.udecl]/17 (n4861), /14 (n4950): adı geçen her bildirim erişilebilir olmalı (overload'lardan biri bile private ise hata). friend istisnası 12.3'te genel olarak söylenmiş; burada yanıltmıyor. | doğru |
| a80b9b99 | atıf | Cilt I, Kısım 16.3 | 16.3 using bildirimini anlatıyor (isim alanı örneğiyle). | uygun |
| 2d4bbb91 | başlık | 17.5 İsim arama: türemiş sınıf taban sınıftaki ismi gölgeler | 'gölgelenme' ve 'isim arama' sözlükle uyumlu. | uygun |

## 17.6 Çalışma zamanı çok biçimliliği

`cilt-1-temel/kisim-17-kalitim/17-06-calisma-zamani-cok-bicimliligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fa22ce6e | cümle | Şimdiye kadar hangi fonksiyonun çağrılacağına derleyici derleme zamanında karar veriyordu; buna **static binding** denir. | Terim sözlükte (Cilt I 17.6), kalın. Önceki kısımların örneklerinde sanal çağrı ya da fonksiyon göstericisi üzerinden çağrı yok, bu yüzden şimdiye kadar sözü doğru. | uygun |
| 3b40b603 | cümle | Kalıtım, kararın çalışma zamanına bırakılmasına imkân verir; buna **dynamic binding** veya **late binding** denir. | [class.virtual]: sanal çağrıda çalışan fonksiyon nesnenin dinamik türüne bağlıdır. Terimler sözlükte (Cilt I 17.6). | doğru |
| 05fb590c | cümle | Aynı çağrının, nesnenin gerçek türüne göre farklı fonksiyonları çalıştırmasına **çok biçimlilik** *(polymorphism)* denir. | [class.virtual]/10 Not, [expr.call]/2 (n4861 /3): son geçersiz kılan dinamik türe göre seçilir. | doğru |
| 4add3a14 | cümle | Bunun için taban sınıftaki fonksiyonu `virtual` olarak bildirirsiniz; böyle bir fonksiyona **sanal fonksiyon** *(virtual function)*, türemiş sınıfta aynı isim, parametre listesi ve niteleyicilerle (ör. `const`) yeniden bildirilmesine **geçersiz kılma** *(overriding)* denir. | [class.virtual]/1–2 (n4861: ad, parametre listesi, cv, ref niteleyicisi; n4950: 'corresponds' + /7). Dönüş türü tanımın parçası değil, ayrı koşuldur (/8). | doğru |
| 720c32f5 | cümle | En az bir sanal fonksiyon bildiren ya da devralan sınıfa **çok biçimli sınıf** *(polymorphic class)* denir. | [class.virtual]/1: n4861 'declares or inherits', n4950 'class with a virtual member function'. | doğru |
| d8d385f9 | cümle | Karar çalışma zamanına ancak çağrı gösterici ya da referans üzerinden yapılırsa bırakılır; üye fonksiyonun içinden yapılan nitelenmemiş çağrı da `this` göstericisi (Kısım 12.6) üzerinden yapılmış sayılır (bkz. Kısım 17.9; istisnalar Cilt II, Kısım 6.2): | [expr.call]/2 (n4861 /3), [class.virtual]/10 Not; örtülü this: [class.mfct.non-static]/3 (n4861), [class.mfct.non.static]/2 (n4950). Nitelenmiş çağrı ve kurucu/sonlandırıcı istisnaları Cilt II 6.2'de. | doğru |
| 1b1de544 | kod | 13 satır, ilki: `class Sekil {` | Doğru; test: dinamik türün ciz'i çağrıldı. | uygun |
| c78997f7 | cümle | `goster` fonksiyonu `Daire` sınıfını tanımaz, tanımak zorunda da değildir. | İddia yok; yanıltmıyor. | uygun |
| 28c013f9 | cümle | Yarın yazacağınız yeni bir `Sekil` türü için de aynı fonksiyon çalışır. | [class.virtual]/2, [expr.call]/2; test edildi. | doğru |
| 8c67146b | cümle | Kazanç budur. | İddia yok; yanıltmıyor. | uygun |
| 37173f6b | cümle | **`override` yazın.** Yazmasanız da olur, ama yazarsanız derleyici gerçekten bir taban sınıf fonksiyonunu geçersiz kıldığınızı doğrular. | [class.virtual]/5: override yazılıp hiçbir taban fonksiyonu geçersiz kılınmazsa program hatalıdır. /1: yazmak zorunlu değil. | doğru |
| e1e80e11 | cümle | İmzada ufak bir hata yaptığınızda sessizce yeni bir fonksiyon tanımlamış olmazsınız, hata alırsınız. | [class.virtual]/5; test: const unutulunca sentaks hatası. | doğru |
| af0a46cd | cümle | Türemiş sınıfta `virtual` anahtar sözcüğünü tekrar yazmak gerekmez; sanal bir fonksiyonu geçersiz kılan fonksiyon da sanaldır ve hiyerarşinin geri kalanında öyle kalır. | [class.virtual]/1 ve dipnotu (virtual yinelemesi gereksiz); test edildi. | doğru |
| d43e31c9 | cümle | Aynı isimli ama parametre listesi ya da `const` niteleyicisi farklı bir fonksiyon ise geçersiz kılmaz, Kısım 17.5'teki gibi tabandaki ismi gölgeler. | [class.virtual]/3 Not (D::f(int) gizler), /2; test: const'suz sürüm geçersiz kılmadı. | doğru |
| bef72e91 | cümle | **`final` ile geçersiz kılmayı ya da türetmeyi kapatabilirsiniz.** Sanal bir fonksiyonun bildiriminde `final` yazılırsa, o fonksiyonu bu sınıftan türemiş sınıflarda geçersiz kılmak sentaks hatasıdır. | [class.virtual]/4; test edildi. | doğru |
| 2328aef2 | cümle | Sınıf tanımında sınıf adından sonra `final` yazılırsa o sınıf taban sınıf olarak kullanılamaz; ondan sınıf türetmek sentaks hatasıdır. | [class.pre]/5; test edildi. | doğru |
| 4780710d | cümle | Böylece bir sanal fonksiyonun artık geçersiz kılınmayacağını ya da bir sınıfın türetilmek için tasarlanmadığını derleyiciye denetletirsiniz: | İddia yok; yanıltmıyor. | uygun |
| 802491a9 | kod | 14 satır, ilki: `class Kare : public Sekil {` | Hata yorumları iki derleyicide doğrulandı; öteki satırlar derlendi. | uygun |
| e8b08a2a | cümle | `override` ile `final` birlikte yazılabilir; sıraları önemli değildir. | [class.mem]: virt-specifier-seq sıra koymaz, her biri en çok bir kez; 'final override' derlendi. | doğru |
| 890b45c1 | cümle | Üye fonksiyonlarda ikisi de yalnızca sanal bir fonksiyonun sınıf içindeki bildiriminde yazılır: sanal olmayan bir fonksiyona yazmak da, sınıf dışındaki tanımda (Kısım 12.5) yazmak da sentaks hatasıdır. | [class.mem]/14 (n4861), [class.mem.general]/15 (n4950): yalnızca sanal üye fonksiyonun ilk bildiriminde; test: üç yanlış kullanım da hata. | doğru |
| 7cd2dbed | cümle | `override` ve `final` aslında anahtar sözcük değil, birer **özel anlamlı isim** *(identifier with special meaning)* sayılır: yalnızca üye fonksiyon bildiriminde parametre listesi ve niteleyicilerden sonra (`final` ayrıca sınıf tanımında sınıf adından hemen sonra) özel anlam taşırlar, başka yerde sıradan isimdir; örneğin `int final = 0;` geçerlidir. | [lex.name]/2 Tablo 4, [class.pre]/5; konum [class.mem] sözdiziminden. 'int final = 0;' ve final/override adlı değişken-fonksiyon derlendi. | doğru |
| 0705d402 | atıf | Cilt I, Kısım 12.6 | İddia yok; yanıltmıyor. | uygun |
| 5a569f73 | atıf | Cilt I, Kısım 17.9 | 17.9 nesne üzerinden çağrıyı gösteriyor. | uygun |
| 45c04566 | atıf | Cilt II, Kısım 6.2 | 6.2 istisnaları sayıyor. | uygun |
| a9f13510 | atıf | Cilt I, Kısım 17.5 | İddia yok; yanıltmıyor. | uygun |
| 1163d780 | atıf | Cilt I, Kısım 12.5 | 12.5 sınıf dışındaki tanımı anlatıyor. | uygun |
| 87f414d9 | başlık | 17.6 Çalışma zamanı çok biçimliliği | Dosyadaki terimlerin hepsi sözlükte. | uygun |

## 17.7 Sanal sonlandırıcı işlev

`cilt-1-temel/kisim-17-kalitim/17-07-sanal-sonlandirici-islev.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0190aacb | cümle | Dinamik ömürlü bir nesneyi taban sınıf göstericisi üzerinden siliyorsanız, taban sınıfın sonlandırıcı işlevi **`virtual` olmak zorundadır.** | [expr.delete]/3 (n4861, n4950): statik tür dinamik türden farklıysa tabanın sanal sonlandırıcısı olmalı, yoksa tanımsız. C++20'nin 'destroying operator delete' istisnası kitapta hiç geçmiyor, burada yanıltmıyor. | doğru |
| 47c10a35 | kod | 2 satır, ilki: `Sekil* p = new Daire;` | [expr.delete]/3; 17.6'daki Sekil/Daire ile geçerli. | uygun |
| e0ee2861 | cümle | Kural: **çok biçimli olarak kullanılacak her taban sınıfın sonlandırıcı işlevi `virtual` olmalıdır.** | Tasarım kuralı (standart yalnızca silme durumunda ister); koşulu sonraki cümlede. | uygun |
| 217c1e37 | cümle | Unutulur ve türemiş sınıf nesnesi taban sınıf göstericisi üzerinden silinirse sonuç tanımsız davranıştır. | [expr.delete]/3 (aynı istisna notuyla). | doğru |
| 882d91b9 | cümle | Derleyicinin bunu bildirmesi gerekmez. | [defns.undefined]: standart hiçbir gerek koymaz; [intro.compliance] bildirim gereğini tanımsız davranışa yüklemez. | doğru |
| 035b4f46 | başlık | 17.7 Sanal sonlandırıcı işlev | İddia yok; yanıltmıyor. | uygun |

## 17.8 Soyut sınıflar

`cilt-1-temel/kisim-17-kalitim/17-08-soyut-siniflar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5ca6eb20 | cümle | Bazı taban sınıfların kendi başına anlamı yoktur; yalnızca arayüz tanımlarlar. | [class.abstract]/1 Not ile uyumlu. | uygun |
| 02d62ab9 | cümle | Böyle sınıflarda fonksiyonu, tanımlamak zorunda kalmadan bildirmek istersiniz. | [class.virtual]/12: saf olmayan sanal fonksiyon tanımlanmalı; [class.abstract]/2: saf olan yalnızca nitelenmiş adla çağrılırsa. (Saf sanal sonlandırıcı tanım ister, [class.dtor]/11; burada konu edilmiyor.) | doğru |
| 77d99c2d | cümle | Bunun için **saf sanal fonksiyon** *(pure virtual function)* kullanılır: | [class.abstract]/2. | doğru |
| 084ba08e | kod | 5 satır, ilki: `class Sekil {` | [class.abstract]/2; derlendi. | uygun |
| 86d292b2 | cümle | En az bir saf sanal fonksiyonu olan sınıfa **soyut sınıf** *(abstract class)* denir. | [class.abstract]/2, /4 (n4861: 'contains or inherits' ve son geçersiz kılanı saf olan). | doğru |
| 642ac682 | cümle | Soyut sınıf türünden nesne oluşturulamaz; yalnızca gösterici ve referans tanımlanabilir. | [class.abstract]/2–3. 'Türemiş nesnenin alt nesnesi olarak' istisnası 17.1 ve 17.3'ten anlaşılıyor; yanıltmayan sadeleştirme. Test: sentaks hatası. | doğru |
| e2109d50 | cümle | Hiyerarşide geçersiz kılınmamış bir saf sanal fonksiyon kalırsa türemiş sınıf da soyut olur. | [class.abstract]/4; test: T t; sentaks hatası. | doğru |
| e377c95a | cümle | Soyut olmayan sınıflara **somut sınıf** *(concrete class)* denir. | Yerleşik terim (standart tanımlamaz); sözlükte var. | uygun |
| 00a15380 | başlık | 17.8 Soyut sınıflar | İddia yok; yanıltmıyor. | uygun |

## 17.9 Nesne dilimlenmesi

`cilt-1-temel/kisim-17-kalitim/17-09-nesne-dilimlenmesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e95eee5e | cümle | Türemiş sınıf nesnesini taban sınıf türüne **değerle** kopyalarsanız türemiş kısım kaybolur. | [class.copy.ctor]/14, [dcl.init.ref]/5: tabanın kopyalayan kurucusu yalnızca taban alt nesnesine bağlanır; test edildi. | doğru |
| 02d45376 | cümle | Buna **nesne dilimlenmesi** *(object slicing)* denir. | Terim İngilizcesiyle tanıtılmış, sözlükte Cilt I 17.9. | uygun |
| 17b0b1bf | cümle | Aşağıdaki örnekte `Sekil`, Kısım 17.6'daki soyut olmayan sınıftır; Kısım 17.8'deki soyut `Sekil` ile `Sekil s = d;` yazımı sentaks hatası olurdu, çünkü soyut sınıf türünden nesne oluşturulamaz. | [class.abstract]/2; test: soyut S ile 'S s = t;' sentaks hatası. | doğru |
| bacd6e04 | kod | 5 satır, ilki: `Daire d;` | Test: s.ciz() → Sekil, r.ciz() → Daire. | uygun |
| 0935c219 | cümle | Kural buradan çıkar: **çok biçimli davranış istiyorsanız gösterici veya referans kullanın, değer kullanmayın.** | [expr.call]/2, [class.virtual]/10 Not. | doğru |
| 8459bf6a | cümle | Bu, fonksiyon parametreleri için de geçerlidir; taban sınıf türünü değerle parametre olarak almayın. | Öğüt; soyut tabanda zaten sentaks hatası ([class.abstract]/3 Not). | uygun |
| 0ecf6d4a | atıf | Cilt I, Kısım 17.6 | 17.6'daki Sekil soyut değil. | uygun |
| a6c0225a | atıf | Cilt I, Kısım 17.8 | 17.8'deki Sekil soyut. | uygun |
| 111d841d | başlık | 17.9 Nesne dilimlenmesi | Sözlükle uyumlu; tanıtım biçimi c4563f0e'de. | uygun |

## 17.10 Kaçınılması gereken üç şey

`cilt-1-temel/kisim-17-kalitim/17-10-kacinilmasi-gereken-uc-sey.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 76db6419 | cümle | **Kod paylaşmak için kalıtım kurmayın.** Taban sınıfın arayüzünde türemiş sınıf için anlamsız olan bir öğe varsa o sınıftan kalıtım yapılmamalıdır. | Tasarım öğüdü. | uygun |
| b17dd15c | cümle | Bu duruma **improper inheritance** denir; doğru araç *composition*'dır. | Terim kalın yazılıp açıklanıyor; normatif iddia yok. | uygun |
| 81c97e1f | cümle | **Kurucu ve sonlandırıcı işlevlerin içinden sanal fonksiyon çağırmayın.** Taban sınıfın kurucu işlevi çalışırken nesne henüz türemiş tür değildir; sanal çağrı türemiş sınıfa gitmez, taban sınıfta kalır. | [class.cdtor]/4 (iki sürüm): çalışmakta olan kurucu ya da sonlandırıcının sınıfındaki son geçersiz kılan çağrılır. Eski sorun hemen ardından gelen saf sanal cümlesiyle giderildi ([class.abstract]/6). | doğru |
| 66796d3c | cümle | Fonksiyon taban sınıfta saf sanalsa (Kısım 17.8) böyle bir sanal çağrı, fonksiyonun gövdesi yazılmış olsa bile tanımsız davranıştır. | [class.abstract]/6 (iki sürüm): soyut sınıfın kurucu ya da sonlandırıcı işlevinden, kurulan ya da yıkılan nesne için saf sanal fonksiyona sanal çağrı tanımsızdır; gövdenin yazılmış olması istisna sayılmaz. | doğru |
| e5f50476 | cümle | Sonlandırıcı işlevde durum simetriktir. | [class.cdtor]/4 kurucu ve sonlandırıcıyı birlikte söyler; test edildi. | doğru |
| a5a0d21b | cümle | Sebebi Cilt II, Kısım 6.2'de anlatılıyor; şimdilik kural olarak alın. | 6.2 sebebi anlatıyor. | uygun |
| 4332ea3e | cümle | **Geçersiz kılan fonksiyonda farklı varsayılan argüman vermeyin.** Varsayılan argümanlar çalışma zamanında değil, derleme zamanında ve göstericinin ya da referansın **statik türüne** *(static type)*, yani derleme zamanında bilinen türüne göre (Kısım 19.1) seçilir. | [dcl.fct.default]/10 (iki sürüm): sanal çağrı, nesneyi gösteren gösterici ya da referansın statik türüyle belirlenen bildirimin varsayılan argümanlarını kullanır. statik tür sözlükte Cilt I 17.10. | doğru |
| 62a24f6a | cümle | Aşağıdaki kod, çağrılan gövde ile kullanılan argümanın uyuşmadığı, bulunması zor bir hata üretir: | [dcl.fct.default]/10; test: gövde Der, argüman 10. | doğru |
| 3bb73639 | kod | 12 satır, ilki: `class Base {` | [dcl.fct.default]/10. Gövdeler eklenip çalıştırıldı: iki derleyicide iki sürümde Der::f 10 argümanıyla çağrıldı. | uygun |
| 95e435df | atıf | Cilt I, Kısım 17.8 | Kısım 17.8 saf sanal fonksiyonu tanıtıyor. | uygun |
| e4c401e1 | atıf | Cilt II, Kısım 6.2 | 6.2'nin üçüncü maddesi 17.10'a geri atıf veriyor. | uygun |
| 5f09c186 | atıf | Cilt I, Kısım 19.1 | Kısım 19.1 statik ve dinamik türü tanımlıyor ve 17.10a geri atıf veriyor. | uygun |
| 37b1d059 | başlık | 17.10 Kaçınılması gereken üç şey | Giderildi: improper inheritance sözlükte (Cilt I 17.10), statik türün ilk geçtiği yer Cilt I 17.10 olarak düzeltilmiş ve metinde İngilizcesiyle tanıtılmış. | uygun |

## 17.11 Türemiş sınıfta kopyalama ve taşıma

`cilt-1-temel/kisim-17-kalitim/17-11-turemis-sinifta-kopyalama-ve-tasima.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7a0fa89e | cümle | Kopyalama ve taşıma fonksiyonlarını yazmazsanız derleyicinin yazdıkları türemiş sınıfta da doğru sırayı izler: önce taban sınıf kısmını, sonra veri elemanlarını kopyalar ya da taşır (Kısım 13.2). | [class.copy.ctor]/14, [class.copy.assign]/12: önce tabanlar, sonra elemanlar bildirim sırasıyla. | doğru |
| 2e43c509 | cümle | Çoğu sınıfta yapmanız gereken bir şey yoktur. | İddia yok; yanıltmıyor. | uygun |
| b577302c | cümle | **Bu fonksiyonları kendiniz yazarsanız taban sınıf kısmı da sizin sorumluluğunuzdadır.** Kopyalayan ya da taşıyan kurucu işlevin ilk değer verme listesinde taban sınıfı anmazsanız, taban sınıf kısmı kopyalanmaz ya da taşınmaz; taban sınıfın varsayılan kurucu işleviyle kurulur: | [class.base.init]/9.3 (n4950 istisnası yalnızca örtülü tanımlanan kopyalama/taşıma kurucusu); test edildi. | doğru |
| 52115903 | kod | 18 satır, ilki: `class Hesap {` | Test: gun 90, no 0. | uygun |
| 70ab986b | cümle | Program derlenir, ama `b` yarım bir kopyadır. | Test: iki derleyicide -pedantic-errors ile derlendi, no() == 0. | doğru |
| 34ad12ff | cümle | Taban sınıfın varsayılan kurucu işlevi olmasaydı unutmak sentaks hatası olurdu (Kısım 17.3). | [class.base.init]/9.3, [dcl.init]; test: sentaks hatası. | doğru |
| 7f0550f4 | cümle | Doğrusu, kaynağı taban sınıfın kurucu işlevine de geçirmektir. | [class.base.init]/7. | doğru |
| 8d72d187 | cümle | `other` bir türemiş sınıf nesnesidir, ama taban sınıfın `const Hesap&` parametresi onun taban sınıf kısmına bağlanır (Kısım 17.4). | [dcl.init.ref]/5; [conv.ptr]/3 koşulu public kalıtımda sağlanıyor. | doğru |
| cdf8f389 | cümle | Atama fonksiyonunda aynı iş, taban sınıfın atama fonksiyonunu adıyla çağırarak yapılır: | [class.copy.assign]/12.1: derleyicinin yazdığı da nitelenmiş gibi çağırır. | doğru |
| 9215cc3e | kod | 22 satır, ilki: `class VadeliHesap : public Hesap {` | Dört fonksiyon test edildi; derlendi, iki kısım da aktarıldı. | uygun |
| 2641f18b | cümle | **Taban sınıfın atama fonksiyonunu çağırmazsanız** taban sınıf kısmı eski değerinde kalır. | Kullanıcının yazdığı operator= gövdesi neyi atarsa o değişir; örtülü atama yalnızca örtülü tanımlananda ([class.copy.assign]/12). | doğru |
| 9ed72629 | cümle | Bu da derlenir. | Aynı dayanak: tabanı atamamak bir kural ihlali değil. | doğru |
| 29910ea0 | cümle | **Çağrıyı `Hesap::` ile niteleyin.** Yalnızca `operator=(other)` yazarsanız türemiş sınıftaki isim taban sınıftakini gölgeler (Kısım 17.5) ve fonksiyon kendisini çağırır. | [class.copy.assign]/8: tabanın ataması türemiş sınıfınkince hep gizlenir; 'operator=(other)' L-Value ile kopyalayan atamanın kendisini seçer. | doğru |
| e25d9baf | cümle | **`std::move(other)`'ı taban sınıfa geçirmek `sube_`'yi etkilemez.** `std::move` bir şey taşımaz (Kısım 2.4.7); taban sınıfın fonksiyonu yalnızca kendi kısmını taşır. | [class.copy.ctor], [dcl.init.ref]/5: Hesap&& yalnızca taban alt nesnesine bağlanır; test edildi. | doğru |
| f28e8017 | cümle | Bu yüzden sonraki satırda `other.sube_` hâlâ kullanılabilir. | Aynı dayanak; test: sube 'abc' olarak taşındı. | doğru |
| 43489db6 | cümle | Örnekteki dört fonksiyon yalnızca kuralı göstermek içindir; yazılmasalar derleyicinin yazdıkları aynı işi yapardı. | [class.copy.ctor]/14, [class.copy.assign]/12; sınıf başka özel üye bildirmiyor, dördü de örtülü yazılır; test: noexcept de aynı. | doğru |
| 388d5062 | cümle | *Rule of Zero* (Kısım 13.9) türemiş sınıflar için de geçerlidir: bu fonksiyonları yalnızca türemiş sınıfın kendisi bir kaynak yönetiyorsa yazın. | Öğüt; Kısım 13.9 ile tutarlı. | uygun |
| 72929569 | atıf | Cilt I, Kısım 13.2 | 13.2 taban–eleman sırasını söylüyor ve 17.11'e geri atıf veriyor. | uygun |
| 26a70993 | atıf | Cilt I, Kısım 17.3 | 17.3 varsayılan kurucu yoksa hatayı anlatıyor. | uygun |
| 03ddfca8 | atıf | Cilt I, Kısım 17.4 | 17.4 taban referansına dönüşümü anlatıyor. | uygun |
| b064b901 | atıf | Cilt I, Kısım 17.5 | İddia yok; yanıltmıyor. | uygun |
| e87906b8 | atıf | Cilt I, Kısım 2.4.7 | 2.4.7'nin birinci maddesi. | uygun |
| 78054e82 | atıf | Cilt I, Kısım 13.9 | İddia yok; yanıltmıyor. | uygun |
| 93c22478 | başlık | 17.11 Türemiş sınıfta kopyalama ve taşıma | İddia yok; yanıltmıyor. | uygun |

## 17.12 Kalıtımla alınan kurucu işlevler

`cilt-1-temel/kisim-17-kalitim/17-12-kalitimla-alinan-kurucu-islevler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dd69aa17 | cümle | Taban sınıfın kurucu işlevleri türemiş sınıfın kurucu işlevi sayılmaz. | [class.derived]/2 (n4861: kurucular devralınanların dışında; n4950 Not 2: 'explicitly inherited'). | doğru |
| 5e946c96 | cümle | Türemiş sınıf bileşik tür değilse (Kısım 3.10) ve nesnesini de aynı argümanlarla kurmak isterseniz, her biri için argümanları taban sınıfa geçiren ayrı bir kurucu işlev yazmanız gerekir (Kısım 17.3). | [class.base.init]/7; bileşik tür istisnası [dcl.init.aggr]/1–2 (C++17'den beri public tabanlı bileşik tür). | doğru |
| dbf2cd2e | cümle | C++11'den itibaren bunun yerine tek bir `using` bildirimi yazılabilir: | n3337 [class.inhctor]; bugünkü kural [namespace.udecl]/2–3 (P0136R1). | doğru |
| 8737b1af | kod | 19 satır, ilki: `class Belge {` | Derlendi, sayfa değerleri 40/1/12 (test). | uygun |
| 05c3ad24 | cümle | Türemiş sınıf nesnesini kurmakta böyle kullanılan taban sınıf kurucu işlevine **kalıtımla alınan kurucu işlev** *(inherited constructor)* denir. | [class.inhctor.init]/1 'inherited'; sözlükte var. | doğru |
| 17c7fcc4 | cümle | **Taban sınıf kısmını bu kurucu işlev, nesnenin geri kalanını derleyici kurar.** Türemiş sınıfın veri elemanları, varsayılan kurucu işlevi derleyici yazmış gibi hayata gelir: sınıf içi ilk değeri (Kısım 12.11) olan onu alır, olmayana *default-initialization* uygulanır. | [class.inhctor.init]/1: gerisi 'defaulted default constructor' gibi; [class.base.init]/9. CWG2504 yalnızca sanal tabanı ilgilendiriyor. | doğru |
| bd26a689 | cümle | `onayli_`'ya ilk değer verilmeseydi, otomatik ya da dinamik ömürlü bir `Rapor` nesnesinde değeri belirsiz kalırdı. | [class.inhctor.init]/1: öteki elemanlar varsayılan kurucu işlevle kuruluyormuş gibi ilk değer alır; [basic.indet]/1 otomatik ve dinamik ömürde değeri belirsiz bırakır, statik ömürde [basic.start.static]/2 sıfırlar. | doğru |
| f1ea97f6 | cümle | Bu yüzden `using` ile kurucu işlev alan sınıfın veri elemanlarına sınıf içinde ilk değer verin. | Öğüt. | uygun |
| 47148123 | cümle | **Kurucu işlevin özellikleri değişmez.** Varsayılan argümanları geçerlidir; `explicit` olan `explicit` kalır: | [namespace.udecl]/16 (n4861), /13 (n4950): tabanın kurucusu olduğu gibi aday olur; explicit için test: örtülü dönüşüm hata, varsayılan argüman geçerli. | doğru |
| a9c8faac | kod | 3 satır, ilki: `Belge b{"taslak"};` | İki hata satırı da iki derleyicide hata verdi. | uygun |
| 67f893f5 | cümle | `Rapor y{b};` satırı ayrı bir kuralı gösterir: taban sınıfın **kopyalayan ve taşıyan kurucu işlevleri** bu yolla kullanılamaz; elinizdeki bir `Belge` nesnesinden `Rapor` kurulmaz. | [over.match.funcs]/8 (n4950 [over.match.funcs.general]): tek argümanlı kopyalama/taşıma kurucusu aday olmaz; test: Belge'den Rapor kurulamıyor. | doğru |
| c51fe806 | cümle | Bunu istiyorsanız `const Belge&` alan bir kurucu işlevi kendiniz yazın. | İddia yok; yanıltmıyor. | uygun |
| 78525f38 | cümle | **Erişimi `using` bildiriminin yeri belirlemez.** Taban sınıfta `protected` olan bir kurucu işlev, bildirimi `public` bölüme yazsanız da dışarıdan kullanılamaz. | [namespace.udecl]/19 (n4861), /16 (n4950): using bildiriminin erişimi yok sayılır; test edildi. | doğru |
| c09c4f7c | cümle | Öteki üye fonksiyonlarda (Kısım 17.5) ise bildirimin yazıldığı bölüm geçerlidir: | Aynı paragrafın ilk cümlesi ve Örnek 9. | doğru |
| f73c8203 | kod | 16 satır, ilki: `class Cihaz {` | y.no() derlendi; Yazici(int) dışarıdan kurulamıyor (test). | uygun |
| 810175a6 | cümle | Türemiş sınıf kendi kurucu işlevlerini de yazabilir; aynı parametrelerle ikisi de varsa türemiş sınıfınki seçilir. | [namespace.udecl]/14 (n4861), /11 (n4950) D2(int) örneği; test: türemiş sınıfınki seçildi. | doğru |
| 16518366 | cümle | Bu `using` bildiriminde yalnızca **doğrudan** taban sınıfın adı yazılabilir. | [namespace.udecl]/3; test: dolaylı taban sentaks hatası. | doğru |
| 8f66948e | cümle | Birden çok taban sınıfı olan sınıflar için: **Cilt II, Kısım 6.10.** | Cilt II, Kısım 6.10 birden çok tabandan kurucu işlev almayı ve çift anlamlılığı anlatıyor. | uygun |
| d566ee1e | cümle | Bu bildirim en çok, taban sınıfa yeni veri elemanı eklemeyen küçük sınıflarda işe yarar; Kısım 18.4'te kendi hata sınıfınızı yazarken karşınıza çıkacak. | 18.4'teki VeritabaniHatasi tam bu biçimde. | uygun |
| 3bf51e1e | atıf | Cilt I, Kısım 3.10 | 3.10 bileşik türü tanıtıyor. | uygun |
| bb04c06b | atıf | Cilt I, Kısım 17.3 | İddia yok; yanıltmıyor. | uygun |
| 275229ca | atıf | Cilt I, Kısım 12.11 | İddia yok; yanıltmıyor. | uygun |
| 0f694962 | atıf | Cilt I, Kısım 17.5 | 17.5 using ile üye taşımayı anlatıyor. | uygun |
| b7138111 | atıf | Cilt II, Kısım 6.10 | 6.10 birden çok tabandan alınan kurucuları anlatıyor. | uygun |
| ec04c27e | atıf | Cilt I, Kısım 18.4 | 18.4'te using std::runtime_error::runtime_error var. | uygun |
| e119ef1d | başlık | 17.12 Kalıtımla alınan kurucu işlevler | İddia yok; yanıltmıyor. | uygun |

## Geçiş (17.99)

`cilt-1-temel/kisim-17-kalitim/17-99-cilt-ii-ye-gecis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 226e07dc | cümle | **Cilt II'ye geçiş** Buraya kadarki bilgi, kalıtımı doğru kullanarak kod yazmaya yeter. | İddia yok; yanıltmıyor. | uygun |
| efcd0801 | cümle | Sanal gönderimin nasıl çalıştığı ve maliyeti, çoklu kalıtım, `private` kalıtım, kalıtım deyimleri ve çalışma zamanı çok biçimliliğine alternatifler için: **Cilt II, Kısım 6.** | Cilt II 6.1–6.2, 6.5–6.7, 6.10, 6.13 bu konuları içeriyor. | uygun |
| 63e70d96 | atıf | Cilt II, Kısım 6 | İddia yok; yanıltmıyor. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 706ad4df: çift anlamlı tabana dönüşüm `public` kalıtımda da hatadır

```cpp
struct Taban { };
struct Sol : Taban { };
struct Sag : Taban { };
struct Alt : Sol, Sag { };

void dene(Alt& a)
{
    Sol& s = a;
    Taban& t = a;      // sentaks hatası
}
```

### Test 2 — 78e73bec: 17.3'teki `Der` varsayılan kurucusuz tanımlanamaz

```cpp
struct Base { Base(int) { } };
struct Der : Base { Der(int x) : Base{x} { } };

void dene()
{
    Der iyi{1};
    Der d;      // sentaks hatası
}
```

### Test 3 — f2e8b180: global nesnenin değer verilmeyen elemanı sıfırlanır

```cpp
struct Kayit { bool onayli; Kayit() { } };
Kayit k;
bool dene() { return k.onayli == false; }
```

81c97e1f (kurucu işlevde saf sanal çağrı) tanımsız davranış olduğu için denenmedi.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| e1e80e11 | İmzada ufak bir hata yaptığınızda sessizce yeni bir fonksiyon tanımlamış olmazsınız, hata alırsınız. |  doğru |
| 8d72d187 | `other` bir türemiş sınıf nesnesidir, ama taban sınıfın `const Hesap&` parametresi onun taban sınıf kısmına bağlanır (Kısım 17.4). |  doğru |
| 0190aacb | Dinamik ömürlü bir nesneyi taban sınıf göstericisi üzerinden siliyorsanız, taban sınıfın sonlandırıcı işlevi **`virtual` olmak zorundadır.** |  doğru |
| dcf92c48 | Veri elemanları, **bildirim sırasına göre** |  doğru |
| cdf8f389 | Atama fonksiyonunda aynı iş, taban sınıfın atama fonksiyonunu adıyla çağırarak yapılır: |  doğru |
| d43e31c9 | Aynı isimli ama parametre listesi ya da `const` niteleyicisi farklı bir fonksiyon ise geçersiz kılmaz, Kısım 17.5'teki gibi tabandaki ismi gölgeler. |  doğru |
| 2641f18b | **Taban sınıfın atama fonksiyonunu çağırmazsanız** taban sınıf kısmı eski değerinde kalır. |  doğru |
| 37173f6b | **`override` yazın.** Yazmasanız da olur, ama yazarsanız derleyici gerçekten bir taban sınıf fonksiyonunu geçersiz kıldığınızı doğrular. |  doğru |
| 9ed72629 | Bu da derlenir. |  doğru |
| 28c013f9 | Yarın yazacağınız yeni bir `Sekil` türü için de aynı fonksiyon çalışır. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-17.md`'deki 23 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
