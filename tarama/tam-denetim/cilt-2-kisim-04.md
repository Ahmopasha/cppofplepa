# Tam denetim — Cilt II Kısım 4

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-03-04)

`gecisler/cilt-2-ileri/kisim-03-04.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8a667dbf | cümle | İlk üç bölüm değer kategorilerini ve onlara dayanan taşıma ve kopyalama kurallarını ele aldı. | Cilt II Kısım 1–3'ün konularıyla uyuşuyor. | uygun |
| 90ddaa73 | cümle | Kısım 1.2'deki *forwarding reference* ile şablonlara bir adım atılmıştı; bu bölümle birlikte şablonlar kendi başlarına konu ediliyor. | Kısım 1.2 forwarding reference'ı anlatıyor; iddia yok. | uygun |
| ded3f2ad | atıf | Cilt II, Kısım 1.2 | Kısım 1.2 forwarding reference bölümü. | uygun |

## Kısım 4 — İleri Şablon Teknikleri

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 965821d5 | cümle | Cilt I Kısım 22'nin devamıdır. | Cilt I Kısım 22 Şablonlara Giriş; 22.6 bu bölüme gönderiyor. | uygun |
| 048e22af | cümle | Orada şablon **kullanmak** anlatılmıştı; bu bölüm şablon **yazmayı** ele alıyor. | Cilt I 22.6'daki ayrımla aynı (22'de basit şablon yazımı da var, ama bölümün kendi sunumu bu). | uygun |
| 391953e0 | atıf | Cilt II, Kısım 4 | Kısmın kendisi. | uygun |
| cbf8cc48 | atıf | Cilt I, Kısım 22 | Cilt I Kısım 22 Şablonlara Giriş. | uygun |
| 8a962a0e | başlık | Kısım 4 — İleri Şablon Teknikleri | Terim sorunu yok. | uygun |

## 4.1 Şablon parametrelerinin üç biçimi

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-01-sablon-parametrelerinin-dort-grubu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8eeb14fd | cümle | Cilt I Kısım 22.3 üç biçimi tanıtmış, ilk ikisini kullanmıştı. | Cilt I 22.3 üç biçimi adlandırıyor, örnekleri ilk ikisiyle veriyor. | uygun |
| 6991975a | cümle | **Tür parametreleri.** | Terim Cilt I 22.3'te tanıtılmış; [temp.param]/2. | uygun |
| c7070027 | kod | 1 satır, ilki: `template<typename T>` | Tür parametresi bildirimi; [temp.param]/1-2. | uygun |
| 6b7ce80b | cümle | **Tür olmayan parametreler.** Türleri bir **yapısal tür** *(structural type)* olmalıdır: tamsayı, `enum`, gerçek sayı türü, gösterici, üye göstericisi ve `std::nullptr_t` gibi skaler türler; L-Value referanslar; bütün taban sınıfları ve statik olmayan veri elemanları `public` olan ve `mutable` olmayan, bunların türleri de yapısal tür ya da yapısal türlerin (çok boyutlu olabilen) dizisi olan literal (Kısım 18.2) sınıf türleri. | [temp.param]/7 (n4950): skaler tür, L-Value referans, koşulları sayılan literal sınıf türü; liste birebir. mutable, private üye, private taban ve R-Value referans üyeli türler iki derleyicide de reddedildi. | doğru |
| 3497756a | cümle | C++17'den itibaren tür yerine `auto` da yazılabilir (Kısım 4.15). | N4659 [temp.param]/4.6 ve N4950 [temp.param]/6.2: tür, placeholder type içerebilir. Kısım 4.15 konuyu anlatıyor; örnek C++14'te reddedildi, C++17'de derlendi. | doğru |
| d4e83a26 | cümle | Gerçek sayı türleri ve sınıf türleri C++20 ile eklendi. | n4659 [temp.param]/4 ve /7 gerçek sayı ve sınıf türlerini dışlıyor, n4861 ve n4950 [temp.param] yapısal tür kavramıyla kabul ediyor. C++17 kipinde Sabit<1.5> iki derleyicide de hata. | doğru |
| 4c0220c3 | kod | 2 satır, ilki: `template<typename T, std::size_t N>` | Derlendi (iki derleyici); [temp.param]/6. | uygun |
| 234142bd | cümle | **Şablon şablon parametreleri.** Parametrenin kendisi bir şablondur. | [temp.param]/1 (template-head type-parameter-key), /3. | doğru |
| 479d2874 | kod | 5 satır, ilki: `template<typename T, template<typename, typename> class Kap>` | Derlendi; std::vector iki tür parametreli olduğu için eşleşir, [temp.arg.template]. | uygun |
| eac5466b | cümle | Kullanım alanı dardır; kap şablonunun kendisini parametre yapmak istediğinizde gerekir. | Kullanım önerisi; yanıltmıyor. | uygun |
| 7a807505 | cümle | Çoğu durumda `typename Kap` yazıp argüman olarak `std::vector<int>` gibi hazır bir tür beklemek daha esnektir. | Tasarım önerisi; yanıltmıyor. | uygun |
| bd18262c | cümle | Üç biçimin her biri `...` ile bildirilirse bir parametre paketi olur; konusu Kısım 4.5. | [temp.param]/17, [temp.variadic]/1. | doğru |
| 557343dd | atıf | Cilt I, Kısım 22.3 | 22.3 üç biçimi tanıtıyor. | uygun |
| 8ac8c4c5 | atıf | Cilt II, Kısım 18.2 | 18.2 literal türü ve koşullarını anlatıyor. | uygun |
| 40ecda96 | atıf | Cilt II, Kısım 4.15 | 4.15 tür olmayan parametrede auto'yu anlatıyor. | uygun |
| cffba2d5 | atıf | Cilt II, Kısım 4.5 | 4.5 paketleri anlatıyor (değer paketi örneği 4.15'te). | uygun |
| a9742131 | başlık | 4.1 Şablon parametrelerinin üç biçimi | Yapısal tür tanıtılmış ve sözlükte; öteki terimler Cilt I 22.3'te. | uygun |

## 4.2 Örnekleme

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-02-ornekleme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2ffbceef | cümle | Şablon bir kod değil, kod üreten bir kalıptır. | Benzetme; Cilt I 22.5 ile aynı. | uygun |
| ac264071 | cümle | Derleyicinin bir şablondan gerçek kod üretmesine **örnekleme** *(instantiation)* denir; üretilen ürüne **özelleştirme** *(specialization)* denir. | [temp.spec.general]/1, /4. | doğru |
| 39d3c696 | cümle | Terim karışıklığına dikkat: "specialization" hem örnekleme ürününü hem de 4.3–4.4'teki özelleştirme mekanizmasını adlandırır. | [temp.spec.general]/4: specialization hem örneklenen varlık hem explicit specialization; [temp.spec.partial.general]/1. | doğru |
| 841fc7c3 | cümle | Bağlamdan ayırt edilir. | İddia yok. | uygun |
| 6d8ed71a | cümle | Örnekleme iki şekilde tetiklenir. | [temp.spec.general]/4: implicitly ya da explicitly instantiated. | doğru |
| e27f9dde | cümle | **Örtülü örnekleme** *(implicit instantiation)*, şablonun kullanıldığı yerde kendiliğinden olur. | [temp.inst]/2, /4, /5; tamamlanmış tür ya da tanım gerektiren kullanım (ayrıntısı Cilt I 22.5'te). | doğru |
| 556f8e46 | cümle | **Açık örnekleme** ise elle istenir: | [temp.explicit]/1-2. | doğru |
| e68b2b1e | kod | 1 satır, ilki: `template class Kutu<int>;      // açık örnekleme tanımı` | [temp.explicit]/2, /4; `extern` ile başlamadığı için tanım; derlendi. | uygun |
| af27df62 | cümle | Açık örnekleme tanımı, özelleştirmeyi yazıldığı çeviri biriminde örnekler. | [temp.explicit]/7 ve /11 (n4950): açık örnekleme tanımı özelleştirmeyi ve o noktada tanımlı üyeleri örnekler. Ayrı çeviri birimleriyle derlenip bağlandı. | doğru |
| 25554243 | cümle | Fonksiyon şablonlarının ve sınıf şablonu üye fonksiyonlarının tanımları (geri dönüş türü çıkarılanlar ile `inline` ya da `constexpr` olanlar dışında) bu sayede başlık dosyasından çıkarılıp o çeviri birimine, açık örnekleme satırından önce konabilir; öteki çeviri birimleri yalnızca bildirimi görür ve açıkça örneklenmiş özelleştirmeleri kullanır. | [temp.pre]/10, [temp.explicit]/7 ve /11, [temp.inst]/1 (n4950); inline için [basic.def.odr], çıkarılan dönüş türü için [dcl.spec.auto]. Tanımı ayrı kaynakta olan üye ve fonksiyon şablonu iki derleyicide bağlandı, auto üye tanımsız kullanılınca hata verdi. | doğru |
| 32ebc33f | cümle | Sınıf şablonunun tanımı ise başlıkta kalır. | [basic.def.odr]/13, [temp.inst]/2: tamamlanmış tür gerektiren her çeviri biriminde tanım gerekir. | doğru |
| 1c44f5c5 | cümle | Bedeli esnekliktir: hiçbir yerde açıkça örneklenmemiş bir özelleştirme, fonksiyonun tanımını görmeyen bir çeviri biriminde örnekleme gerektirecek biçimde kullanılırsa derleyicinin bildirmek zorunda olmadığı bir hata olur. | [temp.pre]/10: "no diagnostic is required". | doğru |
| 8ca5245a | cümle | Üye fonksiyonların tanımı başlıkta duruyorsa öteki çeviri birimleri, kullandıkları üye fonksiyonları kendileri de örtülü olarak örnekler. | [temp.inst]/4 (n4950): üye, tanımı gereken bağlamda kullanılınca örtülü örneklenir; açık örnekleme tanımı başka birimdeyse ona erişilemez ve örnekleme sürer. | doğru |
| 53ef3d39 | cümle | Bunu **açık örnekleme bildirimi** *(explicit instantiation declaration)* önler; `extern` ile başlar ve başlığa yazılır: | [temp.explicit]/2 (extern ile başlar) ve [temp.inst]/1, /4 (n4950): erişilebilir bildirim örtülü örneklemeyi önler. Başlığa yazmak kullanım biçimi; istisnalar izleyen cümlelerde. | doğru |
| 249bc17f | kod | 2 satır, ilki: `extern template class Kutu<int>;    // başlıkta: açık örnekleme bildirimi` | İki satır iki derleyicide de derlendi; bildirim-tanım sırası [temp.explicit]/13'e uygun (ters sırayı clang++ reddetti). | uygun |
| 3729bf30 | cümle | Bildirimi gören çeviri birimi, `Kutu<int>`'in üye fonksiyonlarını (geri dönüş türü çıkarılanlar ile `inline` ya da `constexpr` olanlar dışında) örneklemez; programın başka bir yerinde örneklendiklerini varsayar. | [temp.inst]/1 (1.1, 1.2) ve /4 (n4950); istisnalar fonksiyonlar için eksiksiz (constexpr ve consteval örtülü inline'dır). Tanımsız bağlamada iki derleyici de dis() için çözülmemiş sembol bıraktı. | doğru |
| 31548e8a | cümle | Sınıf tanımının içinde tanımlanan üye fonksiyonlar `inline` sayıldığı için (Cilt I, Kısım 11.3) yine örneklenebilir; ama aşağıdaki tanım koşulu onlar için de geçerlidir. | [class.mfct]/1, [temp.inst]/1 (1.1) ve [temp.explicit]/13 Note 4 (n4950). Tanım birimi olmadan sınıf içi üye iki derleyicide de bağlanamadı; adlandırılmış modül istisnası atıf verilen 11.3'te. | doğru |
| 982194cb | cümle | Bildirilen özelleştirme, bildirim olmasa örtülü örnekleme gerektirecek biçimde kullanılıyorsa açık örnekleme tanımı programın tam bir yerinde bulunmalıdır; hiç yoksa bu da derleyicinin bildirmek zorunda olmadığı bir hatadır. | [temp.explicit]/13 (bulunmalı, yoksa IFNDR) ve [temp.spec.general]/5.1 (en çok bir kez) (n4950). Tanım birimi olmadan iki derleyicide bağlama hatası. | doğru |
| 3c874e12 | atıf | Cilt I, Kısım 11.3 | Cilt I 11.3 sınıf bloğunda tanımlanan üye fonksiyonların örtülü inline olduğunu anlatıyor. | uygun |
| 0d5a61bb | başlık | 4.2 Örnekleme | terim_sozlugu.md'de specialization satırı artık Cilt II 4.2'yi gösteriyor; terim metinde de ilk kez 4.2'de İngilizcesiyle tanıtılıyor. Sorun giderilmiş. | uygun |

## 4.3 Tam özelleştirme

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-03-tam-ozellestirme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 58116229 | cümle | **Tam özelleştirme** *(explicit specialization)*, belirli bir tür için şablonun tamamen farklı bir sürümünü yazmaktır. | [temp.expl.spec]/1. | doğru |
| 3e5c227c | kod | 10 satır, ilki: `template<typename T>` | Derlendi; Kutu<int> "genel", Kutu<bool> "bool için özel" yazdı. | uygun |
| 6c42e05e | cümle | `template<>` yazımındaki boş açılı parantez, "hiçbir parametre açıkta kalmadı" demektir. | [temp.expl.spec]/1; [temp.spec.general]/3. | doğru |
| 3c2143be | cümle | Fonksiyon şablonları da tam özelleştirilebilir, ama **yapılmamalıdır.** | Yapılabilirliği: [temp.expl.spec]/1.1. Yapılmaması öneri. | doğru |
| 61ffe458 | cümle | Fonksiyon özelleştirmeleri *overload resolution*'a normal fonksiyonlar gibi katılmaz; önce hangi şablonun seçileceğine karar verilir, sonra o şablonun özelleştirmesi aranır. | [temp.over]/1: her şablondan tek aday sentezlenir, seçilen adayın özelleştirmesi kullanılır; test: f(T), f<int*> özelleştirmesi ve f(T*) ile f(&i) özelleştirmeyi değil f(T*)'ı seçti. | doğru |
| a94dae1f | cümle | Sonuç, sezgiye aykırı seçimler olur. | Değerlendirme; test sonucuyla uyumlu. | uygun |
| f987d913 | cümle | Fonksiyon şablonlarında özelleştirme yerine **function overloading** kullanın. | Öneri. | uygun |
| 069ac7b7 | cümle | Normal bir fonksiyon yazmak, özelleştirme yazmaktan hem daha basit hem daha öngörülebilirdir. | Değerlendirme. | uygun |
| 65f4e6c6 | başlık | 4.3 Tam özelleştirme | Terim tanıtılmış, sözlükte 4.3. | uygun |

