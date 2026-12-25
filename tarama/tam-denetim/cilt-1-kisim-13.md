# Tam denetim — Cilt I Kısım 13

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-12-13)

`gecisler/cilt-1-temel/kisim-12-13.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 85bbbf16 | cümle | Kısım 12'de kurucu ve sonlandırıcı işlevler tanıtıldı. | Kısım 12.8 ve 12.9 bu iki işlevi tanıtıyor. | uygun |
| 22f71254 | cümle | Nesnelerin kopyalanması ve taşınması da benzer üye fonksiyonlarla yönetilir. | [special]/1 ile uyumlu; giriş cümlesi. | uygun |
| 0d2d5f03 | cümle | Bu fonksiyonların ne zaman derleyici tarafından yazıldığı, yazılanın ne zaman yetmediği ve yetmediğinde ne yapılacağı bu bölümün konusu. | Konu listesi 13.2, 13.5, 13.6–13.10 ile örtüşüyor. | uygun |
| 72b36dd2 | atıf | Cilt I, Kısım 12 | Kısım 12 — Sınıflar; kurucu ve sonlandırıcı işlevler 12.8–12.9. | uygun |

## Kısım 13 — Özel Üye Fonksiyonlar

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7ed3e00c | atıf | Cilt I, Kısım 13 | Kısmın kendi başlığı. | uygun |
| 38738f2a | başlık | Kısım 13 — Özel Üye Fonksiyonlar | Terim sözlükte var (özel üye fonksiyonlar, 13.1). | uygun |

## 13.1 Altı fonksiyon

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-01-alti-fonksiyon.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d85d6ab6 | cümle | Her sınıf için siz bildirmediğinizde derleyicinin örtülü olarak bildirebileceği altı üye fonksiyon vardır; bunlara **özel üye fonksiyonlar** *(special member functions)* denir: | [special]/1 ve Note 1 (N4861, N4950): altı fonksiyon, gerektiğinde örtülü bildirim. | doğru |
| fa1b057f | tablo | Fonksiyon: Varsayılan kurucu işlev; Ne zaman devreye girer: Argümansız nesne oluşturulurken | [class.default.ctor]/1, /5; [dcl.init.general]/7 (N4861 [dcl.init]/7). | doğru |
| 0ac6995d | tablo | Fonksiyon: Sonlandırıcı işlev; Ne zaman devreye girer: Nesnenin hayatı biterken | [class.dtor]; [basic.life]/1. | doğru |
| a04eb647 | tablo | Fonksiyon: Kopyalayan kurucu işlev; Ne zaman devreye girer: Aynı türden bir nesneden **hayata gelirken** | [class.copy.ctor]/1; [dcl.init.general]/16.6.2. Taşımadan farkı aynı tablonun taşıyan satırıyla veriliyor. | doğru |
| 900758ff | tablo | Fonksiyon: Kopyalayan atama fonksiyonu; Ne zaman devreye girer: Hayattaki bir nesneye aynı türden atama yapılırken | [class.copy.assign]/1. Taşıyan atama ayrı satırda ayrılıyor. | doğru |
| 004fb70e | tablo | Fonksiyon: Taşıyan kurucu işlev; Ne zaman devreye girer: Kaynağı devralınacak bir nesneden hayata gelirken | [class.copy.ctor]/2; [over.ics.rank]/3.2.3. | doğru |
| c8c7f5e7 | tablo | Fonksiyon: Taşıyan atama fonksiyonu; Ne zaman devreye girer: Hayattaki bir nesneye kaynak devralınarak atanırken | [class.copy.assign]/3; [over.ics.rank]/3.2.3. | doğru |
| 4b3b5c7e | cümle | Kurucu ile atama arasındaki ayrım sürekli karıştırılır. | Gözlem; normatif iddia yok. | uygun |
| 7dc00c9d | cümle | Ölçüt tektir: **nesne o anda hayata mı geliyor, yoksa zaten hayatta mı?** | İlk değer verme [dcl.init.general]/16.6, atama [expr.ass] ve [class.copy.assign]; test: T b = a kurucu, c = a atama. | doğru |
| 91235b69 | kod | 4 satır, ilki: `Myclass a;` | İki derleyici, C++20/23: b kopyalayan kurucuyla, c kopyalayan atamayla; yorumlar doğru. | uygun |
| 2deae251 | başlık | 13.1 Altı fonksiyon; tablo: Fonksiyon / Ne zaman devreye girer | "Kopyalayan kurucu işlev", "kopyalayan atama fonksiyonu" ve "varsayılan kurucu işlev"in İngilizceleri (copy constructor, copy assignment operator, default constructor) burada verilmiyor; iki ciltte ve terim_sozlugu.md'de de hiç geçmiyor. Taşıyan karşılıkları ise 2.4.7'de tanıtılmış ve sözlükte var. | biçim |

## 13.2 Derleyici ne zaman yazar

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-02-derleyici-ne-zaman-yazar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 17da7013 | cümle | Siz hiçbirini ve başka bir kurucu işlevi bildirmezseniz altısı da örtülü olarak bildirilir ve derleyici onları gerektiğinde yazar; herhangi bir kurucu işlev (kopyalayan ya da taşıyan kurucu işlev dahil) bildirdiğinizde varsayılan kurucu işlev örtülü bildirilmez (Kısım 12.8; tam tablo Cilt II, Kısım 2.2). | [class.default.ctor]/1; [class.copy.ctor]/6, /8; [class.copy.assign]/2, /4; [class.dtor]; [dcl.fct.def.default]/5 (odr-use). CWG 2871 (DR) kurucu şablonlarını da katıyor; cümleyle çelişmiyor. | doğru |
| 652cb9a6 | cümle | Bazı durumlarda örtülü bildirilen fonksiyon silinmiş (Kısım 13.10) sayılır; örneğin referans ya da `const` veri elemanı olan bir sınıfın kopyalayan atama fonksiyonu. | [class.copy.assign]/7.2–7.4: const sınıf dışı tür ve referans elemanda silinir; const sınıf türünde, const nesneye uygulanabilen bir operator= yoksa silinir. Kural static olmayan elemanlar içindir (test: static const int elemanlı sınıf atanabiliyor); bağlam nesnenin kopyalanması. | doğru |
| ad1fc28b | cümle | Derleyicinin yazdığı kopyalama fonksiyonları, varsa önce taban sınıf kısımlarını (Kısım 17.11), sonra her veri elemanını **bildirim sırasına göre** karşılıklı kopyalar. | [class.copy.ctor]/14, [class.base.init]/13; [class.copy.assign]/12. (Union istisnası: [class.copy.ctor]/15.) | doğru |
| a14b386d | cümle | Buna **üye üye kopyalama** *(memberwise copy)* denir. | "memberwise copy/move": [class.copy.ctor]/14, [class.copy.assign]/12; sözlükte 13.2. | doğru |
| a843ed86 | cümle | Çoğu sınıf için bu davranış doğrudur ve hiçbir şey yazmanız gerekmez. | Tavsiye niteliğinde genel değerlendirme. | uygun |
| 29cb94aa | cümle | Yetmediği başlıca durumu Kısım 13.5'te göreceğiz. | 13.5'e yönlendirme. | uygun |
| 09aca92e | atıf | Cilt I, Kısım 12.8 | 12.8: kurucu bildirilince varsayılan kurucunun örtülü bildirilmemesi anlatılıyor. | uygun |
| 8d04df5e | atıf | Cilt II, Kısım 2.2 | Cilt II 2.2: bildirim baskılama tablosu. | uygun |
| c45b0349 | atıf | Cilt I, Kısım 13.10 | 13.10: = delete. | uygun |
| bd5a94d4 | atıf | Cilt I, Kısım 17.11 | 17.11: önce taban sınıf kısmı, sonra veri elemanları. | uygun |
| cc4e8c93 | atıf | Cilt I, Kısım 13.5 | 13.5: varsayılan kopyalamanın yetmediği yer. | uygun |
| dd24ea71 | başlık | 13.2 Derleyici ne zaman yazar | Terimler sözlükle uyumlu; memberwise copy tanıtılmış. | uygun |

## 13.3 Kopyalayan kurucu işlev ne zaman çağrılır

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-03-kopyalayan-kurucu-islev-ne-zaman-cagrilir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 93967960 | cümle | Kopyalayan kurucu işlev, yeni bir nesneye aynı türden bir L-Value'dan ilk değer verilirken çağrılır. | [dcl.init.general]/16.6.2 (N4861 [dcl.init]/17.6.2); [over.ics.ref]/3. R-Value durumları 13.7'de. | doğru |
| 88a04248 | cümle | Tipik üç yer: | "Tipik" sözcüğü listeyi eksiksiz saymıyor. | uygun |
| 0c945ff6 | kod | 6 satır, ilki: `void func(Myclass m);            // 1. değerle geçirilen parametre: func(a) çağrısında` | Dört durum da test edildi: func(a), bar(), b = a, c{a} birer kopyalayan kurucu çağırıyor. | uygun |
| 7860052c | cümle | Bu örnekte üçüncü maddedeki iki yazım da kopyalayan kurucu işlevi çağırır; aralarında davranış farkı yoktur. | [dcl.init.general]/16.6.2; [dcl.init.list]/3.2, [over.match.list]; Myclass'ta explicit kopya kurucu ya da initializer_list kurucusu yok. Test: ikisi de "copy". | doğru |
| 452af49b | cümle | İlk değer veren ifade (argüman ya da döndürülen ifade de) aynı türden bir PR-Value ise ne kopyalayan ne de taşıyan kurucu işlev çağrılır; nesne doğrudan o ifadeden ilk değer alır (Kısım 12.17); fonksiyon gövdesinde tanımlanmış, dönüş türüyle aynı türden yerel (`static` olmayan) bir nesne döndürülürken de kopyalama elenebilir (kopyalama eliminasyonu, Cilt II, Kısım 3.1) ya da yerine taşıma denenir; değerle alınmış bir parametre döndürülürken eleme olmaz ama yine önce taşıma denenir (Kısım 13.12). | [dcl.init.general]/16.6.1; [class.copy.elision]/1.1 (parametre dışlanmış); örtülü taşıma N4861 [class.copy.elision]/3, N4950 [expr.prim.id.unqual]/4. [class.temporary]/3'teki trivial tür serbestliği gözlemlenebilir kurucu çağrısı doğurmaz. Test: -fno-elide-constructors ile parametre "move". | doğru |
| 2c39b587 | atıf | Cilt I, Kısım 12.17 | 12.17: aynı türden PR-Value'dan ilk değer verilince ne geçici nesne ne kopya oluştuğu söyleniyor. | uygun |
| f93f56cf | atıf | Cilt II, Kısım 3.1 | Cilt II 3.1: eliminasyonun söz konusu olduğu bağlamlar. | uygun |
| 4243dc8c | atıf | Cilt I, Kısım 13.12 | 13.12: PR-Value, yerel nesne ve parametre döndürme. | uygun |
| a7b81582 | başlık | 13.3 Kopyalayan kurucu işlev ne zaman çağrılır | Terimler uyumlu; kopyalama eliminasyonuna ileri atıf veriliyor. | uygun |

