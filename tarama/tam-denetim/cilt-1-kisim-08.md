# Tam denetim — Cilt I Kısım 8

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-07-08)

`gecisler/cilt-1-temel/kisim-07-08.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9d793496 | cümle | C'de bir fonksiyonun, çağıranın nesnesini değiştirebilmesi için ona o nesnenin adresi geçirilir. | N1570 6.5.2.2/4 ve dipnot 93: parametre değişikliği argümanı etkilemez, nesneye gösterici geçirilirse gösterilen nesne değiştirilebilir | doğru |
| 34adfa2d | cümle | C++ bu iş için başka bir araç ekledi: referans. | [dcl.ref]/3 (`void f(double& a)` örneği) ve [expr.call]/9 notu; C'de referans türü yok (N1570 6.2.5) | doğru |
| 4c1c34a8 | cümle | Kısım 2.4'te değer kategorileriyle birlikte tanıtılan bağlama kuralları, bu bölümde referansın kendisi üzerinden ayrıntılandırılıyor. | Bağlama kuralları 2.4.5'te; Kısım 8 onları ayrıntılandırıyor | uygun |
| 80b3e8e3 | atıf | Cilt I, Kısım 2.4 | 2.4 başlığı var; bağlama kuralları 2.4.5'te | uygun |

## Kısım 8 — Referanslar

`cilt-1-temel/kisim-08-referanslar/08-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 82be5044 | atıf | Cilt I, Kısım 8 | Başlık var, geçiş Kısım 8'in altına giriyor | uygun |
| fdaf320d | başlık | Kısım 8 — Referanslar | Dosya numarası ve başlık uyuşuyor | uygun |

## 8.1 Referans nedir

`cilt-1-temel/kisim-08-referanslar/08-01-referans-nedir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1e9a149c | cümle | Referans, bağlandığı nesne için **ikinci bir isim gibi kullanılır.** | [dcl.ref]/1 notu: referans, nesnenin bir adı gibi düşünülebilir (n4861 ve n4950 aynı) | doğru |
| 828297a1 | cümle | Var olan bir nesneye bağlandığında yeni bir nesne oluşturmaz, o nesneye bir ad daha verir. | [dcl.init.ref]/1, /5.1 ve örnekleri; tür uyumsuzluğundaki geçici nesne istisnası iki cümle sonra veriliyor | doğru |
| 9789ab2a | cümle | (Geçici bir değere —`100` gibi, X-Value olmayan bir R-Value'ya— bağlanan referans ise o sırada oluşturulan geçici bir nesneye bağlanır; bkz. Kısım 8.3. | [dcl.init.ref]/5.3 ve /5.4.2, [conv.rval]/1, [class.temporary]/2.1: PR-Value geçici nesneye dönüşür, referans ona bağlanır; X-Value doğru biçimde dışarıda bırakılmış | doğru |
| 41e8ef54 | cümle | Türler uyumsuzsa da geçici nesne oluşturulabilir; bkz. Kısım 8.4.) | [dcl.init.ref]/5.4.2 (`const double& rcd2 = 2;` örneği) | doğru |
| b70fff87 | kod | 4 satır, ilki: `int x = 10;` | [dcl.init.ref]/1-2; çıktı 20 | uygun |
| fc55930f | cümle | Göstericiden farkı burada başlar: gösterici bir nesnedir ve başka bir nesnenin adresini tutar; referans ise bir nesne değildir, bağlandığı nesneyi belirtir. | [basic.pre]/3 (nesne ile referans ayrı varlıklar), [basic.types.general]/8 (referans türü nesne türü değil, gösterici türü nesne türü), [basic.compound]/3; boş gösterici sadeleştirmesi 8.2'de tamamlanıyor | doğru |
| 9600bbdb | atıf | Cilt I, Kısım 8.3 | 8.3 geçici nesneye bağlanmayı anlatıyor | uygun |
| 41322657 | atıf | Cilt I, Kısım 8.4 | 8.4 uyumsuz türde geçici nesneyi anlatıyor | uygun |
| 402a894e | başlık | 8.1 Referans nedir | Yeni terim yok; L/R/X-Value 2.4'te tanıtıldı | uygun |

## 8.2 İki değişmez kural

`cilt-1-temel/kisim-08-referanslar/08-02-iki-degismez-kural.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5f71b267 | cümle | **Referansa ilk değer vermek zorunludur.** | [dcl.init.ref]/1, [dcl.ref]/5; istisnalar iki cümle sonra | doğru |
| d021852f | kod | 1 satır, ilki: `int& r;      // sentaks hatası` | [dcl.init.ref]/3 örneği `int& r1; // error`; Clang ve GCC, C++20/23'te hata | uygun |
| 4dcd1790 | cümle | İstisnalar, ilk değerin başka bir yerden geldiği bildirimlerdir: `extern` bildirimi (tanım başka yerdedir), sınıf tanımı içindeki referans veri elemanı bildirimi (bkz. Kısım 12), parametre bildirimi (fonksiyon parametresine ilk değeri çağrı, `catch` bloğundaki parametreye yakalanan hata nesnesi verir; bkz. Kısım 18.3) ve referans döndüren fonksiyonun dönüş türü (ilk değerini `return` deyimi verir; bkz. Kısım 8.6). | [dcl.init.ref]/3; [except.handle]/15, N4950 /14. Denetçinin bulduğu 'yan tümce' 'catch bloğu' yapıldı; 'hata nesnesi' burada anılıyor, atıf verilen 18.3'te tanıtılıyor. | doğru |
| 406f7b4e | cümle | **Referans bir kez bağlandıktan sonra başka bir nesneye bağlanamaz.** Sonraki atamalar referansa değil, bağlandığı nesneye yapılır. | [dcl.init.ref]/2 ve notu, [expr.ass] | doğru |
| 80d0ee24 | kod | 4 satır, ilki: `int x = 10, y = 99;` | [dcl.init.ref]/2; çıktı 99 | uygun |
| 33405ced | cümle | Gösterici `nullptr` tutabilir; referans ise ilk değer alırken geçerli bir nesneye (ya da fonksiyona) bağlanmak zorundadır. | [dcl.ref]/5 (geçerli nesne ya da fonksiyon), [basic.compound]/3.3; CWG453 (Mart 2024 DR) ifadeyi değiştirdi ama nesne ya da fonksiyona bağlanma zorunluluğu ve boş göstericiden bağlamanın tanımsızlığı sürüyor | doğru |
| ca1241db | cümle | Bu yüzden tanımsız davranış içermeyen bir programda **boş referans** *(null reference)* diye bir şey yoktur ve referans parametre alan bir fonksiyonda boş gösterici denetimine gerek kalmaz. | [dcl.ref]/5 notu: iyi tanımlı programda null reference olamaz; CWG453 ve CWG2823 sonrasında da geçerli | doğru |
| c3710136 | cümle | Bu, referansın her zaman kullanılabilir olduğu anlamına gelmez: bağlandığı nesnenin ömrü referanstan önce bitebilir. | [basic.life]/2 ve /7: referansın ömrü nesneninkinden bağımsız | doğru |
| e4c7bdb4 | cümle | Ömrü bitmiş bir nesneye bağlı kalan referansa **dangling reference** denir (bkz. Kısım 8.3 ve 8.6); onu kullanmak tanımsız davranıştır. | [basic.life]/7 (n4861 ve n4950): nesneye erişim, üye fonksiyon çağrısı vb. tanımsız; 'dangling reference' adı [class.temporary]/6.12 notunda. Standardın izin verdiği sınırlı kullanımlar (değere bağlı olmayanlar) sadeleştirmeyle atlanmış, yanıltmıyor | doğru |
| f34a8e53 | atıf | Cilt I, Kısım 12 | Referans veri elemanlarının ilk değeri 12.10'da anlatılıyor | uygun |
| c473b313 | atıf | Cilt I, Kısım 18.3 | 18.3 yakalama parametresini ve hata nesnesini anlatıyor. | uygun |
| 758702b8 | atıf | Cilt I, Kısım 8.6 | 8.6 referans döndürmeyi anlatıyor | uygun |
| ff718a52 | atıf | Cilt I, Kısım 8.3 | 8.3 dangling reference'a götüren iki durumu anlatıyor | uygun |
| accd3344 | başlık | 8.2 İki değişmez kural | 'boş referans' ve 'dangling reference' tanıtılmış, ikisi de sözlükte 8.2 ile kayıtlı | uygun |