## 4.4 Kısmi özelleştirme

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-04-kismi-ozellestirme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 095ff815 | cümle | **Kısmi özelleştirme** *(partial specialization)*, belirli bir kalıba uyan bütün argümanlar için ayrı bir tanım yazmaktır: örneğin bir parametre sabitlenebilir ya da argümanın biçimi sınırlanabilir. | [temp.spec.partial.general]/1 ve /3 (n4950): argümanlar kısmi özelleştirmeninkilere uyduğunda asıl tanım yerine kullanılan ayrı tanım; sabitleme ve biçim sınırlama örnek olarak verilmiş. Cift örnekleri iki derleyicide doğrulandı. | doğru |
| 8223cafa | cümle | Tek bir argüman kümesine değil bir kalıba uygulandığı için tam özelleştirmeden daha kapsayıcıdır. | [temp.spec.partial.general]/1, [temp.expl.spec]/1 (n4950): biri bir argüman kalıbı, öteki tek argüman kümesi içindir. | doğru |
| b8735d69 | kod | 6 satır, ilki: `template<typename T, typename U>` | Derlendi; yorumlar doğru. | uygun |
| aff50ec2 | cümle | **Kısmi özelleştirme yalnızca sınıf şablonlarında ve değişken şablonlarında yapılabilir.** Fonksiyon şablonlarında mümkün değildir; orada yine *function overloading* kullanılır. | [temp.decls.general]/2: "shall be a class or variable template"; test: fonksiyon şablonunda hata. | doğru |
| dc8899a0 | cümle | Bir türe birden fazla kısmi özelleştirme uyarsa daha özel olanı seçilir; hiçbiri ötekilerden daha özel değilse kullanım sentaks hatasıdır. | [temp.spec.partial.match]/1.2. | doğru |
| 475a5eea | cümle | Dizi türleri buna iyi bir örnektir. | İddia yok. | uygun |
| 1ae6143b | cümle | Boyut türün parçası olduğu için `int[3]` ile `int[4]` farklı türlerdir; boyutu yazılmayan `int[]` de ayrı bir türdür ve **boyutu belirtilmemiş dizi** *(array of unknown bound)* diye anılır: | [dcl.array]/1-3; [basic.types.general]/6. | doğru |
| 6f181087 | kod | 15 satır, ilki: `template<typename T>` | Beş değer static_assert ile doğrulandı. | uygun |
| d3eb9ca1 | cümle | **Asıl şablon** *(primary template)* ile özelleştirmenin parametre sayısı aynı olmak zorunda değildir: `Tur<T[N]>`'de `T` ile `N`, verilen dizi türünden çıkarılır. | [temp.spec.partial.general]/3 örnekleri ve [temp.spec.partial.match]/2: argümanlar çıkarımla bulunur. Terim İngilizcesiyle tanıtılmış, sözlükte var; örnek iki derleyicide doğru sonuç verdi. | doğru |
| d7ad8100 | cümle | `std::unique_ptr`'ın dizi sürümü (Cilt I, Kısım 25.2) bu yolla yazılmıştır: `std::unique_ptr<int[]>`, şablonun `T[]` için kısmi özelleştirmesini kullanır. | [unique.ptr.runtime.general]: `template<class T, class D> class unique_ptr<T[], D>`. | doğru |
| d5cf9c3f | cümle | Boyutu belirtilmemiş dizi tamamlanmamış bir türdür (Cilt I, Kısım 2.6); `sizeof`'a verilemez ve bu türden nesne oluşturulamaz. | [basic.types.general]/5-6; [expr.sizeof]/1; [basic.def]. | doğru |
| c1372f73 | cümle | İlk değer verilen bir tanımda ise boyut ilk değerden bulunur (aşağıda listedeki değerlerin sayısıdır) ve nesnenin türü boyutu belli bir dizi olur: | [dcl.array]/7 ve [dcl.init.aggr]/10 (n4950): atlanan boyut ilk değerlerden hesaplanır, tür N elemanlı dizi olur. decltype(dolu) iki derleyicide int[3]. | doğru |
| c6f1bac6 | kod | 3 satır, ilki: `using Dizi = int[];` | dolu'nun türü int[3] (static_assert); `Dizi bos;` iki derleyicide hata. | uygun |
| 1bb67720 | cümle | Cilt II Kısım 1.1.7'deki değer kategorisi tespit kodu, değişken şablonunun kısmi özelleştirmesine dayanıyordu; oradaki `p<T&>` ve `p<T&&>` tanımları bu mekanizmanın örnekleridir. | 1.1.7'deki p, p<T&>, p<T&&> değişken şablonu ve kısmi özelleştirmeleri. | doğru |
| 9d0f9dde | atıf | Cilt I, Kısım 25.2 | 25.2 unique_ptr'ın dizi sürümünü anıyor. | uygun |
| 87e464d4 | atıf | Cilt I, Kısım 2.6 | 2.6 tamamlanmamış türü ve sizeof/nesne yasağını anlatıyor. | uygun |
| 5fa5e6f9 | atıf | Cilt II, Kısım 1.1.7 | 1.1.7 söz edilen kodu içeriyor. | uygun |
| 03a9dba3 | başlık | 4.4 Kısmi özelleştirme | Terimler tanıtılmış, sözlükte 4.4. | uygun |

## 4.5 Değişken sayıda parametre

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-05-degisken-sayida-parametre.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ab61ed43 | cümle | Parametre sayısı önceden belli olmayan şablonlar yazılabilir; bunlara **variadic template** denir. | [temp.variadic] (n4950) bölüm adı Variadic templates; paket sıfır ya da daha çok argüman alır (/1). | doğru |
| 1700c085 | kod | 2 satır, ilki: `template<typename... Ts>` | Bildirim geçerli. | uygun |
| bced97cb | cümle | `Ts` bir **parametre paketidir**; sıfır veya daha fazla türü temsil eder. | [temp.variadic]/1, /4. | doğru |
| c73d84d5 | cümle | `args` ise bir **fonksiyon parametre paketidir** *(function parameter pack)*. | [temp.variadic]/2. | doğru |
| 304fffed | cümle | Paketin eleman sayısı `sizeof...` ile alınır: | [expr.sizeof]/4; [temp.variadic]/9. | doğru |
| 8ae6dc0f | kod | 2 satır, ilki: `template<typename... Ts>` | Derlendi. | uygun |
| 6c697810 | cümle | Paketi kullanmaya **açma** *(pack expansion)* denir ve `...` ile yapılır. | [temp.variadic]/5 (sizeof... ve katlama da açmadır), /7: açılmayan paket adı hatadır. | doğru |
| b6e38974 | cümle | Açma, paketin her elemanı için deseni tekrarlar: | [temp.variadic]/5, /8. | doğru |
| f81135d8 | kod | 5 satır, ilki: `template<typename... Ts>` | [temp.variadic]/7; std::forward kullanımı doğru. | uygun |
| 184d8c1e | cümle | Bu, Cilt II Kısım 1.2.5'teki mükemmel gönderimin değişken sayıda parametreye genellenmiş hâlidir; `emplace_back` tam olarak böyle yazılır. | [sequence.reqmts] a.emplace_back(args): nesne `std::forward<Args>(args)...` ile kurulur. | doğru |
| 62b50cb2 | cümle | **Desen** *(pattern)*, **`...`'dan önceki parçanın (argümanın, ilk değerin, taban sınıfın) tamamıdır; yalnızca paketin adı olmak zorunda değildir.** | [temp.variadic]/5.4, /5.5, /5.7. | doğru |
| 2a257b50 | cümle | Açma, deseni her eleman için bir kez yazar; bir liste içinde sonuçları virgülle ayırır (katlama ifadesinde sonuçları operatör birleştirir; Kısım 4.6). | [temp.variadic]/8, /10, /11. | doğru |
| 22c5c16e | cümle | `args` paketinin elemanları `p1`, `p2`, `p3` ise: | İddia yok. | uygun |
| 90b802ac | tablo | Yazım: `f(args...)`; Desen: `args`; Açılımı: `f(p1, p2, p3)` | [temp.variadic]/5.4, /11. | doğru |
| 02a586ac | tablo | Yazım: `f(&args...)`; Desen: `&args`; Açılımı: `f(&p1, &p2, &p3)` | [temp.variadic]/5 Örnek 4 (`f(&rest ...)`). | doğru |
| fbc75345 | tablo | Yazım: `f(++args...)`; Desen: `++args`; Açılımı: `f(++p1, ++p2, ++p3)` | [temp.variadic]/5.4, /8. | doğru |
| 86ceeedb | tablo | Yazım: `f(10 * args...)`; Desen: `10 * args`; Açılımı: `f(10 * p1, 10 * p2, 10 * p3)` | [temp.variadic]/5.4: desen initializer-clause'un tamamı. | doğru |
| c48f24c8 | tablo | Yazım: `f(args * args...)`; Desen: `args * args`; Açılımı: `f(p1 * p1, p2 * p2, p3 * p3)` | [temp.variadic]/5.4, /8. | doğru |
| eb55a641 | tablo | Yazım: `f(g(args)...)`; Desen: `g(args)`; Açılımı: `f(g(p1), g(p2), g(p3))` | [temp.variadic]/5.4, /8. | doğru |
| 567c6cbd | tablo | Yazım: `f(g(args...))`; Desen: `args`; Açılımı: `f(g(p1, p2, p3))` | [temp.variadic]/7: paketi en içteki açma açar. | doğru |
| fccbb991 | tablo | Yazım: `f(0, args..., 0)`; Desen: `args`; Açılımı: `f(0, p1, p2, p3, 0)` | [temp.variadic]/5.4, /11. | doğru |
| 06dd7f7b | tablo | Yazım: `f(sizeof(args)...)`; Desen: `sizeof(args)`; Açılımı: `f(sizeof(p1), sizeof(p2), sizeof(p3))` | [temp.variadic]/5.4; [expr.sizeof]/1. | doğru |
| 414cc4e4 | cümle | `g(args)...` ile `g(args...)` farklıdır: ilkinde `g` her eleman için bir kez, ikincisinde bütün elemanlarla tek kez çağrılır. | [temp.variadic]/7-8. | doğru |
| 5dc166e2 | cümle | `sizeof(args)...` her elemanın boyutunu, `sizeof...(args)` ise eleman sayısını verir. | [expr.sizeof]/1, /4. | doğru |
| 13cbbb52 | cümle | Paket boşsa açılım da boştur: `f(args...)`, `f()` olur. | [temp.variadic]/11: N sıfırsa boş liste. | doğru |
| ec4f44fd | cümle | Desende henüz açılmamış en az bir paket bulunmalıdır. | [temp.variadic]/7: "shall name one or more packs that are not expanded". | doğru |
| a9e6453e | cümle | Böyle birden çok paket varsa hepsi birlikte açılır; yukarıdaki `std::forward<Ts>(args)...` böyledir. | [temp.variadic]/7-8. | doğru |
| 8837dde8 | cümle | Birlikte açılan paketlerin eleman sayıları eşit olmalıdır, yoksa sentaks hatası olur. | [temp.variadic]/7; test: farklı uzunlukta hata (şablon argüman çıkarımında çıkarım başarısızlığı, [temp.deduct.general]/11.1). | doğru |
| 26f91067 | cümle | Açılmış bir paket, başka bir açmanın deseninde yer alabilir. | [temp.variadic]/7 Örnek 5 (`f(h(args ...) + args ...)`). | doğru |
| 183965a5 | cümle | Her `...` kendi desenindeki, henüz açılmamış paketleri açar: | [temp.variadic]/7. | doğru |
| 842a062c | kod | 6 satır, ilki: `template<typename... Ts>` | Çalıştırıldı: 6 0 4. | uygun |
| e7194294 | cümle | İçteki `args...` `std::max`'ın listesini doldurur; dıştaki `...`'nın deseni `std::max({args...}) - args`'tır. | [temp.variadic]/5.4, /7. | doğru |
| 9bd179ef | cümle | Sonuç `std::max({3, 9, 5}) - 3`, `std::max({3, 9, 5}) - 9`, `std::max({3, 9, 5}) - 5` olur. | [temp.variadic]/8; çıktı 6, 0, 4. | doğru |
| 999159a4 | cümle | `std::array`'in şablon argümanları ilk değerlerden çıkarılır (Kısım 4.7). | [array.cons]: `array(T, U...) -> array<T, 1 + sizeof...(U)>`. | doğru |
| 2f97432c | cümle | **Paket her yerde açılamaz.** `args...;` diye bir deyim yazılamaz; standart, açmaya izin verilen yerleri tek tek sayar. | [temp.variadic]/5 listesi; `a...;` iki derleyicide hata. | doğru |
| 6b57b3d1 | cümle | Argüman listesi dışında en sık kullanılanlar şablon argümanı listesi, küme parantezli ilk değer listesi ve taban sınıf listesidir: | Üçü de [temp.variadic]/5 listesinde; sıklık değerlendirmesi. | uygun |
| 993f1ca7 | kod | 8 satır, ilki: `template<typename T>` | Derlendi; adresler'in türü static_assert ile doğrulandı. | uygun |
| 58bd4def | cümle | Burada da `...`'nın yeri anlamı değiştirir: `Parca<Ts>...` her tür için ayrı bir taban sınıf üretir. | [temp.variadic]/5.5. | doğru |
| a6f175c0 | cümle | `Taban<Ts...>` ise bütün türleri, `Taban<Ts*...>` bu türlere göstericileri argüman olarak alan tek bir taban sınıftır. | [temp.variadic]/5.7, /8. | doğru |
| c7a98538 | cümle | Lambdanın yakalama listesinde açma Kısım 12.9'da, `using` bildiriminde açma Kısım 14.4'tedir. | [temp.variadic]/5.10, /5.2; atıflar yerinde. | doğru |
| 88d98254 | cümle | **Fonksiyon argümanlarının hesaplanma sırası belirtilmemiştir.** `f(g(args)...)` çağrısında `g`'nin önce hangi elemanla çağrılacağına güvenilemez. | [expr.call]/7: parametrelerin ilk değer verilmesi birbirine göre indeterminately sequenced; /7 örneğinde "unspecified". | doğru |
| 70f19cd3 | cümle | Küme parantezli ilk değer listesinde ise elemanlar soldan sağa hesaplanır. | [dcl.init.list]/4. | doğru |
| a12c8ada | cümle | C++17 öncesinde paketi işlemenin bir yolu özyinelemeydi: | Katlama N4659'da geldi ([expr.prim.fold]). | uygun |
| 2ae313f8 | kod | 7 satır, ilki: `void yazdir() { }                          // özyinelemenin tabanı` | Çalıştırıldı; 1a2.5 yazdı. | uygun |
| 5199f910 | cümle | Bir başka yol, paketi küme parantezli bir ilk değer listesinde açmaktı: | Doğru; [temp.variadic]/5.4. | uygun |
| 6989d68c | kod | 5 satır, ilki: `template<typename... Ts>` | Çalıştırıldı; boş paketle de derlendi. | uygun |
| 97b76967 | cümle | Desen `((std::cout << args), 0)`'dır: virgül operatörü önce elemanı yazdırır, sonra `0` üretir. | [temp.variadic]/5.4; [expr.comma]/1. | doğru |
| 958b06b3 | cümle | Dizinin değerleri kullanılmaz; dizi yalnızca açmaya yer sağlamak ve soldan sağa sırayı güvenceye almak içindir. | [dcl.init.list]/4. | doğru |
| d12f203b | cümle | Baştaki `0`, paket boşken dizinin elemansız kalmasını önler. | [dcl.init.aggr]/10: boyutu bilinmeyen dizi `{}` ile ilk değer alamaz; test: hata. | doğru |
| fdeeea98 | cümle | Kısım 4.6'daki katlama ifadeleri bu örneklerde iki yolun da yerini alır. | 4.6'daki örneklerle uyumlu. | uygun |
| f931ff48 | atıf | Cilt II, Kısım 1.2.5 | 1.2.5 mükemmel gönderim ve emplace'i anlatıyor. | uygun |
| 58e7060b | atıf | Cilt II, Kısım 4.6 | 4.6 katlama ifadeleri. | uygun |
| 9df433bf | atıf | Cilt II, Kısım 4.7 | 4.7 CTAD. | uygun |
| 600725bc | atıf | Cilt II, Kısım 12.9 | 12.9 lambda yakalamasında paket açma. | uygun |
| 1b91359f | atıf | Cilt II, Kısım 14.4 | 14.4 Overloader: `using Ts::operator()...`. | uygun |
| 53b7216a | başlık | 4.5 Değişken sayıda parametre; Açma desenleri; tablo: Yazım / Desen / Açılımı; Paketin elemanlarını tek tek işlemek | Variadic template 4.5'in ilk cümlesinde tanıtılıyor ve sözlükte Cilt II 4.5 olarak var. Sorun giderilmiş. | uygun |