## 13.4 Kopyalayan atama fonksiyonu

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-04-kopyalayan-atama-fonksiyonu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 10ffb908 | cümle | Aynı türden nesneler birbirine atandığında çağrılır. | Hafif: koşulsuz "aynı türden nesneler birbirine atandığında çağrılır" geniş; sağ taraf const olmayan R-Value ise ve taşıyan atama varsa o seçilir ([over.ics.rank]/3.2.3; test: x = foo() "move="). 13.3 aynı kuralı "L-Value'dan" diye sınırlıyor, bu cümle ne sınırlıyor ne 13.7'ye atıf veriyor. | eksik |
| d913120b | cümle | Geri dönüş türü, zincirleme atamayı mümkün kılmak için sınıfın kendisine referanstır: | Örtülü bildirilen için X&: [class.copy.assign]/2, /6; = default için de zorunlu: [dcl.fct.def.default]/2.5. Kullanıcının yazdığında standart dönüş türünü dayatmaz, X& yerleşik atamayla aynı davranıştır ([expr.ass]/1); gerekçe bununla uyumlu. | doğru |
| b334fb1b | kod | 1 satır, ilki: `Myclass& operator=(const Myclass& other);` | Geçerli bildirim; iki derleyici, C++20/23. | uygun |
| 51183e17 | kod | 1 satır, ilki: `a = b = c;      // zincirleme atama bu sayede çalışır` | [expr.ass]/1: atama sağdan sola gruplanır; derlendi. | uygun |
| f25b64fe | başlık | 13.4 Kopyalayan atama fonksiyonu | Terim metinle tutarlı; İngilizcesinin eksikliği 13.1 başlık maddesinde yazıldı. | uygun |