## 8.3 `const` referanslar ve geçici nesneler

`cilt-1-temel/kisim-08-referanslar/08-03-const-referanslar-ve-gecici-nesneler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2da4c9ff | cümle | Kısım 2.4.5'te `const T&`'nin R-Value bağlayabildiğini görmüştük. | 2.4.5'teki tablo ve [dcl.init.ref]/5.2-5.4 | doğru |
| cadb552e | cümle | R-Value, `100` gibi geçici bir değerse bunun mekanizması şudur: derleyici geçici bir nesne oluşturur ve referansı ona bağlar. | [dcl.init.ref]/5.3-5.4 ve [class.temporary]: PR-Value'dan geçici nesne oluşturulur, referans ona bağlanır. | doğru |
| 211d52ef | cümle | (Var olan bir nesneyi belirten bir X-Value'ya bağlanırken türler uyumluysa, bit alanları (Kısım 8.4) dışında, geçici nesne oluşmaz.) | [dcl.init.ref]/5.3.1: bit alanı olmayan X-Value'ya, türler uyumluysa doğrudan bağlanılır. | doğru |
| b6baf701 | kod | 1 satır, ilki: `const int& r = 100;      // arka planda geçici bir nesne var` | [dcl.init.ref]/5.3, [conv.rval]/1 | uygun |
| ec5a2ffe | cümle | Normalde geçici nesnenin hayatı, onu içeren **tam ifadenin** *(full-expression)* sonunda biter. | [class.temporary]/4; istisnalar /5-/7'de (C++23'te aralık tabanlı `for`, P2718R0 dahil), 'Normalde' sözcüğü yer bırakıyor | doğru |
| 3643b815 | cümle | Tam ifade, başka bir ifadenin parçası olmayan ifadedir; çoğu zaman `;` ile biten bir deyimin ifadesidir. | [intro.execution]/5.6; bildirimdeki tam ifade sonraki cümlede | doğru |
| 5877d2c5 | cümle | Bir bildirimde değişkenin ilk değer alması da ilk değer ifadeleriyle birlikte tek bir tam ifadedir. | [intro.execution]/5.4: init-declarator, ilk değer verenin ifadeleriyle birlikte tam ifadedir; n4861 ve n4950 aynı | doğru |
| 68c3680b | cümle | Referansa ilk değer verilirken oluşan geçici nesne o referansa bağlandığında ise ömrü **referansın ömrü kadar uzatılır**; başka bir referans ya da referans döndüren bir çağrı aracılığıyla yapılan bağlanma ömrü uzatmaz. | [class.temporary]/6: ifade biçimleri listesi (/6.1-/6.8) dışındaki bağlamalar uzatmaz; istisnalar /6.9-/6.12, en önemli ikisi bölümün devamında | doğru |
| 9365871c | cümle | Bu, `const T&` için de `T&&` için de geçerlidir. | [class.temporary]/6 L-Value ve R-Value referans ayırmıyor; örneği `int&& a = ...` | doğru |
| d9d9e75b | cümle | Buna **ömrün uzatılması** *(lifetime extension)* denir. | Terim burada İngilizcesiyle tanıtılıyor; sözlük 8.3'ü gösteriyor. | uygun |
| 997cb684 | kod | 2 satır, ilki: `const std::string& r = std::string{"merhaba"};` | [class.temporary]/6.1; geçici nesne r'nin ömrü boyunca yaşar | uygun |
| 5722428e | cümle | Bu uzatmanın en sık karşılaşılan iki istisnası vardır ve ikisi de hata kaynağıdır. | [class.temporary]/6.9-/6.12 dört istisna sayıyor; ikisi (/6.11 dönüş, /6.9 parametre) seçilmiş ve 'en sık karşılaşılan' denmiş, liste tam diye sunulmamış | doğru |
| aebf0fa7 | cümle | **Fonksiyondan döndürülen referans için geçerli değildir**: `const std::string& f() { return "abc"; }` fonksiyonunda `return` deyiminin oluşturduğu geçici nesne o deyimin sonunda yok olur, çağırana bir *dangling reference* (Kısım 8.2) döner. | [class.temporary]/6.11: return deyimindeki geçici nesnenin ömrü uzatılmaz, tam ifadenin sonunda yok olur. | doğru |
| 9c1f8337 | cümle | Ve **referans veri elemanı, kurucu işlevin (bkz. Kısım 12) referans parametresinden ilk değer alıyorsa geçerli değildir**. | [class.temporary]/6.9: parametreye bağlanan geçici nesne yalnızca tam ifadenin sonuna kadar yaşar; elemanın parametre üzerinden bağlanması /6'daki biçimlerden değil | doğru |
| 589e277d | cümle | Kurucu işleve argüman olarak verilen geçici nesne, kurucu işlev çağrısını içeren tam ifade bitince yok olur ve veri elemanı bir *dangling reference* olarak kalır. | [class.temporary]/6.9: parametreye bağlanan geçici nesne çağrıyı içeren tam ifadenin sonuna kadar yaşar. C++23'teki for istisnası aynı bölümün kutusunda. | doğru |
| 6a883f72 | cümle | İki istisnanın gerekçesi: **Cilt II, Kısım 17.6.** | Cilt II 17.6 iki istisnanın gerekçesini veriyor | uygun |
| 03a7f8b3 | not | Standart Notu — C++23 | N4950 [class.temporary]/5, /7 ve [stmt.ranged]; P2644R1 ile P2718R0 açılıp okundu, kutu ikisiyle de uyumlu. | doğru |
| 9c96d320 | cümle | **C++23 öncesi:** Aralık tabanlı `for` döngüsü (Kısım 23.3), `:`'dan sonra yazılan ifadeyi arka planda bir referansa bağlar. | [stmt.ranged]/1: for-range-initializer 'auto&& range' değişkenine bağlanır (N4659, N4861 ve N4950'de aynı). | doğru |
| d68f5420 | cümle | Bu ifadede oluşan geçici nesneler için döngüye özgü bir kural yoktu, ömrün uzatılmasının genel kuralları geçerliydi: ömrü uzatılmayanlar döngü başlamadan yok olurdu. | n4861 [stmt.ranged]/1 (auto&& range = init ayrı bir tam ifade) ve [class.temporary]/4-6: üç bağlam arasında döngüye özgü kural yok, dördüncü bağlam n4950 [class.temporary]/7 ile geldi (P2718R0). clang++ ve g++-16: C++20'de veri elemanı ve değer döndüren çağrı döngü sonuna kadar yaşadı, referans döndüren çağrının geçici nesnesi begin'den önce yok oldu; C++23'te döngü sonunda. | doğru |
| 078858d7 | cümle | **C++23 ile:** Bu ifadede oluşan geçici nesneler, çağrılan fonksiyonların değerle alınan parametreleri dışında, döngü bitene kadar yaşar. | N4950 [class.temporary]/7: fonksiyon parametresi nesneleri dışındakiler referansın ömrü boyunca yaşar. Test: geçici nesne döngüden sonra yok oldu. | doğru |
| ebb0d994 | cümle | **Neden değişti:** Geçici bir nesnenin elemanına referans döndüren bir çağrının sonucunda dolaşmak (`for (char c : kisi_getir().ad())` gibi) beklenmedik biçimde tanımsız davranışa yol açıyordu (P2644R1; standart metni P2718R0). | P2644R1 'getData().getValue()' türü çağrıları bozuk, tanımsız davranış ve şaşırtıcı diye anlatıyor; P2718R0 onun standart metni. | doğru |
| ef6e7f50 | atıf | Cilt I, Kısım 2.4.5 | 2.4.5 `const T&`'nin R-Value bağladığını anlatıyor | uygun |
| e6d01556 | atıf | Cilt I, Kısım 8.4 | 8.4 bit alanlarına doğrudan bağlanılamadığını söylüyor. | uygun |
| a542a756 | atıf | Cilt I, Kısım 8.2 | dangling reference 8.2'de tanıtılıyor | uygun |
| d184c16a | atıf | Cilt I, Kısım 12 | Kurucu işlev 12.8'de | uygun |
| 156ed6ff | atıf | Cilt II, Kısım 17.6 | 17.6 başlığı ve konusu uyuşuyor | uygun |
| a910be29 | atıf | Cilt I, Kısım 23.3 | 23.3 aralık tabanlı for'u anlatıyor. | uygun |
| b91774dd | başlık | 8.3 `const` referanslar ve geçici nesneler | tam ifade ve life extension tanıtılmış, sözlükte 8.3 ile kayıtlı (İngilizce ad için bkz. 89ad5832) | uygun |