## 4.6 Katlama ifadeleri

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-06-katlama-ifadeleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c8b3135c | cümle | C++17, paketin elemanlarını bir operatörle tek ifadede birleştiren **katlama ifadesini** *(fold expression)* ekledi; Kısım 4.5'teki özyineleme ve yardımcı dizi böyle işler için artık gerekmez. | [expr.prim.fold]/1 n4659'da var, n4140'ta yok; tanım uyuyor. Özyineleme ve yardımcı dizi 4.5'te, orada da 4.6'ya gönderiliyor. | doğru |
| a43cd686 | cümle | **İfade parantez içinde olmak zorundadır.** | [expr.prim.fold]/1 sözdizimi. | doğru |
| 429e3340 | cümle | Dört biçimi vardır: | [expr.prim.fold]/2-3. | doğru |
| 25f5a916 | tablo | Biçim: Sol tekli *(unary left)*; Yazım: `(... op paket)`; Açılımı: `((a op b) op c)` | [expr.prim.fold]/2 ve [temp.variadic]/10.1 (n4950). Çıkarma ile iki derleyicide çalıştırıldı: (1-2)-4. | doğru |
| 717d4785 | tablo | Biçim: Sağ tekli *(unary right)*; Yazım: `(paket op ...)`; Açılımı: `(a op (b op c))` | [expr.prim.fold]/2 ve [temp.variadic]/10.2 (n4950). Çalıştırıldı: 1-(2-4). | doğru |
| 8a4f4722 | tablo | Biçim: Sol ikili *(binary left)*; Yazım: `(ilk op ... op paket)`; Açılımı: `(((ilk op a) op b) op c)` | [expr.prim.fold]/3 ve [temp.variadic]/10.3 (n4950). Çalıştırıldı: ((100-1)-2)-4. | doğru |
| f3204c5d | tablo | Biçim: Sağ ikili *(binary right)*; Yazım: `(paket op ... op ilk)`; Açılımı: `(a op (b op (c op ilk)))` | [expr.prim.fold]/3 ve [temp.variadic]/10.4 (n4950). Çalıştırıldı: 1-(2-(4-100)). | doğru |
| 529f0334 | kod | 10 satır, ilki: `template<typename... Ts>` | Çalıştırıldı; ilki sol tekli, ikincisi sağ tekli katlama. | uygun |
| 96f47c0d | cümle | Tekli katlamada paket boşsa yalnızca birkaç operatör için tanımlı bir sonuç vardır (`&&` için `true`, `\|\|` için `false`, `,` için `void`). | [temp.variadic]/10, Tablo 20. | doğru |
| f60a9a45 | cümle | Diğer operatörlerde boş paket sentaks hatası verir; ikili katlama bu sorunu ilk değerle çözer. | [temp.variadic]/10: listede olmayan operatörde ill-formed; test: + ile hata. | doğru |
| 43593a4b | atıf | Cilt II, Kısım 4.5 | 4.5'in son alt başlığı özyinelemeyi ve yardımcı diziyi gösteriyor. | uygun |
| 8da79b1e | başlık | 4.6 Katlama ifadeleri; tablo: Biçim / Yazım / Açılımı | Fold expression 4.6'nın ilk cümlesinde, dört biçimin İngilizcesi tabloda verilmiş; sözlükte fold expression, unary fold ve binary fold 4.6'yı gösteriyor. Sorun giderilmiş. | uygun |

## 4.7 CTAD ve deduction guide

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-07-ctad-ve-deduction-guide.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 711793af | cümle | C++17, sınıf şablonlarında kurucu işlev argümanlarından tür çıkarımını mümkün kıldı. | N4659 [over.match.class.deduct], P0091R3; N4140'ta yok. | doğru |
| 8c392583 | cümle | Buna **CTAD** *(class template argument deduction)* denir. | [over.match.class.deduct]; kısaltma Cilt I 22.4'te de tanıtılmış. | doğru |
| cd669a23 | kod | 2 satır, ilki: `std::pair p{1, 2.5};           // std::pair<int, double>` | static_assert ile doğrulandı. | uygun |
| c363b911 | cümle | Derleyici, kurucu işlevlerden örtülü çıkarım kuralları üretir; bileşik türlerde C++20'den itibaren `{...}` ya da `(...)` içinde verilen ilk değerlerden de üretir (Kısım 14.4). | [over.match.class.deduct]/1 (n4861 ve n4950): kurucu işlevlerden adaylar ve boş olmayan küme parantezli ya da parantezli listeden aggregate deduction candidate. Agg a(1,2) ve Agg a{1,2} C++20 ve C++23'te iki derleyicide çıkarıldı. | doğru |
| c94d0575 | cümle | Bunlar yetmediğinde **deduction guide** yazılır (bileşik türe *deduction guide* yazılırsa ilk değerlerden kural üretilmez): | [over.match.class.deduct]/1 (n4861 ve n4950): aday yalnızca there are no deduction-guides for C ise eklenir. İlgisiz bir kural yazılınca Agg a{1,2} iki derleyicide de hata verdi. | doğru |
| 5567508e | kod | 8 satır, ilki: `template<typename T>` | decltype(k) == Kutu<std::string> doğrulandı; [over.match.best.general] (guide örtülü adaya üstün). | uygun |
| 8e9d430b | cümle | *Deduction guide* sınıfın dışında, sınıfla aynı kapsamda yazılır ve bir bildirimdir; gövdesi yoktur. | [temp.deduct.guide]/1, /3. | doğru |
| a98d9d79 | cümle | Tür olmayan parametreler de çıkarılabilir. | [over.match.class.deduct]/1.1; [temp.deduct.type]. | doğru |
| b2e37b56 | cümle | Kurucu işlevin parametresi diziye referanssa (Cilt I, Kısım 8.8) hem eleman türü hem eleman sayısı argümandan gelir: | [temp.deduct.call], [temp.deduct.type]. | doğru |
| 60798a0e | kod | 7 satır, ilki: `template<typename T, std::size_t N>` | decltype(t) == Tampon<double, 4> doğrulandı. | uygun |
| f0c6e70b | cümle | C++20'den itibaren çıkarım, bir sınıf şablonunu adlandıran eş isim şablonlarıyla (Kısım 4.10) da yapılır. | N4861 [over.match.class.deduct]/2 (P1814R0); N4659'da yok. | doğru |
| 7ffba629 | cümle | Eş ismin sabitlediği argümanlar aynı kalır, yalnızca kendi parametreleri çıkarılır. | [over.match.class.deduct]/3.2-3.3. | doğru |
| 91000882 | cümle | Bunun için ayrı bir *deduction guide* yazılmaz; derleyici, adlandırılan sınıf şablonunun örtülü çıkarım kurallarından ve *deduction guide*'larından eş isim şablonununkileri türetir: | [over.match.class.deduct]/3 (n4950) ve [temp.deduct.guide]/3: eş ismin kuralları adlandırılan şablonunkilerden türetilir, eş isme kural yazılamaz. Kullanıcı kuralının da taşındığı iki derleyicide doğrulandı. | doğru |
| 54478001 | kod | 3 satır, ilki: `template<typename T>` | decltype(c) == std::pair<int, double> doğrulandı. | uygun |
| af62a276 | not | Standart Notu — C++17 | CTAD: P0091R3, N4659'da var, N4140'ta yok; gerekçe önergede. | doğru |
| ae7c107e | cümle | **C++17 öncesi:** Sınıf şablonlarında tür argümanları açıkça yazılmak zorundaydı. | N4140'ta CTAD yok; P0091R3 "we need to specify the template arguments". | doğru |
| 830cb4a1 | cümle | Bunu aşmak için `std::make_pair` ve `std::make_tuple` gibi yardımcı fonksiyon şablonları yazılırdı; fonksiyon şablonlarında çıkarım zaten vardı. | N4140 [pairs.spec], [tuple.creation]; [temp.deduct.call]; P0091R3. | doğru |
| a760b1d9 | cümle | **C++17 ile:** Kurucu işlev argümanlarından çıkarım yapılabilir. | N4659 [over.match.class.deduct]. | doğru |
| df104e8b | cümle | `make_` fonksiyonlarına çoğu durumda gerek kalmadı. | Değerlendirme; P0091R3'ün amacıyla uyumlu. | uygun |
| 40a1f0df | cümle | **Neden değişti:** Tür argümanları, fonksiyon şablonlarında olduğu gibi kurucu işlevin argümanlarından çıkarılabilirdi; `make_` fonksiyonları sınıf şablonları için ayrıca yazılan ve adlandırılışı tutarsız ek koddu. | P0091R3, The problem: "extra boilerplate", "doesn't follow any consistent convention for make functions", "as is usual with template functions". | doğru |
| 19357681 | atıf | Cilt II, Kısım 14.4 | 14.4, bileşik sınıf şablonu için C++20'de eklenen çıkarım adayını anlatıyor. | uygun |
| 3fb8fe40 | atıf | Cilt I, Kısım 8.8 | 8.8 diziye referansı anlatıyor. | uygun |
| f7df8e62 | atıf | Cilt II, Kısım 4.10 | 4.10 eş isim şablonu. | uygun |
| 387289b1 | başlık | 4.7 CTAD ve deduction guide | CTAD ve deduction guide tanıtılmış, sözlükte. | uygun |