## 13.5 Varsayılan kopyalamanın yetmediği yer

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-05-varsayilan-kopyalamanin-yetmedigi-yer.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0d16d1f9 | cümle | Sınıfınız bir **kaynak** yönetiyorsa, yani veri elemanları arasında dinamik bellek adresi, dosya tanıtıcısı, soket gibi bir şey varsa, üye üye kopyalama yanlış sonuç verir. | Hafif: "yönetiyorsa, yani veri elemanları arasında dinamik bellek adresi ... varsa" kaynağa sahip olmayı adresi tutmakla eşitliyor. Belleğin sahibi olmayan, yalnızca gösteren bir göstericide üye üye kopyalama doğrudur ([class.copy.ctor]/14; yanlışlık sonlandırıcının serbest bırakmasından doğuyor). Okur her gösterici elemanda derin kopya gerektiğini sanabilir. | eksik |
| e2d17ce5 | kod | 6 satır, ilki: `class Yazi {` | Sorunu gösteriyor; kopyalanınca ASan çift serbest bırakma bildiriyor. | uygun |
| f402b71c | cümle | Derleyicinin yazdığı kopyalayan kurucu işlev `p` göstericisini kopyalar. | [class.copy.ctor]/14.3: gösterici elemana karşılığından doğrudan ilk değer verilir. | doğru |
| 0c2b459d | cümle | Sonuçta **iki nesne aynı belleği gösterir.** | [class.copy.ctor]/14.3; gösterici değeri kopyalanır. | doğru |
| 70b44f06 | cümle | İkisinin de sonlandırıcı işlevi çalışınca aynı bellek iki kez serbest bırakılır ve program tanımsız davranışa girer. | [basic.stc]/4 (geçersiz gösterici değerini serbest bırakma fonksiyonuna geçirmek tanımsız); [expr.delete]/2. Test: ASan double-free. | doğru |
| 0055564d | cümle | Buna **sığ kopyalama** *(shallow copy)* denir. | Yerleşik terim, İngilizcesiyle tanıtılmış, sözlükte var. | uygun |
| 56648544 | cümle | İstenen ise **derin kopyalamadır** *(deep copy)*: kaynağın kendisinin de kopyalanması. | Yerleşik terim, İngilizcesiyle tanıtılmış, sözlükte var. | uygun |
| 67bafe9c | kod | 4 satır, ilki: `Yazi(const Yazi& other) : p{ new char[std::strlen(other.p) + 1] }` | Derin kopya doğru yazılmış. Kaynağı devralınmış nesneyle birlikte okunması 13.7'nin kod maddesinde. | uygun |
| c3b32398 | başlık | 13.5 Varsayılan kopyalamanın yetmediği yer | Terimler sözlükte. | uygun |

## 13.6 Big-Three

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-06-big-three.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c27b78cd | cümle | Yukarıdaki sınıf sonlandırıcı işleve ihtiyaç duyuyordu; çünkü kaynak yönetiyordu. | 13.5'teki sınıfın özeti. | uygun |
| 86db4848 | cümle | Kaynak yönetiyorsa kopyalaması da özel olmalıydı. | 13.5'in sonucu. | uygun |
| 8029796f | cümle | Bu gözlem bir kurala dönüşür: | Bağlantı cümlesi. | uygun |
| 59189c48 | cümle | **Big-Three:** Sonlandırıcı işlev, kopyalayan kurucu işlev ve kopyalayan atama fonksiyonundan **birini** yazmanız gerekiyorsa, muhtemelen **üçünü birden** yazmanız gerekiyordur. | "muhtemelen" ile verilen tasarım kuralı; [class.copy.ctor]/6, [class.copy.assign]/2 ve [depr.impldec] ile aynı yönde. | uygun |
| fe03d846 | cümle | Üçünden birini yazmanız, sınıfın derleyicinin varsayabileceğinden daha karmaşık bir şey yönettiği anlamına gelir. | Hafif: "birini yazmanız ... daha karmaşık bir şey yönettiği anlamına gelir" kesin söyleniyor; en sık karşı örnek hiçbir kaynak yönetmeyen taban sınıfa yazılan virtual sonlandırıcıdır (Kısım 17.7). O durumda örtülü kopyalama fonksiyonları doğru çalışır; istisna burada anılmıyor, yalnızca 13.9'da ima ediliyor. | eksik |
| efc75b62 | cümle | Diğer ikisinin varsayılan hâli de büyük ihtimalle yanlıştır. | "büyük ihtimalle" ile verilen tasarım yargısı. | uygun |
| 49dca576 | başlık | 13.6 Big-Three | Hafif: Big-Three burada tanımlanan bir terim ama terim_sozlugu.md'de satırı yok ("çevrilmedi" olarak da). | biçim |

