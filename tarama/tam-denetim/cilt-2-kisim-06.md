# Tam denetim — Cilt II Kısım 6

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-05-06)

`gecisler/cilt-2-ileri/kisim-05-06.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8de81f80 | cümle | Şablonlar derleme zamanında çok biçimlilik sağlar: hangi kodun çalışacağına derleme sırasında karar verilir. | Şablon özelleştirmesi ve çağrılacak fonksiyon derleme sırasında belirlenir: [temp.inst], [over.match]; şablon içindeki sanal çağrı ayrı konu. | doğru |
| 7a523acb | cümle | Bu bölüm diğer yola, Cilt I'de kullanımı anlatılan çalışma zamanı çok biçimliliğine dönüyor; onun nasıl gerçeklendiğini, maliyetini ve alternatiflerini ele alıyor. | Cilt I 17.6 kullanımı anlatıyor; Kısım 6 gerçeklemeyi (6.1), maliyeti (6.1) ve alternatifleri (6.13) işliyor. | uygun |

## Kısım 6 — Kalıtımın İç Yapısı ve İleri Kullanımları

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9f6be213 | cümle | Cilt I, Kısım 17'nin devamıdır. | Cilt I Kısım 17 kalıtımdır; 17.99 bu kısma gönderiyor. | uygun |
| d91d4187 | atıf | Cilt II, Kısım 6 | Hedef var: Kısım 6 başlığı. | uygun |
| 5eba0ce5 | atıf | Cilt I, Kısım 17 | Hedef var: Cilt I Kısım 17 — Kalıtım. | uygun |
| 9a9030c9 | başlık | Kısım 6 — Kalıtımın İç Yapısı ve İleri Kullanımları | Terimler sözlüğe uygun (kalıtım). | uygun |

## 6.1 Sanal gönderim nasıl çalışır

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-01-sanal-gonderim-nasil-calisir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 39546779 | cümle | Standart yalnızca sonucu belirler: sanal bir fonksiyon bir gösterici ya da referans üzerinden çağrıldığında, nesnenin dinamik türündeki **son geçersiz kılan** *(final overrider)* fonksiyon çalışır. | [expr.call]/2 (nesne ifadesinin dinamik türündeki son geçersiz kılan), [class.virtual]/2; nitelenmiş çağrı ve kurucu/sonlandırıcı istisnaları 6.2'de veriliyor. | doğru |
| 51beaf79 | cümle | Tekli kalıtımda bu, fonksiyonun dinamik türden tabana doğru çıkıldığında rastlanan ilk bildirimidir. | [class.virtual]/2: en türemiş sınıfta başka geçersiz kılan yoksa fonksiyon son geçersiz kılandır. Beş sınıflı tekli kalıtım zincirinde iki derleyicide sınandı. | doğru |
| 69ea8db8 | cümle | Çalışacak fonksiyonun böyle, çalışma zamanında seçilmesine **sanal gönderim** *(virtual dispatch)* denir (Cilt I, Kısım 17.6'da *dynamic binding* adıyla anlatılan kavram). | [class.virtual]/1 Not 1 ve /10 Not 3: çağrı nesnenin dinamik türüne göre yorumlanır. Cilt I 17.6 aynı kavramı dynamic binding adıyla veriyor; terim sözlükte var. | doğru |
| 788618f1 | cümle | Bunun nasıl sağlanacağını standart belirtmez. | [intro.object]/1 Not 2: gerçekleme türü belirlemeye yarayan bilgiyi üretir, biçimi söylenmez; [expr.call]/2 yalnızca sonucu verir. | doğru |
| 836aabfe | cümle | Yaygın gerçekleme şudur: sanal fonksiyonu olan her sınıf için fonksiyon adreslerinden oluşan bir tablo, *vtable* üretilir; böyle bir sınıf türünden her nesneye de bu tabloyu gösteren gizli bir gösterici, *vptr* eklenir. | 'Yaygın gerçekleme' diye verilmiş; Itanium C++ ABI 2.5 (virtual table, virtual pointer) ile uyuşuyor. Çoklu kalıtımda vptr birden çok olabilir, cümle bunu dışlamıyor. | doğru |
| 1d8f44de | kod | 17 satır, ilki: `class Base {` | Derlenir; p->f() Derived::f, p->g() Base::g: [class.virtual]/2, [expr.call]/2. | uygun |
| 92703e86 | cümle | Aşağıdaki şekil bu örneğin yaygın gerçeklemedeki karşılığıdır; nesnenin içinde `vptr`'nin yerini de taban sınıf alt nesnesinin yerini de standart belirlemez: | Taban alt nesnelerinin yerleşim sırası belirtilmemiş: [class.derived.general]/5; vptr standartta geçmez. | doğru |
| edb7709b | şekil | vptr-yerlesimi.svg: p, d nesnesini gösterir. Nesnede başta vptr, ardından Base'den gelen x ve Derived'ın y üyesi bulunur. Nesnedeki vptr, Derived sınıfının tablosunu gösterir. Tablonun f satırında Derived::f, g satırında Base::g fonksiyonunun adresi vardır. | Şekil, alternatif metin ve örnek kod uyuşuyor (vptr, x, y; f -> Derived::f, g -> Base::g). | uygun |
| a237ce77 | cümle | `p->f()` çağrısında nesnenin `vptr`'sinden tabloya, tablonun `f` satırından da `Derived::f`'ye ulaşılır. | Şekildeki gerçeklemenin anlatımı; sonuç [expr.call]/2 ile aynı, Itanium C++ ABI 2.5. | doğru |
| 8b3dcb2d | cümle | `Derived`, `g`'yi geçersiz kılmadığı için kendi tablosunun `g` satırında `Base::g`'nin adresi durur. | Gerçekleme anlatımı; g'nin son geçersiz kılanı Base::g: [class.virtual]/2. | doğru |
| 6ac45f27 | cümle | Bu gerçeklemenin tipik sonuçları (standart bunları istemez): | Sonuçların standartta istenmediği doğru; [class.virtual], [intro.object]/1 Not 2. | doğru |
| 917703ec | cümle | Sanal fonksiyonu olan bir sınıfın nesneleri gizli göstericiyi taşıdığı için büyür. | Yaygın gerçekleme olarak verilmiş; Itanium C++ ABI 2.4-2.5. | doğru |
| 3188ff9c | cümle | Sanal çağrı bir dolaylılık katmanı ekler; çağrılacak fonksiyon derleme zamanında bilinmediğinde satır içi yerleştirme (Cilt I Kısım 11.2) genellikle yapılamaz. | Gerçekleme sonucu olarak verilmiş, 'genellikle' ile sınırlanmış; satır içi yerleştirme gerçeklemeye bırakılmıştır ([dcl.inline]). | doğru |
| f9046674 | cümle | Nesnenin dinamik türü, çalışma zamanında `vptr`'nin hangi tabloyu gösterdiğinden okunur. | Gerçekleme anlatımı; Itanium C++ ABI 2.5 (tablodaki typeinfo göstericisi). | doğru |
| 55f76142 | cümle | Bu maliyet çoğu uygulamada önemsizdir. | Değerlendirme; standart iddiası yok. | uygun |
| 98e969ce | cümle | Önem kazandığı yerler için Kısım 6.13'teki alternatiflere bakın. | Yönlendirme; 6.13 var. (Type erasure'ın maliyete çare gibi sunulması add663e3'te.) | uygun |
| 67b258a3 | atıf | Cilt I, Kısım 17.6 | Cilt I 17.6 dynamic binding'i tanıtıp anlatıyor. | uygun |
| cecb10ad | atıf | Cilt I, Kısım 11.2 | Cilt I 11.2 satır içi yerleştirmeyi tanıtıyor. | uygun |
| cad04941 | atıf | Cilt II, Kısım 6.13 | 6.13 alternatifleri anlatıyor. | uygun |
| 65095be8 | başlık | 6.1 Sanal gönderim nasıl çalışır | Giderildi: 6.1 'sanal gönderim' (virtual dispatch) terimini tanıtıyor ve Cilt I 17.6'daki dynamic binding'e bağlıyor; sözlükte var. | uygun |

## 6.2 Sanal gönderimin devreye girmediği yerler

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-02-sanal-gonderimin-devreye-girmedigi-yerler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7a591f4a | cümle | Sanal fonksiyon bildirmek, her çağrının dinamik olacağı anlamına gelmez. | [class.virtual]/16, [class.cdtor]/4, [expr.call]/2. | doğru |
| 6379ee2e | cümle | **Nesnenin kendisi üzerinden yapılan çağrılarda.** Gösterici ya da referans olmayan bir nesne değişkeninde dinamik tür statik türle aynıdır; çağrılan fonksiyon zaten statik türün son geçersiz kılanıdır; yaygın gerçeklemede dolaylılığa da gerek kalmaz. | Değişken tam nesnedir, türü en çok türemiş türdür: [intro.object]/6, [defns.dynamic.type]; çağrılan yine son geçersiz kılandır ([expr.call]/2). Dolaylılık kısmı gerçekleme diye işaretli. | doğru |
| e9e109e5 | cümle | **Nitelenmiş çağrılarda.** `p->Base::f()` yazdığınızda sanal gönderim baypas edilir. | [class.virtual]/16, [expr.call]/2 (qualified-id). | doğru |
| f443c8aa | cümle | **Kurucu ve sonlandırıcı işlevlerin içinde.** Cilt I Kısım 17.10'daki kuralın sebebi budur. | Cilt I 17.10 kuralı veriyor ve sebebi için buraya gönderiyor. | uygun |
| 43f68ab8 | cümle | Kurulmakta ya da yıkılmakta olan nesne üzerinden yapılan sanal çağrıda, çalışmakta olan kurucu ya da sonlandırıcı işlevin sınıfındaki son geçersiz kılan çağrılır: taban sınıfın kurucu işlevi çalışırken türemiş kısım daha hayata gelmemiştir, sonlandırıcısı çalışırken de türemiş kısım yıkılmıştır; türemiş sınıftaki geçersiz kılan çağrılsaydı ilk değer almamış ya da yıkılmış elemanları kullanabilirdi. | Giderildi: saf sanal durum ve taban listesi bitmeden çağrı hemen sonraki iki cümlede, Cilt I 17.10'da da saf sanal durum var. Genel kural [class.cdtor]/4; iki derleyicide sınandı. | doğru |
| 370faa43 | cümle | Seçilen son geçersiz kılan saf sanalsa çağrı tanımsız davranıştır (Cilt I, Kısım 17.10). | [class.abstract]/6: kurucu ya da sonlandırıcıdan, kurulan ya da yıkılan nesne için saf sanal fonksiyona sanal çağrı tanımsızdır. Cilt I 17.10 da aynısını söylüyor. | doğru |
| 8232890b | cümle | Kurucu işlevin ilk değer verme listesinde, bütün taban sınıflara ilk değer verilmesi tamamlanmadan (ör. taban sınıf kurucusuna geçilen argümanda) nesnenin statik olmayan bir üye fonksiyonunu çağırmak da tanımsız davranıştır. | [class.base.init]/16 ve Örnek 11: bütün taban mem-initializer'ları bitmeden ctor-initializer'dan üye fonksiyon çağrısı tanımsızdır; tabanın kendisi kurulmuş olsa da. | doğru |
| 6d9373bf | cümle | Yaygın gerçeklemede `vptr` kurucuların çalışma sırasına göre kademeli olarak kurulur ve yıkılırken geri alınır. | 'Yaygın gerçekleme' diye verilmiş; Itanium C++ ABI 2.6 (kuruluş sırasında sanal tablolar). | doğru |
| 46cc2b2f | cümle | **Değerle geçildiğinde.** Dilimlenme olduğu için ortada zaten türemiş nesne kalmaz. | Parametre statik türden yeni bir tam nesnedir: [expr.call]/6, [dcl.init]; Cilt I 17.9 ile uyumlu. | doğru |
| 52c8afcf | atıf | Cilt I, Kısım 17.10 | 17.10'da kurucu/sonlandırıcı içinden sanal çağrı kuralı var. | uygun |
| a25b43e0 | başlık | 6.2 Sanal gönderimin devreye girmediği yerler | Sorun yok ('sanal gönderim' terimi için bkz. 65095be8). | uygun |

## 6.3 Statik tür üzerinden çözülen üç şey

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-03-statik-tur-uzerinden-cozulen-uc-sey.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 29295cf9 | cümle | Cilt I Kısım 2.3'te isim arama, *overload resolution* ve erişim kontrolünün sırası verilmişti. | Cilt I 2.3 isim arama, overload resolution ve erişim kontrolünü bu sırayla veriyor. | uygun |
| 595c4724 | cümle | Üçü de derleme zamanında işler. | [basic.lookup.general]/1 ve [class.access.virt]/2: arama, overload resolution ve erişim denetimi çağrı noktasında ifadenin türüne göre işler, nesnenin dinamik türüne bakmaz. | doğru |
| 75f0e6f1 | cümle | Kalıtım, o sıralamanın en şaşırtıcı sonuçlarını doğurur. | Giriş cümlesi. | uygun |
| be3163dc | cümle | Çok biçimlilik yalnızca **hangi gövdenin çalışacağını** çalışma zamanına bırakır. | Sanal çağrı için: [expr.call]/2; dönüş türü statik seçilen fonksiyonunki ([expr.call]/4). | doğru |
| d8a7aff5 | cümle | Bunun dışındaki her şey derleme zamanında ve statik türe göre kararlaştırılır. | Sanal çağrı bağlamında: dönüş türü [expr.call]/4, erişim [class.access.virt]/1-2, varsayılan argüman [dcl.fct.default]/10, ad arama [class.member.lookup]. (typeid ve dynamic_cast çağrı kuralı değildir, Cilt I Kısım 19'da.) | doğru |
| 5f856ba8 | cümle | Üç kalem özellikle şaşırtıcıdır: | Tabloya giriş; üç statik kalem var. | uygun |
| 9fb314e3 | tablo | Ne: İsim arama (`.`, `->`, `::` ile); Neye göre: **statik** tür | [basic.lookup.qual], [class.member.lookup]/1-3: arama nesne ifadesinin (statik) sınıfında ya da adı yazılan sınıfta yapılır. | doğru |
| fa1ad95c | tablo | Ne: Erişim kontrolü; Neye göre: **statik** tür | [class.access.virt]/2, [class.access.base]/5. | doğru |
| 9daf321f | tablo | Ne: Varsayılan argümanlar; Neye göre: **statik** tür | [dcl.fct.default]/10. | doğru |
| 1bd369f4 | tablo | Ne: Çağrılan gövde; Neye göre: **dinamik** tür | [expr.call]/2. | doğru |
| 8159fc1a | cümle | Cilt I, Kısım 17.10'daki varsayılan argüman tuzağı bu tablonun bir sonucudur. | [dcl.fct.default]/10; Cilt I 17.10 örneği aynı sonucu veriyor. | doğru |
| 1f6f1402 | cümle | Erişim kontrolünün statik türe bakması ise şunu mümkün kılar: taban sınıfta `public` olan bir sanal fonksiyon, türemiş sınıfta `private` olarak geçersiz kılınabilir ve taban sınıf göstericisi üzerinden yine çağrılabilir. | [class.access.virt]/1 ve Örnek 1; test (t1.cpp, TB/TD) çağrının derlenip türemiş gövdeyi çalıştırdığını gösterdi. | doğru |
| 546903f4 | cümle | Kısım 6.6'daki NVI deyimi bu davranışın üzerine kurulur. | NVI'da taban, türemiş sınıfta private olabilen fonksiyonu kendi bildirimi üzerinden çağırır: [class.access.virt]/1. | doğru |
| 927abe83 | atıf | Cilt I, Kısım 2.3 | Cilt I 2.3 üç adımı sırasıyla veriyor. | uygun |
| db653276 | atıf | Cilt I, Kısım 17.10 | 17.10'da varsayılan argüman örneği var. | uygun |
| df5eb8da | atıf | Cilt II, Kısım 6.6 | 6.6 NVI'yı anlatıyor. | uygun |
| 1a1dccc8 | başlık | 6.3 Statik tür üzerinden çözülen üç şey; tablo: Ne / Neye göre | Başlık ve tablo başlığı uygun. | uygun |

## 6.4 Covariance

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-04-covariance.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cbf6a5b6 | cümle | Geçersiz kılan fonksiyonun geri dönüş türü, taban sınıftakiyle aynı olmak zorunda değildir. | [class.virtual]/8. | doğru |
| 22ca8dc9 | cümle | Taban sınıf `B*` döndürüyorsa türemiş sınıf, `B`'den türetilmiş bir `D*` döndürebilir. | [class.virtual]/8; koşulları (belirsiz olmayan, erişilebilir taban) aşağıda veriliyor. | doğru |
| 2ab97d2b | cümle | Buna **covariant return type** denir. | [class.virtual]/8 'covariant'. | doğru |
| e169779f | kod | 8 satır, ilki: `class Sekil {` | Derlenir (clang++, g++-16, C++23); [class.virtual]/8-9 (dönüş türü D'nin kendisi). | uygun |
| 6f66ef42 | cümle | Referanslar için de geçerlidir: iki dönüş türü de sınıf göstericisi, ikisi de L-Value referans ya da ikisi de R-Value referans olmalıdır. | [class.virtual]/8.1. Karışık biçimler (L-Value'ya karşı R-Value referans, göstericiye karşı referans) iki derleyicide hata verdi. | doğru |
| 88a344f6 | cümle | Taban sınıftaki dönüş türünün sınıfı, türemiş sınıftakiyle aynı sınıf ya da onun çift anlamlı olmayan ve erişilebilir bir tabanı olmalıdır. | Giderildi: eksik koşul ([class.virtual]/9) sonraki cümlede söyleniyor. Cümlenin kendisi [class.virtual]/8.2 ile uyuşuyor. | doğru |
| d668b1d5 | cümle | Sınıflar farklıysa türemiş sınıftaki dönüş türünün sınıfı, geçersiz kılan fonksiyonun bildirildiği yerde tamamlanmış bir tür (Cilt I, Kısım 2.6) ya da türemiş sınıfın kendisi olmalıdır. | [class.virtual]/9: sınıflar farklıysa D::f'nin dönüş sınıfı bildirim noktasında tamamlanmış ya da D'nin kendisi olmalıdır. İleri bildirimli tür iki derleyicide hata, D'nin kendisi geçerli. | doğru |
| f7b0d9aa | cümle | İki gösterici ya da referansın kendi `const`/`volatile` nitelemesi aynı olmalıdır; türemiş sınıftaki dönüş türünün sınıfı, tabandakinde olmayan bir `const`/`volatile` niteleme taşıyamaz. | [class.virtual]/8.3; test E6. | doğru |
| ab0f7cc2 | cümle | Kazancı, türemiş türle çalışan kodun `cast` yapmak zorunda kalmamasıdır. | Türemiş türle çağrıda sonuç dönüştürülmez: [class.virtual]/9 ve örneği, [expr.call]/4. | doğru |
| 07df7fb8 | atıf | Cilt I, Kısım 2.6 | Cilt I 2.6 tamamlanmış ve tamamlanmamış türleri anlatıyor. | uygun |
| b3639d57 | başlık | 6.4 Covariance | Sözlükte covariant return type çevrilmeden kullanılıyor. | uygun |

## 6.5 Sanal kurucu işlev deyimi

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-05-sanal-kurucu-islev-deyimi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0050fa50 | cümle | C++'ta kurucu işlevler `virtual` olamaz: kurucu bildiriminde belirteç olarak yalnızca `friend`, `inline`, `constexpr`, `consteval` ve `explicit` yazılabilir. | [class.ctor.general]/1: belirteçler friend, inline, constexpr, consteval ya da explicit olabilir; liste eksiksiz. virtual ve static iki derleyicide hata verdi. | doğru |
| 9f6dba76 | cümle | Sanal çağrı var olan bir nesnenin dinamik türüne dayanır; kurucu işlev çalışmadan önce o türden bir nesne yoktur. | [class.virtual]/11 Not 4 (sanal çağrı belirli bir nesneye dayanır), [basic.life]/1; açıklama yazarın gerekçesi olarak yazılmış, standarda mal edilmiyor. | doğru |
| 86e2db31 | cümle | Ama elinizde bir taban sınıf göstericisi varken, ardındaki nesnenin **kendi türünden** bir kopyasını oluşturmak isteyebilirsiniz. | Amaç cümlesi. | uygun |
| de03256f | cümle | Çözüm, işi sanal bir fonksiyona devretmektir. | İddia içermeyen geçiş cümlesi; ardından gelen kod bunu gösteriyor. | uygun |
| a95f9878 | cümle | Bu deyime **sanal kurucu işlev** *(virtual constructor)* denir: | Terim İngilizcesiyle tanıtılmış, sözlükte Cilt II 6.5 yeriyle var. | uygun |
| fbdf605f | kod | 14 satır, ilki: `class Sekil {` | İki derleyicide derlendi ve çalıştırıldı; Daire kopyası Daire oluyor, sanal sonlandırıcı işlevle siliniyor. | uygun |
| 86b7e531 | cümle | Kısım 6.4'teki covariance sayesinde `Daire::clone` doğrudan `Daire*` döndürebilir. | [class.virtual]/8-9. | doğru |
| fb559c49 | cümle | Somut her sınıf `clone`'u kendisi geçersiz kılmalıdır. | Tavsiye cümlesi; gerekçesi sonraki cümlede. | uygun |
| 82a6919b | cümle | `Daire`'den türetilen bir sınıf bunu yapmazsa onun nesnesi için `Daire::clone` çalışır ve kopya yalnızca bir `Daire` olur; nesne dilimlenir. | [class.virtual]/2: clone geçersiz kılınmazsa son geçersiz kılan Daire::clone'dur ve new Daire(*this) yalnızca Daire kısmını kopyalar. Testte türemiş nesnenin kopyası Daire çıktı. | doğru |
| 50d52343 | atıf | Cilt II, Kısım 6.4 | 6.4 covariance'ı anlatıyor. | uygun |
| 57031731 | başlık | 6.5 Sanal kurucu işlev deyimi | Giderildi: 6.5 'sanal kurucu işlev' (virtual constructor) adını veriyor, terim sözlükte var. | uygun |

## 6.6 NVI — Non-Virtual Interface

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-06-nvi-non-virtual-interface.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f9087e0b | cümle | Taban sınıfın arayüzü ile özelleştirme noktalarını ayırmaya yarar. | Amaç cümlesi. | uygun |
| 407e5d1c | cümle | Arayüz fonksiyonları `public` ve sanal **değildir**; özelleştirme noktaları `private` ve sanaldır. | Deyimin tanımı; standart iddiası yok. Sonlandırıcı işlev istisnası için bkz. 26cf7998. | uygun |
| c973b75f | cümle | Sonlandırıcı işlev bu ayrımın dışındadır: nesneler taban sınıf göstericisiyle silinecekse `public` ve sanal olmalıdır (Cilt I, Kısım 17.7). | [expr.delete]/3 (statik türün sanal sonlandırıcısı olmalı) ve /12 (sonlandırıcıda erişim denetimi). Cilt I 17.7 ile tutarlı. | doğru |
| 756368b9 | kod | 14 satır, ilki: `class Rapor {` | İki derleyicide derlendi; private govde türemişte geçersiz kılınıp yazdir üzerinden ve taban göstericisiyle silinerek çalıştırıldı. | uygun |
| eb0a2aea | cümle | Türemiş sınıf `govde`'yi geçersiz kılar ama `yazdir`'ın akışını değiştiremez. | Sanal olmayan yazdir geçersiz kılınamaz: [class.virtual]/1-2, /10. | doğru |
| 625d2291 | cümle | Taban sınıf, özelleştirmeden önce ve sonra kod çalıştırma hakkını elinde tutar; ön koşul ve son koşul denetimi, kilitleme, günlükleme buraya konur. | Tasarım açıklaması. | uygun |
| 2c53fb1b | cümle | `private` bir sanal fonksiyonun türemiş sınıfta geçersiz kılınabilmesi, geçersiz kılmanın erişimden bağımsız olmasındandır: geçersiz kılma yalnızca ad, parametre listesi, `const`/`volatile` ve referans niteleyicisine bakar; erişime bakmaz. | [class.virtual]/2 ve dipnot 100 (erişim dikkate alınmaz), /7 (referans niteleyicisi; CWG2496), [basic.scope.scope]/3-4. | doğru |
| c14eae20 | cümle | `yazdir`'ın içindeki `govde()` çağrısının çalışması ise Kısım 6.3'teki kuralın sonucudur: erişim kuralları fonksiyonun bildirimine göre belirlenir, onu geçersiz kılan fonksiyondan etkilenmez; erişim, geçersiz kılan fonksiyona göre değil, çağrının yapıldığı yerdeki statik türün (`Rapor`) bildirimine göre denetlenir. | [class.access.virt]/1-2; this'in statik türü const Rapor*. | doğru |
| 9b532d91 | atıf | Cilt I, Kısım 17.7 | Cilt I 17.7 sanal sonlandırıcı işlev kuralını anlatıyor. | uygun |
| 77becdcb | atıf | Cilt II, Kısım 6.3 | 6.3 erişimin statik türe göre denetlendiğini anlatıyor. | uygun |
| c48a0d67 | başlık | 6.6 NVI — Non-Virtual Interface | NVI sözlük 1. bölümde; açılımı başlıkta. | uygun |

## 6.7 `private` ve `protected` kalıtım

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-07-private-ve-protected-kalitim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5085fe6a | cümle | `public` kalıtım is-a ilişkisi kurar. | Cilt I 17.1-17.2 ile uyumlu tasarım tanımı. | uygun |
| 50211e37 | cümle | `private` kalıtım kurmaz; taban sınıfın **gerçeklemesini** devralır, arayüzünü değil. | [class.access.base]/1 ve /5: tabanın public ve protected üyeleri türemişte private olur, dışarıda tabana örtülü dönüşüm yoktur; is-a ilişkisi kurulmaz. | doğru |
| 3943e66f | cümle | `private` kalıtımda: | Listeye giriş. | uygun |
| e3524c06 | cümle | Taban sınıfın `public` ve `protected` öğeleri türemiş sınıfta `private` olur. | [class.access.base]/1. | doğru |
| 6ca4e208 | cümle | Türemiş sınıf, taban sınıfın bir öğesini `public` bir `using` bildirimiyle açmadıkça dışarıdaki kod ona türemiş sınıf üzerinden erişemez. | [class.access.base]/4-5: taban dışarıda erişilemezse üyesi türemiş sınıf adıyla erişilemez; public using açar. Veri elemanı, statik üye ve using durumu iki derleyicide sınandı. | doğru |
| 2b663852 | cümle | Türemiş sınıf göstericisi ya da referansı, taban sınıf göstericisine ya da referansına yalnızca tabanın erişilebilir olduğu yerde, yani türemiş sınıfın üyelerinde ve `friend`lerinde örtülü olarak dönüşür; dışarıda dönüşmez. | [class.access.base]/4-5 ve Not 2, [conv.ptr]/3; test (t1.cpp, Oz). | doğru |
| 5ca60b78 | cümle | Bu, *composition*'ın yaptığı işin aynısıdır. | Tasarım değerlendirmesi; ayrıldığı yerler hemen ardından veriliyor. | uygun |
| 7309aa6f | cümle | Dolayısıyla varsayılan tercih *composition* olmalıdır. | Tasarım önerisi. | uygun |
| 2b746a4a | cümle | `private` kalıtımın *composition*'a üstün geldiği iki durum vardır: taban sınıfın `protected` öğelerine erişmeniz gerekiyorsa, ya da taban sınıfın bir sanal fonksiyonunu geçersiz kılmanız gerekiyorsa. | Tasarım değerlendirmesi, sayı yazarın sınıflaması; iki durumun kendisi doğru ([class.access.base]/1, [class.access.virt]/1). | uygun |
| d5aebecc | cümle | Bir üçüncü durum daha vardır ve o Kısım 6.8'in konusudur. | Yönlendirme; 6.8'de üçüncü durum var. | uygun |
| b47c803a | cümle | `protected` kalıtım, `private` kalıtımla neredeyse aynıdır. | [class.access.base]/1, /4. | doğru |
| 38ab7288 | cümle | Tek farkı, taban sınıfın ilgili öğelerinin türemiş sınıfta `protected` kalması, dolayısıyla bir alt kuşağa da görünür olmasıdır. | [class.access.base]/1 ve /4.3: üyeler ve taban dönüşümü türemiş kuşağa da açılır. | doğru |
| 1f52db5e | atıf | Cilt II, Kısım 6.8 | 6.8 üçüncü durumu (boş taban) anlatıyor. | uygun |
| 76ff4b74 | başlık | 6.7 `private` ve `protected` kalıtım | Sorun yok. | uygun |

## 6.8 Empty Base Optimization

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-08-empty-base-optimization.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8284ecaa | cümle | Statik olmayan veri elemanı bulunmayan bir sınıf ne işe yarar? | Soru, iddia yok; ardından gelen [intro.object]/8 koşullarıyla (statik olmayan veri elemanı bulunmayan sınıf) uyuşuyor. | uygun |
| 4853b123 | cümle | Etiketleme, ilke sınıfı (Kısım 14.8) ve derleme zamanı bilgisi taşıma için kullanılır. | Giderildi: önceki soru cümlesi artık yalnızca statik olmayan veri elemanının bulunmamasını söylüyor, arayüzü dışlamıyor. 14.8’deki ilke sınıfı tanımıyla çelişki kalmadı. | uygun |
| f8aa5fa6 | cümle | Böyle bir sınıfın `sizeof` değeri sıfır olamaz; tam bir nesnenin ve sıradan bir veri elemanının boyutu sıfırdan büyük olmalıdır. | [intro.object]/8.1, [class.pre]/6 Not 3, [expr.sizeof]/2. | doğru |
| 9f85aa69 | cümle | Ancak boş sınıf bir **taban sınıf** olarak kullanıldığında ona yer ayrılmayabilir. | [intro.object]/7-8, [class.derived.general]/7 Not 5. | doğru |
| 12bee4fa | cümle | Buna **empty base optimization** denir. | Yerleşik ad; sözlükte var. | uygun |
| 19e05b4b | cümle | Sanal fonksiyonu ya da sanal tabanı (Kısım 6.11), boyutu sıfırdan büyük bir alt nesnesi ya da uzunluğu sıfırdan büyük adsız bit alanı olan bir sınıf türünden alt nesnenin boyutu her zaman sıfırdan büyüktür. | [intro.object]/8.3-8.4. | doğru |
| 8813fdd8 | cümle | Bunların dışında, boş sınıf **standart düzenli** *(standard-layout)* bir sınıfsa taban alt nesnesinin boyutu sıfırdır; öteki boş sınıflarda durum gerçeklemeye bağlıdır. | [intro.object]/8 (N4950; N4861 ile aynı kural), sonraki kusur raporları bu kısmı değiştirmiyor (CWG2795, CWG2744). | doğru |
| 735fe6c7 | cümle | Boş bir sınıfın standart düzenli olması için sanal fonksiyonu ya da sanal tabanı olmamalı, aynı türden birden fazla taban alt nesnesi de bulunmamalıdır. | [class.prop]/3.2 ve /3.5; boş sınıfta öteki maddeler boşta kalır, /3.4 de bu ikisine iner. Test: iki Q tabanlı boş U standart düzenli değil. | doğru |
| 88c5c524 | kod | 3 satır, ilki: `struct Bos { };` | Yorumlar [intro.object]/8 ile uyumlu; testte sizeof 8 ve 4. | uygun |
| a5b69a62 | cümle | Standart kütüphane gerçeklemeleri, örneğin bellek ayırıcı ve karşılaştırıcı nesnelerini kap sınıflarında tutarken bu tekniği sık kullanır; standart bunu istemez. | [container.reqmts] ve [container.alloc.reqmts] saklama biçimi ya da boyut koşulu koymuyor; üç kütüphanenin kaynağında bakıldı: ayırıcı ya da boş karşılaştırıcı taban sınıf yapılıyor (stl_vector.h, xtree, libc++ 17 compressed_pair.h). | doğru |
| f2a2f8f3 | cümle | Boş tabanın yer harcamaması, `private` kalıtımın *composition*'a üstün geldiği üçüncü durumdur. | 6.7'deki listenin tamamlanması; dayanağı [intro.object]/8. | uygun |
| fa4ae3c7 | cümle | C++20'den itibaren veri elemanı da yer harcamayabilir (aşağıdaki kutu), ama sıfır boyut güvencesi yalnızca standart düzenli boş taban sınıf için vardır. | [intro.object]/7.2, /8: güvence yalnızca standart düzenli, veri elemansız taban alt nesnesine. | doğru |
| bdc09775 | not | Standart Notu — C++20 | [[no_unique_address]] C++20'de geldi: [dcl.attr.nouniqueaddr] N4861'de var, N4659'da yok; P0840R2. Neden bölümü P0840R0'ın Motivation kısmında. (Kutuda önerge numarası yok; kitapta 32 kutunun 13'ünde de yok.) | doğru |
| fd50172e | cümle | **C++20 öncesi:** Boş bir nesneyi yer harcamadan saklamanın yolu, onu taban sınıf yapmaktı. | N4659 [intro.object]: en çok türemiş nesnenin boyutu sıfırdan büyük, yalnızca taban alt nesnesi sıfır olabilir. | doğru |
| 4da8a21e | cümle | **C++20 ile:** Statik olmayan veri elemanına `[[no_unique_address]]` yazılabilir: `struct Uye { [[no_unique_address]] Bos b; int x; };`. | [dcl.attr.nouniqueaddr]/1. | doğru |
| 1b740372 | cümle | Eleman sıfır boyutlu olabilir; o zaman başka bir elemanla ya da taban sınıf alt nesnesiyle, türleri farklıysa, aynı adresi paylaşabilir. | [intro.object]/7-9, [dcl.attr.nouniqueaddr]/2; CWG2795 cv farkını saymaz. | doğru |
| 263c9a04 | cümle | Sıfır boyutlu olup olmadığı gerçeklemeye bağlıdır. | [intro.object]/8 son cümleler. | doğru |
| 9b8dd8b7 | cümle | **Neden değişti:** Taban sınıf yolu `final` sınıflarda kullanılamaz, taban sınıf erişilemez olsa bile üye adları türemiş sınıfı kullanan koda karışır ve doğal olarak veri elemanı olacak bir durumu taban sınıfa taşımayı gerektirir. | P0840R0 Motivation: final sınıflar, ad sızması, veri elemanı olacak durumun tabana taşınması. | doğru |
| 93c4ec51 | atıf | Cilt II, Kısım 14.8 | Cilt II 14.8'de 'İlke sınıflarıyla karşılaştırma' başlığı terimi tanıtıyor. | uygun |
| 7eb6bc2b | atıf | Cilt II, Kısım 6.11 | 6.11 sanal tabanı anlatıyor. | uygun |
| 37146ba3 | başlık | 6.8 Empty Base Optimization | Sözlükte çevrilmeden. | uygun |

## 6.9 Kısıtlı çok biçimlilik

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-09-kisitli-cok-bicimlilik.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1d1424ed | cümle | Çok biçimliliğin yalnızca seçtiğiniz fonksiyonlarda başlatılabilmesini isteyebilirsiniz. | İddia içermeyen amaç cümlesi; ardından gelen friend örneği bunu gösteriyor. | uygun |
| 85d46815 | cümle | `private` kalıtımda türemiş sınıftan taban sınıfa örtülü dönüşümü yalnızca türemiş sınıfın üyeleri ve `friend`'leri yapabilir (Kısım 6.7). | [class.access.base]/4.2 ve /5 Note 2, [conv.ptr]/3. Testte private kalıtımda Derived-Base dönüşümü yalnızca üye ve friend içinde derlendi; doğrudan ve dolaylı türeyenlerin üye ve friend’lerinde iki derleyici de reddetti. | doğru |
| 5c276cba | cümle | Bir fonksiyonu `friend` bildirirseniz dönüşüm o fonksiyonda da yapılabilir; oradan taban sınıf referansı alan bir fonksiyona geçirilen nesnede sanal gönderim çalışır. | [class.access.base]/4.2: friend içinde taban erişilebilirdir; referans bağlanınca sanal çağrı dinamik türe gider. Kitaptaki blok iki derleyicide Derived yazdı. | doğru |
| 0ee97b47 | cümle | Üyeler ve `friend`'ler dışındaki kodda bu dönüşüm sentaks hatasıdır. | [conv.ptr]/3 ve [dcl.init.ref]/4: erişilemeyen tabana örtülü dönüşüm ill-formed. izinsiz() iki derleyicide hata verdi. | doğru |
| a9bfa0f2 | cümle | Buna **kısıtlı çok biçimlilik** *(restricted polymorphism)* denir: | Terim Türkçe ve İngilizcesiyle tanıtılmış, sözlükte 6.9 ile kayıtlı. Standart terim değildir; İngilizce karşılık dış kaynakta doğrulanamadı, Sutter aynı teknik için controlled polymorphism diyor. | uygun |
| 6df3baa4 | kod | 21 satır, ilki: `class Base {` | Blok clang++ ve g++-16 ile C++23’te denendi: izinli() Derived yazıyor, izinsiz() içindeki çağrı erişim hatası veriyor; yorumlar doğru. | uygun |
| 22c37249 | cümle | `protected` kalıtımda bu dönüşümü, türemiş sınıftan (burada `Derived`) doğrudan türeyen sınıfların üyeleri ve `friend`'leri de yapabilir. | [class.access.base]/4.3: R, N’den türeyen P’nin üyesi ya da friend’i ise ve taban P’de private ya da protected ise erişilir; doğrudan türeyende her kalıtım türünde sağlanır. Dolaylı türeyende ancak aradaki kalıtım private değilse geçerlidir, cümle bunu söylemiyor ama yanlış da kılmıyor. | doğru |
| 8c679c9f | cümle | Erişim, sanal fonksiyonun kendisinde de daraltılabilir: onu taban sınıfta `protected` yaparak dışarıya kapatır, hiyerarşiye açık bırakırsınız. | [class.access.virt]/1-2 ve [class.protected]/1: erişim çağrıdaki ifadenin türündeki bildirime göre denetlenir, taban üzerinden dışarıdan çağrı hatadır. Statik türe bakıldığı 6.3’te söyleniyor. | doğru |
| 3041efd0 | cümle | Sınırı şudur: türemiş sınıf, taban sınıfın statik olmayan `protected` üyesine bir nesne ifadesi üzerinden erişirken ifadenin statik türü kendi sınıfı (ya da ondan türeyen bir sınıf) olmalıdır; ifadenin türü taban sınıfsa, ardındaki nesne kendisi olsa bile erişim sentaks hatasıdır. | [class.protected]/1 ve örneği; test E8. | doğru |
| 5e68188c | atıf | Cilt II, Kısım 6.7 | 6.7, dönüşümün yalnızca türemiş sınıfın üyelerinde ve friend’lerinde yapılabildiğini söylüyor; atıf yerinde. | uygun |
| df19ab8b | başlık | 6.9 Kısıtlı çok biçimlilik | Giderildi: terim metinde İngilizcesiyle tanıtılıyor, terim_sozlugu.md’de restricted polymorphism satırı Cilt II 6.9’u gösteriyor. | uygun |

## 6.10 Çoklu kalıtım

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-10-coklu-kalitim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2ac53b8c | cümle | Bir sınıf birden fazla taban sınıftan türetilebilir; buna **çoklu kalıtım** *(multiple inheritance)* denir. | [class.mi]/1 ve Not 1: birden çok doğrudan taban 'multiple inheritance' diye anılır. Terim sözlükte var. | doğru |
| 9624fe1b | cümle | Kalıtımların hepsi `public` ise iki taraflı is-a ilişkisi kurulur. | Tasarım tanımı. | uygun |
| 06a1696b | kod | 7 satır, ilki: `class A { public: void fA(); virtual void vfA(); };` | Derlenir; iki geçersiz kılma da geçerli. | uygun |
| dc505c3a | cümle | **Kalıtım biçimini her taban sınıf için ayrı yazın.** `class AB : public A, B` yazarsanız `B`'den `private` kalıtım yapmış olursunuz; türemiş sınıf `struct` ile tanımlanmışsa varsayılan `public`'tir. | [class.access.base]/2. | doğru |
| 7104fdef | cümle | **İsim arama.** Ad önce türemiş sınıf kapsamında aranır. | [class.member.lookup]/3. | doğru |
| 42c8a903 | cümle | Bulunamazsa taban sınıfların hepsinde **aynı anda** aranır. | [class.member.lookup]/4-5. | doğru |
| 89291aba | cümle | Ayrı tabanlarda ayrı bildirimler bulunur ve bunlardan biri ötekini gizlemezse çift anlamlılık hatası oluşur; *function overloading* devreye girmez, çünkü kapsamlar farklıdır. | [class.member.lookup]/5.1-5.2 ve /6: bildirim kümeleri farklıysa ve biri ötekini gizlemiyorsa arama geçersizdir, overload resolution'a geçilmez. func(int) ve func(double) örneği iki derleyicide hata. | doğru |
| ae4da5d6 | cümle | Böyle bir gizleme, ortak bir sanal tabandaki adı ara sınıflardan yalnızca biri yeniden bildirdiğinde oluşur. | [class.member.lookup]/5.1, /9 Not 5 ve Örnek 3. Sanal tabanda tek yeniden bildirim geçerli; ikisi de bildirince ve sanal olmayan tabanda hata, iki derleyicide sınandı. | doğru |
| 23dfbfde | cümle | Tür adlarında karşılaştırılan, gösterilen türdür: iki taban aynı türü gösteren birer tür eş ismi bildiriyorsa hata oluşmaz. | [class.member.lookup]/2: tür bildirimlerinin yerine gösterdikleri türler konur, kümeler aynıysa /5.3 uygulanır. clang++ kabul ediyor, g++-16 bu noktada standarttan ayrılıp hata veriyor. | doğru |
| 0ca64061 | cümle | Adın bulunduğu tabanların hepsinde bütünüyle aynı bildirimlere ulaşılıyorsa hata, yalnızca ad statik olmayan bir veri elemanının ya da fonksiyonun adıysa ve nesnede bildirimin ait olduğu tabandan birden fazla alt nesne varsa oluşur (Kısım 6.11). | [class.member.lookup]/5.3, /8 Not 4, /11 ve [expr.ref]/7. Ortak tabanı iki ara sınıfta using ile getirmek de standarda göre geçerli ([basic.lookup.general]/3), ama iki derleyici de bunu reddediyor. | doğru |
| 5fe2a7d3 | kod | 7 satır, ilki: `class A  { public: void func(int);    };` | [class.member.lookup]/5.2, /6; test E10, nitelenmiş çağrı geçerli. | uygun |
| e68b964f | cümle | **Taban sınıfların yazılma sırası** kurulma sırasını belirler: sanal olmayan doğrudan taban sınıflar bildirimdeki sırayla kurulur (sanal taban sınıflar bunlardan önce kurulur; Kısım 6.11). | [class.base.init]/13.1-13.2. | doğru |
| 4a565f59 | cümle | Nesne içindeki yerleşim sırası ise belirtilmemiştir. | [class.derived.general]/5. | doğru |
| 613bd4b2 | cümle | Türemiş nesnenin içinde iki taban sınıfın da ayrı birer alt nesnesi vardır. | [class.mi]/4, [class.derived.general]/3. | doğru |
| f2a0baf8 | cümle | Yukarıdaki ilk örnekteki `A` ve `B` sanal fonksiyon taşıdığı için alt nesneleri sıfır boyutlu olamaz; bu yüzden `A*` ve `B*` dönüşümleri aynı adresi vermez. | [intro.object]/8.3 ve /9; test: adresler farklı. | doğru |
| 7089f934 | cümle | **Kopyalama ve taşıma.** Derleyicinin yazdığı fonksiyonlar taban sınıf kısımlarını bildirimdeki sırayla, her birini kendi türüne uygun biçimde kopyalar ya da taşır. | [class.copy.ctor]/14, [class.copy.assign]/12. | doğru |
| 14eb995a | cümle | Siz yazarsanız her taban sınıfı ayrıca anmanız gerekir; anmadığınız taban sınıf kurucu işlevde varsayılan kurucu işleviyle kurulur, atamada eski değerinde kalır (Cilt I, Kısım 17.11): | [class.base.init]/9.3; atamada anılmayan alt nesneye dokunulmaz; Cilt I 17.11 ile uyumlu. | doğru |
| a2529f89 | kod | 11 satır, ilki: `class AB : public A, public B {` | Bağlamıyla derlenir (iki derleyici). | uygun |
| 563bdf4f | cümle | İlk değer verme listesine önce `B(other)` yazsanız da kurucu işlevler bildirimdeki sırayla çağrılır. | [class.base.init]/13.2. | doğru |
| 9b20354c | cümle | **Kalıtımla alınan kurucu işlevler** (Cilt I, Kısım 17.12). | Konu başlığı ve atıf; 17.12 buraya gönderiyor. | uygun |
| 731f2ef2 | cümle | Kurucu işlevleri alınacak her taban sınıf `using` ile ayrıca anılır. | [namespace.udecl]/2-3: bildirim adı yazılan doğrudan tabanın kurucularını alır. | doğru |
| 701ba2ca | cümle | Seçilen kurucu işlev yalnızca geldiği taban sınıf kısmını kurar; öteki taban sınıflar varsayılan kurucu işlevleriyle kurulur: | [class.inhctor.init]/1; CWG2504 yalnızca sanal tabanı etkiler. | doğru |
| c2e65b99 | kod | 22 satır, ilki: `class Konum {` | İki derleyicide s geçerli, t çift anlamlı (test E2); [over.match.best.general]/2 kardeş tabanları ayırmaz. | uygun |
| 1c880c05 | cümle | Çözüm, türemiş sınıfta o parametrelerle kendi kurucu işlevinizi yazmaktır: `explicit Simge(int x) : Konum(x), Renk(x) { }`. | [over.match.best.general]/2.7: türemiş sınıfın kendi kurucusu yeğlenir; test Simge2. | doğru |
| 375a558e | cümle | Taban sınıflardan birinin varsayılan kurucu işlevi yoksa ötekinden alınan kurucu işlevle nesne kurmak sentaks hatasıdır. | [class.inhctor.init]/1 Örnek 1 (D2 f(1.0)); test E5. | doğru |
| ff40245d | atıf | Cilt II, Kısım 6.11 | 6.11 sanal tabanların kuruluşunu anlatıyor. | uygun |
| 29baf977 | atıf | Cilt I, Kısım 17.11 | 17.11 kopyalama ve atamada anılmayan tabanı anlatıyor. | uygun |
| e62b6728 | atıf | Cilt I, Kısım 17.12 | 17.12 kalıtımla alınan kurucu işlevleri anlatıyor. | uygun |
| 88a090e9 | başlık | 6.10 Çoklu kalıtım | Giderildi: ilk cümle 'çoklu kalıtım' (multiple inheritance) terimini tanıtıyor, sözlükte var. | uygun |

## 6.11 Elmas formasyonu ve sanal kalıtım

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-11-elmas-formasyonu-ve-sanal-kalitim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e1941467 | cümle | En tepede bir taban sınıf, ondan ayrı ayrı türetilen iki sınıf ve o ikisinden çoklu kalıtımla türetilen bir dördüncü sınıf. | Tanım; diyagramla uyumlu. | uygun |
| cbbf072d | cümle | Bu şekle **elmas formasyonu** *(diamond formation)* denir. | Terim İngilizcesiyle tanıtılmış, sözlükte Cilt II 6.11 yeriyle var. | uygun |
| 675a065d | kod | 5 satır, ilki: `Device` | Metin çizimi hiyerarşiyi doğru gösteriyor. | uygun |
| e5f98573 | cümle | `FaxModem` nesnesinin içinde **iki adet** `Device` alt nesnesi bulunur: biri `Fax` üzerinden, biri `Modem` üzerinden. | [class.mi]/4-5 (sanal olmayan kalıtım; sanal kalıtım aşağıda ayrıca geliyor). | doğru |
| 3c8843cc | cümle | Bu iki soruna yol açar. | Geçiş cümlesi. | uygun |
| 8efcd26e | cümle | **Birincisi derleme zamanına ilişkindir:** `FaxModem` üzerinden `Device`'ın statik olmayan bir veri elemanına ya da fonksiyonuna erişmeye çalıştığınızda bunun hangi alt nesneye ait olduğu belli değildir, çift anlamlılık hatası alırsınız. | [expr.ref]/7 ve [class.mi]/3 Not 3: statik olmayan üyede çift anlamlılık, statik üye ve türde değil. Veri elemanı ve fonksiyon iki derleyicide hata verdi. | doğru |
| 9e5f9ae4 | cümle | Niteleyerek çözülebilir ama bu, semptomu gizlemekten ibarettir. | [class.mi]/5 Not 4: Fax:: ya da Modem:: ile niteleme geçerli. | doğru |
| 219ed28b | cümle | **İkincisi mantıksaldır:** iki `Device` alt nesnesinden birinde yaptığınız değişiklik diğerine yansımaz. | Ayrı alt nesneler: [class.mi]/4. | doğru |
| b8d76998 | cümle | Problem alanında tek bir cihaz varken bellekte iki tane vardır. | Tasarım gözlemi. | uygun |
| d70c5c02 | cümle | Çözüm **sanal kalıtımdır** *(virtual inheritance)*. | Terim İngilizcesiyle tanıtılmış, sözlükte var; [class.mi]/4 ile uyumlu. | uygun |
| bb9e6c74 | cümle | Ara sınıflar taban sınıftan `virtual` olarak türetilirse, en alttaki sınıfta yalnızca bir adet taban sınıf alt nesnesi bulunur. | [class.mi]/4, /6. | doğru |
| 8ccedba4 | kod | 4 satır, ilki: `class Device { };` | Derlenir; bütün ara sınıflar virtual. | uygun |
| 1662544f | cümle | Aşağıdaki şekilde solda `Fax` ve `Modem`'in `Device`'tan `virtual` olmadan, sağda `virtual` ile türetildiği durumdaki `FaxModem` nesnesi vardır. | Şeklin açıklaması, svg ile uyumlu. | uygun |
| 94b28ca3 | cümle | Sağdaki oklar `Fax` ve `Modem`'in aynı `Device` alt nesnesini paylaştığını gösterir, nesnede saklanan bir gösterici anlamına gelmez. | [class.mi]/6; [class.derived.general]/5 Not 3 (okun bellekte karşılığı olması gerekmez). | doğru |
| 1b819171 | cümle | Şekil alt nesnelerin sayısını gösterir; bellekte hangi sırayla durdukları standartta belirtilmemiştir: | [class.derived.general]/5. | doğru |
| 90a6a964 | şekil | elmas-kalitim.svg: Solda, sanal kalıtım yokken, FaxModem nesnesinin içindeki Fax ve Modem alt nesnelerinin her birinde ayrı bir Device vardır. Sağda, sanal kalıtımla, doğrudan FaxModem'in içinde tek bir Device vardır; Fax ve Modem'den ona birer ok gider, ikisi bu alt nesneyi paylaşır. | Şekil ve alternatif metin uyuşuyor. | uygun |
| 7e929285 | cümle | **Sanal kalıtımın getirdiği üçüncü problem.** Normal çoklu kalıtımda en alttaki sınıfın kurucu işlevi, doğrudan taban sınıflarının kurucu işlevlerini çağırır; onlar da kendi tabanlarını çağırır. | [class.base.init]/13.2. | doğru |
| 945ccf34 | cümle | Sanal kalıtımda bu zincir çalışmaz: paylaşılan taban sınıfın kurucu işlevini çağırmak **en alttaki sınıfın sorumluluğudur.** | [class.base.init]/13.1, /7. | doğru |
| 706728de | cümle | Ara sınıfların ilk değer verme listesindeki çağrılar yok sayılır. | [class.base.init]/7: sanal tabanı kuran mem-initializer, en çok türemiş olmayan sınıfın kurucusunda yok sayılır; bağlam paylaşılan taban. | doğru |
| b56fbabf | cümle | Paylaşılan taban sınıfın varsayılan kurucu işlevi yoksa en alttaki sınıfın örtülü varsayılan kurucu işlevi silinmiş tanımlanır ve o sınıftan nesne oluşturmak sentaks hatasıdır. | [class.default.ctor]/2.7, [special]/7 (sanal taban, sınıf soyut değilse); bileşik tür de olamaz ([dcl.init.aggr]/1). Test E3. | doğru |
| 677c6c93 | cümle | Bu durumda kurucu işlevi kendiniz yazarsanız, devreden kurucu işlev (Cilt I Kısım 12.12) olmayan her kurucu işlev paylaşılan tabanı ilk değer verme listesinde çağırmalıdır; çağırmayan kurucu işlev sentaks hatasıdır. | [class.base.init]/9.3 (devretmeyen kurucular); test E4. Soyut sınıf istisnası (Not 3) nesnesi olan en alttaki sınıfı ilgilendirmez. | doğru |
| 8fa8abac | cümle | Çözüm, paylaşılan taban sınıfı en alttaki sınıfın listesinde açıkça çağırmaktır: | [class.base.init]/7, /13.1. | doğru |
| 489e4092 | kod | 4 satır, ilki: `class FaxModem : public Fax, public Modem {` | Bağlamıyla derlenir (iki derleyici). | uygun |
| 4b42b21d | atıf | Cilt I, Kısım 12.12 | 12.12 devreden kurucu işlevleri anlatıyor. | uygun |
| 55139cdd | başlık | 6.11 Elmas formasyonu ve sanal kalıtım | Sözlükteki karşılıklarla uyumlu (İngilizceleri için bkz. caf10afa, dac36b04). | uygun |

## 6.12 Fragile Base Class Problem

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-12-fragile-base-class-problem.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b5730909 | cümle | **Fragile base class problem**, taban sınıfta yapılan bir değişikliğin, sözdizimsel olarak hiçbir şeyi bozmadan türemiş sınıfların davranışını hatalı hâle getirmesidir. | Terimin tanımı; ad metinde anılıyor ve sözlükte 'çevrilmedi' diye var. | uygun |
| 158492c8 | cümle | Kalıtımın en sinsi başarısızlık biçimidir. | Değerlendirme. | uygun |
| 5af705a4 | cümle | Sayaç tutan bir küme sınıfı düşünün. | Örneğe giriş. | uygun |
| 6c02fe7f | cümle | Taban sınıfın sanal olmayan `add` ve `add_range` fonksiyonları var; ikisi de işi `..._impl` fonksiyonlarına devrediyor, bunlar ise `protected` ve sanal. | Örnek senaryonun tarifi; sonraki cümlelerle ve kurulan test koduyla tutarlı. | uygun |
| 80cd2151 | cümle | Türemiş sınıf bu `_impl` fonksiyonlarını geçersiz kılıp önce sayacı artırıyor, sonra taban sınıftakini çağırıyor. | Senaryonun tarifi; protected üyeyi türemişten nitelenmiş adla çağırmak geçerli, iki derleyicide derlendi. | uygun |
| 429a6139 | cümle | Taban sınıfın ilk sürümünde `add_range_impl` elemanları doğrudan alttaki kaba ekliyorsa sayaç doğru çalışır. | Senaryo koda döküldü: ilk sürümde 3 öğelik add_range ve bir add sonrasında sayaç 4, iki derleyicide. | doğru |
| 1f2ecab9 | cümle | Bir gün taban sınıfın bakımcısı onu, kod tekrarını azaltmak için döngü içinde `add` çağıracak şekilde yeniden yazarsa her eleman iki kez sayılır: önce türemiş sınıfın `add_range_impl`'i bütün aralığı, sonra döngüdeki her `add` çağrısıyla türemiş sınıfın `add_impl`'i o elemanı. | [class.virtual]/2: add içinden çağrılan add_impl'in son geçersiz kılanı türemiş sınıftakidir. Testte 3 öğelik add_range sayacı 6 yaptı. | doğru |
| bcb6ce3d | cümle | **Sayaç iki katına çıkar.** | Testte 3 öğe için sayaç 6 çıktı, iki derleyicide. | doğru |
| dffce84b | cümle | Türemiş sınıf değişmedi. | Örnek anlatımı. | uygun |
| 85408e7e | cümle | Taban sınıfın arayüzü değişmedi. | Örnek anlatımı. | uygun |
| c994b534 | cümle | Yine de davranış bozuldu. | Örnek anlatımı. | uygun |
| 04a18810 | cümle | Buna karşı savunma, taban sınıfın `_impl` fonksiyonlarının, sanal bir fonksiyonu çağıran arayüz fonksiyonlarını ya da başka sanal fonksiyonları içeriden çağırmamasıdır; çağırıyorlarsa bu, sınıfın belgesinde yazmalıdır. | Tasarım tavsiyesi; senaryodaki hatanın nedeni (add_range_impl içinden sanal add_impl'e varan add çağrısı) ile uyuşuyor. | uygun |
| 21621c9c | cümle | Kısım 6.6'daki NVI deyimi tek başına yetmez: yukarıdaki taban sınıf da NVI düzenindedir; tek farkı, türemiş sınıf taban sınıftakini çağırabilsin diye `_impl` fonksiyonlarının `private` değil `protected` olmasıdır. | 6.6'daki NVI tanımıyla (private ve sanal) tutarlı; private üye türemişten çağrılamaz ([class.access.general]/1), protected olan çağrılabilir. | doğru |
| 1831909b | atıf | Cilt II, Kısım 6.6 | 6.6 NVI'yı anlatıyor. | uygun |
| 1ab45e07 | başlık | 6.12 Fragile Base Class Problem | Giderildi: ad ilk cümlede kalın verilip tanımlanıyor, sözlükte 'çevrilmedi' diye Cilt II 6.12 yeriyle var. | uygun |

## 6.13 Çalışma zamanı çok biçimliliğine alternatifler

`cilt-2-ileri/kisim-06-kalitimin-ic-yapisi-ve-ileri-kullanimlari/06-13-calisma-zamani-cok-bicimliligine-alternatifler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 260a7138 | cümle | Üç alternatif vardır. | Bölümün çerçeve cümlesi; ardından CRTP, std::variant ve type erasure olmak üzere üçü de anlatılıyor. | uygun |
| 30dfa83f | cümle | İlk ikisi, türler derleme zamanında biliniyorsa kullanılabilir ve çoğunlukla Kısım 6.1'deki maliyet önem kazandığında düşünülür; üçüncüsünün amacı maliyeti azaltmak değil, ortak taban sınıf zorunluluğunu kaldırmaktır. | Tasarım değerlendirmesi; bölümün devamıyla, 11.5 ve 14.3 ile tutarlı (type erasure sanal çağrı kullanmayı sürdürüyor). | uygun |
| 8add8c00 | cümle | **CRTP** *(Curiously Recurring Template Pattern)*. | Açılım doğru; sözlükteki ve 4.16'daki yazımla aynı. | uygun |
| b1ab2820 | cümle | Türemiş sınıf, taban sınıf şablonuna kendisini şablon argümanı olarak geçirir. | Kod örneğiyle uyuşuyor (class Somut : public Taban<Somut>); örnek iki derleyicide derlendi. | uygun |
| 34ed9a34 | cümle | Çok biçimlilik derleme zamanında çözülür: sanal fonksiyon yoktur, çağrılan fonksiyon statik türe göre belirlenir ve satır içi yerleştirilebilir. | Sanal fonksiyon yok; çağrı statik türdeki sıradan üye fonksiyona çözülür: [expr.call]/2, [expr.static.cast]/12. | doğru |
| 6844a586 | kod | 9 satır, ilki: `template<typename Der>` | Derlenir; Somut nesnesinde static_cast geçerli ([expr.static.cast]/12). | uygun |
| 84a91a82 | cümle | Bedeli, ortak bir taban tür kalmamasıdır; `Taban<A>` ile `Taban<B>` ilgisiz türlerdir, dolayısıyla hepsini tek bir kapta tutamazsınız. | Farklı argümanlı özelleştirmeler farklı türlerdir ([temp.type]/1); ortak taban olmadığından tek öğe türlü bir kap ikisini doğrudan tutamaz. | doğru |
| d86019f1 | cümle | **`std::variant`.** Tür kümesi kapalı ve önceden biliniyorsa, kalıtım yerine `std::variant` ile modelleyip `std::visit` ile dağıtım yapabilirsiniz. | [variant.visit], [variant.variant.general]/1; 11.5 ile uyumlu. | doğru |
| fdf2c3ae | cümle | Dinamik bellek kullanılmaz. | [variant.variant.general]/1: tutulan değer için dinamik bellek gibi ek alan kullanılamaz (LWG4141 yalnızca ifadeyi düzeltiyor). Tutulan türün kendi ayırmaları ayrı; 11.5 bunu açık yazıyor. | doğru |
| 244eaa1c | cümle | **Type erasure.** Ortak bir taban sınıf gerektirmeden çok biçimli davranış elde etmenin yoludur; `std::function` bunun standart kütüphanedeki örneğidir. | [func.wrap.func.general]: çok biçimli sarmalayıcı, çağrılabilirin ortak tabanı gerekmez; 14.3 ile uyumlu. | doğru |
| 7fa0628f | cümle | `std::variant` Kısım 11.5'te, *type erasure* Kısım 14.3'te ayrıntılı olarak ele alınıyor. | 11.5 std::variant'ı, 14.3 type erasure'ı anlatıyor. | uygun |
| dbe7b5e3 | cümle | CRTP'nin *mixin* sınıflarla karşılaştırması Kısım 14.8'de, yanlış türden türetmeye karşı `friend` ile alınan önlem Kısım 4.16'dadır. | 14.8 'CRTP'den farkı', 4.16 'CRTP'de friend' alt başlıkları var. | uygun |
| e8558aa0 | atıf | Cilt II, Kısım 6.1 | 6.1 maliyeti anlatıyor. | uygun |
| 36c586c8 | atıf | Cilt II, Kısım 11.5 | Hedef 11.5 std::variant. | uygun |
| 775e7464 | atıf | Cilt II, Kısım 14.3 | 14.3'te Type Erasure alt başlığı var. | uygun |
| b3156f01 | atıf | Cilt II, Kısım 14.8 | 14.8'de CRTP karşılaştırması var. | uygun |
| 6f17a2b3 | atıf | Cilt II, Kısım 4.16 | 4.16'da CRTP'de friend önlemi var. | uygun |
| 0ca9765f | başlık | 6.13 Çalışma zamanı çok biçimliliğine alternatifler | Sorun yok. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 6748357d, 595434c2: iki kat sayma, tabanın `add_range_impl`'i `add` çağırırsa olur

```cpp
#include <iostream>
#include <vector>

class Kume {
public:
    virtual ~Kume() = default;
    void add(int x) { add_impl(x); }
    void add_range(const std::vector<int>& v) { add_range_impl(v); }
protected:
    virtual void add_impl(int) { }
    virtual void add_range_impl(const std::vector<int>& v) { for (int x : v) add(x); }
};

class Sayan : public Kume {
public:
    int n = 0;
protected:
    void add_impl(int x) override { ++n; Kume::add_impl(x); }
    void add_range_impl(const std::vector<int>& v) override
    {
        n += static_cast<int>(v.size());
        Kume::add_range_impl(v);
    }
};

int main()
{
    Sayan s;
    s.add_range({1, 2, 3});
    std::cout << s.n;      // 6
}
```

Metnin anlattığı değişiklikte, yani döngü `add_range`'in kendisindeyken, `add_range_impl` hiç
çağrılmadı ve sayaç 3 çıktı.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 9e5f9ae4 | Niteleyerek çözülebilir ama bu, semptomu gizlemekten ibarettir. |  doğru |
| f8aa5fa6 | Böyle bir sınıfın `sizeof` değeri sıfır olamaz; tam bir nesnenin ve sıradan bir veri elemanının boyutu sıfırdan büyük olmalıdır. |  doğru |
| 8b3dcb2d | `Derived`, `g`'yi geçersiz kılmadığı için kendi tablosunun `g` satırında `Base::g`'nin adresi durur. |  doğru |
| 42c8a903 | Bulunamazsa taban sınıfların hepsinde **aynı anda** aranır. |  doğru |
| cbf6a5b6 | Geçersiz kılan fonksiyonun geri dönüş türü, taban sınıftakiyle aynı olmak zorunda değildir. |  doğru |
| b47c803a | `protected` kalıtım, `private` kalıtımla neredeyse aynıdır. |  doğru |
| 39546779 | Standart yalnızca sonucu belirler: sanal bir fonksiyon bir gösterici ya da referans üzerinden çağrıldığında, nesnenin dinamik türündeki **son geçersiz kılan** *(final overrider)* fonksiyon çalışır. |  doğru |
| 546903f4 | Kısım 6.6'daki NVI deyimi bu davranışın üzerine kurulur. |  doğru |
| e9e109e5 | **Nitelenmiş çağrılarda.** `p->Base::f()` yazdığınızda sanal gönderim baypas edilir. |  doğru |
| e5f98573 | `FaxModem` nesnesinin içinde **iki adet** `Device` alt nesnesi bulunur: biri `Fax` üzerinden, biri `Modem` üzerinden. |  doğru |

Seçilenlerin dışında bir gözlem, 2c53fb1b (6.6): C++23'te tabandaki fonksiyonun referans
niteleyicisi yokken türemiş sınıfta `f() &` yazılırsa fonksiyon tabandakini geçersiz kılar ve
niteleyiciler farklı olduğu için program hatalıdır ([class.virtual]/2 ve /7; CWG 2496).
C++20 metninde (N4861) aynı kod yalnızca gizliyordu. Cümle niteleyiciye bakıldığını söylüyor ve
bu doğru; farkın sonucunu kitap hiçbir yerde anlatmıyor. Sonuç "doğru" kaldı, madde yeniden
denetim gerektirmedi. Denemede clang++ hata verdi, g++-16 derledi.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-06.md`'deki 27 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 5 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