## 4.8 SFINAE

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-08-sfinae.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2482a1cb | cümle | Şablon argümanları yerleştirilirken geçersiz bir tür ya da ifade oluşursa sentaks hatası olmaz; aday yalnızca **listeden düşer.** | [temp.deduct.general]/8; [temp.over]/1. Sınırı sonraki paragrafta. | doğru |
| ce1d705b | cümle | İlkenin adı buradan gelir: *substitution failure is not an error*. | [temp.deduct.general]/8; yerleşik ad. | doğru |
| 3b450b55 | kod | 4 satır, ilki: `template<typename T>` | Çalıştırıldı; func(int) seçildi. | uygun |
| ecc21553 | cümle | Kural yalnızca **doğrudan bağlamda** *(immediate context)* geçerlidir. | [temp.deduct.general]/8. | doğru |
| da0a06c8 | cümle | Yerleştirmenin yapıldığı başlıca yerler fonksiyonun `noexcept` belirteci dışındaki türü (geri dönüş ve parametre türleri) ve şablon parametresi bildirimleridir; aşağıdaki `std::enable_if_t` bir şablon parametresi bildirimindedir. | [temp.deduct.general]/7 (explicit belirteci de var, "başlıca" ile karşılanıyor); CWG 2054 yalnızca kısmi özelleştirmeyi ekliyor. | doğru |
| 4a962ec9 | cümle | Yerleştirmenin tetiklediği bir sınıf şablonu örneklemesinin içi ve fonksiyonun gövdesi doğrudan bağlamda değildir; buralarda oluşan hata sentaks hatasıdır. | [temp.deduct.general]/7-8, Not 6; CWG 1844/P4149R1 bu kuralı değiştirmiyor; test: örneklenen sınıfın içindeki hata sentaks hatası. | doğru |
| 9eeb8a28 | cümle | SFINAE'yi bilinçli olarak kullanmanın standart aracı `std::enable_if`'tir: | [meta.trans.other], enable_if. | doğru |
| 05730c01 | kod | 3 satır, ilki: `template<typename T,` | Derlenebilir; yorum doğru (is_integral bool ve char'ı da kapsar). | uygun |
| a87b388d | cümle | Bir başka araç `std::void_t`'dir (C++17). | n4659 [meta.type.synop] void_t'yi içeriyor, n4140 içermiyor. | doğru |
| 255edc55 | cümle | Tür argümanları ne olursa olsun `void` veren bir eş isim şablonudur (Kısım 4.10); ama argümanlardan biri geçersizse yerleştirme başarısız olur. | [meta.type.synop] void_t = void ve [temp.alias]/3 (n4950): bağımlı template-id'ye argüman yerleştirme yine uygulanır, geçersizse başarısız olur. | doğru |
| a12960b0 | cümle | Kısmi özelleştirmeyle birlikte, bir türün belirli bir üyesi olup olmadığını sorar: | [temp.spec.partial.match] ve [temp.alias]/3 (n4950); örnek iki derleyicide doğru sonuç verdi. | doğru |
| 64e58784 | kod | 6 satır, ilki: `template<typename T, typename = void>` | İki derleyicide C++20 ve C++23 ile derlendi, iki static_assert de sağlandı. | uygun |
| b094794e | cümle | `int::value_type` diye bir tür olmadığı için kısmi özelleştirmenin argüman listesine yapılan yerleştirme `int`'te başarısız olur; özelleştirme düşer ve asıl şablon kullanılır. | Giderildi: asıl şablon 4.4'te (primary template) diye tanıtılıyor ve sözlükte var. İddia [temp.spec.partial.match]/1-2 ile doğru, örnek derlendi. | doğru |
| 3a5f9781 | cümle | `std::true_type` ile `std::false_type` Kısım 5.2'de. | 5.2 iki eş ismi tanımlarıyla veriyor. | uygun |
| f5a96e2f | cümle | Bu yazımlar C++20 öncesinin çözümüdür ve okunmaları zordur. | Değerlendirme cümlesi; kavramlar C++20 ile geldi, yanıltmıyor. | uygun |
| 1ed31e9f | cümle | C++20'nin kavramları aynı işi çok daha açık biçimde yapar: **Kısım 7.** | [temp.constr], [temp.deduct.general]/5: sağlanmayan kısıt çıkarımı başarısız kılar; N4659'da kavram yok. | doğru |
| 1e5059ec | atıf | Cilt II, Kısım 4.10 | 4.10 eş isim şablonlarını anlatıyor. | uygun |
| 9d826bde | atıf | Cilt II, Kısım 5.2 | 5.2 std::true_type ve std::false_type'ı anlatıyor. | uygun |
| ab3d7a43 | atıf | Cilt II, Kısım 7 | Kısım 7 Concepts. | uygun |
| de86a47b | başlık | 4.8 SFINAE | SFINAE açılmış, doğrudan bağlam tanıtılmış ve sözlükte. | uygun |

## 4.9 İki aşamalı isim arama

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-09-iki-asamali-isim-arama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 248e7670 | cümle | Şablon gövdesindeki isimler iki ayrı anda aranır. | [temp.res.general]/1. | doğru |
| 38b6c6a9 | cümle | **Bağımsız isimler** *(non-dependent)*, şablon parametresine bağlı olmayan isimlerdir; şablonun **tanımlandığı** noktada aranır ve bağlanır. | [temp.res.general]/1. | doğru |
| 923fe08b | cümle | **Bağımlı isimler** *(dependent)* şablon parametresine bağlıdır; her özelleştirme için, argümanlar yerleştirildikten sonra aranır. | [temp.res.general]/1: "looked up for each specialization (after substitution)". | doğru |
| ccd7dd60 | cümle | Bağımlı çağrıdaki nitelenmemiş fonksiyon adı olağan aramayla tanım noktasından, argümana bağlı isim aramayla (Cilt I Kısım 16.5) örnekleme noktasından da aranır. | [temp.dep.general]/2 Not 1; [basic.lookup.argdep]/4; N4861 [temp.dep.candidate]/1. | doğru |
| 4c9c077f | cümle | Şablondan sonra bildirilen fonksiyonu yalnızca ikincisi, o da argüman türüyle ilişkili bir isim alanındaysa bulur. | [basic.lookup.argdep]/4; [temp.res.general]/1 Örnek 2. | doğru |
| 2f6f64b9 | cümle | Bunun iki pratik sonucu vardır. | İddia yok. | uygun |
| 25048e1d | cümle | **Bağımlı bir nitelenmiş isim tür belirtiyorsa `typename` yazmanız gerekir.** Derleyici, `T::X`'in bir tür mü yoksa bir statik veri elemanı mı olduğunu tanım anında bilemez ve varsayılan olarak tür **olmadığını** varsayar. | [temp.res.general]/3-5; C++20 istisnaları aynı bölümün notunda. | doğru |
| a4d5f28d | kod | 5 satır, ilki: `template<typename T>` | Blok kapsamı; typename'siz hâli iki derleyicide hata. | uygun |
| f4eb7df3 | cümle | **Bağımlı bir üye şablonu, şablon argüman listesi (`<...>`) yazarak çağırıyorsanız `template` yazmanız gerekir.** | [temp.names]/3 ve Example 1 (n4950): bağımlı nitelenmiş ada gelen < işareti template yoksa küçüktür sayılır. t.f<int>() ve T::st<int>() iki derleyicide de hata. | doğru |
| 8c628ec4 | kod | 5 satır, ilki: `template<typename T>` | template'siz hâli iki derleyicide hata. | uygun |
| f74c13cc | cümle | Onsuz `<` işareti karşılaştırma operatörü sanılır. | [temp.names]/3 Örnek 1: "< means less than". | doğru |
| 01c5fcdf | cümle | Şablon argümanları çıkarılıyor ve liste hiç yazılmıyorsa (`t.uye_sablon(5)`) `<` yoktur ve `template` yazılmaz; boş liste (`<>`) yazılırsa yine gerekir. | [temp.names]/3 ve /6, Example 3 (n4950): template'ten sonra argüman listesi gelmelidir, a.template f(t) hatadır, f<>(t) geçerlidir. t.uye_sablon<>(5) iki derleyicide hata; listesiz template'i clang++ reddetti, g++ kabul ediyor. | doğru |
| 4bc0979b | not | Standart Notu — C++20 | P0634R3; N4861 [temp.res]/5'te var, N4659'da yok. | doğru |
| f9f09c84 | cümle | **C++20 öncesi:** Bağımlı nitelenmiş bir isim tür belirtiyorsa, taban sınıf listesi ve üye ilk değer listesindeki taban sınıf adı gibi birkaç istisna dışında `typename` yazılırdı. | N4659 [temp.res]/3, /5; P0634R3: base-specifier ve mem-initializer-id istisnaları. | doğru |
| bef3d852 | cümle | **C++20 ile:** Yalnızca türün gelebileceği bağlamlarda `typename` yazılmayabilir: eş isim bildiriminin sağ tarafı (`using deger = T::deger_turu;`), `->` ile yazılan geri dönüş türü, sınıf kapsamındaki üye bildiriminin tür belirteci gibi. | [temp.res.general]/4 (4.2.2, 4.2.4, 4.3.2) ve Örnek 5. | doğru |
| 26fd4ee6 | cümle | Yukarıdaki gibi blok kapsamındaki değişken bildirimlerinde ve şablon argüman listelerinde (`std::vector<typename T::deger_turu>`) hâlâ zorunludur. | [temp.res.general]/4 listesinde yoklar; test: iki derleyicide hata. | doğru |
| c18f8a38 | cümle | **Neden değişti:** Yalnızca türün gelebileceği yerlerde `typename` istemek gereksiz yazımdı ve okunabilirliği bozuyordu. | P0634R3 Summary: "a waste of source code space (and is detrimental to readability)". | doğru |
| 7bfefdaf | atıf | Cilt I, Kısım 16.5 | 16.5 ADL'i anlatıyor. | uygun |
| 54d7a37f | başlık | 4.9 İki aşamalı isim arama | Bağımlı/bağımsız isim tanıtılmış, sözlükte. | uygun |

## 4.10 Eş isim ve değişken şablonları

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-10-es-isim-ve-degisken-sablonlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 13126ce7 | cümle | **Eş isim şablonu** *(alias template)*, tür eş ismini şablonlaştırır. | [temp.alias]/1. | doğru |
| 11db99c5 | cümle | `typedef` bunu yapamaz; Cilt I Kısım 16.1'de `using`'in üstünlüğü olarak belirtilmişti. | [temp.pre]/2: şablon bildirimi alias-declaration olabilir, typedef değil; test: hata. | doğru |
| 52fa7d3a | kod | 3 satır, ilki: `template<typename T>` | Geçerli; [temp.alias]/2. | uygun |
| 106d497f | cümle | **Değişken şablonu** *(variable template)*, değişkeni şablonlaştırır. | [temp.pre]: bildirimi değişken olan şablon variable template'dir (Örnek 1: pi). | doğru |
| d5ae12e8 | kod | 4 satır, ilki: `template<typename T>` | Geçerli. | uygun |
| 91eeb9fd | cümle | `<type_traits>` başlığındaki `_v` ekli isimler bu mekanizmayla tanımlanmıştır: `std::is_integral_v<T>`, `std::is_integral<T>::value`'nun kısaltmasıdır. | [meta.type.synop]: `constexpr bool is_integral_v = is_integral<T>::value;`. | doğru |
| 4e1f0ec7 | atıf | Cilt I, Kısım 16.1 | 16.1 using'in şablonlaştırılabilmesini anlatıyor. | uygun |
| a7aebb18 | başlık | 4.10 Eş isim ve değişken şablonları | İki terim de tanıtılmış, sözlükte. | uygun |

## 4.11 Kendi iteratörünüzü yazmak

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-11-kendi-iteratorunuzu-yazmak.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ab7b18ec | cümle | Algoritmalar iteratörün kategorisini (Cilt I Kısım 23.2) ve öteki tür bilgilerini sorgular; bunları sunmanın en açık yolu üye tür bildirimleridir: | [iterator.traits]/3.1 ile uyumlu; öneri. | uygun |
| 201d1271 | kod | 8 satır, ilki: `class Iteratorum {` | iterator_traits üyeleri static_assert ile doğrulandı. | uygun |
| 2dbc322f | cümle | Klasik algoritmalar bu bilgilere doğrudan değil, `std::iterator_traits` üzerinden erişir (Ranges'ın iteratör kavramları için bkz. Kısım 7.6): | [iterator.traits]/1 (n4950): algoritmaların yalnızca iteratörler üzerinden yazılabilmesi için türler iterator_traits'ten alınır. Ranges ayrımı belirtilmiş. | doğru |
| 36476447 | kod | 6 satır, ilki: `template<typename Iter>` | Geçerli. | uygun |
| 76a143be | cümle | Aradaki katmanın sebebi, **çıplak göstericilerin de iteratör sayılmasıdır.** | [iterator.requirements.general]/1-2 (iteratörler göstericilerin genellemesidir), [iterator.traits]/5 (gösterici özelleştirmesi). | doğru |
| 94cfa21f | cümle | `int*` bir sınıf değildir; içine `value_type` yazamazsınız. | [basic.compound]; göstericinin üyesi olmaz. | doğru |
| 30c5d11a | cümle | `std::iterator_traits`, göstericiler için kısmi özelleştirilmiştir ve bu bilgileri onlar adına sunar. | [iterator.traits]/5. | doğru |
| 5d19b5b3 | kod | 6 satır, ilki: `template<typename T>` | [iterator.traits]/5 ile aynı iki üye (iterator_concept atlanmış, "temsili"). | uygun |
| 6f8f4ad3 | cümle | Bu, Kısım 4.4'teki kısmi özelleştirmenin standart kütüphanedeki en öğretici uygulamasıdır. | Değerlendirme. | uygun |
| af42c6b1 | not | Standart Notu — C++20 | N4659 ve N4861 [iterator.traits] karşılaştırıldı; sürüm doğru. | doğru |
| a20072a8 | cümle | **C++20 öncesi:** C++17'de beş üye türden biri bile eksikse `std::iterator_traits<I>`'nin hiç üyesi olmazdı. | N4659 [iterator.traits]/2 (LWG 2408). | doğru |
| b73b2d07 | cümle | **C++20 ile:** Öteki dört üye tür varsa `pointer` yazılmayabilir; `void` sayılır. | [iterator.traits]/3.1; static_assert ile doğrulandı. | doğru |
| 37320e90 | cümle | Biri eksikse ve sınıf girdi iteratörü koşullarını sağlıyorsa eksik türler (kategori dahil) işlemlerden hesaplanır; ama `value_type` üye olarak verilir, `difference_type` ise üye yoksa `-` işleminden çıkarılır. | [iterator.traits]/3.2, [readable.traits]/1, [incrementable.traits]/1 (n4950); iki derleyicide doğrulandı. value_type yerine element_type üyesi de olabilir, ama işlemlerden hesaplanmadığı doğru; sadeleştirme yanıltmıyor. | doğru |
| c78827b5 | cümle | Bu koşulu sağlamayan ama kopyalanabilir olup `*i`, `I&` döndüren `++i` ve `*i++` işlemlerini sunan sınıfta kategori `std::output_iterator_tag`, `value_type` `void` olur; bunlar da sağlanmıyorsa üye olmaz. | [iterator.traits]/2 (cpp17-iterator), /3.3-3.4; static_assert ile doğrulandı. | doğru |
| f2f2552f | atıf | Cilt I, Kısım 23.2 | 23.2 kategorileri anlatıyor. | uygun |
| e0ff4d4a | atıf | Cilt II, Kısım 7.6 | 7.6 iterator başlığının iteratör kavramlarını anlatıyor. | uygun |
| a419c952 | atıf | Cilt II, Kısım 4.4 | 4.4 kısmi özelleştirme. | uygun |
| 8a8ddfe7 | başlık | 4.11 Kendi iteratörünüzü yazmak | Terim sorunu yok. | uygun |

## 4.12 Yardımcı iteratörler

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-12-yardimci-iteratorler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 189ebad6 | cümle | Standart kütüphane, kap dışındaki şeyleri iteratör arayüzüne uyduran sınıflar sunar. | Genel tanıtım; [predef.iterators], [stream.iterators]. | uygun |
| 146d2f1c | cümle | **Akım iteratörleri** *(stream iterators)*. | Terim tanıtılmış, sözlükte. | uygun |
| ad506126 | cümle | Bir akımı kap gibi gösterir. | Benzetme. | uygun |
| a07bc729 | kod | 5 satır, ilki: `std::vector<int> v{1, 2, 3};` | Çalıştırıldı; istream_iterator çiftiyle küme parantezi aralık kurucusunu seçti. | uygun |
| 144ca8ab | cümle | **Ekleme iteratörleri** *(insert iterators)*. | Sözlükte ekleme iteratörü. | uygun |
| 2bf90267 | cümle | Algoritmalar kabın boyutunu değiştirmez (Cilt I Kısım 23.7); ekleme iteratörü yazmayı kaba ekleme çağrısına çevirerek bu sınırı aşar. | [insert.iterators.general]/1-2; [back.insert.iter.ops]/2 push_back. | doğru |
| db081666 | kod | 2 satır, ilki: `std::vector<int> hedef;` | Geçerli. | uygun |
| 27060273 | cümle | `std::back_inserter`, `std::front_inserter` ve `std::inserter` biçimleri vardır. | [insert.iterators.general]/2. | doğru |
| 43407c64 | cümle | **`std::move_iterator`.** `*` işlemi elemanı R-Value olarak verir; bu sonuçtan nesne kuran ya da atayan kod, taşınabilen elemanı kopyalamak yerine taşır. | [move.iterators.general]/1 (n4950): * işlemi sonucu R-Value'ya dönüştürür. decltype std::string&&, kaynak elemanlar taşındı (iki derleyici). | doğru |
| c2a1d8f6 | kod | 5 satır, ilki: `std::vector<std::string> kaynak{"a", "b", "c"};` | Çalıştırıldı; hedef 3 elemanlı. | uygun |
| 66d95c05 | cümle | Kaynak kaptaki elemanlar artık kaynağı devralınmış durumdadır (bkz. Kısım 2.5). | [lib.types.movedfrom]/1. | doğru |
| 50f7100e | cümle | `std::copy` gibi klasik algoritmaların bir çıktı iteratöründen istediği azdır: kopyalanabilmeli, atanabilmeli, `*it = deger`, `++it`, `it++` ve `*it++ = deger` işlemlerini sunmalıdır. | [output.iterators]/1 Table 88 ve [iterator.iterators]/2 (n4950). Yalnızca bu işlemleri olan, üye türü bulunmayan sınıf std::copy ile iki derleyicide C++20 ve C++23'te çalıştı. | doğru |
| 020d4cfe | cümle | Bu işlemlerin gerçekten bir kabın elemanına erişmesi gerekmez. | [output.iterators]; std::ostream_iterator örneği. | doğru |
| 0298e1f1 | cümle | `std::ostream_iterator`'ın sadeleştirilmiş bir benzeri şöyle yazılır: | İddia yok. | uygun |
| 2f02c742 | kod | 24 satır, ilki: `template<typename T>` | Çalıştırıldı: "3 \| 1 \| 2 \| "; std::ostream_iterator aynı çıktıyı verdi. | uygun |
| 38b20a6a | cümle | Bütün iş atama operatöründedir. | Kodla uyumlu. | uygun |
| 9beb26d7 | cümle | `*` ve `++` nesnenin kendisini döndürür; `*it = 3` ifadesi bu yüzden `it = 3` ile aynıdır ve akıma yazar. | Kodla uyumlu; [ostream.iterator.ops]/1-3 aynı tasarım. | doğru |
| 99b1afb3 | cümle | Ayırıcı, sonuncusu dahil her değerden sonra yazılır; ayırıcı verilmiş bir `std::ostream_iterator` da böyle davranır. | [ostream.iterator.general]/1, [ostream.iterator.ops]/1. | doğru |
| ceeef328 | cümle | Akım, referans değil gösterici olarak saklanır: iteratörler atanabilir olmalıdır, referans türünden bir veri elemanı ise sınıfın örtülü bildirilen kopyalayan atama fonksiyonunun silinmesine yol açar. | [iterator.iterators]/2.1 (Cpp17CopyAssignable); [class.copy.assign]/7.3. | doğru |
| 127564c4 | cümle | `os` bir dosya akımı da olabilir (Cilt I, Kısım 26.5); algoritma aradaki farkı görmez. | std::ofstream bir std::ostream'dir; atıf yerinde. | uygun |
| c135e51e | atıf | Cilt I, Kısım 23.7 | 23.7 algoritmanın kabın boyutunu değiştirmediğini söylüyor. | uygun |
| b6b82c08 | atıf | Cilt II, Kısım 2.5 | 2.5 kaynağı devralınmış durum. | uygun |
| a70cf40e | atıf | Cilt I, Kısım 26.5 | 26.5 dosya akımları. | uygun |
| 525c2b93 | başlık | 4.12 Yardımcı iteratörler; Bir çıktı iteratörü yazmak | Akım iteratörü ve ekleme iteratörü İngilizcesiyle verilmiş ve sözlükte var; çıktı iteratörü Cilt I 23.2'de tanıtılmış. | uygun |

## 4.13 Demeti argüman listesine açmak

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-13-demeti-arguman-listesine-acmak.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9dd92233 | cümle | Elinizde bir `std::tuple` varsa ve onu bir fonksiyonun argüman listesine dönüştürmek istiyorsanız, paket açma sözdizimi işe yaramaz; demet bir paket değildir. | [temp.variadic]/1-5: açılan şey pakettir; std::tuple bir sınıf türüdür | doğru |
| bbac077c | cümle | `std::apply`, demetin öğelerini ayrı argümanlar olarak çağrıya geçirir. | [tuple.apply]/1 | doğru |
| 212b3bb5 | kod | 4 satır, ilki: `#include <tuple>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı (6) | uygun |
| f5cb838f | cümle | Genelleştirilmiş lambda ile birlikte, demetin üzerinde dolaşmanın yaygın yolunu verir (bkz. Kısım 12.4): |  | uygun |
| ffa9bf13 | kod | 3 satır, ilki: `std::apply([](const auto&... ogeler) {` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| cebc7e43 | cümle | Yakın akrabası `std::invoke`'tur. |  | uygun |
| 524e2266 | cümle | O, bir çağrılabilir nesneyi **tek tip** biçimde çağırmaya yarar; sıradan fonksiyonlar, üye fonksiyon göstericileri ve veri elemanı göstericileri (Cilt I, Kısım 32.3) farklı sözdizimleri gerektirir, `std::invoke` bu farkı gizler. | [func.invoke]/2, [func.require]/1.1-1.7 | doğru |
| 8e04f453 | kod | 4 satır, ilki: `struct S { int x; void f(); };` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı; [func.require]/1.1, 1.4 | uygun |
| 75de22f1 | cümle | Çağrılabilirin türü bilinmeyen şablon kodunda `std::invoke` kullanılır. |  | uygun |
| a47b495c | cümle | `std::apply` da çağrılabiliri demetin öğeleriyle aynı kurala göre çağırır: standart onu `std::invoke` ile aynı çağırma işlemiyle tanımlar. | [tuple.apply]/1 (INVOKE), [func.invoke]/2; N4861 [tuple.apply]/1 aynı | doğru |
| df69fc30 | cümle | `std::apply`'ın nasıl yazılabileceği Kısım 4.17'dedir. |  | uygun |
| df382ce3 | atıf | Cilt II, Kısım 12.4 | 12.4 genelleştirilmiş lambdayı anlatıyor | uygun |
| 875a0676 | atıf | Cilt I, Kısım 32.3 | 32.3 iki üye göstericisi türünü ve .* yazımını anlatıyor | uygun |
| 7c6996a3 | atıf | Cilt II, Kısım 4.17 | 4.17 son alt başlık | uygun |
| 61279f70 | başlık | 4.13 Demeti argüman listesine açmak | "demet" sözlükte (Cilt I 23.26) | uygun |

## 4.14 Yapısal bağlamanın arayüzü

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-14-yapisal-baglamanin-arayuzu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8adfc343 | cümle | Cilt I, Kısım 4.7'de dizileri ve veri elemanlarına erişilebilen sınıfları ayrıştırdık. | 4.7 dizileri ve erişilebilir veri elemanlı sınıfları ayrıştırıyor | uygun |
| d28cda38 | cümle | `std::pair` ve `std::tuple` nesneleri ise veri elemanlarıyla değil, bir arayüzle ayrıştırılır. | [dcl.struct.bind]/4; [pair.astuple], [tuple.helper]/1-2 | doğru |
| 2821311b | cümle | C++23 standardı, bu arayüzü sağlayan `std::pair`, `std::tuple`, `std::array` ve `std::ranges::subrange` türlerini **tuple-like** diye anar. | [tuple.like]/1 (n4950): array, pair, tuple ya da ranges::subrange özelleştirmesi; liste eksiksiz. | doğru |
| 5ee9e7c4 | cümle | Arayüzü kendi sınıfınız için yazarsanız veri elemanları `private` olan bir nesneyi de ayrıştırabilirsiniz; ama sınıfınız bu dörtlüye katılmaz, örneğin `std::apply`'a (Kısım 4.13) verilemez. | [dcl.struct.bind]/4, [tuple.like]/1 ve [tuple.apply] (tuple-like Tuple kısıtı) (n4950). Kisi örneği ayrıştırıldı, std::apply'a verilince iki derleyicide de hata. | doğru |
| edea60bc | cümle | Yapısal bağlama, ilk değeri gizli bir değişkene verir ve isimleri onun öğelerine bağlar. | [dcl.struct.bind]/1, 3-5 | doğru |
| e92d9733 | cümle | Öğelerin nasıl bulunacağını gizli değişkenin türü belirler. | [dcl.struct.bind]/3-5 | doğru |
| b6e5cc11 | cümle | Bu türe, referanslığı atılarak, `E` diyelim; derleyici şu sırayı izler: | [dcl.struct.bind]/1 ve Not 1: E referans türü değildir | doğru |
| 8a2ac92d | cümle | `E` bir dizi türüyse isimler dizinin elemanlarına bağlanır. | [dcl.struct.bind]/3 | doğru |
| a24ceb08 | cümle | `std::tuple_size<E>` tamamlanmış bir sınıf türüyse ve `value` adlı bir üyesi varsa arayüz kullanılır. | [dcl.struct.bind]/4 (CWG2386) | doğru |
| 5217abb7 | cümle | Öteki sınıflarda isimler veri elemanlarına bağlanır. | [dcl.struct.bind]/5 | doğru |
| f83baa92 | cümle | İkinci yol seçildikten sonra üçüncüye dönülmez: `std::tuple_size` özelleştirilmiş ama arayüzün kalanı yazılmamışsa, veri elemanlarının hepsi `public` olsa da bildirim sentaks hatasıdır. | [dcl.struct.bind]/4-5 ("Otherwise" zinciri); test: iki derleyici de reddetti | doğru |
| 66ba7600 | tablo | Parça: `std::tuple_size<E>::value`; Ne verir: Öğe sayısı; isim sayısı buna eşit olmalıdır | [dcl.struct.bind]/4 | doğru |
| a1d4fd7e | tablo | Parça: `std::tuple_element<I, E>::type`; Ne verir: `I` numaralı öğenin türü; numara 0'dan başlar | [dcl.struct.bind]/4; [tuple.helper]/3 (zero-based) | doğru |
| dc4900d9 | tablo | Parça: `get<I>`; Ne verir: `I` numaralı öğe | [dcl.struct.bind]/4 | doğru |
| 5c4e1782 | cümle | Derleyici her isim için gizli bir referans tanımlar ve onu `get<I>`'nin sonucuna bağlar: | [dcl.struct.bind]/4 (r_i değişkenleri) | doğru |
| 9430d9a9 | kod | 9 satır, ilki: `std::tuple<int, std::string> t{456, "ulya"};` | [dcl.struct.bind]/4; g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 3e0a96e7 | cümle | `get` her öğe için bir kez çağrılır; isim sonradan kullanıldıkça yeniden çağrılmaz. | [dcl.struct.bind]/4: get çağrısı r_i'nin ilk değeridir; CWG2867 sırayı belirler, sayıyı değiştirmez; test: sayaç 2 | doğru |
| dc0f4c57 | cümle | `auto` ile yazılan bildirimde gizli değişken `t`'nin kopyasıdır, `r0` ile `r1` yine referanstır. | [dcl.struct.bind]/1, 4 | doğru |
| 28093ecf | cümle | Gizli değişken `get`'e, türü L-Value referansıysa L-Value, değilse (ör. `auto` ile yazılan bildirimde) R-Value olarak verilir. | [dcl.struct.bind]/4 (lvalue / xvalue) | doğru |
| 1edc18bc | cümle | `get` bir L-Value veriyorsa gizli referans L-Value referansı, öteki durumlarda R-Value referansıdır; `get` değer döndürüyorsa geçici nesnenin ömrü bu referansın ömrü kadar uzar. | [dcl.struct.bind]/4; [class.temporary]/6.1 | doğru |
| 78a2db16 | cümle | `decltype(id)` gizli referansın türünü değil, `std::tuple_element`'in verdiği türü gösterir; burada `int`'tir. | [dcl.type.decltype]/1.1; [dcl.struct.bind]/4 (referenced type); test | doğru |
| baa27b79 | kod | 25 satır, ilki: `class Kisi {` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 569a361a | cümle | `Kisi` program tanımlı bir tür olduğu için bu iki standart şablonu özelleştirebiliriz (Kısım 14.7). | [namespace.std]/2 | doğru |
| 0e2832ca | cümle | Özelleştirmeler, sınıfın ilk ayrıştırıldığı yerden önce yazılmalıdır. | [temp.expl.spec]/7 | doğru |
| 3572bc3c | cümle | `std::integral_constant` Kısım 5.2'de, `if constexpr` Kısım 5.4'te anlatılıyor. |  | uygun |
| 1f7e0bc7 | cümle | Standart, `std::tuple_size` özelleştirmelerinin `std::integral_constant<std::size_t, N>` tabanlı olmasını ister; yalnızca `value` üyesi yazmak bu koşulu karşılamaz. | [tuple.helper]/1; [meta.rqmts]/1 (temel özellikten türeme şartı); [namespace.std]/2(b) | doğru |
| c99ab128 | cümle | **`get` önce sınıfta aranır.** Sınıfın, ilk şablon parametresi tür olmayan bir `get` üye fonksiyon şablonu varsa `e.get<I>()` çağrılır. | [dcl.struct.bind]/4 (P0961R1) | doğru |
| cb86be8f | cümle | Yoksa `get<I>(e)` çağrılır ve `get` yalnızca argümana bağlı isim aramayla (Cilt I, Kısım 16.5) bulunur; bu yüzden serbest `get`, sınıfla aynı isim alanına yazılır; `std::tuple_size` ve `std::tuple_element` özelleştirmeleri ise global kapsamda ya da `std` isim alanında yazılır. | [dcl.struct.bind]/4 ve Not 3; [temp.expl.spec]/3; [namespace.std]/2 | doğru |
| f3149d71 | cümle | Yukarıdaki `get` değer döndürür, yani isimler kopyalara bağlanır. | [dcl.struct.bind]/4; [class.temporary]/6.1 | doğru |
| 390d2d9e | cümle | `auto& [no, ad] = k;` yazılsa da `no`'ya atama `k`'yi değiştirmez. | [dcl.struct.bind]/4; test | doğru |
| 10c5d97d | cümle | Öğelerin değiştirilebilmesi için `get` referans döndürmelidir. | [dcl.struct.bind]/4: değer dönerse isim geçici nesneye bağlanır | doğru |
| 853992fd | cümle | Aşağıdaki sınıfta `get`, `const` olan ve olmayan nesneler için ayrı yazılmış bir üye fonksiyon şablonudur: |  | uygun |
| ffdd6657 | kod | 32 satır, ilki: `class Olcum {` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 1dbf55d1 | cümle | Üye `get`'lerin referans niteleyicisi (Kısım 16.2) olmadığı için `auto [x, y] = o;` bildirimi de çalışır; aynı iş referans döndüren serbest `get`'lerle yapılırsa `&&` *overload*'u da gerekir. | [dcl.struct.bind]/4 (e xvalue), [over.match.funcs.general]/5: niteleyicisiz üye R-Value nesneyle de çağrılır; test (serbest get'li biçim && olmadan derlenmedi) | doğru |
| 6701cdc1 | cümle | Bu *overload* yoksa R-Value olarak verilen gizli değişken için `const &` *overload*'u seçilir ve `const` olmayan öğe türünün gizli referansı dönen `const` referansa bağlanamaz. | [dcl.struct.bind]/4 (U_i = T_i&), [dcl.init.ref]; test: iki derleyici de const kaybı nedeniyle reddetti | doğru |
| 9cfde00a | cümle | **`get`'in döndürdüğü tür, `std::tuple_element`'in verdiği türle uyuşmalıdır.** `Kisi` için yazılan `get`, `const std::string&` döndürseydi `auto [no, ad] = k;` sentaks hatası olurdu: ikinci öğenin gizli referansı `std::string&` türünden olur ve `const` bir nesneye bağlanamaz. | [dcl.struct.bind]/4; test: iki derleyici de reddetti | doğru |
| d89bbba8 | cümle | `const auto` ile yazılan bildirimde sorun çıkmaz, çünkü öğe türü o zaman `const std::string`'dir; `const` türler için `std::tuple_size` ve `std::tuple_element`'i standart kütüphane kendisi sağlar. | [dcl.struct.bind]/1; [tuple.helper]/4, 7; test | doğru |
| 41ff0142 | cümle | `get` değer döndürüyorsa uyuşmazlık sessiz de kalabilir: `int` döndüren bir `get` ile `long` veren bir `std::tuple_element` derlenir ve isim, dönüştürülmüş geçici bir `long` nesnesine bağlanır. | [dcl.struct.bind]/4 (U_i = long&&); [class.temporary]/6; test | doğru |
| 66782ff9 | cümle | Standart kütüphanede `std::array` ve `std::ranges::subrange` (Kısım 8.8) da bu arayüzü sağlar. | [array.tuple]; [ranges.syn] (tuple_size/tuple_element subrange özelleştirmeleri); [range.subrange.access]/10 | doğru |
| 35bcca6a | cümle | `std::ranges::subrange` için `get` değer döndürür; isimler, aralığın başının ve sonunun kopyalarına bağlanır: | [range.subrange.access]/10: get auto döndürür | doğru |
| 946d1d65 | kod | 2 satır, ilki: `std::vector<int> v{1, 3, 3, 5};` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| d28577cd | cümle | Yapısal bağlama bildirimine `const`, `static` ve `thread_local` yazılabilir, `constexpr` yazılamaz. | [dcl.pre]/6 (static, thread_local, auto, cv; constexpr yok); test. constexpr izni C++26'dır | doğru |
| bb9f11b7 | cümle | İsimler, gizli değişken `static` ya da `thread_local` olmayan yerel bir değişkense, lambdalarla yakalanabilir (Cilt I, Kısım 24.3); yakalanan, gizli değişkenin bütünü değil, ismin bağlandığı öğedir. | [basic.pre]/7 (local entity); [expr.prim.lambda.capture]/1, 10; P1381R1 §2 (yalnızca ismin öğesi) | doğru |
| a8410da6 | cümle | Öteki bildirimlerin (`static`, `thread_local` ya da global) isimleri ise yakalanmadan kullanılır. | [basic.pre]/7: otomatik ömürlü olmayan değişkenin yapısal bağlaması yerel varlık değildir; test | doğru |
| e8cf31a8 | kod | 5 satır, ilki: `constexpr std::pair p{3, 6};` | [dcl.pre]/6; g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı; constexpr satırı iki derleyicide de hata | uygun |
| d13507d9 | not | Standart Notu — C++20 | P1091R3, P1381R1; N4659 [dcl.dcl]/8 ile N4861 [dcl.pre] karşılaştırıldı | doğru |
| ace4879b | cümle | **C++20 öncesi:** Yapısal bağlama bildirimine `static` ve `thread_local` yazılamazdı. | N4659 [dcl.dcl]/8: yalnızca auto ve cv | doğru |
| 54a4d41c | cümle | İsimler doğrudan yakalanamazdı; ilk değerli yakalama (`[en = en]`, Kısım 12.3) gerekirdi. | P1091R3 §10 ve §14 (yakalama yasağının kaldırılması); ilk değerli yakalama P1381R1 §4'te "always was well-formed" | doğru |
| cdc8dfa5 | cümle | **C++20 ile:** İkisi de yazılabilir; isimler kopyalanarak ya da referansla (P1381R1) yakalanabilir. | N4861 [dcl.struct.bind]/1, [expr.prim.lambda.capture]; P1091R3 (kopya), P1381R1 (referans). Bit alanının referansla yakalanamaması bütün bit alanları için geçerli genel kuraldır ([expr.prim.lambda.capture]/12) | doğru |
| 42928cee | cümle | **Neden değişti:** Yapısal bağlama bildirimlerinin değişken bildirimlerine göre çok sayıda kısıtı vardı; amaç bunları azaltmaktı (P1091R3). | P1091R3 §3: "a lot of restriction on structured bindings compared to variable declarations" | doğru |
| 9243db67 | atıf | Cilt I, Kısım 4.7 |  | uygun |
| 4760ef81 | atıf | Cilt II, Kısım 4.13 | 4.13 std::apply'ı anlatıyor. | uygun |
| d2023065 | atıf | Cilt II, Kısım 14.7 | 14.7 program tanımlı tür koşulunu anlatıyor | uygun |
| 1c3e994a | atıf | Cilt II, Kısım 5.2 |  | uygun |
| 5f25fa69 | atıf | Cilt II, Kısım 5.4 |  | uygun |
| f17ac1d0 | atıf | Cilt I, Kısım 16.5 |  | uygun |
| 11e152aa | atıf | Cilt II, Kısım 16.2 |  | uygun |
| e4246108 | atıf | Cilt II, Kısım 8.8 | 8.8 subrange'i tanıtıyor | uygun |
| 47026e68 | atıf | Cilt I, Kısım 24.3 |  | uygun |
| af3c36f3 | atıf | Cilt II, Kısım 12.3 |  | uygun |
| ed3e9e19 | başlık | 4.14 Yapısal bağlamanın arayüzü; Arayüzün parçaları; tablo: Parça / Ne verir; Kendi sınıfınız için; Bildirimde yazılabilenler ve yakalama | yapısal bağlama ve tuple-like sözlükte | uygun |

## 4.15 Tür olmayan parametrede `auto`

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-15-tur-olmayan-parametrede-auto.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dc8d9f7f | cümle | Tür olmayan parametrenin (Kısım 4.1) türü şablonda yazılıysa, şablon verilen argümanı o türe dönüştürür. | [temp.arg.nontype]/2 (converted constant expression) | doğru |
| 9c1b09da | cümle | Her türden değer alabilsin diye tür de parametre yapılırsa, onu her kullanımda ayrıca yazmak gerekir. |  | uygun |
| 1bde82ee | cümle | C++17'den itibaren tür yerine `auto` yazılabilir; parametrenin türü argümandan çıkarılır: | N4659 [temp.param]/4.6, [temp.arg.nontype]/1; N4140 [temp.param]'da yok; P0127R2 | doğru |
| d134a9a6 | kod | 13 satır, ilki: `template<typename T, T v>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı; Sabit<g> iki derleyicide de hata | uygun |
| 6b8879f7 | cümle | `std::integral_constant` (Kısım 5.2) birinci biçimdedir. | [meta.help]: template<class T, T v> | doğru |
| ea67b2cb | cümle | İkinci biçimde de `v` bir tür değil, değerdir; `auto` yalnızca türünün yazılmadığını gösterir. |  | uygun |
| 06aed06f | cümle | Tür, `auto x = argüman;` bildirimindeki gibi çıkarılır ve yapısal tür olmalıdır. | [temp.arg.nontype]/1; [temp.param]/6-7 | doğru |
| 8c4bd43b | cümle | Argüman yine sabit ifade olmalıdır: `g`, `const` ya da `constexpr` olmadığı için değeri sabit ifade değildir ve argüman olamaz, ama statik ömürlü olduğu için adresi olabilir. | [temp.arg.nontype]/2; [expr.const]/5, 13.3; test | doğru |
| 9836721d | cümle | Otomatik ömürlü bir yerel değişkenin adresi sabit ifade değildir, bu yüzden argüman olamaz. | [expr.const]/13.3; test | doğru |
| 56335d0d | cümle | **Değerler eşit, türler farklıysa özelleştirmeler de farklıdır.** `Sabit<5>` ile `Sabit<2 + 3>` aynı türdür; `Sabit<5>` ile `Sabit<5u>` ise ayrı türlerdir, çünkü birincide `v` `int`, ikincide `unsigned int` olur. | [temp.type]/1.3, 2 (aynı tür şartı); test | doğru |
| 5f00eb38 | cümle | Parametre `template<int v>` diye bildirilseydi `5u` da `int`'e dönüştürülür, ikisi aynı tür olurdu. | [expr.const]/12.7 (5u sığdığı için daraltıcı değil); [temp.type]/1.3; test | doğru |
| 1352e9e5 | cümle | `auto`, fonksiyon ve değişken şablonlarında da kullanılır: | [temp.param]/6.2; test | doğru |
| afab0d23 | kod | 6 satır, ilki: `template<auto v>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| a8faf09d | cümle | **`decltype(auto)` referans da çıkarabilir.** `auto` referans çıkarmaz; `decltype(auto)` ise argümana `decltype` kurallarını uygular (Kısım 1.2.8), bu yüzden parantez sonucu değiştirir: | [temp.arg.nontype]/1; [dcl.type.auto.deduct]; [dcl.type.decltype]/1.3, 1.5; test | doğru |
| 9bff6663 | kod | 8 satır, ilki: `template<decltype(auto) r>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı; artir<sayi> iki derleyicide de hata | uygun |
| 2dc7bc66 | cümle | **Parametre paketinde her değerin türü ayrı çıkarılır.** `template<int... Vs>` her argümanı `int`'e dönüştürür, dönüştürülemeyeni de daraltıcı dönüşüm gerektireni de kabul etmez (`nullptr` ve `2.5` verilemez); `template<auto... Vs>` her değerin kendi türünü korur: | [temp.arg.nontype]/1-2; [expr.const]/12; test (2.5 ve nullptr reddedildi, auto... ayrı ayrı çıkarıldı) | doğru |
| 2c416f42 | kod | 8 satır, ilki: `template<auto... Vs>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| d1ca8ffa | cümle | C++20'den itibaren yapısal tür olan sınıfların nesneleri de argüman olabilir. | N4861 [temp.param]/6-7; N4659 [temp.param]/7 sınıf türünü yasaklıyor | doğru |
| 56d6c730 | cümle | `auto` ile bunun en kısa örneği lambdadır; C++20'den önce şablon argümanında lambda ifadesi de yazılamazdı: | N4659 [expr.prim.lambda]/2: "shall not appear in ... a template-argument"; N4861'de yasak yok (P0315R4) | doğru |
| 958e5618 | kod | 6 satır, ilki: `template<auto f>` | CWG2845 (DR): yakalamasız lambdanın kapanış türü yapısaldır; g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 320512b6 | cümle | Çağrılacak fonksiyon nesnede saklanmaz, türün parçasıdır. | [temp.type]/1.3; [temp.param]/8 | doğru |
| 92c38980 | cümle | Her lambda ifadesinin kapanış türü ayrı olduğundan (Kısım 12.1), aynı lambda iki yerde yazılırsa iki ayrı `Uygula` türü oluşur. | [expr.prim.lambda.closure]/1 (unique); test | doğru |
| 0ded1464 | cümle | Yakalama yapan lambda bu yolla verilemez; kapanış türü, yalnızca köşeli ayracı boş olan (`[]`) lambdalarda yapısal türdür. | CWG2845 (DR, Mart 2024): "structural type if and only if the lambda has no lambda-capture"; varsayılan yakalama da lambda-capture'dır | doğru |
| 61ba5d63 | cümle | `std::pair` ve `std::array`, elemanlarının türü yapısalsa yapısal türdür: `Sabit<std::pair{3, 4}>` ve `Sabit<std::array{7, 8}>` geçerlidir. | [pairs.pair] (structural type cümlesi), [array.overview]/4; test | doğru |
| 0c596a2d | cümle | Statik olmayan bir `private` veri elemanı bulunan sınıf ise yapısal tür değildir (tam koşullar: Kısım 4.1); parametre bu türden olamaz. | [temp.param]/6, 7.3.1; test | doğru |
| c5f920cf | cümle | **Bir yazı, sınıf türünden parametreyle şablon argümanı yapılabilir.** Gösterici türünden parametre yazı sabitini gösteremez; `template<const char* p>` ile bildirilen bir şablona `"boy"` verilemez. | [temp.arg.nontype]/3.2, 5; test | doğru |
| 8596ffcd | cümle | Karakterleri kendi içine kopyalayan bir sınıf bu engeli kaldırır: | [temp.arg.nontype]/5 (A("Pyrophoricity") örneği) | doğru |
| c455786e | kod | 10 satır, ilki: `template<std::size_t N>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 51b41909 | cümle | `Yazi` bir sınıf şablonunun adıdır; parametrenin türü argümandan CTAD ile (Kısım 4.7) çıkarılır, burada `Yazi<4>` olur. | [temp.param]/6.3; [temp.arg.nontype]/1; [dcl.type.class.deduct]; test: Yazi<4> | doğru |
| d833be40 | cümle | `"boy"`, `Yazi`'nin kurucu işlevine giden argümandır; şablon argümanının kendisi, karakterleri taşıyan `Yazi<4>` nesnesidir. | [temp.arg.nontype]/5 örneği; [temp.param]/8 | doğru |
| 1ddb4163 | cümle | Aynı türden iki argüman, taban sınıfları ve veri elemanları tek tek eşitse eşit sayılır (sınıfın `operator==` fonksiyonu kullanılmaz); bu yüzden programın neresinde yazılırsa yazılsın `Alan<"boy">` aynı türdür. | [temp.type]/1.3, 2.8, 2.10; test | doğru |
| 2f5c2ab1 | cümle | Sınıf türünden bir parametrenin adı, `const` ve statik ömürlü bir nesneyi gösterir; `isim` bu sayede `ad.s`'nin karakterlerini gösterebilir. | [temp.param]/8 | doğru |
| b39b4f25 | cümle | Parametre sınıf türünden ya da referans değilse adı bir PR-Value'dur: `Sabit<5>` içinde `v`'nin adresi alınamaz ve değeri değiştirilemez. | [temp.param]/8 Not 3 ve Örnek 3; [expr.prim.id.unqual]/3; test | doğru |
| 860a3cfb | cümle | Gerçek sayı türleri de C++20 ile eklendi. | n4659 [temp.param]/7 gerçek sayı türünü yasaklıyor, n4861'den beri skaler tür olarak yapısal. C++17 kipinde double argüman iki derleyicide hata. | doğru |
| 923de58b | cümle | Karşılaştırma yuvarlanmış değerler üzerinden yapılır: `0.7 - 0.4` işleminin sonucu `0.3` sabitinin değerinden farklı çıkarsa `Sabit<0.3>` ile `Sabit<0.7 - 0.4>` ayrı türlerdir. | [temp.type]/2.2; test: iki türün farklı çıktığı görüldü | doğru |
| 6428df9b | atıf | Cilt II, Kısım 4.1 | 4.1 yapısal türün tam koşullarını veriyor | uygun |
| 07bc45f5 | atıf | Cilt II, Kısım 5.2 |  | uygun |
| a906311a | atıf | Cilt II, Kısım 1.2.8 | 1.2.8 parantezli biçimi de gösteriyor | uygun |
| 082dc78d | atıf | Cilt II, Kısım 12.1 |  | uygun |
| 916fdc5e | atıf | Cilt II, Kısım 4.7 |  | uygun |
| 9880f657 | başlık | 4.15 Tür olmayan parametrede `auto`; C++20 ile gelen argüman türleri | terimler sözlükte | uygun |

## 4.16 Şablonlarda `friend` bildirimi

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-16-sablonlarda-friend-bildirimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 18addd4f | cümle | `friend` bildirimlerinin genel kuralları Cilt I, Kısım 12.16'dadır. |  | uygun |
| a58f54d6 | cümle | Bir sınıf şablonunda `friend` bildirimi o şablondan üretilen her özelleştirme için ayrı ayrı geçerli olur; bu yüzden erişim hakkının tek bir özelleştirmeye mi, hepsine mi verildiği ayrıca belirtilir. | [temp.friend]/1-2 | doğru |
| fdc7049a | kod | 7 satır, ilki: `template<typename T> class Dugum;               // friend class Dugum<T> için gerekli` | [temp.friend]/1, 3; [class.friend]/3; g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 918c0da3 | cümle | **Tek özelleştirme.** `Liste<int>`, `Dugum<int>`'e erişim verir, `Dugum<long>`'a vermez. | [temp.friend]/1 | doğru |
| bf222a83 | cümle | **Şablonun tamamı.** Kısmi ve tam özelleştirmeler de buna dahildir. | [temp.friend]/4 | doğru |
| b0f2fbb8 | cümle | Yalnızca bir kısmi özelleştirmeye `friend` verilemez. | [temp.friend]/7 | doğru |
| e7ff23d1 | cümle | **Şablon parametresi.** `T` bir sınıf türü değilse bildirimin etkisi yoktur; `Liste<int>` geçerlidir. | [class.friend]/3 ("otherwise, the friend declaration is ignored") ve R<int> örneği; test | doğru |
| 70e57107 | cümle | İkinci biçim, bir şablonun özelleştirmeleri birbirinin `private` bölümüne erişecekse gerekir, çünkü `Sayac<int>` ile `Sayac<double>` ayrı sınıflardır: | [temp.friend]/3-4; [temp.type]/1 | doğru |
| da80a6cc | kod | 11 satır, ilki: `template<typename T>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| ba950aa9 | cümle | `friend` bildirimi olmasaydı `s.deger` sentaks hatası olurdu; Cilt I, Kısım 22.4'teki `Sayac` bu yüzden `al()` fonksiyonunu kullanıyor. | [class.access.general]; 22.4'te atama şablonu diger.al() kullanıyor | doğru |
| 00918985 | cümle | **Fonksiyonu sınıf içinde tanımlamak en kısa yoldur (Cilt I, Kısım 14.4).** |  | uygun |
| 0cdd9fcf | kod | 13 satır, ilki: `template<typename T>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 2a04f9ac | cümle | `Kesir<int>` için oluşan `operator*` şablon değildir; parametreleri `const Kesir<int>&` olan sıradan bir fonksiyondur ve ADL ile bulunur (*hidden friend*, Kısım 14.2). | [temp.friend]/1 (process örneği); [class.friend]/6; [basic.lookup.argdep]/4 | doğru |
| b80c87e3 | cümle | Bu yüzden argümanlarda örtülü dönüşüm yapılabilir. | [over.best.ics]: şablon olmayan fonksiyonun parametrelerinde kullanıcı tanımlı dönüşüm uygulanır; test | doğru |
| 21f17a3b | cümle | Aynı operatör sınıf dışında `template<typename T>` ile yazılsaydı `yarim * 3` sentaks hatası olurdu: `Kesir<T>` parametresine verilen `3`'ten `T` çıkarılamaz, çıkarım `int`'ten `Kesir<int>`'e dönüşümü hesaba katmaz. | [temp.deduct.call]/4; [temp.deduct.type] | doğru |
| 72fcd291 | cümle | Sınıf içinde tanımlanan `friend` fonksiyonun, `requires` cümlesi (Kısım 7.2) yoksa, parametre türleri şablonun her özelleştirmesinde farklı olmalıdır; bunun en kolay yolu parametrelerden birini sınıfın kendi türünden (`const Kesir&` gibi) yapmaktır, ADL de fonksiyonu bu sayede bulur. | [temp.inst]/3 Example 4, [temp.friend]/9 (n4950), ADL için [basic.lookup.argdep]. Aynı parametreli iki özelleştirme hata, requires cümlelisi geçerli (iki derleyici); gereğin sonucu izleyen cümlede. | doğru |
| 12007032 | cümle | `requires` cümlesi olmayan `friend` fonksiyonun parametre türleri aynı kalırsa ikinci özelleştirme örneklendiğinde fonksiyon yeniden tanımlanmış olur; bu sentaks hatasıdır. | [temp.inst]/3 ve Example 4 (n4950): örneklenen friend bildirimi tanım sayılır, ikincisi yeniden tanımdır. İki derleyicide redefinition hatası, tek özelleştirmede hata yok. | doğru |
| 8076b090 | cümle | **Sınıf dışında tanımlanan bir fonksiyon şablonunun yalnızca eşleşen özelleştirmesine erişim vermenin alışılmış yolu, bildirimde adın ardına şablon argüman listesi yazmaktır.** Aşağıdaki bildirim, dışarıda tanımlanan bir fonksiyon şablonuna erişim vermez: | [temp.friend]/1 (preempt<T> ile process karşılaştırması) | doğru |
| 4359d490 | kod | 5 satır, ilki: `template<typename T>` |  | uygun |
| 5af771f2 | cümle | `friend` satırı, `Olcum<int>` için parametresi `const Olcum<int>&` olan ve **şablon olmayan** bir fonksiyon bildirir. | [temp.friend]/1 (process örneği) | doğru |
| 21d26eef | cümle | `std::cout << olcum` yazıldığında, sınıf dışındaki şablonla dönüşümler bakımından eşit olan bu fonksiyon seçilir (Cilt I, Kısım 22.2); tanımı olmadığı için de program hatalıdır; hata genellikle bağlama aşamasında görülür (Cilt I, Kısım 0.3). | [over.match.best.general]/2.4 (şablon olmayan aday yeğlenir); [basic.def.odr]/11 (odr-use edilen fonksiyonun tanımı şart, tanı şartı yok); test: iki derleyicide de bağlama hatası | doğru |
| 73d87eea | cümle | Yalnızca eşleşen özelleştirmeye erişim vermek için şablon önceden bildirilir ve `friend` bildiriminde adın ardına şablon argüman listesi (burada `<>`) yazılır: | [temp.friend]/1; [temp.deduct.decl]/1-2 | doğru |
| 96f63dad | kod | 15 satır, ilki: `template<typename T> class Olcum;` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| f2099ef5 | cümle | `<>`, bildirilenin bir fonksiyon şablonunun özelleştirmesi olduğunu söyler; şablon argümanı parametreden çıkarılır. | [temp.deduct.decl]/1; [temp.friend]/1 | doğru |
| 4ff6ea8c | cümle | `<T>` de yazılabilir; argüman fonksiyonun parametre ya da geri dönüş türünden çıkarılamıyorsa ve varsayılanı da yoksa açıkça yazılması gerekir. | [temp.deduct.decl]/1 (A, bildirimin bütün fonksiyon türü) ve [temp.arg.explicit]/3.5, /4 (n4950). Dönüş türünden, varsayılandan ve <T> ile yazılan biçimler derlendi; çıkarılamayan <> iki derleyicide hata. | doğru |
| 62b566c3 | cümle | `Olcum<int>` yalnızca `T = int` ile üretilen `operator<<`'ya erişim verir. | [temp.friend]/1 | doğru |
| 7523cd57 | cümle | `template<typename U> friend std::ostream& operator<<(std::ostream&, const Olcum<U>&);` bildirimi de geçerlidir; `<>` ve ileri bildirim istemez, ama şablonun bütün özelleştirmelerine erişim verir. | [temp.friend]/3, /4 ve Example 1 (n4950): şablon friend bildirimi bütün özelleştirmeleri kapsar. İleri bildirimsiz örnekte Olcum<char>'ın private üyesine int özelleştirmesinden erişildi. | doğru |
| cd1b76f1 | cümle | Aynı `operator<<`, `Kesir`'deki gibi sınıf içinde de tanımlanabilir; o durumda ileri bildirim ve `<>` gerekmez. | [temp.friend]/1, [temp.inst]/5 (n4950); sınıf içinde tanımlı operator<< ileri bildirimsiz iki derleyicide çalıştı. | doğru |
| 495a1a17 | cümle | **CRTP** *(Curiously Recurring Template Pattern)* kalıbında (Kısım 6.13) taban sınıfa yanlış türün verilmesi gözden kaçabilir. | Açılım verilmiş, 6.13 ile aynı; cümle yanıltmıyor. | uygun |
| 706c3dc8 | cümle | Kurucu işlevi `private` yapıp şablon parametresine `friend` vermek bu hatayı derleme zamanında yakalar: | [class.friend]/3; [class.default.ctor]/2 (erişilemeyen taban kurucusu); test | doğru |
| a1fc4ad0 | kod | 14 satır, ilki: `template<typename Der>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı; Yanlis y; iki derleyicide de hata | uygun |
| ac552570 | cümle | `Taban<Somut>`'un varsayılan kurucu işlevine yalnızca `Somut` erişebilir; `Yanlis y;` bu yüzden derlenmez. | [class.friend]/2-3, 10 (Yanlis'a arkadaşlık geçmez); [class.default.ctor]/2; test | doğru |
| a55f20dc | cümle | Bu önlem olmasaydı `y.arayuz()`, `Somut` olmayan bir nesneyi `Somut*` ile kullanırdı; bu tanımsız davranıştır. | [expr.static.cast]/12 ("Otherwise, the behavior is undefined") | doğru |
| ae52c340 | cümle | `Somut`'taki `friend` bildirimi ise ters yöndedir: `arayuz()`'ün `private` bir `impl()`'i çağırabilmesini sağlar. | [class.friend]/1, 3; test | doğru |
| 4cd3e7f8 | cümle | `Somut`'a kurucu işlev bildirilmezse C++20'den itibaren `Somut s{};` de sentaks hatasıdır: `Somut` bu hâliyle bir bileşik türdür (Kısım 16.6); `{}` yazıldığında tabanına ilk değeri `Somut`'un kurucu işlevi değil, bildirimin yazıldığı kod verir ve `Taban`'ın `private` kurucu işlevine oradan erişilemez. | [dcl.init.aggr]/1 ve Note 1, /5 ([dcl.init.list]/3 ile; n4861 ve n4950): bileşik ilk değer verme tabanın private kurucu işlevine erişemez. Somut s{} C++20 ve C++23'te iki derleyicide hata. | doğru |
| c4e22e04 | cümle | (C++17'de `Taban` da bileşik tür sayıldığı için kurucu işlevi çağrılmazdı.) | n4659 [dcl.init.aggr]/1: kullanıcının sağlamadığı (= default) kurucu işlev bileşik türü bozmaz, Taban da bileşiktir. Somut s{} C++17 kipinde iki derleyicide derlendi. | doğru |
| 12d6d3e5 | cümle | `public` bölümde `Somut() = default;` bildirmek bunu giderir. | [dcl.init.aggr]/1.1 (n4861 ve n4950): bildirilen kurucu işlev bileşikliği kaldırır, taban Somut'un kurucu işlevinden kurulur ve friend erişimi vardır. İki derleyicide derlendi. | doğru |
| 55f0a7e4 | atıf | Cilt I, Kısım 12.16 |  | uygun |
| ebf9cf72 | atıf | Cilt I, Kısım 22.4 | 22.4'teki atama şablonu al() kullanıyor | uygun |
| 7ad5fc94 | atıf | Cilt I, Kısım 14.4 |  | uygun |
| cb17ed01 | atıf | Cilt II, Kısım 14.2 |  | uygun |
| 8bb21f25 | atıf | Cilt II, Kısım 7.2 | 7.2 requires cümlesini ve sondaki biçimini anlatıyor. | uygun |
| 1ae0c259 | atıf | Cilt I, Kısım 22.2 | şablon olmayan fonksiyonun seçilmesi kuralı orada | uygun |
| 676df003 | atıf | Cilt I, Kısım 0.3 | bağlayıcı ve tanımsız başvuru hatası orada | uygun |
| ea5f132b | atıf | Cilt II, Kısım 6.13 |  | uygun |
| 94d4a564 | atıf | Cilt II, Kısım 16.6 | 16.6 bileşik tür koşullarını ve C++20 değişikliğini anlatıyor. | uygun |
| dd395505 | başlık | 4.16 Şablonlarda `friend` bildirimi; Sınıflara `friend` vermek; Fonksiyonlara `friend` vermek; CRTP'de `friend` | CRTP'nin açılımı 4.16'daki ilk cümlede ve 6.13'te verilmiş; sözlükte Cilt II 4.16 (ayrıntısı 6.13). Sorun giderilmiş. | uygun |

## 4.17 `std::index_sequence`

`cilt-2-ileri/kisim-04-ileri-sablon-teknikleri/04-17-std-index-sequence.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2e04af04 | cümle | Bir demetin öğelerine `std::get<I>(t)` ile erişilir ve `I` bir sabit ifade olmalıdır; bu yüzden demet sıradan bir döngüyle dolaşılamaz. | [tuple.elem]/1 (I şablon parametresi); [temp.arg.nontype]/2 | doğru |
| b4588553 | cümle | Elimizde `0, 1, 2, ...` değerlerinden oluşan bir `Is` paketi olsaydı `std::get<Is>(t)...` yazıp bütün öğeleri açabilirdik (Kısım 4.5). | [temp.variadic]/5, 8 | doğru |
| b6a2e691 | cümle | C++14'te gelen `std::index_sequence` (`<utility>`) bu paketi elde etmenin yoludur. | N4140 [utility], [intseq]; N3337'de yok | doğru |
| 6a62aeda | kod | 14 satır, ilki: `template<typename Demet, std::size_t... Is>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı (2.5, ali, A, 555) | uygun |
| 36a8f9b6 | cümle | `std::index_sequence_for<Ts...>`, `Ts` dört tür içerdiğinde `std::index_sequence<0, 1, 2, 3>` türüdür. | [utility.syn]; [intseq.make]/2 | doğru |
| 293d7cd3 | cümle | `yazdir` bu türden bir nesne geçirir; `yazdir_impl`'in ikinci parametresinden `Is` paketi `0, 1, 2, 3` olarak çıkarılır. | [temp.deduct.type]/8-9; test | doğru |
| 2d97ba68 | cümle | Parametrenin adı yoktur, çünkü nesnenin kendisi kullanılmaz: sayılar nesnede değil, türündedir. | [intseq.intseq]: yalnızca value_type ve static size() | doğru |
| f7cc9437 | cümle | İki fonksiyon yazılmasının nedeni de budur; `Is` ancak çıkarımla elde edilir. |  | uygun |
| 18633248 | cümle | C++20'den itibaren şablon parametresi listesi olan bir lambda (Kısım 12.4) ikinci fonksiyonun yerini tutabilir: | N4861 [expr.prim.lambda] dilbilgisi (template-parameter-list); N4659'da yok; test | doğru |
| 395eb0da | kod | 7 satır, ilki: `template<typename... Ts>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 02c03603 | cümle | `std::index_sequence`, herhangi bir tamsayı türüyle çalışan `std::integer_sequence` sınıf şablonunun `std::size_t` için kısaltmasıdır. | [utility.syn]; [intseq.intseq]/1 (T bir tamsayı türü) | doğru |
| 2eea24f0 | cümle | Aşağıdakilerden yalnızca ilki sınıf şablonudur, ötekiler eş isim şablonlarıdır (Kısım 4.10): | [utility.syn] | doğru |
| 50894c8d | tablo | Ad: `std::integer_sequence<T, degerler...>`; Karşılığı: Asıl şablon; `value_type` ve `size()` üyeleri var | [intseq.intseq] | doğru |
| 6cf14e4c | tablo | Ad: `std::index_sequence<degerler...>`; Karşılığı: `std::integer_sequence<std::size_t, degerler...>` | [utility.syn] | doğru |
| 1f28734a | tablo | Ad: `std::make_integer_sequence<T, N>`; Karşılığı: `std::integer_sequence<T, 0, 1, ..., N-1>` | [intseq.make]/2 | doğru |
| e507654f | tablo | Ad: `std::make_index_sequence<N>`; Karşılığı: `std::make_integer_sequence<std::size_t, N>` | [utility.syn] | doğru |
| 033722a0 | tablo | Ad: `std::index_sequence_for<Ts...>`; Karşılığı: `std::make_index_sequence<sizeof...(Ts)>` | [utility.syn] | doğru |
| 0b7661bc | kod | 2 satır, ilki: `static_assert(std::is_same_v<std::make_index_sequence<3>, std::index_sequence<0, 1, 2>>);` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| c2e44ee9 | cümle | Desende `Is`'in `std::get` ile kullanılması gerekmez; bir indis olarak da yazılabilir: | demete örneği iki derleyicide derlendi; desen kuralı [temp.variadic]/5 ile uyumlu. | uygun |
| 55e28d1a | kod | 11 satır, ilki: `template<typename T, std::size_t N, std::size_t... Is>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| fdabd8bd | cümle | `Is` desende hiçbir değer vermeden, yalnızca tekrar sayısını belirlemek için de bulunabilir. | [temp.variadic]/5: desende paketin adı geçmesi yeter | doğru |
| 9e6dcebf | cümle | Aşağıdaki fonksiyon, bütün elemanları aynı değerde olan bir dizi kurar: |  | uygun |
| 6d5c4994 | kod | 11 satır, ilki: `template<typename T, std::size_t... Is>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 8b143f11 | cümle | `((void)Is, deger)` ifadesinde virgül operatörü `Is`'i atar ve `deger`'i verir. | [expr.comma]/1 | doğru |
| 6acd8243 | cümle | Elemanlar doğrudan `deger`'den kopyalanarak kurulduğu için `T`'nin varsayılan kurucu işlevi olması gerekmez; önce diziyi kurup sonra `fill` ile doldurmak bunu gerektirirdi. | [dcl.init.aggr]/4.2; [array.members] (fill), [dcl.init.general]/7; test: varsayılan kurucusu olmayan türle derlendi | doğru |
| 5079393c | cümle | Kısım 4.13'teki `std::apply` bu teknikle yazılır: | [tuple.apply]/1 | doğru |
| 92f23667 | kod | 13 satır, ilki: `template<typename F, typename Demet, std::size_t... Is>` | [tuple.apply]/1 ile aynı yapı; g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 34b52d5f | cümle | `std::forward<Demet>(t)` açılımda her öğe için bir kez geçer. | [temp.variadic]/8 | doğru |
| d7de2436 | cümle | Bu, aynı nesneyi birden çok kez taşımak değildir: `std::forward` yalnızca değer kategorisini belirler, her `std::get<Is>` de demetin yalnızca kendi öğesine erişir. | [forward]/3; [tuple.elem]/2-3 | doğru |
| e9b163db | cümle | Öğelerin kendileri yetiyorsa Kısım 4.13'teki `std::apply` yeterlidir; yukarıdaki `demete` de onunla yazılabilirdi. | [tuple.apply], [tuple.like]/1 (std::array de kabul edilir); test: demete std::apply ile yazıldı | doğru |
| 682bf3be | cümle | `std::index_sequence`, indisin kendisi gerektiğinde ya da öğelerin yalnızca bir bölümü seçileceğinde kullanılır. | Kullanım önerisi; 4.17'deki örneklerle tutarlı, yanıltmıyor. | uygun |
| 7beaa2fa | cümle | İndislerin `0`'dan başlaması ya da ardışık olması gerekmez: | [intseq.intseq]/1 (n4950): integer_sequence<T, I...> için değerlere sıra koşulu yok. index_sequence<0, 2> ve <3, 0, 0> ile iki derleyicide derlendi. | doğru |
| fe4de379 | kod | 7 satır, ilki: `template<typename Demet, std::size_t... Is>` | g++ 16 ve clang ile C++23 kipinde derlenip çalıştırıldı | uygun |
| 0a439eff | atıf | Cilt II, Kısım 4.5 |  | uygun |
| 79a7ddd6 | atıf | Cilt II, Kısım 12.4 | 12.4 []<...> yazımını gösteriyor | uygun |
| 5021b7c8 | atıf | Cilt II, Kısım 4.10 |  | uygun |
| cc4a2849 | atıf | Cilt II, Kısım 4.13 |  | uygun |
| a601dd4b | başlık | 4.17 `std::index_sequence`; Ailenin öteki adları; tablo: Ad / Karşılığı; Diziden demet yapmak; `std::apply` nasıl yazılır? | terimler sözlükte | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 55b39749: `template` yalnızca argümanlar `<...>` ile yazılırsa gerekir

```cpp
struct S { template <typename T> int uye(T) { return 1; } };

template <typename T>
int f(T t) { return t.uye(5) + t.template uye<int>(5); }

int x = f(S{});
```

### Test 2 — 3c94c9cb: kısmi özelleştirme hiçbir parametreyi sabitlemeyebilir

```cpp
template <typename T, typename U> struct Cift { static constexpr int n = 0; };
template <typename T, typename U> struct Cift<T*, U*> { static constexpr int n = 1; };

static_assert(Cift<int, char>::n == 0 && Cift<int*, char*>::n == 1);
```

### Test 3 — 5ac77d91: tuple arayüzünü yazan sınıf ayrıştırılır, ama `std::apply` onu kabul etmez

```cpp
#include <cstddef>
#include <tuple>
#include <utility>

struct N {
    int a = 1, b = 2;
    template <std::size_t I>
    int get() const { if constexpr (I == 0) return a; else return b; }
};
template <> struct std::tuple_size<N> : std::integral_constant<std::size_t, 2> { };
template <std::size_t I> struct std::tuple_element<I, N> { using type = int; };

int f() { auto [x, y] = N{}; return x + y; }
```

`std::apply([](int x, int y) { return x + y; }, N{})` çağrısını iki derleyici de reddetti.

### Test 4 — 21b9d465, 30a6e38f: `requires`'lı `friend` tanımı her özelleştirmede ayrı fonksiyondur

```cpp
template <typename T>
struct Kutu {
    friend int say(int) requires (sizeof(T) > 0) { return sizeof(T); }
};

Kutu<char> a;
Kutu<int> b;
```

### Test 5 — e4c393bb: `friend` bildiriminde şablon argümanı geri dönüş türünden çıkarılabilir

```cpp
template <typename T>
T yap();

template <typename T>
class Kutu { friend T yap<>(); };

Kutu<int> k;
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 1dbf55d1 | Üye `get`'lerin referans niteleyicisi (Kısım 16.2) olmadığı için `auto [x, y] = o;` bildirimi de çalışır; aynı iş referans döndüren serbest `get`'lerle yapılırsa `&&` *overload*'u da gerekir. |  doğru |
| 56335d0d | **Değerler eşit, türler farklıysa özelleştirmeler de farklıdır.** `Sabit<5>` ile `Sabit<2 + 3>` aynı türdür; `Sabit<5>` ile `Sabit<5u>` ise ayrı türlerdir, çünkü birincide `v` `int`, ikincide `unsigned int` olur. |  doğru |
| d5cf9c3f | Boyutu belirtilmemiş dizi tamamlanmamış bir türdür (Cilt I, Kısım 2.6); `sizeof`'a verilemez ve bu türden nesne oluşturulamaz. |  doğru |
| aff50ec2 | **Kısmi özelleştirme yalnızca sınıf şablonlarında ve değişken şablonlarında yapılabilir.** Fonksiyon şablonlarında mümkün değildir; orada yine *function overloading* kullanılır. |  doğru |
| 106d497f | **Değişken şablonu** *(variable template)*, değişkeni şablonlaştırır. |  doğru |
| 26f91067 | Açılmış bir paket, başka bir açmanın deseninde yer alabilir. |  doğru |
| 9cfde00a | **`get`'in döndürdüğü tür, `std::tuple_element`'in verdiği türle uyuşmalıdır.** `Kisi` için yazılan `get`, `const std::string&` döndürseydi `auto [no, ad] = k;` sentaks hatası olurdu: ikinci öğenin gizli referansı `std::string&` türünden olur ve `const` bir nesneye bağlanamaz. |  doğru |
| 6c697810 | Paketi kullanmaya **açma** *(pack expansion)* denir ve `...` ile yapılır. |  doğru |
| b2e37b56 | Kurucu işlevin parametresi diziye referanssa (Cilt I, Kısım 8.8) hem eleman türü hem eleman sayısı argümandan gelir: |  doğru |
| 58116229 | **Tam özelleştirme** *(explicit specialization)*, belirli bir tür için şablonun tamamen farklı bir sürümünü yazmaktır. |  doğru |
| b6e38974 | Açma, paketin her elemanı için deseni tekrarlar: |  doğru |
| 4c9c077f | Şablondan sonra bildirilen fonksiyonu yalnızca ikincisi, o da argüman türüyle ilişkili bir isim alanındaysa bulur. |  doğru |
| c73d84d5 | `args` ise bir **fonksiyon parametre paketidir** *(function parameter pack)*. |  doğru |
| a8faf09d | **`decltype(auto)` referans da çıkarabilir.** `auto` referans çıkarmaz; `decltype(auto)` ise argümana `decltype` kurallarını uygular (Kısım 1.2.8), bu yüzden parantez sonucu değiştirir: |  doğru |
| edea60bc | Yapısal bağlama, ilk değeri gizli bir değişkene verir ve isimleri onun öğelerine bağlar. |  doğru |
| dc0f4c57 | `auto` ile yazılan bildirimde gizli değişken `t`'nin kopyasıdır, `r0` ile `r1` yine referanstır. |  doğru |
| a43cd686 | **İfade parantez içinde olmak zorundadır.** |  doğru |
| c5f920cf | **Bir yazı, sınıf türünden parametreyle şablon argümanı yapılabilir.** Gösterici türünden parametre yazı sabitini gösteremez; `template<const char* p>` ile bildirilen bir şablona `"boy"` verilemez. |  doğru |
| 9beb26d7 | `*` ve `++` nesnenin kendisini döndürür; `*it = 3` ifadesi bu yüzden `it = 3` ile aynıdır ve akıma yazar. |  doğru |
| 40a1f0df | **Neden değişti:** Tür argümanları, fonksiyon şablonlarında olduğu gibi kurucu işlevin argümanlarından çıkarılabilirdi; `make_` fonksiyonları sınıf şablonları için ayrıca yazılan ve adlandırılışı tutarsız ek koddu. |  doğru |
| e27f9dde | **Örtülü örnekleme** *(implicit instantiation)*, şablonun kullanıldığı yerde kendiliğinden olur. |  doğru |
| 8a2ac92d | `E` bir dizi türüyse isimler dizinin elemanlarına bağlanır. |  doğru |
| 2dc7bc66 | **Parametre paketinde her değerin türü ayrı çıkarılır.** `template<int... Vs>` her argümanı `int`'e dönüştürür, dönüştürülemeyeni de daraltıcı dönüşüm gerektireni de kabul etmez (`nullptr` ve `2.5` verilemez); `template<auto... Vs>` her değerin kendi türünü korur: |  doğru |
| 567c6cbd | Yazım: `f(g(args...))`; Desen: `args`; Açılımı: `f(g(p1, p2, p3))` |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-04.md`'deki 28 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 5 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