## 13.7 Taşıma

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-07-tasima.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ecab8bbf | cümle | Kaynağı artık kullanılmayacak bir nesneden (örneğin geçici bir nesneden) kopyalamak yerine kaynağını **devralmak** daha ucuzdur. | [container.reqmts]: kapların taşıyan kurucusu std::array dışında sabit, kopyalama doğrusal karmaşıklıkta. Cümle kaynağı devralmayla sınırlı. | doğru |
| a392e1c4 | cümle | Buna **taşıma** *(move)* denir. | Terim İngilizcesiyle tanıtılmış. | uygun |
| 53397b90 | kod | 9 satır, ilki: `class Yazi {` | Hafif: 13.5'in kopyalayan kurucusuyla birlikte okununca bozuluyor. Taşıma other.p'yi nullptr bırakıyor; kaynağı devralınmış Yazi kopyalanınca 13.5'teki std::strlen(other.p) boş göstericiyle çağrılıyor, tanımsız davranış (test: ASan SEGV, C++20/23). Metin nesnenin "geçerli bir durumda" bırakıldığını söylüyor, oysa Big-Five için iki parçayı birleştiren okurun sınıfında p'nin boş olmaması koşulu bozuluyor. Kod tek başına doğru. | sorun |
| b3094f78 | cümle | `noexcept`, fonksiyonun hata göndermeyeceğini (Kısım 18) bildirir; taşımadaki önemi Cilt II, Kısım 13.2'dedir. | noexcept bölümü doğru ([except.spec]/1), ama taşımadaki önemi Cilt II 13.2'de anlatılmıyor; konu Cilt II 2.6 "noexcept ve taşıma"dadır (Cilt I 18.8 ve 13.99 da oraya gönderiyor). | biçim |
| 0bb2b3ae | cümle | Taşıyan fonksiyonun iki görevi vardır ve ikisi de zorunludur (taşıyan atama fonksiyonu ayrıca hedef nesnenin eski kaynağını sızdırmaz: ya serbest bırakır ya da kaynağı devralınmış nesneye verir): kaynağı almak, ve kaynağı devralınmış nesneyi geçerli bir durumda, en azından **sonlandırıcı işlevi güvenle çalışabilecek** ve yeniden atanabilecek biçimde bırakmak (Kısım 2.4.7). | Kullanıcı sınıfı için tasarım kuralı; standart bunu yalnızca kütüphane türleri için söyler ([lib.types.movedfrom]/1) ve kütüphaneye verilen türden ister ([utility.arg.requirements], MoveConstructible notu). Çift serbest bırakma gerekçesi [basic.stc]/4. Parantezdeki iki seçenek (serbest bırakma ya da takas) doğru. | doğru |
| d35eda32 | cümle | İkincisini ihmal ederseniz aynı belleği iki kez serbest bırakırsınız; bu tanımsız davranıştır. | [basic.stc]/4; [expr.delete]/2. | doğru |
| 2f6c401b | cümle | İki adımı tek ifadede birleştiren `std::exchange` Cilt II, Kısım 2.9'da anlatılır. | Cilt II 2.9; [utility.exchange] tanımıyla uyumlu: eski değeri döndürüp yenisini atar. | doğru |
| 9d0ab15c | cümle | Kopyalama ya da taşıma fonksiyonlarından biri çağrılacaksa (aynı türden bir PR-Value'dan ilk değer verilirken hiçbiri çağrılmaz, Kısım 13.3), taşıyan fonksiyonlar, argüman `const` olmayan bir R-Value olduğunda seçilir (`const` bir R-Value'da kopyalayan fonksiyon seçilir, Kısım 13.12). | [over.ics.rank]/3.2.3; [over.ics.ref]/3; [dcl.init.ref]; PR-Value [dcl.init.general]/16.6.1. Test: const nesnede std::move "copy". | doğru |
| 007fbb0e | cümle | Bir L-Value'yu taşıtmak istiyorsanız `std::move` ile işaretlersiniz (Kısım 2.4.7). | [forward]: std::move X-Value'ya static_cast; const koşulu önceki cümlede. | doğru |
| 2a1e1855 | cümle | **Taşıyan fonksiyon hiç bildirilmemişse kopyalayan fonksiyon çağrılır** (Kısım 13.8; tam tablo Cilt II, Kısım 2.2). | [class.copy.ctor]/8 ve Note 3; [over.ics.ref]/3. Test: CO türünde "CO copy". | doğru |
| ef28a4b4 | cümle | Taşıma bir iyileştirmedir; yokluğunda, kopyalayan fonksiyon kullanılabiliyorsa program yanlış çalışmaz, en fazla daha yavaş çalışır (kopyalayan fonksiyon da silinmişse çağrı sentaks hatasıdır). | Hafif: "kopyalayan fonksiyon kullanılabiliyorsa program yanlış çalışmaz" koşulu yetersiz; kopyalamanın doğru da olması gerekir. 13.5'teki Yazi'de taşıyan bildirilmez ama örtülü kopyalayan kullanılabilir ([class.copy.ctor]/6, /8): Yazi b = std::move(a); sığ kopyalar ve çift serbest bırakır (test: ASan double-free). | eksik |
| 00f0c1a6 | cümle | Taşıyan fonksiyon silinmiş (`= delete`, Kısım 13.10) olarak bildirilmişse ise çağrı sentaks hatasıdır. | [dcl.fct.def.delete]/2; [over.match]. Örtülü ya da = default ile silinmiş taşıma yok sayılır ([class.copy.ctor]/10 Note 4), cümle "= delete bildirilmişse" diyerek onu dışarıda bırakıyor. Test: return mx; de hata, C++20/23. | doğru |
| e38c2efc | atıf | Cilt I, Kısım 18 | noexcept 18.8'de. | uygun |
| 4ad4e5b9 | atıf | Cilt II, Kısım 13.2 | Yanlış başlık: Cilt II 13.2 "noexcept belirteci ve operatörü" taşımadan hiç söz etmiyor. noexcept'in taşımadaki rolü Cilt II 2.6'da; Cilt I 18.8 aynı konu için 2.6'ya gönderiyor. | sorun |
| 5bd7c008 | atıf | Cilt I, Kısım 2.4.7 | 2.4.7: std::move ve kaynağı devralınmış nesne. | uygun |
| 732fc855 | atıf | Cilt II, Kısım 2.9 | Cilt II 2.9: std::exchange, taşımanın iki adımı. | uygun |
| f315d301 | atıf | Cilt I, Kısım 13.3 | 13.3: PR-Value'da hiçbiri çağrılmaz. | uygun |
| 7eaaa328 | atıf | Cilt I, Kısım 13.12 | 13.12: const dönüş değerinde kopyalayan atama. | uygun |
| ed7eb01b | atıf | Cilt I, Kısım 13.8 | 13.8: birini bildirmek ötekilerin yazılmasını engeller. | uygun |
| 0a553a75 | atıf | Cilt II, Kısım 2.2 | Cilt II 2.2: tam tablo. | uygun |
| 2eb21f44 | atıf | Cilt I, Kısım 13.10 | 13.10: = delete. | uygun |
| f0aec9ae | başlık | 13.7 Taşıma | Hafif: "taşıma (move)" burada terim olarak tanıtılıyor ama terim_sozlugu.md'de satırı yok (yalnızca move constructor, move assignment operator, move-only var). | biçim |