## 8.4 Tür uyumu

`cilt-1-temel/kisim-08-referanslar/08-04-tur-uyumu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6614e207 | cümle | Referansın nesneye doğrudan bağlanabilmesi için türler uyumlu olmalıdır: aynı tür ya da türemiş sınıftan bir nesne için taban sınıf türü (bkz. Kısım 17); her ikisinde de referansa `const` eklenebilir, bağlanan ifadenin `const` niteliği ise (nesnenin kendisi `const` olmasa bile) düşürülemez; düşürmek geçici nesne oluşturmaz, sentaks hatasıdır. | [dcl.init.ref]/4, /5.1, /5.4.3; CWG2801 (Kasım 2023 DR) ilişkili türde geçici nesne oluşmasını tümden kapatıyor. Benzer türler (`const int* const&` ile `int*`, CWG2352) atlanmış, dönüşüm operatörü istisnası 2.4.5'te; yanıltmayan sadeleştirme | doğru |
| 6aeae946 | cümle | Türler uyumluysa ve referans o ifadenin değer kategorisine bağlanabiliyorsa (Kısım 2.4.5) nesneye doğrudan bağlanır; bit alanlarına (Kısım 12.11) ise doğrudan bağlanılamaz. | [dcl.init.ref]/5.1, 5.3 ve [class.bit]/3: bit alanına referans doğrudan bağlanmaz, const referans geçici nesneye bağlanır (test edildi). | doğru |
| 5d0d2b55 | cümle | Türler uyumlu olduğu hâlde değer kategorisi uymuyorsa (ör. `int` türünden bir değişkene `int&&` bağlamak) geçici nesne oluşturulmaz, sentaks hatasıdır. | [dcl.init.ref]/5.4.4; 'int&& r = i;' iki derleyicide C++20 ve C++23'te reddedildi. | doğru |
| 7f7115aa | cümle | Türler uyumlu değilse: | Örneği tanıtan geçiş | uygun |
| f1df38f2 | kod | 3 satır, ilki: `int ival = 100;` | [dcl.init.ref]/5.2 ve /5.4.2; standardın `double& rd3 = i;` ve `const double& rcd2 = 2;` örnekleri; iki derleyicide, iki kipte doğrulandı | uygun |
| ca46937f | cümle | İkincisinin neden geçerli olduğu 8.3'ten çıkar: derleyici `ival`'den bir `double` geçici nesnesi üretip referansı ona bağlar. | [dcl.init.ref]/5.4.2 | doğru |
| f2f68e4c | cümle | Bu da `T&`'nin, yani `const` olmayan L-Value referansın neden aynı şeyi yapamadığını açıklar: `dr = 5.0;` yazsaydınız geçici nesneyi değiştirmiş olurdunuz, `ival` etkilenmezdi. | [dcl.init.ref]/5.2: const olmayan L-Value referans dönüşümle oluşan geçici nesneye bağlanmaz; 'double& dr = ival;' reddedildi. | doğru |
| 54b50723 | cümle | Dil, sessizce yanlış çalışacak bu koda izin vermez. | [dcl.init.ref]/5.2: `double& dr = ival;` sentaks hatası; gerekçe yazarın yorumu ve standarda mal edilmiyor | doğru |
| 09ccd190 | cümle | (`double&& rr = ival;` ise geçerlidir; `rr` de `ival`'e değil, ondan üretilen geçici nesneye bağlanır.) | [dcl.init.ref]/5.4 ve standarttaki rrd3 örneği; test: rr değişince ival değişmedi. | doğru |
| 8d942bb4 | cümle | Benzer biçimde, `const` bir nesneyi `const` olmayan bir referansa bağlayamazsınız: | [dcl.init.ref]/4, /5.2, /5.4.3; `T&` ve `T&&` için de geçerli | doğru |
| eb44a0d8 | kod | 3 satır, ilki: `const int cx = 5;` | [dcl.init.ref]/5.1-/5.2; `int& r = cx;` iki derleyicide hata | uygun |
| 95237f67 | atıf | Cilt I, Kısım 17 | Taban sınıf referansına dönüşüm 17.4'te | uygun |
| f4557bad | atıf | Cilt I, Kısım 2.4.5 | 2.4.5 referans bağlama kurallarını veriyor. | uygun |
| 720d2d9c | atıf | Cilt I, Kısım 12.11 | 12.11 bit alanını anlatıyor. | uygun |
| 387e7a3f | başlık | 8.4 Tür uyumu | Terimler sözlüğe uyuyor; taban/türemiş sınıf ileri atıflı | uygun |

## 8.5 Fonksiyon parametresi olarak referanslar

`cilt-1-temel/kisim-08-referanslar/08-05-fonksiyon-parametresi-olarak-referanslar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 47e203a9 | cümle | Referansların asıl kullanım yeri burasıdır. | Yazarın değerlendirmesi, dil iddiası yok | uygun |
| 6a2efe70 | cümle | Parametreyi L-Value referans yapmanın iki ayrı sebebi olabilir ve hangisi için yaptığınızı `const` ile belirtirsiniz. | Tasarım önerisi; iddia içermiyor. | uygun |
| 63d8b8d4 | cümle | (Argümanın kaynağını devralmak için kullanılan `T&&` parametre Kısım 13.7'de.) | Yönlendirme; 13.7 taşımayı ve T&& parametreyi anlatıyor. | uygun |
| acb6023b | cümle | **Okumak için alıyorsanız `const T&`.** Kopyalama maliyeti doğmaz, çağıran koda kısıtlama gelmez. | [dcl.init.ref]/5.1-5.4: `const T&` L-Value'ya doğrudan bağlanır, R-Value ve dönüştürülebilir değerleri de kabul eder; [expr.call]/9 notu | doğru |
| 4e09495b | kod | 1 satır, ilki: `void yazdir(const std::string& s);` | Bildirim geçerli | uygun |
| ac7ea0ef | cümle | **Değiştirmek için alıyorsanız `T&`.** Fonksiyonun çağıranın nesnesini değiştireceği, imzadan (Kısım 9.2) okunur. | [expr.call]/9 notu: referans parametre argümanı değiştirebilir; R-Value kabul etmez ([dcl.init.ref]/5.2). Sonradan yalnızca 'imza' için 9.2 atfı eklendi. | doğru |
| eca6a980 | kod | 1 satır, ilki: `void buyut(std::string& s);` | Bildirim geçerli | uygun |
| 9b10053a | cümle | **Parametre referans ya da gösterici olacaksa, okumak için `const T&` ya da `const T*`, değiştirmek için `T&` ya da `T*` kullanın** (Kısım 6.4). | Kullanım önerisi; 6.4 göstericilerde const'u anlatıyor. | uygun |
| ce4bce82 | cümle | Bu ayrımı tutarlı uygularsanız, fonksiyon imzası tek başına ne yaptığını anlatır. | Tavsiyenin gerekçesi; normatif iddia yok. | uygun |
| 1e407e1f | cümle | Yerleşik türlerde (`int`, `double`, gösterici) okuma için referans kullanmanın kazancı yoktur; değerle geçin. | Yazım önerisi; C++ Core Guidelines F.16 aynı gerekçeyi veriyor (2.4.6 aynı şeyi 'genellikle' diyerek söylüyor) | uygun |
| 753e815d | cümle | Referans, kopyalaması pahalı olan türler içindir. | Okuma parametresi bağlamında öneri; değiştirme amacı yukarıda ayrıca söylenmiş | uygun |
| 57d75e5d | cümle | Argümanı değerle geçirmek (parametre, argümandan ilk değer alan ayrı bir nesnedir) **call-by-value**, referansla geçirmek **call-by-reference** diye anılır. | [expr.call] (N4861 /7, N4950 /6): her parametreye karşılık gelen argümandan ilk değer verilir. | doğru |
| 09a4e2ed | cümle | Birinin diğerine mutlak üstünlüğü yoktur; hangisinin doğru olduğu türün kopyalama maliyetine ve fonksiyonun niyetine bağlıdır. | Tasarım değerlendirmesi; normatif iddia yok. | uygun |
| 7eb6fd5e | atıf | Cilt I, Kısım 13.7 | 13.7 taşımayı anlatıyor. | uygun |
| 8e57ae18 | atıf | Cilt I, Kısım 9.2 | 9.2 imzayı tanımlıyor; 7.3 ve 7.4 de aynı yere atıf veriyor. | uygun |
| 15164e4b | atıf | Cilt I, Kısım 6.4 | 6.4 const ile gösterici bildirimlerini anlatıyor. | uygun |
| 53edb4a1 | başlık | 8.5 Fonksiyon parametresi olarak referanslar | Giderildi: call-by-value ve call-by-reference 8.5'te kalın yazılıp açıklanıyor, ikisi de sözlükte 8.5 ile var. | uygun |

## 8.6 Geri dönüş değeri olarak referanslar

`cilt-1-temel/kisim-08-referanslar/08-06-geri-donus-degeri-olarak-referanslar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b96a8f21 | cümle | Bir fonksiyon L-Value referans döndürebilir. | [dcl.fct]/15 (n4861 /11), [dcl.ref]/3 `int& g(int i)` örneği | doğru |
| 47ec0e46 | cümle | Döndürdüğünde çağrı ifadesi L-Value olur; `const` olmayan bir L-Value referans döndürüyorsa atamanın solunda da durabilir. | [expr.call]/13 (n4861 /14), [expr.ass]/1; atanabilirliğin türe bağlı olduğu (diziler) 2.4.2'de söylendi | doğru |
| 0d549256 | cümle | (Nesne türüne R-Value referans (`T&&`) döndüren bir çağrı ise X-Value'dur; bkz. Kısım 2.4.3.) | [expr.call]/13: nesne türüne `T&&` X-Value; fonksiyon türüne `T&&` L-Value olduğundan 'nesne türüne' kaydı yerinde (test: decltype((fr()))) | doğru |
| 48c85602 | kod | 5 satır, ilki: `int& eleman(std::vector<int>& v, int i)` | İki kipte derlendi; vec[3] 42 oldu | uygun |
| b253faa6 | cümle | **Yerel bir nesneye referans döndürmeyin.** | Kural; C++ Core Guidelines F.43. `static` yerelin istisna olduğu e9f1812b'de | uygun |
| 003fa235 | kod | 5 satır, ilki: `const int& bozuk()` | İki derleyicide C++20 ve C++23 ile derlendi; metin sonucun dangling reference olduğunu söylüyor. | uygun |
| 1d9c1f09 | cümle | Bu kod sentaks hatası değildir. | Giderildi: örnek artık 'const int&' döndürüyor, C++20 ve C++23'te iki derleyicide de geçerli; 'int&' yazımının C++23 farkı ayrıca açıklanıyor. | doğru |
| dd7c7a0d | cümle | Dönen referans, artık var olmayan bir nesneyi gösterir; kullanmak tanımsız davranıştır. | [basic.stc.auto]/1, [basic.life]/1.5 ve /7. Cümle derlenen (C++20) örnek için doğru; C++23'te örnek derlenmediğinden 1d9c1f09 ile birlikte ele alınmalı | doğru |
| 10adb95c | cümle | (Geri dönüş türü `int&` yazılsaydı kod C++20'de yine sentaks hatası vermezdi; C++23'ten itibaren ise verir, çünkü buradaki `return x;` deyiminde `x` X-Value sayılır ve `int&` ona bağlanamaz; bağlanma kuralı Kısım 2.4.5'te, bu değişiklik Cilt II, Kısım 1.1.2'de.) | N4861 [class.copy.elision]/3, N4950 [expr.prim.id.unqual]/4, P2266R3. 'int&' yazımı C++20'de derlendi, C++23'te iki derleyicide reddedildi. | doğru |
| a7888209 | cümle | Kural: referans döndürüyorsanız, döndürdüğünüz şeyin **fonksiyon çağrısından daha uzun yaşadığından** emin olun. | Kural; C++ Core Guidelines F.43, [basic.life]/7 | uygun |
| e9f1812b | cümle | Çağıranın referansla verdiği ve çağrıdan sonra da yaşayan bir nesnenin kendisi ya da elemanı, yaşamaya devam eden bir nesnenin veri elemanı ve `static` ömürlü nesneler bu koşulu sağlar; `static` olmayan yerel nesneler (değerle alınan parametreler dahil) sağlamaz. | [basic.stc.static]/1, [basic.stc.auto]/1, [expr.call]/6 (parametrenin ömrü en geç tam ifadenin sonunda biter); blok kapsamında `thread_local` `static`'i de içerir ([dcl.stc]/3). `return` deyiminde oluşan geçici nesne listede yok, bkz. 81b5d9e1 (8.3) | doğru |
| 48b96fd5 | cümle | Referans parametreye (`const T&` ya da `T&&`) bağlanan nesne geçiciyse (argüman geçici bir değerse ya da tür dönüşümüyle geçici nesne oluştuysa; bkz. Kısım 8.4), o nesne çağrıyı içeren tam ifadenin sonunda yok olur (C++23'teki `for` istisnası Kısım 8.3'te); ona ya da elemanına dönen referans o noktadan sonra bir *dangling reference*'tır. | [class.temporary]/6.9; for istisnası N4950 /7. | doğru |
| 9d62ab36 | atıf | Cilt I, Kısım 2.4.3 | 2.4.3 X-Value'yu tanıtıyor (çağrı ifadesi için kuralın kendisi 2.4.4'te) | uygun |
| 35c928df | atıf | Cilt I, Kısım 2.4.5 | 2.4.5 bağlanma kurallarını veriyor. | uygun |
| 9b788a92 | atıf | Cilt II, Kısım 1.1.2 | Cilt II 1.1.2 C++23 değişikliğini anlatıyor. | uygun |
| 5fed8d9e | atıf | Cilt I, Kısım 8.4 | 8.4 tür dönüşümüyle oluşan geçici nesneyi anlatıyor | uygun |
| 5b6468ee | atıf | Cilt I, Kısım 8.3 | 8.3'teki Standart Notu for istisnasını anlatıyor. | uygun |
| d11e09b6 | başlık | 8.6 Geri dönüş değeri olarak referanslar | Terimler sözlüğe uyuyor; dangling reference 8.2'de tanıtıldı | uygun |

## 8.7 Referans mı gösterici mi

`cilt-1-temel/kisim-08-referanslar/08-07-referans-mi-gosterici-mi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 47111bd5 | tablo | İlk değer verme; Gösterici: isteğe bağlı; Referans: **zorunlu** (istisnalar: Kısım 8.2) | [dcl.init.ref]/1 ve /3; gösterici ilk değersiz tanımlanabilir ([dcl.init.general]/7, [basic.indet]); `const` gösterici ayrıntısı atlanmış, yanıltmıyor | doğru |
| 57d510e6 | tablo | Sonradan başkasına bağlama; Gösterici: mümkün; Referans: **mümkün değil** | [dcl.init.ref]/2; gösterici atanabilir ([expr.ass]/1) | doğru |
| 9a00d6fd | tablo | Boş olma; Gösterici: `nullptr`; Referans: **mümkün değil** | [dcl.ref]/5 notu, [basic.compound]/3.3 | doğru |
| 7e081b05 | tablo | Kendisine gösterici/referans; Gösterici: `T**` geçerli; Referans: `T& &` **geçersiz** | [dcl.ref]/5: referansa referans yok; `int& & rr` iki derleyicide hata (tür eş ismiyle çökme Cilt II 1.2.2'de) | doğru |
| 7295ac3e | tablo | Dizisi; Gösterici: `T*[N]` geçerli; Referans: `T&[N]` **geçersiz** | [dcl.ref]/5, [dcl.array]/4; `int& ar[3]` iki derleyicide hata | doğru |
| 9ea5bcf3 | tablo | Nesne midir; Gösterici: evet; Referans: hayır | [basic.types.general]/8, [basic.pre]/3 | doğru |
| 97ba6a37 | cümle | Seçim kuralı şudur: | Öneriyi tanıtıyor | uygun |
| a02ade01 | cümle | **Referans kullanabildiğiniz her yerde referans, zorunda kaldığınız yerde gösterici kullanın.** | Yazım önerisi; C++ Core Guidelines F.60 ile uyumlu | uygun |
| c601003c | cümle | Göstericiye en çok şu durumlarda gerek duyarsınız: bağlantının isteğe bağlı olması gerekiyorsa (yokluğu `nullptr` ile ifade edilir), sonradan başka bir nesneye yönlendirmeniz gerekiyorsa, ya da bir dizide tutmanız gerekiyorsa. | [dcl.ref]/5: referans dizisi ve null referans yok; [dcl.init.ref]/2: referans ilk değerden sonra başka nesneye yönlendirilemez. | doğru |
| 200785b3 | cümle | Son ikisinde göstericinin yerini `std::reference_wrapper` da tutabilir (Kısım 32.1). | [refwrap]: kopyalanıp atanabilen sarmalayıcı, atama yeniden yönlendirir. Dizi ve yeniden yönlendirme test edildi. | doğru |
| fbf0ca89 | cümle | Fonksiyon parametresinde seçim, fonksiyonun argümanla ne yapacağına bağlıdır. | Tabloyu tanıtıyor | uygun |
| 0eff0726 | cümle | Tabloda `T` belirli bir türün yerini tutar, şablon parametresi değildir (Kısım 8.9): | Tablodaki `T&&`'nin forwarding reference sanılmasını önlüyor; [temp.deduct.call]/3 | uygun |
| aa2404ff | tablo | Fonksiyon ne yapacak: Yerleşik türden ya da kopyalanması ucuz bir değeri okuyacak; Parametre: `T`; Ayrıntısı: Kısım 8.5 | Öneri; C++ Core Guidelines F.16; 8.5 ile tutarlı | uygun |
| 6a6430cb | tablo | Fonksiyon ne yapacak: Kopyalanması pahalı ya da kopyalanamayan bir nesneyi okuyacak; Parametre: `const T&`; Ayrıntısı: Kısım 8.5 | Öneri; C++ Core Guidelines F.16; kopyalanamayan türde de bağlanma kopya gerektirmez ([dcl.init.ref]/5.1) | uygun |
| 60d7afca | tablo | Fonksiyon ne yapacak: Çağıranın nesnesini değiştirecek; Parametre: `T&`; Ayrıntısı: Kısım 8.5 | Öneri; C++ Core Guidelines F.17 | uygun |
| 0064c90f | tablo | Fonksiyon ne yapacak: Nesne olmayabilir (`nullptr` geçilebilir); varsa yalnızca okuyacak; Parametre: `const T*`; Ayrıntısı: Kısım 8.7 | Öneri; C++ Core Guidelines F.60 | uygun |
| dbc89d10 | tablo | Fonksiyon ne yapacak: Nesne olmayabilir (`nullptr` geçilebilir); varsa değiştirecek; Parametre: `T*`; Ayrıntısı: Kısım 8.7 | Öneri; C++ Core Guidelines F.60 | uygun |
| 89c9d3b2 | tablo | Fonksiyon ne yapacak: Nesnenin kaynağını devralacak; Parametre: `T&&`; Ayrıntısı: Kısım 2.4.6, 13.7 | Öneri; C++ Core Guidelines F.18; 2.4.6 ile tutarlı | uygun |
| 7ec66033 | tablo | Fonksiyon ne yapacak: Dinamik ömürlü nesnenin tek sahibi olacak; Parametre: `std::unique_ptr<T>`; Ayrıntısı: Kısım 25.2 | Öneri; C++ Core Guidelines R.32 | uygun |
| 77d2ec11 | tablo | Fonksiyon ne yapacak: Dinamik ömürlü nesnenin sahipliğini paylaşacak; Parametre: `std::shared_ptr<T>`; Ayrıntısı: Kısım 25.3 | Öneri; C++ Core Guidelines R.34 | uygun |
| 5a0fdacc | cümle | Son iki satır yalnızca sahiplik el değiştirecekse ya da paylaşılacaksa geçerlidir. | Öneri; C++ Core Guidelines R.30 | uygun |
| e202e50b | cümle | Nesneyi yalnızca okuyan ya da değiştiren fonksiyon, nesne `std::unique_ptr` ya da `std::shared_ptr` ile tutuluyor olsa da yukarıdaki okuma ve değiştirme satırlarına göre yazılır. | Öneri; C++ Core Guidelines F.7 | uygun |
| 5e581534 | atıf | Cilt I, Kısım 8.2 | İstisnalar 8.2'de sayılıyor | uygun |
| 2c3dd2c6 | atıf | Cilt I, Kısım 8.5 | 8.5 okuma ve değiştirme parametrelerini anlatıyor | uygun |
| d16a0d38 | atıf | Cilt I, Kısım 2.4.6 | 2.4.6 `T&&` parametreyi anlatıyor | uygun |
| b39bb08a | atıf | Cilt I, Kısım 13.7 | 13.7 kaynağın devralınmasını anlatıyor | uygun |
| 660c049c | atıf | Cilt I, Kısım 25.2 | 25.2 tek sahipliği ve devrini anlatıyor | uygun |
| 2bb27619 | atıf | Cilt I, Kısım 25.3 | 25.3 paylaşılan sahipliği anlatıyor | uygun |
| 62390c96 | atıf | Cilt I, Kısım 32.1 | 32.1 std::reference_wrapper'ı anlatıyor. | uygun |
| 95a141da | atıf | Cilt I, Kısım 8.9 | 8.9 şablon parametresi `T&&`'yi anlatıyor | uygun |
| cc3b0e4b | başlık | 8.7 Referans mı gösterici mi; tablo:  / Gösterici / Referans; Değer mi, referans mı, gösterici mi; tablo: Fonksiyon ne yapacak / Parametre / Ayrıntısı | Başlıklar ve tablo sütunları içerikle uyuşuyor; dinamik ömür ve akıllı göstericiler ileri atıflı | uygun |

## 8.8 Diziye ve fonksiyona referans

`cilt-1-temel/kisim-08-referanslar/08-08-diziye-ve-fonksiyona-referans.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 60cee2b8 | cümle | Referans yalnızca sıradan nesnelere bağlanmaz. | Örneği tanıtıyor; [dcl.init.ref]/1 örneği dizi ve fonksiyon referansını içeriyor | uygun |
| 50138e69 | kod | 5 satır, ilki: `int a[5]{};` | [dcl.init.ref]/1 örneğiyle aynı; iki kipte derlendi ve foo çağrıldı | uygun |
| 54dc10a0 | cümle | Diziye referans, dizinin boyutunu tür bilgisi olarak koruduğu için göstericiye dönüşmenin bilgi kaybını önler. | [dcl.array]/1 ve /3 (boyut türün parçası), [conv.array]/1, [dcl.init.ref]/5.1 notu (bağlanırken göstericiye dönüşme bastırılır) | doğru |
| 4cd65ab9 | cümle | İkisi de günlük kodda sık kullanılmaz; şablon yazarken karşınıza çıkar. | Kullanım sıklığı değerlendirmesi; 22.2'deki `goster(T (&)[N])` örneğiyle uyumlu | uygun |
| c97777c3 | cümle | **Diziye gösterici** *(pointer to array)*, dizinin ilk elemanını değil bütününü gösterir. | [basic.compound]/3, [expr.unary.op]/3.2 | doğru |
| 2d021efe | cümle | Dizinin adresi alındığında elde edilen budur; boyut burada da türün parçasıdır: | [expr.unary.op]/3.2, [dcl.array]/1; `int (*pc)[11] = &b;` iki derleyicide hata | doğru |
| 0e781f30 | kod | 5 satır, ilki: `int b[10]{};` | İki kipte derlendi, pc satırı hata verdi, b[2] 7 oldu | uygun |
| d10f3a38 | cümle | Parantez iki yerde de zorunludur: bildirimde parantezsiz `int* pd[10]` on göstericiden oluşan bir dizidir, erişimde parantezsiz `*pb[2]` ise `*(pb[2])` anlamına gelir; derlenir ama `b`'nin dışına erişir, bu da tanımsız davranıştır. | [dcl.array]/4 (`*afp[17]` örneği), [expr.sub]/2, [expr.add]/4 ve [basic.compound]/3: `b` tek elemanlı dizi sayıldığından `pb + 2` bile tanımsız; `*pb[2]` iki derleyicide derlendi | doğru |
| ed600a51 | cümle | `p` ile `pb` aynı adresi tutar ama türleri farklıdır: `p + 1` bir eleman, `pb + 1` ise on elemanlık dizinin tamamı kadar ilerler. | [basic.compound]/4 notu: dizi ve ilk elemanı aynı adrestedir; [expr.add]/4; test: ilerleme 1 ve 10 `int` | doğru |
| 497ceb6b | cümle | Fonksiyon dizi döndüremez, diziye referans döndürebilir. | n4861 [dcl.fct]/11, n4950 [dcl.fct]/15; `int fd()[3];` iki derleyicide hata | doğru |
| aaff31e8 | cümle | Bu türlerin yazımını bir tür eş ismi (Kısım 16.1) kısaltır: | 16.1 dizi türü için `using Dizi = int[10];` örneğini veriyor | uygun |
| 041e0b5f | kod | 8 satır, ilki: `using Uclu = int[3];` | Üç bildirimin dönüş türü is_same ile aynı çıktı; `t` `static` olduğundan C++23'te de L-Value ([expr.prim.id.unqual]/4). Yorumdaki 4.6 atfı doğru | uygun |
| 1f63da7e | atıf | Cilt I, Kısım 16.1 | 16.1 tür eş isimlerini anlatıyor | uygun |
| 9c94328c | başlık | 8.8 Diziye ve fonksiyona referans | 'diziye gösterici' tanıtılmış ve sözlükte 8.8 ile kayıtlı | uygun |

## 8.9 Şablonlarda `T&&`

`cilt-1-temel/kisim-08-referanslar/08-09-ucuncu-referans-turu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 40f54943 | cümle | Şimdiye kadar iki referans türü gördünüz: `T&` ve `T&&`. | [dcl.ref]/2, [basic.compound]/1.4: iki tür referans vardır (2.4.5'teki tablo başlığı `const T&`'yi ayrı sayıp 'Üç referans türü' diyor; sorun orada) | doğru |
| 14b1ae1b | cümle | `T&&` biçimini Kısım 13'te, taşıma semantiğiyle birlikte kullanacaksınız. | 13.7 `Yazi(Yazi&&)` ile kullanıyor | uygun |
| 7ce383b5 | cümle | Dilde başka bir referans türü yoktur, ama `T&&` yazılışının fonksiyon şablonlarında (şablonlar: Kısım 22) özel bir kullanımı vardır. | [basic.compound]/1.4, [temp.deduct.call]/3 | doğru |
| d6ff4f62 | cümle | Bildirimde yazılan `T&&` biçim olarak R-Value referanstır; ancak `T` çağrıdan çıkarılıyorsa, yani `T` çağrıda açıkça yazılmayıp argümanın türünden belirleniyorsa, L-Value argümanla yapılan çağrıda parametre L-Value referans olur: | [temp.deduct.call]/3: forwarding reference R-Value referanstır, L-Value argümanda 'A'ya L-Value referans' kullanılır; [dcl.ref]/6. Test: `g(x)` L-Value referans, `g<int>(x)` hata | doğru |
| b37493e8 | kod | 3 satır, ilki: `void f(Myclass&& x);        // R-Value referans; yalnızca R-Value'ya bağlanır` | `f(m)` iki derleyicide hata, `g` L-Value aldı; farklı türden L-Value'da `f`'nin dönüşümle oluşan geçici nesneye bağlanması 2.4.5'te anlatıldı | uygun |
| c8a33882 | cümle | Bu kullanıma **forwarding reference** denir. | [temp.deduct.call]/3 terimi tanımlıyor | doğru |
| bde80259 | cümle | Aynı çıkarım `auto&& x = expr;` yazımında da yapılır (Kısım 4.2). | [dcl.type.auto.deduct] ve [temp.deduct.call]/3: aynı çıkarım kuralı. Test: L-Value ile int&, PR-Value ile int&&. | doğru |
| 53c0532f | cümle | Şablon yazmaya başlayana kadar bu ayrımla en çok orada karşılaşırsınız. | Okura yönelik değerlendirme; normatif iddia yok. | uygun |
| 53c77b7f | cümle | Kuralın ayrıntısı ve neden böyle tasarlandığı: **Cilt II, Kısım 1.2.** | Cilt II 1.2.1-1.2.5 kuralı ve gerekçesini veriyor | uygun |
| 12d1ee51 | atıf | Cilt I, Kısım 13 | Taşıma 13.7'de | uygun |
| 9e87e133 | atıf | Cilt I, Kısım 22 | Fonksiyon şablonları 22.2'de | uygun |
| ef1c8ff0 | atıf | Cilt I, Kısım 4.2 | 4.2 auto&& çıkarımını anlatıyor. | uygun |
| 05183d95 | atıf | Cilt II, Kısım 1.2 | Cilt II 1.2 başlığı ve konusu uyuşuyor | uygun |
| 951a2d58 | başlık | 8.9 Şablonlarda `T&&` | forwarding reference tanıtılmış ve sözlükte 8.9 ile kayıtlı | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — d682789b: yasak yalnızca `const` olmayan L-Value referans için

```cpp
int dene()
{
    int ival = 3;
    double&& r = ival;
    r = 5.0;
    double& dr = ival;      // sentaks hatası
    return ival;
}
```

### Test 2 — d3b21c70: X-Value'ya bağlanırken geçici nesne oluşmaz

```cpp
#include <utility>

constexpr bool ayni_nesne()
{
    int x = 1;
    const int& r = std::move(x);
    return &r == &x;
}
static_assert(ayni_nesne());
```

### Test 3 — 25b81a24: tür aynı olsa da `T&&` L-Value'ya bağlanmaz

```cpp
void dene(int x)
{
    int&& r = x;      // sentaks hatası
}
```

1d9c1f09 ve ded11385 (8.6) için ayrı test yok: aynı kod kitabın kendi bloğunda duruyor ve kod
denetiminin C++23 denemesinde "düzeltme bekleyen" olarak raporlanıyor.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 57d510e6 | Sonradan başkasına bağlama; Gösterici: mümkün; Referans: **mümkün değil** |  doğru |
| 9d793496 | C'de bir fonksiyonun, çağıranın nesnesini değiştirebilmesi için ona o nesnenin adresi geçirilir. |  doğru |
| 54dc10a0 | Diziye referans, dizinin boyutunu tür bilgisi olarak koruduğu için göstericiye dönüşmenin bilgi kaybını önler. |  doğru |
| 406f7b4e | **Referans bir kez bağlandıktan sonra başka bir nesneye bağlanamaz.** Sonraki atamalar referansa değil, bağlandığı nesneye yapılır. |  doğru |
| 7e081b05 | Kendisine gösterici/referans; Gösterici: `T**` geçerli; Referans: `T& &` **geçersiz** |  doğru |
| 47ec0e46 | Döndürdüğünde çağrı ifadesi L-Value olur; `const` olmayan bir L-Value referans döndürüyorsa atamanın solunda da durabilir. |  doğru |
| 40f54943 | Şimdiye kadar iki referans türü gördünüz: `T&` ve `T&&`. |  doğru |
| ca1241db | Bu yüzden tanımsız davranış içermeyen bir programda **boş referans** *(null reference)* diye bir şey yoktur ve referans parametre alan bir fonksiyonda boş gösterici denetimine gerek kalmaz. |  doğru |
| 2da4c9ff | Kısım 2.4.5'te `const T&`'nin R-Value bağlayabildiğini görmüştük. |  doğru |
| 47111bd5 | İlk değer verme; Gösterici: isteğe bağlı; Referans: **zorunlu** (istisnalar: Kısım 8.2) |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-1-kisim-08.md`'deki 22 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 1 ayrılık çıktı. 4 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, 1d9c1f09 (satır 17; yeni denetim haklı): Eski tablo "sentaks hatası
  değildir" sözünü "C++20 için doğru" diye onaylamış ve "bırakılabilir" demiş (panelde C++23
  değişiklikleri kapsam dışıydı); yeni liste aynı cümleyi "düzeltilmeli", kodu (ded11385) "sorun"
  saymış. C++23'te `int& bozuk() { int x = 10; return x; }` sentaks hatasıdır, yani cümle Cilt
  I'in "C++23'te de doğru" ölçütünü sağlamıyor; kararın geri alınması gerekir.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