## 13.8 Big-Five

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-08-big-five.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bb5b9468 | cümle | Taşıma fonksiyonlarıyla birlikte kural beşe çıkar: | Bağlantı cümlesi. | uygun |
| c1864649 | cümle | **Big-Five:** Sonlandırıcı işlev, kopyalayan kurucu, kopyalayan atama, taşıyan kurucu ve taşıyan atama fonksiyonlarından **birini** yazmanız gerekiyorsa, **beşini birden** yazmanız gerekiyordur. | Hafif: Big-Three "muhtemelen" derken burada "beşini birden yazmanız gerekiyordur" kesin. Taşıyanları yazmamak geçerli bir tasarımdır: kopyalayan devreye girer ([class.copy.ctor]/8 Note 3, 13.7). 13.10'un ve Cilt II 2.3'ün kopyalanamaz sınıfı da yalnızca iki fonksiyon bildiriyor; kural bunlarla çelişir görünüyor. | eksik |
| 8e34a042 | cümle | Bunun teknik bir sebebi de vardır: bu fonksiyonlardan birini bildirmek, diğerlerinin bir kısmının derleyici tarafından yazılmasını engeller. | Beşinin her biri için: [class.copy.ctor]/6, /8; [class.copy.assign]/2, /4 (taşıma bildirilmez ya da kopyalama silinir). is_*_constructible testleri uyuşuyor. | doğru |
| d201c02b | cümle | Hangi bildirimin neyi engellediği Cilt II, Kısım 2.2'deki tabloda. | Cilt II 2.2'deki tabloya yönlendirme; tablo orada. | uygun |
| daff9da5 | atıf | Cilt II, Kısım 2.2 | Cilt II 2.2: bildirim baskılama tablosu. | uygun |
| 494a3e38 | başlık | 13.8 Big-Five | Hafif: Big-Five tanımlanan bir terim (ilk geçişi 12.9, ileri atıflı) ama terim_sozlugu.md'de satırı yok. | biçim |

## 13.9 Rule of Zero

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-09-rule-of-zero.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2dc6b61c | cümle | Big-Five'ın doğru okunuşu "beşini de yaz" değil, **"hiçbirini yazmak zorunda kalmayacak şekilde tasarla"**dır. | Tasarım tavsiyesi. | uygun |
| 17a6315a | cümle | Kaynağı doğrudan tutmak yerine, kaynağı zaten doğru yöneten bir sınıfa devredin: | Tasarım tavsiyesi. | uygun |
| cafcb2ee | kod | 3 satır, ilki: `class Yazi {` | Anlatılanı gösteriyor; altı fonksiyon da kullanılabilir (static_assert, C++20/23). | uygun |
| 7c57bd5e | cümle | Bu sınıf için altı fonksiyonun hiçbirini yazmanıza gerek yoktur. | [special]/1; [class.copy.ctor]/6, /8; [class.copy.assign]/2, /4; test. | doğru |
| 7f1b0f9d | cümle | Derleyicinin yazdığı hepsi doğru çalışır, çünkü `std::string`'in kendi fonksiyonları doğru çalışır. | [class.copy.ctor]/14, [class.copy.assign]/12, [class.dtor]: üyenin kendi fonksiyonları çağrılır. | doğru |
| 5cef1f4b | cümle | **Rule of Zero:** Kaynak yönetimini `std::string`, `std::vector`, `std::unique_ptr`, `std::shared_ptr` (Kısım 25) gibi bunun için yazılmış sınıflara bırakın; kopyalama ve taşıma fonksiyonlarını ve sonlandırıcı işlevi yazmayın (türemiş sınıf nesneleri taban sınıf göstericisiyle siliniyorsa sanal sonlandırıcı için Kısım 17.7). | Tasarım kuralı; sanal sonlandırıcı istisnası ve atfı verilmiş. std::unique_ptr elemanı kopyalamayı siler, tavsiyeyle çelişmez. | uygun |
| 30f95503 | cümle | Pratikte yazdığınız sınıfların ezici çoğunluğu bu kurala uyar. | Deneyime dayanan değerlendirme. | uygun |
| 784b1445 | cümle | Big-Five'a ihtiyaç duyduğunuz yer, o kaynak yöneten sınıfların kendisini yazdığınız yerdir. | Değerlendirme. | uygun |
| a91bacde | atıf | Cilt I, Kısım 25 | Kısım 25: akıllı göstericiler. | uygun |
| 8f3d00b3 | atıf | Cilt I, Kısım 17.7 | 17.7: sanal sonlandırıcı işlev. | uygun |
| 8f536943 | başlık | 13.9 Rule of Zero | Hafif: Rule of Zero tanımlanan bir terim (17.11, 18.6, 21.3 de kullanıyor) ama terim_sozlugu.md'de satırı yok. | biçim |

## 13.10 `= default` ve `= delete`

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-10-default-ve-delete.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d167ad96 | cümle | Derleyicinin yazacağı hâli açıkça istemek için `= default` kullanılır: | [dcl.fct.def.default]/1, /5. Derleyicinin hâli silinmişse = default de silinmiş olur. | doğru |
| c02618e7 | kod | 5 satır, ilki: `class Myclass {` | Geçerli, anlatılanı gösteriyor. Not: ~Myclass() = default; da kullanıcı bildirimidir, taşıyanları bastırır (13.8, Cilt II 2.2). | uygun |
| cd15e868 | cümle | Bir fonksiyonun **hiç olmamasını** istiyorsanız `= delete` kullanılır. | = delete fonksiyonu yok etmez: silinmiş fonksiyon bildirilmiştir, overload resolution'a katılır ve seçilirse program geçersizdir ([dcl.fct.def.delete]/1–2). "Hiç olmaması" bildirilmemiş olmaktır; test: f(int) = delete varken m.f(1) hata, o bildirim yokken n.f(1) f(double)'a gider. Cilt II 2.1 "Not Declared ile Deleted aynı şey değildir" diyerek bu cümleyi geri alıyor; 13.7 de ikisini ayırıyor. | düzeltilmeli |
| 632a3df5 | cümle | Silinmiş bir fonksiyonu çağırmak sentaks hatasıdır: | [dcl.fct.def.delete]/2; kural çağrı dışındaki her anmayı da kapsar, cümle yanlış değil. | doğru |
| 44bfbe7d | kod | 5 satır, ilki: `class Myclass {` | Geçerli; yorum doğru. Bu hâliyle sınıf taşınamaz ve varsayılan kurucusu da yoktur (static_assert), ikisi de 13.2, 13.7, 13.8'den çıkar. | uygun |
| 1d9ab32d | cümle | Bu, kopyalanmaması gereken türleri ifade etmenin doğru yoludur. | [dcl.fct.def.delete]/3 Example 3 (kopyalanamaz sınıf). Taşımanın da kapandığı 13.7–13.8 ve Cilt II 2.3'te. | doğru |
| eac8cdd4 | cümle | Eskiden aynı iş, fonksiyonları `private` bölüme tanımsız olarak bildirerek yapılırdı; artık gerekmiyor. | = delete C++11 ile geldi (N3337 [dcl.fct.def.delete]); önceki yöntem erişim ve tanımsız bildirimle aynı amacı görüyordu. | doğru |
| e638d2cf | başlık | 13.10 `= default` ve `= delete` | Anahtar sözcükler kod yazımıyla. | uygun |

## 13.11 Sık yapılan hatalar

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-11-sik-yapilan-hatalar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 179ebcfc | cümle | **Kopyalama fonksiyonlarında bir elemanı atlamak.** Kopyalayan kurucu işlevin ilk değer verme listesinde atladığınız eleman kopyalanmaz; Kısım 12.10'daki kurala göre ilk değer alır (yerleşik türlerde belirsiz değerle kalabilir). | [class.base.init]/9; [dcl.init.general]/7.3; [basic.indet]/1. | doğru |
| b9f463ef | cümle | Kopyalayan atama fonksiyonunda atladığınız eleman ise **eski değerinde** kalır. | Kullanıcının yazdığı atamada anılmayan elemana dokunulmaz; [class.copy.assign]/12 yalnızca örtülü tanımlanan için. | doğru |
| 6436c823 | cümle | İkisi de geçerli koddur (kopyalayan kurucuda, eleman Kısım 12.10'daki kurala göre ilk değer alabiliyorsa) ve standart bir tanı istemez; program sessizce yanlış çalışır. | [class.base.init]/9; [intro.compliance.general]/2 (geçerli programda tanı gerekmez). Kurucudaki koşul parantezde verilmiş. | doğru |
| 5ee03641 | cümle | Belirsiz değerli bir `int` elemanı okumak ise tanımsız davranıştır. | [basic.indet]/2 (N4861, N4950); istisnalar yalnızca unsigned karakter türleri ve std::byte. | doğru |
| 9d00d744 | cümle | ***Self-assignment*'ı düşünmemek.** | Terim sözlükte (çevrilmedi, 13.11). | uygun |
| f86705c9 | cümle | Kaynak yöneten bir sınıfta kopyalayan atama fonksiyonu, önce eski kaynağı serbest bırakıp sonra yenisini kopyalıyorsa, `a = a;` durumunda kendi kaynağını serbest bırakıp ardından serbest bırakılmış bellekten kopyalamaya çalışır; bu tanımsız davranıştır. | [basic.stc]/4: geçersiz gösterici değeriyle dolaylı erişim tanımsız. | doğru |
| 1cf4be25 | cümle | **Taşıyan fonksiyonda kaynağı devralınmış nesneyi kaynağın sahibi olarak bırakmak.** Kısım 13.7'de anlatıldı; çift serbest bırakmaya yol açar. | [basic.stc]/4; [expr.delete]/2; 13.7 ile uyumlu. | doğru |
| c453acde | cümle | **Big-Five'ı ezberleyip Rule of Zero'yu atlamak.** Beş fonksiyonu doğru yazabiliyor olmak, onları yazmanız gerektiği anlamına gelmez. | Tavsiye. | uygun |
| c4780a8c | atıf | Cilt I, Kısım 12.10 | 12.10: listede yer almayan elemanın ilk değeri. | uygun |
| 69aafcd8 | atıf | Cilt I, Kısım 13.7 | 13.7: ikinci görev. | uygun |
| b22e8f08 | başlık | 13.11 Sık yapılan hatalar | Terimler uyumlu. | uygun |

## 13.12 Değer döndürmekten çekinmeyin

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-12-deger-dondurmekten-cekinmeyin.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3b03a6ae | cümle | Sınıf türünden değer döndüren bir fonksiyon yazdığınızda, "burada bir kopyalama oluyor, optimize etmeliyim" diye düşünmeyin. | Hafif: "sınıf türünden değer döndüren bir fonksiyon" genel söyleniyor, ama bölüm yalnızca PR-Value, yerel nesne ve parametreyi ele alıyor. Veri elemanı, global ya da static nesne döndürülürken kopya gerçekten oluşur ([class.copy.elision]/1.1 dışında; 13.3'ün 2. örneği, Cilt II 3.5; test: getter "copy"). Bu durum anılmadığından okur değer döndüren her fonksiyonda kopya olmadığını sanabilir. | eksik |
| 1323f75b | cümle | Döndürülen ifade aynı türden bir PR-Value ise standart, C++17'den beri kopyalayan ya da taşıyan kurucu işlevin çağrılmamasını zorunlu kılar; dönüş değerinden yeni bir nesneye ilk değer verildiğinde de (`Myclass y = foo();`) kopya ya da taşıma olmaz. | [dcl.init.general]/16.6.1, [stmt.return]/2; C++17: P0135R1. [class.temporary]/3 trivial türlerde ek geçici nesneye izin verir (Cilt II 3.3); kullanıcının gözleyeceği bir kurucu çağrısı yok. Test: silinmiş kopya ve taşımayla derleniyor. | doğru |
| 6142810c | cümle | Fonksiyon gövdesinde tanımlanmış, dönüş türüyle aynı türden yerel (`static` olmayan) bir nesne döndürüldüğünde ise kopyalamanın elenmesine izin verir ama bunu zorunlu kılmaz; elenmezse önce taşıma denenir; taşıyan fonksiyon yoksa nesne kopyalanır (Kısım 13.7). | [class.copy.elision]/1.1; N4861 [class.copy.elision]/3; N4950 [expr.prim.id.unqual]/4, [class.copy.ctor]/8 Note 3. Test: elemesiz "move", taşımasız "CO copy". | doğru |
| 9801f07b | cümle | Değerle alınmış bir parametre döndürüldüğünde eleme olmaz, ama yine önce taşıma denenir. | [class.copy.elision]/1.1 parametreyi dışlar; örtülü taşıma parametreyi kapsar (N4861 [class.copy.elision]/3, N4950 [expr.prim.id.unqual]/4.1). Test: "move". | doğru |
| 566815ad | cümle | Doğrusu budur: | Bağlantı cümlesi. | uygun |
| c25ac7c5 | kod | 5 satır, ilki: `Myclass foo()` | Geçerli; NRVO'ya uygun, yorumu doğru. | uygun |
| 1a64f338 | cümle | Üç yaygın "iyileştirme" girişimi vardır ve üçü de zarar verir. | Üç madde de aşağıda. | uygun |
| 302881a8 | cümle | **`return std::move(mx);` yazmayın.** `std::move` eklediğiniz anda kopyalamanın elenmesi mümkün olmaz ve taşıyan kurucu işlev çağrılır. | [class.copy.elision]/1.1: ifade nesnenin adı olmalı; std::move çağrısı değil. CWG 2930 bunu değiştirmiyor. Test: "move". | doğru |
| 798abd59 | cümle | Taşımak çoğu zaman kopyalamaktan ucuzdur, ama **hiçbir şey yapmamak** ikisinden de ucuzdur. | "Çoğu zaman" ile verilmiş maliyet değerlendirmesi. | uygun |
| 85df0607 | cümle | `return mx;` yazdığınızda nesne zaten gerekirse taşınır. | N4861 [class.copy.elision]/3; N4950 [expr.prim.id.unqual]/4.1; test. | doğru |
| c24af9b8 | cümle | **Geri dönüş türünü `const` yapmayın.** | Tavsiye; gerekçesi izleyen cümlede. | uygun |
| 6f3c28fe | kod | 1 satır, ilki: `const Myclass foo();     // yapmayın` | Geçerli bildirim, kötü örnek olarak işaretli. | uygun |
| 3f0ca253 | cümle | `const` bir dönüş değerinden taşıma yapılamaz: `x = foo();` gibi bir atamada taşıyan atama fonksiyonu yerine kopyalayan atama fonksiyonu çağrılır. | Sınıf türünde PR-Value const'u korur ([expr.type]/2); const R-Value T&&'ye bağlanmaz ([dcl.init.ref], [over.ics.ref]/3). Test: "copy=". | doğru |
| 8e31fde3 | cümle | Değeri korumaya çalışırken performansı kaybedersiniz. | Önceki cümlenin sonucu. | uygun |
| 60ed6936 | cümle | **Referans döndürme kurnazlığına başvurmayın.** Yerel (`static` olmayan) bir nesneye referans döndürürseniz nesne fonksiyon bitince yok olur; döndürülen referansı kullanmak tanımsız davranıştır. | [basic.stc.auto]/1; [basic.life]/7. C++23'te (P2266R3; [expr.prim.id.unqual]/4, [diff.cpp20.expr]/1) yerel nesnenin adını Myclass& ile döndürmek ayrıca sentaks hatası (test: iki derleyici); const Myclass& hâlâ derlenir ve cümle onun için geçerli. Cümle derlendiğini söylemediğinden yanıltmıyor. | doğru |
| e2cf4428 | cümle | Kopyalamadan kaçınmak için bu yola girmeyin, zaten kaçınmanız gereken bir kopyalama yok. | Bağlam yerel nesne döndürme; tavsiye. | uygun |
| dc32e7f6 | cümle | İlk iki kuralın nedeni Cilt II, Kısım 3.5'te. | Cilt II 3.5 iki kuralın sebebini anlatıyor. | uygun |
| 7d92e01b | atıf | Cilt I, Kısım 13.7 | 13.7: taşıyan yoksa kopyalayan çağrılır. | uygun |
| 4c9a4cf6 | atıf | Cilt II, Kısım 3.5 | Cilt II 3.5: std::move ve const T. | uygun |
| 910f61a6 | başlık | 13.12 Değer döndürmekten çekinmeyin | Terimler uyumlu. | uygun |

## Geçiş (13.99)

`cilt-1-temel/kisim-13-ozel-uye-fonksiyonlar/13-99-cilt-ii-ye-gecis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ae5ba5f5 | cümle | **Cilt II'ye geçiş** Bildirimlerin birbirini nasıl bastırdığı, kaynağı devralınmış nesnenin garantileri, `noexcept`'in taşımadaki belirleyici rolü ve taşımanın sessizce devre dışı kaldığı iki senaryo için: **Cilt II, Kısım 2.** | Cilt II 2.2, 2.5, 2.6 ve 2.7 sırasıyla bu konuları anlatıyor. | uygun |
| f6fcaa0b | cümle | 13.12'deki kuralların nedeni ve kopyalamanın hiç yapılmadığı durumlar için: **Cilt II, Kısım 3.** | Hafif: Eski tablonun bulgusu (2026-11, Kısım 13, İşlem). 13.12'de üç kural var; Cilt II 3.5 yalnızca ilk ikisinin nedenini anlatıyor (13.12'nin kendisi de "İlk iki kuralın nedeni Cilt II, Kısım 3.5'te" diyor). Yerel nesneye referans döndürmek Cilt II Kısım 3'te yok. | sorun |
| 3aa353f7 | atıf | Cilt II, Kısım 2 | Cilt II Kısım 2 — Taşıma Semantiği ve Bildirim Kuralları. | uygun |
| f8b70fee | atıf | Cilt II, Kısım 3 | Cilt II Kısım 3 — Kopyalama Eliminasyonu. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — cd15e868: silinmiş fonksiyon yok sayılmaz, seçime katılır

```cpp
int f(double);
int g(double);
int g(int) = delete;

int dene()
{
    g(1);      // sentaks hatası
    return f(1);
}
```

### Test 2 — 10ffb908: sağ taraf R-Value ise taşıyan atama seçilir

```cpp
struct S {
    int* sonuc;
    constexpr S& operator=(const S& s) { *s.sonuc = 1; return *this; }
    constexpr S& operator=(S&& s) { *s.sonuc = 2; return *this; }
};

constexpr int dene()
{
    int n = 0;
    S a{&n};
    a = S{&n};
    return n;
}
static_assert(dene() == 2);
```

53397b90 ve ef28a4b4 çalışma anında ortaya çıkar, bu yüzden blok olarak yazılmadı. 53397b90
elle denendi: 13.5'in kopyalayan kurucusu ve 13.7'nin taşıyan kurucusu tek sınıfta
birleştirilip kaynağı devralınmış nesne kopyalandı; bellek denetimi `std::strlen(nullptr)`
çağrısını yakaladı.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 2a1e1855 | **Taşıyan fonksiyon hiç bildirilmemişse kopyalayan fonksiyon çağrılır** (Kısım 13.8; tam tablo Cilt II, Kısım 2.2). |  doğru |
| 6142810c | Fonksiyon gövdesinde tanımlanmış, dönüş türüyle aynı türden yerel (`static` olmayan) bir nesne döndürüldüğünde ise kopyalamanın elenmesine izin verir ama bunu zorunlu kılmaz; elenmezse önce taşıma denenir; taşıyan fonksiyon yoksa nesne kopyalanır (Kısım 13.7). |  doğru |
| 302881a8 | **`return std::move(mx);` yazmayın.** `std::move` eklediğiniz anda kopyalamanın elenmesi mümkün olmaz ve taşıyan kurucu işlev çağrılır. |  doğru |
| 632a3df5 | Silinmiş bir fonksiyonu çağırmak sentaks hatasıdır: |  doğru |
| 2f6c401b | İki adımı tek ifadede birleştiren `std::exchange` Cilt II, Kısım 2.9'da anlatılır. |  doğru |
| 007fbb0e | Bir L-Value'yu taşıtmak istiyorsanız `std::move` ile işaretlersiniz (Kısım 2.4.7). |  doğru |
| 652cb9a6 | Bazı durumlarda örtülü bildirilen fonksiyon silinmiş (Kısım 13.10) sayılır; örneğin referans ya da `const` veri elemanı olan bir sınıfın kopyalayan atama fonksiyonu. |  doğru |
| 7dc00c9d | Ölçüt tektir: **nesne o anda hayata mı geliyor, yoksa zaten hayatta mı?** |  doğru |
| 004fb70e | Fonksiyon: Taşıyan kurucu işlev; Ne zaman devreye girer: Kaynağı devralınacak bir nesneden hayata gelirken |  doğru |
| 60ed6936 | **Referans döndürme kurnazlığına başvurmayın.** Yerel (`static` olmayan) bir nesneye referans döndürürseniz nesne fonksiyon bitince yok olur; döndürülen referansı kullanmak tanımsız davranıştır. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-13.md`'deki 23 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 2 ayrılık çıktı. 5 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski sorun duruyordu**, f6fcaa0b ("İşlem" paragrafı; eski denetim haklı): Eski panel, Cilt II
  3'e giden atfın 13.12'deki üç kuralın yalnızca ilk ikisini kapsadığını buldu; 13.12 "İlk iki
  kuralın nedeni Cilt II, Kısım 3.5'te" diye düzeltildi, ama 13.99 geçiş kutusu hâlâ "13.12'deki
  kuralların nedeni … Cilt II, Kısım 3" diyor. Yeni liste bu cümleye "uygun" demiş. Hafif: üçüncü
  kuralın (yerel nesneye referans döndürmek) nedeni Cilt II Kısım 3'te yok.
- **İki denetim çelişiyor**, cd15e868 (satır 16; yeni denetim haklı): Eski tablo 13.10'u (başlık
  paragrafı ve satır 16) bütünüyle doğru saymış, dosya değişmemişti. Yeni liste aynı bölümdeki
  "Bir fonksiyonun hiç olmamasını istiyorsanız = delete kullanılır" cümlesine düzeltilmeli demiş:
  silinmiş fonksiyon vardır, overload resolution'a katılır. Satır 16'da açıkça yazılan kural
  (silinmiş fonksiyonu çağırmak sentaks hatasıdır) iki denetimde de doğru.

## Akıcılık notları
