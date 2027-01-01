# Değişiklik kaydı

## Sürüm 1.4 — Ocak 2027

### Bakım

- `BAKIM.md`'ye "Doğruluk taraması" bölümü eklendi (kullanıcı kararı, 2026-12-25): check-list
  yönteminin temel kuralları. Denetçinin yönergesi `tarama/denetim-yonergesi.md`'de.
- Aşama 5'e bitirme planı yazıldı (kullanıcı onayı, 2026-12-25): kitabın tamamı bir
  check-list ile baştan denetlenecek. Aylık sekiz kısımlık tarama durdu.
- Tam denetimin işaretleme geçişi bitti: iki cildin bütün kısımları, ön metinler ve cilt geçişleri
  check-list ile denetlendi. 8.330 maddenin 598'inde sorun bulundu, 17'si yanlış cümleydi.
- Düzeltme geçişi bitti (2027-01-01): 598 maddenin hepsi düzeltildi ya da gerekçesiyle kapatıldı
  (bkz. "Düzeltmeler"). Metinler hakem panelinden geçti; değişen maddeler bağımsız olarak yeniden
  denetlendi.
- Tam denetimde baştan sona okunan ama değişmesi gerekmeyen dosyaların `son_kontrol` alanı denetimin
  ayına (2026-12) çekildi.
- `kapsam.md`, terim sözlüğü ve başvuru tabloları kitabın bugünkü metniyle karşılaştırıldı; 160
  bulgu `tarama/kapsam-sozluk-denetimi.md`'de. Üç dosya da buna göre güncellendi.
- Standart ufku kuralı netleşti (kullanıcı kararı, 2026-12-25): C++23'ten sonraki bir kusur raporu
  yalnızca kitaptaki cümle derlenen kodla çelişiyorsa işlenir; kusur raporu sayılmamış kütüphane
  düzeltmeleri işlenmez. Sekiz madde bu kararla kapatıldı.
- **Standart Notu — C++23** kutusu artık yalnızca özelliğin asıl anlatıldığı yerde aranır; geçerken
  anıldığı yerde atıf yeter (kullanıcı kararı, 2026-12-25).
- `tarama/duzeltme-sorulari.md`: düzeltmeden önce kullanıcıya sorulan kapsam, eksik konu ve terim
  soruları; hepsi 2026-12-25'te karara bağlandı.

### Düzeltmeler

- Cilt I (Kısım 0–32): tam denetimin bulduğu 297 madde ele alındı. Metin, on parça hâlinde AI
  hakem panelinden geçti; değişen maddeler ayrıca bağımsız olarak yeniden denetlendi. Dayanaklar
  `tarama/tam-denetim/` listelerinde. Okuru en çok ilgilendirenler:
  - 8.6: `int&` döndüren fonksiyonda `return x;` (yerel `x`) C++23'te sentaks hatasıdır; kod ve
    anlatım iki standartta da doğru.
  - 8.3: aralık tabanlı `for`'daki geçici nesnelerin ömrü C++23'te uzuyor (Standart Notu kutusu).
    26.4: alan genişliğini hangi işlemlerin kullanıp sıfırladığı.
  - 2.4: C++23'te `return` deyimindeki yerel nesne ifadesinin değer kategorisi.
  - 2.7, 7.4, 11.1: tek tanım kuralının ve `inline`'ın koşulları; modüllerin farkı.
  - 9.2, 9.7: imzanın tam tanımı; overload seçiminde nesne argümanı ve ek ölçütler.
  - 12.6, 12.7: C++23'ün açık nesne parametresi `this` ve `const` anlatımını nasıl etkiliyor.
  - 14.3: yer değiştirmiş `operator==` biçiminin denenmediği durum.
  - 17.10: kurucu ve sonlandırıcı işlevden saf sanal çağrı; varsayılan argümanın statik türe
    bağlanması.
  - 21.5: bağlı liste örneği düğümleri siliyor ve *composition* örneği sayılmıyor.
  - 23.5, 23.13–23.15, 23.17, 23.25: kapların ortak işlemleri, geçersizleşme güvencesini bozan
    işlemler, `std::vector<bool>`'un referans türleri, NaN'lı çiftlerin karşılaştırılması.
  - 25.5: varsayılan silicinin dizilere ve `new` ile oluşturulmamış nesnelere neden uymadığı.
  - 27.2: yarış koşulu ile data race'in farkı.
  - 31.1: `[[maybe_unused]]` etikete, `[[deprecated]]` *concept*'e de yazılabilir.
- Cilt I: terimlerin çoğu artık ilk anlatıldıkları yerde İngilizceleriyle tanıtılıyor. Terim
  sözlüğüne yeni terimler eklendi, yer sütunu düzeltilen metne göre güncellendi.
- Cilt II (Kısım 1–19): tam denetimin bulduğu 289 madde ele alındı; düzen Cilt I'dekiyle aynı. Okuru
  en çok ilgilendirenler:
  - 1.1, 1.2: bit alanının adresi, `void` ifadeler, koşul operatörünün koşulları; *forwarding
    reference*'ın ölçütü ve PR-Value'nun X-Value olarak iletilmesi.
  - 2.7, 3.3, 3.4: taşımanın ve NRVO'nun gerçek koşulları; küme parantezli ilk değer vermenin farkı.
  - 4.2: `extern template`; 4.7: bileşik türlerde CTAD; 4.8: `std::void_t`; 4.16: `requires` cümlesi
    olan `friend`.
  - 5.4, 5.6: seçilmeyen dalda nelerin denetlendiği ve oradaki `return`'lerin tür çıkarımına
    katılmadığı; `static_assert(false)`'ın C++23'teki davranışı (Standart Notu kutusu).
  - 6.9: kısıtlı çok biçimlilik, ders notlarındaki gibi `private` kalıtım ve `friend` ile anlatılıyor
    (kullanıcı kararı, 2027-01-01). 6.12: kırılgan taban sınıf örneği söylenen hatayı gerçekten veriyor.
  - 8.2: ranges'ın temel araçları; 8.1, 8.7, 8.11: eski algoritmaların ara kap gerektirmediği durumlar.
  - 9.4: *coroutine* tutamacının ön koşulları; örnek sınıfın kopyalanması kapatıldı.
  - 10.3, 10.4: biçim alanlarının hangi türlerde geçerli olduğu; `L` seçeneğinin genel yerel ayara
    bağlı olması; C++23'te aralıkların biçimlenmesi.
  - 11.7: katı örtüşme kuralının izin verdiği türler. 12.1: C++23'ün `static` lambdası (Standart Notu
    kutusu).
  - 13.4, 13.5: hata nesnesi kopyalanamazsa ne olduğu; fonksiyon `try` bloğunda üyelere erişim.
  - 15.4, 15.8: koşulu kilitsiz yazmanın *data race* olması; atomik işlemlerin kilitsizliğinin garanti
    olmadığı. 15.5: `std::shared_future` eklendi.
  - 16.1: tür dönüştürme operatör fonksiyonunun hedef türü referans da olabilir. 16.4: `operator!=`
    bildirilmişse yeniden yazmanın ne zaman yapılmadığı; kesir örneği doğru karşılaştırıyor.
  - 17.1: hizalamalı ve boyutlu silme biçimleri; 17.4: hiçbir şey yapmayan *new handler* sonsuz döngü
    değil, tanımsız davranıştır; `std::get_new_handler` eklendi. 17.5, 17.6: yok edilme sırası ve geçici
    nesnelerin ömrü.
  - 18.1, 18.5: `constexpr`'in C++11'den C++23'e değişimi; tanımsız davranış kuralının iki istisnası.
- Cilt II'nin terimleri de tanıtıldıkları yerde İngilizceleriyle veriliyor. `std::bind`'ın argüman yeri
  *placeholder*, `std::format`'ın `{}` alanı *format specifier* diye anılıyor (kullanıcı kararı,
  2027-01-01); "yer tutucu" kullanılmıyor.
- Ön metinler, cilt geçişleri ve kısım geçişleri kitabın bugünkü içeriğine göre düzeltildi.
- "Başvuru Tabloları" listesine on iki tablo eklendi. "Terimler" bölümünün son sütunu artık "ilk geçtiği"
  değil "tanıtıldığı" yeri gösteriyor; sözlük kitabın metnine göre güncellendi.
- `kapsam.md`: 60 satırın yeri, durumu ya da notu kitaba göre düzeltildi.
- PDF: Cilt I 30.1'deki tabloda `x|y` kalıbı araya ters bölü girmiş hâliyle (`x\|y`) basılıyordu;
  düzeltildi.
- PDF: on dört tablonun sütun genişlikleri hücrelerinin uzunluğuna göre ayarlandı; kısım sonundaki
  çizgi artık yeni bir sayfada tek başına kalmıyor.

### Araçlar

- `araclar/denetim_listesi.py`: bir kısmın bütün cümlelerini, tablo satırlarını, kod
  bloklarını, kutularını ve atıflarını maddelere ayırıp `tarama/tam-denetim/` altında liste
  üretir. Kitaptaki cümle değişince yalnızca o maddenin işareti düşer. On bir yeni test.
- Kod denetimi Cilt I'in bloklarını C++23 ile de derliyor (kümülatif ilke). Üç yeni test. Takılan
  tek blok, Cilt I 8.6'daki `return x` örneği, düzeltildi; bekleyen blok kalmadı.
- Kod denetimi: tam denetim listelerindeki altı sınama kodu GitHub'daki eski derleyici sürümlerinde
  takılıyordu. Beşi gerekçeli derleyici farkı olarak kaydedildi; altıncısı (aralıkların `std::format`
  ile biçimlenmesi, C++23) kütüphanede eksik parça olarak tanınıyor. Kitaptaki kodlar etkilenmedi.
- Atıf denetimi: alıntı kutusunda satır sonunda bölünen "(Cilt I, / Kısım 18.1)" gibi atıfların
  cildi artık doğru okunuyor. Bir yeni test.
- GitHub'daki kod denetiminin raporu yükleyen eylemi güncel sürüme geçti (`upload-artifact` v7).
- PDF kaynağı üretilirken tablodaki kodun `\|` yazımı `|` olarak geçiyor; ayırıcı çizgiyi
  `araclar/pdf/cizgi.lua` basıyor. Üç yeni test.

## Sürüm 1.3 — Aralık 2026

### Eklemeler

- Aşama 4 (okur tarafı): dört karar tablosu. Kaynakları ve test kodları
  `tarama/2026-12/cilt-1-karar-tablolari.md`'de. AI hakem panelinden geçti (beş tur).
  - Cilt I 4.2: `auto` kalıplarının verdiği türler.
  - Cilt I 8.7: fonksiyon parametresi değer mi, referans mı, gösterici mi olmalı.
  - Cilt I 23.4: ihtiyaca göre kap seçimi.
  - Cilt I 23.6: ekleme ve silmenin geçersiz kıldığı iteratörler, referanslar ve
    göstericiler; `std::deque`, `std::forward_list` ve sırasız birleşik kaplar da eklendi.
- Cilt I 23.8: `assign`'ın elemanları gösteren iteratörleri, göstericileri ve referansları
  geçersiz kılması ([sequence.reqmts]); `=` ile atamadan sonra eski iteratörlere
  güvenilmemesi öğüdü. Aynı panel çalışmasında geçti.
- PDF'in sonuna "Başvuru Tabloları" bölümü: kitaptaki 22 karar ve başvuru tablosunun
  bağlantılı listesi (`basvuru_tablolari.md`). Leanpub içindekiler listesine de eklendi.
- Aşama 4: kitabın ilk beş şekli. Kaynakları ve test kodları
  `tarama/2026-12/cilt-1-diyagramlar.md` ve `cilt-2-diyagramlar.md`'de. AI hakem
  panelinden geçti (iki tur).
  - Cilt I 23.8: `std::vector` yeniden yer ayırınca eski iteratörün geçersizleşmesi.
  - Cilt I 25.3: iki `std::shared_ptr`, nesne ve ortak kontrol bloğu.
  - Cilt II 1.1.1: GL-Value ve R-Value kümelerinin X-Value'da kesişmesi.
  - Cilt II 6.1: sanal çağrının `vptr` üzerinden izlediği yol; yeni kod örneğiyle.
  - Cilt II 6.11: sanal kalıtım olmadan iki, sanal kalıtımla bir taban alt nesnesi.
- Şekillerin kaynağı `diyagramlar/` klasöründeki SVG dosyalarıdır; `derle.py` PDF için
  TikZ'e çevirir (`araclar/svg_tikz.py`) ve eksik, kullanılmayan ya da alternatif metni
  olmayan şekli bildirir.

### Düzeltmeler

- "Sarkan referans", "sarkan gösterici" ve "sarkar" yerine *dangling reference*, *dangling
  pointer*, *dangling iterator* ve "*dangling* hâle gelir" (kullanıcı kararı, 2026-12-25;
  ders notlarındaki kullanım böyle). Terim Cilt I 8.2'de tanıtılıyor. Cilt II 8.10'un
  başlığı "Dangling koruması" oldu. Terim sözlüğünde üç terim açıklamasıyla yer alıyor.
- Cilt I 8.7: parametre tablosunda `const T*` ve `T*` satırları netleşti; "verilmeyebilir"
  yerine "nesne olmayabilir (`nullptr` geçilebilir)".

### Araçlar

- Kod denetiminin atladığı 20 bloktan 18'i artık derleniyor: dokuzu bağlamla ya da
  olduğu gibi, dokuzu yeni `kod: satir-satir` işaretiyle (her satırı ayrı bir örnek olan
  bloklar tek tek denetlenir). `T x = /* ... */;` yer tutucusu da tanınıyor. Beş yeni
  test.
- macOS'ta Clang'a `-fexperimental-library` verilir; `std::osyncstream` ve paralel
  algoritma örnekleri böylece yerelde de derleniyor.

### Yol haritası

- Kısım sonu soruları listeden çıktı; gerekçesi YOL_HARITASI.md, "Aşama 4".

## Sürüm 1.2 — Aralık 2026

### Eklemeler

- Aşama 4 (okur tarafı):
  - PDF'in sonuna "Terimler" bölümü: terim sözlüğünün İngilizce → Türkçe ve Türkçe →
    İngilizce, alfabetik iki listesi. Çevrilmeyen terimler yalnızca birinci listede;
    başlık numaraları tıklanabilir. Leanpub içindekiler listesine de eklendi.
  - Okur bildirimleri için GitHub formu (`.github/ISSUE_TEMPLATE/`). Cilt I'in ön metni ve
    README forma yönlendiriyor.
- Aşama 3 (ders notlarında olup kitapta olmayan konular; envanter `kapsam.md`):
  - Cilt I 2.2: "İlk değer vermeli `if` ve `switch`" bölümü. Başlangıç deyimi, fazladan
    blokla tek farkla eşdeğerlik ([stmt.if]/3, [stmt.switch]/7), `else` dalında
    görünürlük, koşulda bildirimle fark; Standart Notu — C++17 (P0305R1). AI hakem
    panelinden geçti. Sözlüğe bir kayıt (başlangıç deyimi).
  - Cilt I 4.7: "Yapısal bağlama" bölümü (yeni). Dizi ve sınıf nesnesinin ayrıştırılması,
    üç ilk değer biçimi, gizli değişken ve `auto`/`auto&`/`const auto&`, isim sayısı ve
    `_`, veri elemanlarına bağlanma sırası ve ismin türü ([dcl.struct.bind]/1, /5;
    CWG2312), erişim koşulu; `std::pair`/`std::tuple` arayüzü adıyla anılıyor, mekanizması
    Cilt II'ye kaldı. AI hakem panelinden geçti. Sözlüğe bir kayıt (yapısal bağlama).
  - Cilt I 17.6: `final` (sanal işlevde ve sınıf tanımında; [class.virtual]/4,
    [class.pre]/5), `override` ile birlikte yazımı, yalnızca sanal işlevin sınıf içindeki
    bildiriminde yazılması ([class.mem]/14), özel anlamlı isimler ([lex.name]/2). AI hakem
    panelinden geçti. Sözlüğe bir kayıt (özel anlamlı isim).
  - Cilt I 18.4: standart hata sınıfları ağacı notlardaki derinliğe genişletildi
    (`std::domain_error`, `std::future_error`, `std::underflow_error`, `std::system_error`
    ve `std::ios_base::failure`, `std::bad_*` sınıfları); sınıfların ne zaman gönderildiği
    ve kitaptaki yerleri. Cilt I 18.10 (yeni): `std::terminate`'in çağrıldığı durumlar,
    varsayılan *terminate handler* ve `std::abort`, `std::set_terminate`, handler'ın geri
    dönmemesi, yakalanmayan hatada kaynakların bırakılmayabileceği. AI hakem panelinden
    geçti.
  - Cilt I 22.2: işlev şablonlarının yüklenmesi. Şablon ile şablon olmayan işlevin
    yüklenmesi ve dönüşümler eşitse şablon olmayanın seçilmesi ([over.match.best]/2.4),
    silinmiş şablonla `int` dışındaki türle çağrılamayan işlev, kısmi sıralama ve daha
    özel şablon ([temp.func.order], [temp.deduct.partial]; `T`/`T*`/`T**`/diziye
    referans), dizi argümanında çift anlamlılık, şablon başlığının imzaya girmesi
    ([defns.signature.templ]). Cilt I 22.3: varsayılan şablon argümanları (sınıf ve işlev
    şablonlarında; [temp.param]/12, /14, /15, [temp.arg]/4, [temp.deduct]/5), `<>` ve
    sınıf şablonu argüman çıkarımı, önceki parametreleri kullanan varsayılanlar. AI hakem
    panelinden geçti. Sözlüğe üç kayıt (varsayılan şablon argümanı, kısmi sıralama, daha
    özel).
  - Cilt I 22.4: sınıf şablonunun üye işlevlerinin sınıf dışında tanımlanması, sınıf
    kapsamında yalın şablon adının `Sayac<T>` anlamına gelmesi ([temp.local]/1,
    [basic.scope.class]/4); üye şablonlar ([temp.mem]/1), farklı şablon argümanlarıyla
    üretilmiş sınıflar arasında şablon atama işlevi, şablon atama işlevinin kopyalayan
    atama işlevi sayılmaması ([class.copy.assign]/1). AI hakem panelinden geçti. Sözlüğe
    bir kayıt (üye şablon).
  - Cilt I 20.2: `std::string::size_type` (tür eş ismi, `std::string` için `std::size_t`;
    [basic.string], [default.allocator]) ve karşılaştırma işlevleri: C++20'de yalnızca
    `operator==` ve `operator<=>` bildirilir, `!=`, sıralama operatörleri ve C yazısının
    solda olduğu karşılaştırmalar yeniden yazılır ([string.cmp], [over.match.oper]/3.4);
    karakterle karşılaştırma işlevi yoktur; `compare` üye işlevi ve bölüm karşılaştıran
    yüklemelerde `std::out_of_range` ([string.compare]). AI hakem panelinden geçti.
    Sözlüğe bir kayıt (C yazısı).
  - Cilt I 23.2: `std::begin`/`std::end` (kaplar ve C dizileri; [iterator.range]),
    `iterator`/`const_iterator` ve `cbegin`/`cend`; iteratör işlevleri `std::advance`,
    `std::next`, `std::prev`, `std::distance`, `std::iter_swap` (kategori koşulları, ön
    koşulların ihlali; [iterator.operations], [alg.swap], [res.on.expects]/1), `std::find`
    ile indis bulma; ters iteratörler (`rbegin`/`rend`, `crbegin`/`crend`,
    `std::reverse_iterator` ve `base()`; [container.requirements.general]/10,
    [reverse.iterators]), ters iteratörle bulunan elemanın silinmesi. AI hakem panelinden
    geçti. Sözlüğe bir kayıt (ters iteratör).
  - Cilt I 23.8 `std::vector` (yeni alt bölüm; kapların arayüzleri Kısım 23'ün sonuna
    yeni alt bölümler olarak ekleniyor): bellek ayırıcı parametresi ve `bool` istisnası
    ([vector.overview]); kurucu işlevler, value-initialization ve aralıktan oluşturma
    ([vector.cons]); `capacity`, `reserve`, `shrink_to_fit`, `max_size`, `resize` ve
    yeniden yer ayırma ([vector.capacity]); `[]`/`at`, `data()` ([vector.data]);
    `insert`/`erase` yüklemeleri, dönüş değerleri ve aynı vektörden aralık önkoşulu
    ([sequence.reqmts]); atama, `assign`, `swap`; karşılaştırma
    ([container.requirements.general]). AI hakem panelinden geçti (beş tur). Sözlüğe bir
    kayıt (bellek ayırıcı).
  - Cilt I 23.9 `std::deque` (yeni alt bölüm): uçlarda sabit zamanda ekleme ve silme,
    ortadaki konumun maliyeti ([deque.overview], [deque.modifiers]); `std::vector` ile
    ortak arayüz 23.8'e atıfla; `push_front`, `emplace_front`, `pop_front`; bitişiklik
    garantisinin, `data()`, `capacity()` ve `reserve()`'ün olmaması, `shrink_to_fit`
    ([deque.capacity]); ekleme ve silmede iteratör, referans ve gösterici geçersizleşme
    kuralları ([deque.modifiers]/1, /4); `std::deque<bool>`'un özelleştirme olmaması
    ([vector.bool]). AI hakem panelinden geçti (iki tur).
  - Cilt I 23.10 `std::array` (yeni alt bölüm): sabit eleman sayısının türün parçası
    olması; bileşik tür olarak ilk değer verme ve standardın güvencesinin sınırı
    ([array.overview]/2; daraltıcı dönüşüm, yazılmayan elemanlar, fazla değer); C
    dizisinden farkı (çürümeme, atama, değerle döndürme, taşıma; [dcl.fct]/11);
    `std::vector` ile ortak arayüz 23.8'e atıfla; `fill` ve doğrusal zamanlı `swap`
    ([array.members]); sıfır eleman ([array.zero]); yapısal bağlama ve `std::get`
    ([array.tuple]); iç içe `std::array`. AI hakem panelinden geçti (beş tur).
  - Cilt I 23.11 `std::list` (yeni alt bölüm): konumu bilinen yerde sabit zamanda ekleme
    ve silme, çift yönlü iteratörler, `[]`/`at`/`data`/`capacity`/`reserve` olmaması
    ([list.overview]); ortak arayüz 23.8 ve 23.9'a atıfla; geçersizleşme kuralları
    ([list.modifiers]); algoritma yerine üye işlev: `sort`, `reverse`, `remove`,
    `remove_if`, `unique`, `merge` ve önkoşulları ([list.ops]),
    `std::erase`/`std::erase_if` ([list.erasure]); `splice`'ın üç biçimi, önkoşulları ve
    aktarılan elemanı gösteren iteratörün geçerli kalması ([list.ops]). AI hakem
    panelinden geçti (beş tur).
  - Cilt I 23.12 `std::forward_list` (yeni alt bölüm): tek yönlü bağlı liste, ileri
    iteratörler, `size` ve arka uç işlevlerinin olmaması ([forwardlist.overview]); ortak
    arayüz 23.5, 23.8 ve 23.9'a atıfla; `insert_after`, `emplace_after`, `erase_after`
    ve dönüş değerleri, `before_begin()` ve önkoşullar ([forwardlist.iter],
    [forwardlist.modifiers]); geçersizleşme kuralı; iki uçtan açık aralıklar; öncekini
    bularak silme; `std::list` ile ortak üye işlemler 23.11'e atıfla; `splice_after`'ın
    üç biçimi ve önkoşulları ([forwardlist.ops]). AI hakem panelinden geçti (iki tur).
  - Cilt I 23.13 `std::set` ve `std::multiset` (yeni alt bölüm): sıralı birleşik kap,
    elemanlara yalnızca `const` erişim, ölçüt şablon parametresi, `std::less` ve
    `std::greater` ([set.overview]); eşdeğerlik ile eşitlik farkı, katı zayıf sıralama
    koşulu ([associative.reqmts], [alg.sorting]); kurucular; `insert`'ün dönüş değeri ve
    `std::pair`'in kısa tanıtımı, ipucu alan biçimler, `emplace`; `find`, `count`,
    `contains`, `lower_bound`, `upper_bound`, `equal_range`; `erase` biçimleri ve
    geçersizleşme; `extract`, düğüm tutamacı, tutamaç alan `insert`'ün dönüşü ve `merge`
    ([container.node.overview], [container.insert.return]); `key_comp`. AI hakem
    panelinden geçti (beş tur).
  - Cilt I 23.14 `std::map` ve `std::multimap` (yeni alt bölüm): eleman türü
    `std::pair<const K, T>` ve `const` anahtar ([map.overview]); 23.13'teki ortak
    işlemlere atıf; tek çift alan `insert` ve `std::make_pair` ([pairs.spec]); `[]` ve
    önkoşulu, `at` ve `std::out_of_range` ([map.access]); `try_emplace` ve `emplace`
    farkı ([map.modifiers]); `std::multimap`'te eşdeğerlerin sonuna ekleme ve
    `equal_range` ile dolaşma ([associative.reqmts]); değere göre sıralama ve [sort]
    önkoşulu; düğüm tutamacında `key()`/`mapped()` ([container.node.overview]). AI hakem
    panelinden geçti (üç tur).
  - Cilt I 23.15 Sırasız birleşik kaplar (yeni alt bölüm): dört sırasız kap, karma
    işlevi ve eşitlik karşılaştırıcısı, eşdeğerlik ve karma koşulu ([unord.req]);
    `std::hash`'in hazır özelleştirmeleri ([unord.hash]) ve Cilt II 14.7'ye atıf;
    kovalar, çakışma, kova arayüzü ve önkoşulları, yük faktörü, `rehash` ve `reserve`;
    geçersizleşme kuralları ([unord.req]/9, /14–16); 23.13 ve 23.14'teki ortak işlemlere
    atıf, eksik ve ek üye işlevler, sıraya bakmayan `==`. Terim sözlüğüne kova, çakışma,
    yük faktörü, kovaların yeniden düzenlenmesi, eşitlik karşılaştırıcısı eklendi. AI
    hakem panelinden geçti (dört tur).
  - Cilt I 23.16 Kap uyumlandırıcıları (yeni alt bölüm): `std::stack`, `std::queue`,
    `std::priority_queue`; varsayılan kaplar ve kap koşulları ([stack], [queue.defn],
    [priqueue.overview]), iteratör olmaması, `pop`'un değer döndürmemesi, boş
    uyumlandırıcıda tanımsız davranış; kaptan kurma, `explicit` kurucu işlevler ve CTAD;
    ölçüt, katı zayıf sıralama, `std::greater` ile en küçük eleman, önce ölçüt sonra kap
    alan kurucu işlev; `top`'un dönüş türü örnek türlere bağlı; karşılaştırma
    operatörleri ([stack.ops], [queue.ops]); `protected` `c` ve `comp`, türemiş sınıfla
    genişletme ve düzen bozulursa tanımsız davranış ([priqueue.members], [push.heap],
    [pop.heap]). Terim sözlüğüne yığın, son giren ilk çıkar (LIFO), ilk giren ilk çıkar
    (FIFO) eklendi. AI hakem panelinden geçti (beş tur).
  - Cilt I 23.17 Kapların tür üyeleri (yeni alt bölüm): sıralı, birleşik ve sırasız
    birleşik kapların ortak tür üyeleri tablosu ([container.requirements.general] Tablo
    73); `size_type` ve `difference_type`'ın koşulları, `size_type` öğüdü, `auto` ve tür
    eş ismiyle kullanım; yalnızca bazı kaplarda bulunan tür üyeleri (ters iteratörler,
    `allocator_type`, birleşik ve sırasız birleşik kaplara özgü olanlar;
    [associative.reqmts], [unord.req]); `std::stack`, `std::queue`,
    `std::priority_queue`'nun tür üyeleri; işlev şablonunda `typename` ile kullanım ve
    bağımlı isim ([temp.res]/2, /5). Terim sözlüğünde bağımlı isim kaydına Cilt I 23.17
    eklendi. AI hakem panelinden geçti (üç tur).
  - Cilt I 23.18 Salt okuyan algoritmalar (yeni alt bölüm): ortak kurallar (aranan
    bulunamazsa aralığın sonu, `_if` ve yüklem; [algorithms.requirements]/6–7),
    `std::find`/`std::find_if`, `std::count`/`std::count_if` ve dönüş türü ([alg.find],
    [alg.count]), boş aralıkta `std::all_of`/`std::any_of`/`std::none_of`,
    `std::for_each` ([alg.foreach]), `std::lexicographical_compare`
    ([alg.lex.comparison]), `std::min_element`/`std::max_element`/`std::minmax_element`
    (boş aralık, eşdeğer elemanlar), `std::min`/`std::max` (referans ve ilk değer
    listesi biçimi) ve `std::clamp` ([alg.min.max], [alg.clamp]); geçici argümanla
    sarkan referans öğüdü. Kısım 23.7'ye atıf eklendi. Terim sözlüğüne iki kayıt: yüklem
    (predicate) ve çevrilmeyen terim *heap* (yazar kararı). AI hakem panelinden geçti
    (beş tur).
  - Cilt I 23.19 Değiştiren algoritmalar (yeni alt bölüm): hedefe yazan algoritmaların
    ortak kuralları (kaynak önce, hedefin başlangıcı, dönüş değeri, yer yetmezse
    tanımsız davranış; [iterator.requirements.general]/12), ekleme iteratörü
    (`std::back_inserter`), girdi ve çıktı iteratörü gereksinimi,
    `std::copy`/`std::copy_if`, `std::transform` (iki biçim, yerinde), `std::replace`,
    `std::remove_if`/`std::unique` (denklik önkoşulu), `_copy` sürümleri
    ([algorithms.requirements]/6), `std::swap_ranges`,
    `std::generate`/`std::generate_n`, üç iteratörlü `std::move`, çakışan aralıklar ve
    `std::copy_backward`/`std::move_backward` ([alg.copy], [alg.move]). Kısım 23.7'ye
    atıf eklendi. Terim sözlüğünde ekleme iteratörü kaydına Cilt I 23.19 eklendi. AI
    hakem panelinden geçti (dört tur).
  - Cilt I 23.20 Konumlandıran ve sıralama algoritmaları (yeni alt bölüm): iteratör
    kategorileri, `std::reverse`/`std::reverse_copy` (çakışma önkoşulu; [alg.reverse]),
    `std::sort` ve sıralama ölçütü, katı zayıf sıralama koşulu ([alg.sorting]/3,
    [res.on.functions]/1), `std::stable_sort` ve kararlılık ([algorithm.stable]),
    `std::partial_sort`/`std::partial_sort_copy`/`std::nth_element` ([partial.sort],
    [partial.sort.copy], [alg.nth.element]), `std::partition`/`std::stable_partition` ve
    bölme noktası ([alg.partitions]),
    `std::is_sorted`/`std::is_sorted_until`/`std::is_partitioned` ([is.sorted]). Kısım
    23.7'ye atıf eklendi. Terim sözlüğüne üç kayıt: kararlı (stable), bölümleme
    (partitioning), bölme noktası (partition point). AI hakem panelinden geçti (iki
    tur).
  - Cilt I 23.21 Sıralı aralık algoritmaları (yeni alt bölüm): sıralılık ve
    bölümlenmişlik koşulu ([lower.bound], [upper.bound], [binary.search]/2,
    [equal.range]/2), ikili arama, `std::binary_search`,
    `std::lower_bound`/`std::upper_bound`/`std::equal_range`, sıralı ekleme, ileri
    iteratör gereksinimi ve üye işlevlerin tercihi ([alg.binary.search]),
    `std::set_union`, `std::set_intersection`, `std::set_difference`,
    `std::set_symmetric_difference` (eşdeğer elemanların sayısı, çakışma önkoşulu;
    [alg.set.operations], [res.on.expects]/1), `std::next_permutation` ve ölçütle
    başlangıç sırası ([alg.permutation.generators]). Kısım 23.7'ye atıf eklendi. Terim
    sözlüğüne ikili arama (binary search) eklendi. AI hakem panelinden geçti (üç tur).
  - Cilt I 23.22 *Heap* algoritmaları (yeni alt bölüm): *heap* tanımı ve ikili ağaç
    görünümü ([alg.heap.operations]/1), `std::make_heap` ve standardın belirtmediği
    düzen ([make.heap]), `std::is_heap` ([is.heap]), `std::push_heap`/`std::pop_heap` ön
    koşulları ve kaba ekleme/silme ([push.heap], [pop.heap], [res.on.expects]/1),
    elemanları büyükten küçüğe alma döngüsü, `std::sort_heap` ([sort.heap]), ölçüt ve
    `std::greater`, `std::priority_queue`'nun davranış tanımı ([priqueue.members],
    [priqueue.cons]). Kısım 23.7'ye atıf eklendi. Terim sözlüğüne ikili ağaç (binary
    tree) eklendi. AI hakem panelinden geçti (üç tur).
  - Cilt I 23.23 Sayısal algoritmalar (yeni alt bölüm): `<numeric>` başlığı,
    `std::accumulate` (toplayıcı, boş aralık, sonucun türünün ilk değerin türü olması,
    `0`/`0.0` ve dizgi sabiti tuzakları, iki parametreli çağrılabilir; [accumulate]),
    Standart Notu — C++20 (toplayıcının taşınması, P0616R0), `std::iota` (önek `++`,
    Mandates; [numeric.iota]). Kısım 23.7'ye atıf eklendi. AI hakem panelinden geçti (üç
    tur).
  - Cilt II 8.1: "sayısal algoritmaların ranges sürümü yoktur" cümlesi C++23 için
    daraltıldı (`<numeric>` algoritmalarının çoğu; Cilt I Kısım 23.23'e atıf); Standart
    Notu — C++23 eklendi: `std::ranges::iota` (`<numeric>`'teki tek ranges algoritması)
    ve `std::ranges::fold_left` (`<algorithm>`) ([numeric.ops.overview], [alg.fold]). AI
    hakem panelinden geçti (bir tur).
  - Cilt I 23.24 Bir kap olarak `std::string` (yeni alt bölüm): bitişik kap, iteratörle,
    indisle ve aralık tabanlı `for` ile dolaşma, `front`/`back`, kapasite işlevleri ve
    `std::vector`'den farkı (`reserve` sonrası güvence yok; [string.capacity],
    [vector.capacity]), Standart Notu — C++20 (`reserve` küçültmez, argümansız
    `reserve()` artık önerilmiyor; P0966R1), iteratör geçersizleşmesi
    ([string.require]/4), iteratör alan `insert`/`erase`, algoritmalar ve `std::erase`
    ([string.erasure]). Kısım 20.4'e atıf; terim sözlüğüne "bitişik kap" eklendi. AI
    hakem panelinden geçti (iki tur).
  - Cilt I 23.24: algoritmalar paragrafındaki atıf düzeltildi (`std::reverse` ve
    `std::sort` Kısım 23.20'de; "Kısım 23.19–23.20" yerine "Kısım 23.20"); ilk
    paragrafta tekrar eden "iteratör" sözcüğü sadeleştirildi.
  - Cilt I 26.9 Biçimsiz giriş–çıkış (yeni alt bölüm): `get(c)`/`put`, argümansız
    `get()` ve `EOF` ([char.traits.require]), `read`/`write`, `gcount`
    ([istream.unformatted]; `std::getline` etkilemez, [string.io]), ikili kip ve metin
    kipi ([ios.openmode], [filebuf]/2, C 7.21.2), nesne baytlarını yazıp okumanın tür
    kısıtı ([basic.types]/2), `seekg`/`seekp`/`tellg`/`tellp` (`eofbit` temizliği, metin
    kipinde uzaklık kısıtı; C 7.21.9.2/4; [filebuf.virtuals]/17 nedeniyle
    `seekg(0, std::ios::beg)`). Kısım 26.2 ve 26.5'e atıf; terim sözlüğüne "ikili kip /
    metin kipi" eklendi. AI hakem panelinden geçti (üç tur).
  - Cilt I 23.25 `std::pair` (yeni alt bölüm): veri elemanları ve tür eş isimleri,
    varsayılan kurucu işlevin değerle ilk değer vermesi, CTAD ve `std::make_pair` (C++17
    öncesi yol; dizinin göstericiye dönüşmesi), aynı türden çiftlerin karşılaştırılması
    (sözlük sırası; eşdeğerlik için Cilt II 16.4), `swap`, başka türden çiftten kurma ve
    atama (üye şablonlar; `const` ve taşıma koşulları, [pairs.pair]), iki değer döndürme
    ve yapısal bağlama, `std::get` ([pair.astuple]). Kısım 23.13'ten atıf. AI hakem
    panelinden geçti (beş tur).
  - Cilt I 23.26 `std::tuple` (yeni alt bölüm): demet ve öğe, parametre paketi, kurucu
    işlevler ve CTAD, `std::get` ile sıra numarasıyla ve türle erişim (tür eş ismiyle
    erişim dahil, [tuple.elem]), `std::make_tuple` ve `std::ref`, birden çok değer
    döndürme, `std::tie` ve `std::ignore`, karşılaştırmanın koşulları ([tuple.rel]),
    `std::tie` ile `<` yazmak, demetlerden oluşan kap. 23.25'te `"bir"` yazı sabiti
    cümlesi daraltıldı. Terim sözlüğüne "demet" eklendi. AI hakem panelinden geçti (üç
    tur).
  - Cilt I 23.27 `std::initializer_list` (yeni alt bölüm): `const T` elemanlı arka plan
    dizisi ([dcl.init.list]/5), daraltıcı dönüşüm, `auto` ile çıkarımın koşulu,
    `size`/`begin`/`end` ve aralık tabanlı `for` (boş nesne dahil), elemanların `const`
    olması, sabit ifade olmayan değerler, kopyalamanın elemanları kopyalamaması
    ([support.initlist]), `std::initializer_list` parametreli işlev ve kurucu işlev,
    kurucu işlev önceliği (Kısım 3.9'a atıf), `std::string{49, 'A'}`. Kısım 3.9'dan
    atıf. AI hakem panelinden geçti (üç tur).
  - Cilt I Kısım 28 — Zaman Kütüphanesi (yeni kısım; Kısım 27'den geçiş paragrafı). 28.1
    `std::ratio`: sadeleştirme ve işaret kuralı, `type`, sentaks hatası durumları
    ([ratio.ratio]), SI eş isimleri ve `yocto`/`zepto`/`zetta`/`yotta`'nın koşullu
    tanımı ([ratio.si]), aritmetik ve karşılaştırma şablonları ([ratio.arithmetic],
    [ratio.comparison]). Kısım 26–27 geçişindeki "Cilt I'in son bölümü" ifadesi
    düzeltildi; README'de kısım sayısı 29. AI hakem panelinden geçti (iki tur).
  - Cilt I 28.2 Süreler: `std::chrono::duration` (yeni alt bölüm): tik sayısı ve tik
    uzunluğu ([time.duration]), hazır eş isimler ve tik türlerinin en az genişlikleri,
    süre sonekleri (C++14), kendi süre türü, örtülü dönüşümün koşulu
    ([time.duration.cons]/3), `std::chrono::duration_cast`/`floor`/`ceil`/`round`
    ([time.duration.cast]), aritmetik ve karşılaştırma, C++20'de akıma yazdırma
    ([time.duration.io]). AI hakem panelinden geçti (üç tur).
  - Cilt I 28.3 Zaman Noktaları ve Saatler (yeni alt bölüm): `std::chrono::time_point`
    ve başlangıç noktası ([time.point]), saatlerin üyeleri ([time.clock.req]),
    `system_clock` (C++20'den itibaren Unix zamanı), `steady_clock`,
    `high_resolution_clock`, zaman noktası aritmetiği ve dönüşümü, `steady_clock` ile
    süre ölçme, `to_time_t`/`from_time_t` ([time.clock.system.members]), C++20'de akıma
    yazdırma ([time.clock.system.nonmembers]). Terim sözlüğüne "başlangıç noktası"
    *(epoch)* eklendi. AI hakem panelinden geçti (beş tur).
  - Cilt I Kısım 29 — Rastgele Sayı Üretimi (yeni kısım; Kısım 28'den sonra, kullanıcı
    kararı): kısım başlığı ve Kısım 28'den geçiş paragrafı. 29.1 Rastgele Sayı Motorları:
    motor ile dağılımın ayrımı, motor algoritmasının standartta yazılı olması
    ([rand.req.eng], [rand.predef]), `std::mt19937`, `discard`, tohum ve `seed`,
    `std::random_device` ([rand.device]), `==` ve akıma yazma, motorun kopyalanması ve
    tek motorun paylaşılması. Terim sözlüğüne rastgele sayı motoru, dağılım, durum ve
    tohum eklendi; README'de Cilt I'in kısım sayısı 30. AI hakem panelinden geçti (üç tur).
  - Cilt I 29.2 Dağılımlar: dağılımın motoru referansla alması ([rand.req.dist]),
    `std::uniform_int_distribution` ve `std::uniform_real_distribution` (aralıklar,
    varsayılanlar, önkoşullar), `std::normal_distribution`, CTAD ve tamsayı argüman tuzağı,
    `std::discrete_distribution` (ağırlıklar, `probabilities`), tür kısıtları
    ([rand.req.genl]), `std::shuffle` ([alg.random.shuffle]). Kapsamda `<random>`
    "anlatılıyor"; İleri C++ tablosundaki *biased distribution* satırı da kapandı.
    AI hakem panelinden geçti (iki tur).
  - Cilt I Kısım 30 — Düzenli İfadeler (yeni kısım; Kısım 29'dan sonra, kullanıcı kararı):
    kısım başlığı ve Kısım 29'dan geçiş paragrafı. 30.1 Düzenli İfade Notasyonu: ham yazı
    sabitiyle kalıp yazma ve `"\."` ([lex.ccon]), ECMAScript dilbilgisi ([re.synopt],
    [re.grammar]), öğe tablosu, karakter sınıfları, nicelikler, alt ifadeler ve `(?:...)`,
    geri başvuru, `\b`, `^`, `$` ve C++17'deki `multiline` bayrağı. Notlardaki `^`/`$`
    ("satırın başı") ve `ba{3, 6}k` yanlışları standarda göre düzeltildi. Terim sözlüğüne
    düzenli ifade, eşleşme, alt ifade, geri başvuru, dilbilgisi, nicelik, karakter sınıfı,
    kelime sınırı ve bayrak eklendi; README'de Cilt I'in kısım sayısı 31. AI hakem
    panelinden geçti (beş tur).
  - Cilt I 30.2 Eşleme ve Arama: `std::regex` kurulumu ve `std::regex_error`
    ([re.regex.construct], [re.badexp]), `mark_count`, `icase` ve `nosubs`,
    `std::regex_match` ile `std::regex_search` farkı ([re.alg.match], [re.alg.search]),
    `std::smatch`/`std::cmatch` ve alt eşleşmeler ([re.results], [re.submatch]), geçici
    `std::string` ile silinmiş biçimler (C++14) ve `std::cmatch` için yaşam süresi uyarısı.
    Terim sözlüğüne alt eşleşme eklendi. Kapsamda `std::regex` satırları güncellendi.
    AI hakem panelinden geçti (iki tur).
  - Cilt I 30.3 Eşleşmeleri Gezme ve Değiştirme: `std::sregex_iterator` ([re.regiter];
    `position`'ın aralığın başından sayması, `std::distance` ile sayma, geçici `std::regex`
    alan silinmiş kurucu), `std::sregex_token_iterator` ([re.tokiter]; `0`, `n`, `{1, 2}`
    ve `-1` ile parçalara ayırma), `std::regex_replace` ([re.alg.replace]; `$&`, `$n`,
    `$$`, `format_first_only`). Notlardaki yinelenen kelime kalıbına sondaki `\b`
    eklendi. Kapsamda `std::regex` anlatılıyor oldu. AI hakem panelinden geçti (bir tur).
  - Cilt I Kısım 31 (yeni): *Attribute*'lar; Kısım 30–31 geçişi. Cilt I artık 32 kısım.
    31.1 Sözdizimi ve Uyarılarla İlgili *Attribute*'lar: `[[...]]` sözdizimi ve yazıldığı
    yerler, yanlış yere yazılan *attribute*'un sentaks hatası olması, tanınmayan
    *attribute*'un yok sayılması (C++17'den itibaren) ([dcl.attr.grammar]), C++20'nin
    standart *attribute* tablosu; `nodiscard` (gerekçe yazısı C++20, kurucu işlev ve
    nodiscard tür, P1771R1 kusur raporu), `maybe_unused` (yapısal bağlama, CWG2360),
    `deprecated` (isim alanı ve numaralandırıcı C++17'den itibaren), `fallthrough`.
    Terim sözlüğüne *attribute* eklendi (çevrilmeden). AI hakem panelinden geçti (dört
    tur).
  - Cilt I 31.2 Akış ve Yerleşimle İlgili *Attribute*'lar: `noreturn` (geri dönerse
    tanımsız davranış, ilk bildirim kuralı, çeviri birimleri arasında tutarsızlık)
    ([dcl.attr.noreturn]), `likely`/`unlikely` (yazıldığı yerler, birlikte yazılamaması,
    etiketlerde yalnızca atlamanın sayılması) ([dcl.attr.likelihood]),
    `no_unique_address` (boş veri elemanının boyutu ve adresi)
    ([dcl.attr.nouniqueaddr], [intro.object]), `carries_dependency`. Kapsamda
    attribute'lar anlatılıyor oldu. AI hakem panelinden geçti (iki tur).
  - Cilt II 1.2.8 `decltype(auto)` ve *perfect returning* (yeni): `decltype` kurallarıyla
    tür çıkarımı, tek başına yazılması ([dcl.type.auto.deduct]/4), geri dönüş türünde
    parantezin etkisi ve sarkan referans, sonucu olduğu gibi döndüren sarmalayıcı işlev ve
    lambda, sonucu değişkende tutan biçim; Standart Notu — C++23 (P2266R3:
    `return (m);` ve R-Value referans türünden yerel değişken). Kısım 9.2'ye atıf eklendi.
    Kapsamda dört satır anlatılıyor oldu. Sözlüğe bir kayıt (*perfect returning*). AI
    hakem panelinden geçti (iki tur).
  - Cilt II 15.11 `std::call_once` (yeni): `std::once_flag`, eşzamanlı çağrıda bekleme ve
    görünürlük, "bir kez"in bayrağa bağlı olması, hata gönderilince yeniden deneme
    ([thread.once.callonce]); yerel `static` ile karşılaştırma ([stmt.dcl]/3) ve her nesne
    için ayrı bayrak. Cilt II 15.12 Semaforlar (yeni): `std::counting_semaphore`,
    `std::binary_semaphore`, başlangıç değeri ile `max()` farkı ve ön koşullar,
    `std::mutex` ile fark, haber verme ve sırayla çalışma, `try_` biçimleri
    ([thread.sema.cnt]). Cilt I 27.4 ve Cilt II 17.5'e atıf eklendi. Kapsamda üç satır
    anlatılıyor oldu. Sözlüğe dört kayıt (semafor, sayaçlı semafor, ikili semafor, kritik
    bölge). AI hakem panelinden geçti (tek tur).
  - Cilt II 15.2'ye üç başlık: iş parçacığına argüman geçirme (kopyalama, `std::ref`,
    `detach` ve sarkan referans; [thread.thread.constr]), `std::this_thread` ile
    `hardware_concurrency()` ([thread.thread.this], [thread.thread.static]) ve
    `std::osyncstream` ([syncstream]). Cilt II 15.8'e `std::atomic<std::shared_ptr>`
    ([util.smartptr.atomic]). Cilt II 15.13 `thread_local` (yeni): her iş parçacığında ayrı
    nesne, hayatın başlangıcı ve sonu ([basic.stc.thread], [basic.start.dynamic]/7), adresi
    paylaşılan nesne. Cilt II 15.14 İş parçacığı havuzu (yeni): `std::jthread`,
    `std::condition_variable_any` ve `std::packaged_task` ile düzgün kapanan havuz. Cilt I
    15.1 ve 27.4 ile Cilt II 15.7'ye atıf eklendi. Kapsamda beş satır anlatılıyor oldu;
    eşzamanlılıkta notlardan kalan konu yok. Sözlüğe bir kayıt (iş parçacığı havuzu). Kod
    denetiminin bilinen eksikler listesine iki C++20 kütüphane parçası eklendi. AI hakem
    panelinden geçti (iki tur).
  - Cilt I Kısım 32: Çağrılabilir Nesneler (yeni) ve Kısım 31–32 geçişi. 32.1
    `std::reference_wrapper`, `std::ref`, `std::cref` ([refwrap]); 32.2 `std::function`,
    boş nesne ve `std::bad_function_call`, tutulan kopya ([func.wrap.func]); 32.3 üye
    göstericileri, `.*` ve `->*`, `&` ve parantez zorunluluğu ([expr.unary.op]/4,
    [expr.mptr.oper]); 32.4 `std::mem_fn`, `std::not_fn` ve `std::bind`, bağlanan
    argümanların kopyalanması ([func.bind]), standart kütüphane üyelerinin göstericisini
    oluşturmanın belirtilmemiş davranış olması ([namespace.std]/6, C++20'den itibaren).
    Cilt I 18.4 ve 23.26 ile Cilt II 4.13, 14.3 ve 15.2'de atıflar güncellendi. Kapsamda
    altı satır anlatılıyor oldu. Sözlüğe iki kayıt (üye göstericisi, yer tutucu). AI hakem
    panelinden geçti (iki tur).
  - Cilt I 23.28: `std::bitset` (yeni): kurma, bitleri değiştirme ve sorgulama, vekil
    nesne döndüren `[]`, operatörler, dönüşümler ([template.bitset], [bitset.members]).
  - Cilt II 2.9: `std::exchange` (yeni), 13.6: `std::nested_exception` (yeni):
    `std::throw_with_nested`, `std::rethrow_if_nested` ([utility.exchange],
    [except.nested]). 8.6'ya notlarda olup kitapta olmayan yedi görünüm eklendi:
    `drop_while` (C++20), `slide`, `adjacent`, `pairwise`, `chunk_by`, `join_with` ve
    `repeat` (C++23). Cilt I 13.7, 14.7 ve 18.7'ye atıf eklendi. Kapsamda üç satır
    anlatılıyor, bir satır kısmen oldu. Kod denetiminin bilinen eksikler listesine C++23
    görünümleri eklendi. AI hakem panelinden geçti (iki tur).
  - Cilt II 4.14: yapısal bağlamanın arayüzü (yeni): üç yolun sırası, `std::tuple_size`,
    `std::tuple_element`, `get`, kendi sınıfı için arayüz ([dcl.struct.bind]/3–5,
    [tuple.helper]); lambdada yakalama ve `static` için Standart Notu — C++20 (P1091R3).
  - Cilt II 16.7: koşullu `explicit` (yeni; [dcl.fct.spec]/4, P0892R2).
  - Diziler: Cilt I 8.8'e diziye gösterici ve diziye referans döndüren fonksiyonlar;
    Cilt II 4.4'e dizi türleri için özelleştirme ve boyutu belirtilmemiş diziler;
    Cilt II 4.7'ye boyutun argümandan çıkarılması eklendi. Cilt I 4.7 ve 12.13'e atıf
    eklendi. Kapsamda sekiz satır anlatılıyor oldu. Sözlüğe üç kayıt (*tuple-like*,
    diziye gösterici, boyutu belirtilmemiş dizi). AI hakem panelinden geçti (iki tur).
  - Cilt II 4.15: tür olmayan parametrede `auto` (yeni): türün argümandan çıkarılması,
    `decltype(auto)`, `auto` paketleri, C++20 ile lambda, `std::pair`, `std::array` ve
    yazı argümanları ([temp.arg.nontype], [temp.param]/6–8, [temp.type]).
  - Cilt II 4.16: şablonlarda `friend` bildirimi (yeni): tek özelleştirmeye, şablonun
    tamamına ve şablon parametresine `friend`; sınıf içinde ve dışında tanımlanan
    operatörler; CRTP'de `friend` ([temp.friend], [class.friend]/3). Cilt I 12.16,
    Cilt II 4.1 ve 6.13'e atıf eklendi. Kapsamda iki satır anlatılıyor oldu; şablon
    konuları tamamlandı. AI hakem panelinden geçti (üç tur).
  - Cilt II 12.7: `constexpr` lambda (yeni): örtülü ve açık `constexpr`, önceden
    oluşturulmuş kapanış nesnesinden okunan yakalama, `consteval` lambda
    ([expr.prim.lambda.closure]/5–6, [expr.const]/5).
  - Cilt II 12.8: *stateless lambda* ve *positive lambda* (yeni): tekli `+` ile fonksiyon
    göstericisine dönüşüm ([expr.unary.op]/7), varsayılan kurma ve atama
    ([expr.prim.lambda.closure]/14), `decltype` içinde lambda; Standart Notu — C++20
    (P0624R2, P0315R4).
  - Cilt II 12.9: lambdada paket açma (yeni): paketin yakalanması, ilk değerli yakalama
    paketi ([expr.prim.lambda.capture]/17), `auto...` parametre, katlama deseninde lambda;
    Standart Notu — C++20 (P0780R2). Cilt II 12.4'e `operator()<20>()` yazımı eklendi.
  - Cilt II 18.5: sabit ifadede tanımsız davranış (yeni): `throw` ile ön koşul denetimi,
    bellek hataları, `static_assert` ile sınama ve sınırları ([expr.const]/5). Cilt I 6.6
    ve 24.5 ile Cilt II 12.1, 12.3, 17.9, 18.1'e atıf eklendi. Kapsamda sekiz satır
    anlatılıyor oldu; lambda ve `constexpr` konuları tamamlandı. Sözlüğe iki kayıt
    (*stateless lambda*, *positive lambda*). AI hakem panelinden geçti (iki tur).
  - Cilt I 17.11: türemiş sınıfta kopyalama ve taşıma (yeni): elle yazılan fonksiyonlarda
    taban sınıf kısmının sorumluluğu ([class.base.init]/9, [class.copy.assign]/12).
  - Cilt I 17.12: kalıtımla alınan kurucu işlevler (yeni): `using Taban::Taban;`, veri
    elemanlarının ilk değerleri, erişim, kopyalayan ve taşıyanın alınmaması
    ([class.inhctor.init], [namespace.udecl]/3, /16, [over.match.funcs]/8). Cilt I 17.3 ve
    18.4'e atıf eklendi.
  - Cilt II 6.10: çoklu kalıtımda kopyalama, taşıma ve kalıtımla alınan kurucu işlevler.
  - Cilt II 14.2: pimpl'de `const` erişim, *fast pimpl* kodu ve `std::launder`
    ([intro.object]/3, [ptr.launder]); Standart Notu — C++23 (`std::aligned_storage`,
    P1413R3).
  - Cilt II 14.9: *named constructor* ve fabrika fonksiyonları (yeni). Cilt II 14.10:
    *strong type* (yeni): etiket, lambdayla ayırma ve başlık dosyası sorunu, CRTP ile
    işlem ekleme.
  - Sınıf konuları tamamlandı; kapsamda dokuz satır anlatılıyor oldu. "devralınan"
    yerine "kalıtımla alınan" yazıldı (Cilt I 18.4, Cilt II 14.4, 14.8, 16.6). Sözlüğe
    dört kayıt. AI hakem panelinden geçti (iki tur).
  - Cilt II 4.5: paket açma desenleri, iç içe açma, açmaya izin verilen yerler
    ([temp.variadic]/5, /7) ve katlama ifadesinden önceki dizi yöntemi.
  - Cilt II 4.17: `std::index_sequence` (yeni): demet yazdırmak, diziden demet, tekrar
    sayısı olarak paket, `std::apply`'ın yazılışı ([intseq], [tuple.apply]).
  - Cilt II 15.1: *sequenced-before*, *synchronizes-with* ve *happens-before*
    ([intro.execution]/8–9, [intro.races]/10–21). Cilt I 27.2'ye ve Cilt II 15.8'e atıf
    eklendi.
  - Cilt II 15.3: deadlock, `std::lock`, `std::adopt_lock`, `std::defer_lock`,
    `std::recursive_mutex` ve `std::timed_mutex` ([thread.lock.algorithm],
    [thread.mutex.recursive]); Standart Notu — C++17 (`std::scoped_lock`, P0156R2).
  - "ölümcül kilitlenme" yerine *deadlock* yazıldı (kullanıcı kararı; Cilt I 27.2, Cilt II
    15.3, 15.14, sözlük). Kapsam tablosunda eskimiş dokuz satır düzeltildi; SOLID, komut
    satırı argümanları, koşullu derleme ve `<cstdarg>` için kapsam kararları yazıldı. AI
    hakem panelinden geçti (iki tur).
  - C++20'nin küçük değişiklikleri (notlar: İleri C++ d. 19) konularına dağıtıldı:
    - Cilt I 7.5 (yeni): `std::source_location` ([support.srcloc]); Standart Notu — C++20.
    - Cilt I 23.29 (yeni): ikiye tümleyen gösterimi, negatif değerleri kaydırmak
      ([expr.shift]) ve `<bit>` fonksiyonları ([bit]); Standart Notu — C++20 (P0907R4,
      P1236R1).
    - Cilt II 11.8 (yeni): `std::bit_cast` ([bit.cast]) ve `std::endian`; Standart Notu —
      C++20 (P0476R2).
    - Cilt I 23.17: `std::ssize`, `std::cmp_less` ailesi, `std::in_range`. Cilt I 3.7:
      göstericiden `bool`'a daraltıcı dönüşüm (P1957R2). Cilt I 12.11: bit alanları ve
      sınıf içi ilk değerleri. Cilt I 14.5: köşeli parantez içinde virgül; Standart
      Notu — C++23 (P1161R3, P2128R6). Cilt I 15.2: eleman sayısı yazılmayan `new T[]`.
      Cilt I 16.6: iç içe yazımda `inline`. Cilt II 4.7: eş isim şablonlarıyla çıkarım
      (P1814R0); clang 18 bunu desteklemediği için kod denetimine derleyici farkı kaydı.
    - Cilt I 4.4, 10.4, 23.28, 26.9 ve Cilt II 11.7'ye atıf eklendi. Sözlüğe beş kayıt.
      AI hakem panelinden geçti (üç tur).
  - Notlardaki kalan küçük konular eklendi; `kapsam.md`'nin A grubu tamamlandı:
    - Cilt I 0.6 (yeni): koşullu derleme ([cpp.cond], [cpp.predefined]); 0.5'e `main`'in
      parametreli biçimi, 9.9'a C ile C++'ın ortak başlığı, 16.6'ya sürüm seçimi.
    - Cilt I 18.11 (yeni): `assert` ve `NDEBUG` ([assertions]). Cilt I 4.6: birden çok
      `return` deyiminde tür çıkarımı ([dcl.spec.auto]); 24.2'ye atıf.
    - Cilt II 2.3: *move-only* sınıflar. Cilt II 4.12: çıkış iteratörü yazmak
      ([output.iterators]). Cilt II 11.2: komut satırı argümanları ([basic.start.main]).
    - Cilt II 13.2: Standart Notu — C++17, dinamik hata belirtimi ve `std::unexpected`
      (P0003R5).
    - Cilt II 14.9: *Singleton*. Cilt II 14.11 (yeni): SOLID ilkeleri; notlarda yalnızca
      S açıklandığı için öteki dördü Robert C. Martin'in makalelerinden doğrulandı.
      README'nin provenans bölümüne yazıldı.
    - Cilt I 0.4, 23.13, 23.25 ve Cilt II 5.6, 15.11, 17.5'te atıf ve terim uyarlandı.
      Sözlüğe altı kayıt. AI hakem panelinden geçti (üç tur).
  - Dersin güncel programında olup notlarda olmayan C++23 konuları (birinci grup; kaynağı
    standart, README'nin provenans tablosunda):
    - Cilt II 11.9 (yeni): `std::expected` ve `std::unexpected` ([expected]). Cilt II
      11.4'e `std::optional`'ın `and_then`, `transform` ve `or_else` fonksiyonları
      ([optional.monadic]).
    - Cilt II 13.7 (yeni): `std::stacktrace`; listeyi hata nesnesinde saklamak
      ([stacktrace]).
    - Cilt II 18.6 (yeni): `if consteval`; Standart Notu — C++23,
      `std::is_constant_evaluated` (P1938R3).
    - Cilt II 13.2 ve 18.3'te atıf. Sözlüğe üç kayıt. AI hakem panelinden geçti
      (üç tur).
  - Aynı konuların ikinci grubu:
    - Cilt II 16.8 (yeni): birden çok parametreli `operator[]` ([over.sub], [expr.sub],
      P2128R6).
    - Cilt II 11.10 (yeni): `std::mdspan`; uzunluklar ve yerleşim ([mdspan]).
    - Cilt II Kısım 19 (yeni): `std::flat_map` ve `std::flat_set`; kurmak ve seçmek
      ([flat.map], [flat.set]). Kısım 18'den 19'a geçiş; Cilt II açılışındaki tablo.
    - Cilt I 23.14'te atıf. Sözlüğe iki kayıt. AI hakem panelinden geçti (üç tur).
  - Dersin güncel programındaki öteki konular:
    - Cilt II 9.8 (yeni): *coroutine* tabanlı *task* türü ve *cooperative multitasking*
      ([dcl.fct.def.coroutine], [expr.await], [coroutine.noop]); 9.7'de atıf.
    - Cilt II 14.12–14.16 (yeni): kap deyimleri, *gather*, *named parameter*, vekil nesne,
      *virtual friend*.
    - Cilt II 15.3: livelock. Cilt II 15.4: *guarded suspension* adı.
    - Cilt II 2.5: *self-move assignment* ([lib.types.movedfrom]/2, LWG 2839);
      2.9'da atıf.
    - Sözlüğe on dört kayıt. AI hakem panelinden geçti (üç tur).

### Terim

- *function*'ın karşılığı "işlev" yerine "fonksiyon" oldu; yalnızca "kurucu işlev" ve
  "sonlandırıcı işlev" kaldı (kullanıcı kararı, 2026-12-22). Ders notlarındaki kullanım
  böyle: "üye fonksiyon" ve "sanal fonksiyon" geçiyor, "kurucu fonksiyon" hiç geçmiyor.
  Kitapta 938 yer, 23 dosya ve klasör adı değişti; içerik değişmedi. `terim_sozlugu.md`
  güncellendi; 6. bölümdeki kural tersine döndü ve istisna sütunu aldı, `derle.py` bu
  sütunu okuyor. Daha eski kayıtlarda "işlev" olduğu gibi duruyor.
- *overloading*'in karşılığı "yükleme" bırakıldı, terim çevrilmeden yazılıyor: *function
  overloading*, *operator overloading*, *overload resolution*; tek tek fonksiyonlar için
  *overload*, eylem için *overload* etmek (kullanıcı kararı, 2026-12-23). Ders notlarındaki
  kullanım böyle. Cilt I Kısım 9 ve 14'ün, ayrıca Cilt I 9.1 ve 14.5 ile Cilt II 1.1.6 ve
  17.2'nin başlıkları ve dosya adları da değişti; içerik değişmedi. Sözlükte olmayan "aşırı
  yükleme" (Cilt II 1.2.5, 11.5, 14.7) da kalktı. `terim_sozlugu.md` güncellendi;
  `derle.py` bırakılan öbekleri satır sonunda bölünmüş olsa da yakalıyor. `kapsam.md`'deki
  program başlıkları ve daha eski kayıtlar olduğu gibi duruyor.
- `derle.py`: Leanpub içindekiler listesinde italik başlıklar yıldız işaretiyle çıkıyordu,
  artık `<em>` ile yazılıyor.
- "Eşzamanlılık" yerine *concurrency*, "eşzamanlı" yerine *concurrent* (kullanıcı kararı,
  2026-12-23): Cilt I Kısım 27 ve Cilt II Kısım 15'in adları, klasörleri ve metin.
- "Eşyordam" yerine *coroutine* (*coroutine state*, *coroutine frame*), "eşzamansız"
  yerine *asynchronous*, "kendine atama" yerine *self-assignment* (kullanıcı kararı,
  2026-12-23); Cilt II 9.4'ün adı ve dosyası da değişti.

### Düzeltmeler

- Cilt I 2.5: iki kez açılmış kod bloğu düzeltildi; aynı `sizeof(int)` örneğinin yinelenen
  satırı silindi.
- Cilt I 3.9: küme parantezli ilk değer vermede öncelik tanınan kurucu işlevin tanımı
  standarda göre daraltıldı: ilk parametresi `std::initializer_list` olan ve varsa öteki
  parametrelerinin hepsi varsayılan argümanlı kurucu işlev ([dcl.init.list]/2); boş küme
  parantezi istisnası varsayılan kurucu işlevin varlığına bağlandı ([over.match.list]/1).
  AI hakem panelinden geçti (iki tur).
- Cilt I 23.27: kurucu işlev önceliği cümlesi küme parantezinin boş olmadığı durumla
  sınırlandı; boş küme parantezi dahil kuralın tamamı için Kısım 3.9'a atıf
  ([over.match.list]/1.1). AI hakem panelinden geçti (bir tur).
- Tarama sonu normatif düzeltmeler (iddia tablosu `tarama/2026-12/tarama-sonu.md`; AI
  hakem panelinden geçti):
  - Cilt II 1.1.3: nesne türüne R-Value referans döndüren çağrı X-Value, işlev türüne
    R-Value referans döndüren çağrı L-Value üretir ([expr.call]/13).
  - Cilt II 17.5: `std::cout`'un Nifty Counter ile kurulduğu iddiası kalktı; standart
    yalnızca davranışı ister.
  - Cilt II 17.9: kontrol bloğu bir gerçekleme ayrıntısı olarak anlatıldı; standardın
    belirlediği davranış (`use_count`, silici, `expired()`) ayrıldı. `Base*`'a önceden
    dönüştürülmüş adres; göstericiden kurulumun yeni kontrol bloğu oluşturması; ikinci
    silmenin tanımsız davranış olması; `std::make_shared`'in tek ayırması bir öneri.
    `std::unique_ptr` silicisinin boyutu yaygın gerçeklemelere bağlandı; Cilt I 25.5'e
    yanlış atıf kalktı.
  - Cilt I 17.4: kod yorumlarında "OK" → "geçerli".
  - Cilt II 6.13: CRTP atfı düzeltildi (14.8 yalnızca mixin karşılaştırması).
  - Cilt II 9.3: "program tanımlı tür" tanıtıldı, atıf Kısım 14.7.
- Tarama sonu biçim işleri:
  - Kural öncesi işlenen on kısma `std::` öneki (Cilt I 6, 8, 27; Cilt II 1, 2, 3, 8, 15,
    17, 18): kütüphane adları, iç isim alanları tam nitelenerek (`std::ranges::`,
    `std::views::`, `std::execution::`, `std::memory_order::`); üye adları öneksiz.
  - "İşleç" → "operatör": Cilt II 11.7 ve 15.8.
  - Klasör taramasında değişmeyen 22 dosyanın `son_kontrol` alanı tarama ayına getirildi.
- Cilt II Kısım 16 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-16.md`):
  - 16.1: tür dönüştürme işlevinde C++23 açık nesne parametresi; `bool`'a bağlamsal
    dönüşüm ve `explicit` dönüşüm işlevi.
  - 16.2: referans niteleyicisinin işlevin seçimini belirlemesi; `const&` sürümü.
  - 16.3: açık nesne parametresinin ilk değer alması; şablonun 16.2'deki sürümlerden
    farkı ve sarkan referans; atıflar Kısım 12.6 ve 6.13.
  - 16.4: taban sınıflar önce karşılaştırılır; ters çevrilmiş adaylar; Standart Notu
    kutusunun "Neden değişti" satırı P0515R0'a dayandırıldı.
  - 16.5: alt çizgisiz son ekler gelecekteki standartlaştırmaya ayrılmıştır.
  - 16.6: bileşik tür koşulları C++20/23 metnine getirildi; C++17 kuralı; C++20'nin
    sıkılaştırması ve parantezli ilk değer verme.
  - Sözlüğe üç kayıt.
- Cilt II Kısım 14 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-14.md`):
  - 14.2: Pimpl'de kurucu işlevin tanımı da kaynak dosyada; ikili uyumluluk standardın
    konusu değil; Hidden Friend'in sıradan aramada bulunmaması ve kazancı; `friend`
    `private` ve `protected` üyeleri açar; Thread-Safe Interface'in gerekçesi
    (`std::mutex`'i yeniden kilitlemek tanımsız davranış).
  - 14.3: `throw h;` dilimler, `throw;` dilimlemez; "maliyetsiz" çıktı.
  - 14.4: C++20'den beri bileşik türlerde deduction guide gerekmez.
  - 14.5: Scope Guard örneğinde boş gösterici denetimi ve `std::FILE`; Nifty Counter'da
    ortak sayaç ile yardımcı nesne ayrıldı, atıf Kısım 17.5; `std::ios_base::Init` tarifi.
  - 14.6: parametresiz `throw;` sözdizimsel olarak `catch` bloğuyla sınırlı değil.
  - 14.7: kendi karma türü; [namespace.std]/2 kuralı; yeni Standart Notu — C++20 (işlev
    şablonlarını özelleştirme yasağı, P0551R3).
  - 14.8: boş taban kuralının mixin zincirindeki yeri; `[[no_unique_address]]`.
  - Sözlüğe üç kayıt; README'de kutu sayısı otuz.
- Cilt II Kısım 13 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-13.md`):
  - 13.1: hata göndermeme garantisi `noexcept` belirtecinden ayrıldı; `std::vector`
    paragrafı Kısım 2.6'ya getirildi; atıflar.
  - 13.2: belirteç işlevin dışına hata ile çıkılmamasıyla tanımlandı; koşullu biçim
    örneği değişti; operatörün cevabı bildirimlere göre; `std::terminate` öncesinde
    yığının geri sarılması gerçeklemeye bağlı.
  - 13.3: gerekçe Kısım 6.3'teki statik/dinamik tür ayrımına bağlandı; C++17 Standart
    Notu kutusu düzeltildi (C++14'te de gösterici ataması ve geçersiz kılma denetleniyordu;
    "Neden değişti" P0012R1'e dayandırıldı).
  - 13.4: `std::current_exception` ve `std::rethrow_exception` hatayı ya da kopyasını
    gösterir; boş değerle `std::rethrow_exception` tanımsız davranış; `std::terminate`
    kuralı `std::thread`/`std::jthread` ile sınırlandı; atıf Kısım 15.5.
  - 13.5: işlev `try` bloğunun kapsamı alt nesnelerin ilk değer almasının tamamı.
  - Sözlüğe üç kayıt.
- Cilt II Kısım 12 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-12.md`):
  - 12.1: kapanış türü modelinde ayrılmış `__` adı yerine `Kapanis`; referansla
    yakalamada veri elemanının belirtilmemiş olması; `const` istisnası (`this` ile
    bildirilen parametre); `decltype`; işlev göstericisine dönüşüm koşulu (yakalama
    listesi boş, genelleştirilmiş lambda, `[=]`).
  - 12.2: referansla yakalamada `mutable` gerekmemesinin gerekçesi; `const` kapanış
    nesnesinde çağrı; algoritmaların işlev nesnelerini kopyalayabilmesi.
  - 12.3: ilk değerli yakalama terim olarak tanıtıldı; sahipliği taşımanın yolu;
    `size_t` yorumu çıktı.
  - 12.4: C++14 iddiası lambdayla sınırlandı; `auto` parametrede `decltype` yolu.
  - 12.5: örnek birden çok deyimli hesaplamayla değişti; `const` ikilemi düzeltildi.
  - 12.6: `auto f = ...` ilk değer ifadesindeki ad kuralı; `std::function` için maliyet
    iddiası çıktı; özyinelemeli açık nesne parametreli lambdaya `-> int`.
- Cilt II Kısım 11 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-11.md`):
  - 11.2: bellek ayrılıp ayrılmadığını standart belirtmez; geçici nesnenin tam ifadenin
    sonuna kadar yaşaması.
  - 11.3: sabit uzunluklu `std::span`'in uzunluğu saklayıp saklamadığını standart
    belirtmez.
  - 11.4: değer yokken `*o` tanımsız davranıştır.
  - 11.5: `std::variant`'ın değersiz kalabilmesi; `std::visit`'te aynı dönüş türü
    zorunluluğu; atıflar "Kısım 12.4" ve "Kısım 6.13"; `vptr` yaygın gerçekleme.
  - 11.6: hız iddiası çıktı; derleme zamanında bilinen, olası türlerin kümesidir.
  - 11.7: kaydırmada sağ operand tamsayı, karşılaştırmalar; temel türü belli `enum`'a
    doğrudan küme parantezli ilk değer verme kuralı.
  - Metinde `std::` önekleri; sözlüğe bir kayıt.
- Cilt II Kısım 10 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-10.md`):
  - 10.1: kod yorumundaki derleyici davranışı çıktı; akımlarda alan genişliği istisnası;
    `std::printf` kullanıcı tanımlı türler için genişletilemez.
  - 10.2: yalnızca geçersiz dizgi ve eksik argüman sentaks hatasıdır, fazla argüman
    geçerlidir; `consteval` olan `std::format_string`'in kurucusu; `std::vformat`'ta
    çalışma zamanı denetimi.
  - 10.3: genel yapıda dolgu hizalamaya bağlı, `L` seçeneği; işaret ve duyarlık satırları.
  - 10.4: atıf "Kısım 14.7"; `format` `const` üye işlev.
  - 10.6: hız iddiası çıktı; Unicode çıktısının koşulları.
  - 10.7: `std::getline`, `std::FILE*` ve `std::ostream&` biçimleri; kutunun "Neden
    değişti" satırı P0645R10'a dayandırıldı.
  - Terim tanıtımları ve sözlüğe dört kayıt.
- Cilt II Kısım 9 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-09.md`):
  - 9.1, 9.4: çağrı yığını ve dinamik bellek gerçekleme ayrıntısı olarak çerçevelendi;
    *HALO* çıkarıldı, yerine eşyordam durumu ve [dcl.fct.def.coroutine]/9 geldi.
  - 9.2: `co_yield` eşdeğerliği ve askıya alma kararı; tablo koşullu askıya almaya göre
    düzeltildi; eşyordam olamayan işlevlerin listesi tamamlandı.
  - 9.3: `std::coroutine_traits` ve özelleştirme koşulu; nesne parametresinin türü;
    `get_return_object` sırası; `return_value`/`return_void` kuralları.
  - 9.4: kendiliğinden yok etme, `destroy()` önkoşulu, `operator delete` araması.
  - 9.5: `await_transform` ve `operator co_await` sırası; askıya almanın `await_suspend`'den
    önce olması; `await_suspend`'in dönüş türleri.
  - 9.6: başka iş parçacığında devam ettirmenin standart güvencesi; görünmeyen yumuşak tire.
  - 9.7: doğrulanamayan "en çok eleştirilen" yargısı çıktı; kutunun "Neden değişti"
    satırı N3858'e dayandırıldı.
  - Terim tanıtımları ve sözlüğe üç kayıt.
- Cilt II Kısım 7 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-07.md`):
  - 7.1, 7.8: derleyici tanısına dayanan anlatım standardın söylediğine getirildi; kutudaki
    doğrulanamayan "Neden değişti" satırı kaldırıldı.
  - 7.2: `requires` cümlesinin dilbilgisi sınırı ve tam `bool` koşulu; sondaki biçim ve
    şablonlu işlev.
  - 7.4: bileşik gereklilikte `decltype((ifade))` ve `noexcept`; sıklık iddiası çıktı.
  - 7.5: kısıtsız `f4` eşdeğer biçimlerden çıkarıldı; atıf düzeltildi.
  - 7.6: iteratör kavramları C++17 kategorileriyle birebir aynı değil; etiket denetimi.
  - 7.7: kısıt sıralamasının koşulları; *subsumption* = kapsama; atomik kısıtların özdeşliği.
  - `std::` önekleri, `requires` cümlesi/ifadesi terim tanıtımları; sözlüğe dört kayıt.
- Cilt II Kısım 6 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-06.md`):
  - 6.1: vtable/`vptr` yaygın gerçekleme olarak çerçevelendi; standardın hükmü son geçersiz
    kılan; boyut ve satır içi yerleştirme iddiaları gerçekleme.
  - 6.2: kurucu/sonlandırıcı içindeki sanal çağrı [class.cdtor]/4'e göre ve gerekçesiyle.
  - 6.4: covariance koşulları; 6.5: kurucu belirleyicileri; 6.6: geçersiz kılma erişimden
    bağımsızdır.
  - 6.7: `private` tabana dönüşüm türemişin içinde geçerli; 6.9: `protected` erişim statik
    türe bağlı.
  - 6.8: boş taban alt nesnesi koşullarıyla sıfır boyutlu; `sizeof` değerleri ve kütüphane
    iddiası gerçekleme; yeni Standart Notu — C++20 (`[[no_unique_address]]`).
  - 6.10: `struct` varsayılanı, kurulma sırası, yerleşim sırası belirtilmemiş.
  - 6.11: `sizeof` çıktısı ve derleyici tanı metinleri çıktı; silinmiş kurucu kuralı.
  - 6.13: CRTP cümlesi, atıflar. Standart Notu sayısı 29. Sözlüğe dört kayıt.
- Cilt II Kısım 5 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-05.md`):
  - 5.2: tag dispatching C++17 öncesindeki yollardan biri (kapalı sayım kalktı).
  - 5.3: `std::decay` `volatile`'ı da düşürür; çürüyen tür.
  - 5.4: "`static if` adıyla da anılır" çıktı; seçilmeyen dal yalnızca şablon örneklenirken
    örneklenmez, şablon dışında iki dal da denetlenir; bağımsız isimler seçilmeyen dalda da
    aranır; kutunun "Neden değişti" satırı P0128R1'e göre.
  - 5.5: `std::declval` için "tanımı yoktur" yerine ODR kuralı; ifadenin türü referans
    değil (Kısım 1.1.2); referans dönüş türünün gerekçesi.
  - 5.6: hata mesajının uzunluğu derleyici davranışı; standart yalnızca mesajı önerir.
  - 5.7: çıkarıma katılmayan işlev parametresidir; `T` başka nereden gelir.
  - Terim tanıtımları, atıf biçimi, `std::` önekleri. Sözlüğe iki terim.
- Cilt II Kısım 4 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-2-kisim-04.md`):
  - 4.1: "dört grup" yerine üç biçim (her biri paket olabilir); başlık değişti. Tür olmayan
    parametre türleri yapısal tür tanımına göre.
  - 4.2: açık örneklemede sınıf tanımı başlıkta kalır; taşınamayan işlevler (dönüş türü
    çıkarılan, `inline`, `constexpr`); derleme süresi iddiası çıktı.
  - 4.5: C++17 öncesinde özyineleme tek yol değildi (ilk değer listesinde paket açma).
  - 4.7: kutunun "Neden değişti" satırı P0091R3'ün gerekçesine göre.
  - 4.8: geçersiz tür ya da ifade; yerleştirme yerleri ve doğrudan bağlam dışı hatalar.
  - 4.9: bağımlı çağrıda olağan arama tanım noktasından, ADL örnekleme noktasından da;
    yeni Standart Notu — C++20 (`typename`'in yazılmayabildiği bağlamlar).
  - 4.11: yeni Standart Notu — C++20 (`std::iterator_traits`'in üye türleri);
    gösterici özelleştirmesinde `value_type` `std::remove_cv_t<T>`.
  - 4.12: Cilt I 23.7 atfı; 4.13: `std::apply` ile INVOKE ilişkisi.
  - Terim tanıtımları ve `std::` önekleri. Standart Notu sayısı 28. Sözlüğe yedi terim.
- Cilt I Kısım 26 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-26.md`):
  - 26.1: `std::ios_base` şablon değil; standart akım nesneleri `char` için dört, `wchar_t`
    karşılıkları anıldı; tamponlama yerine `std::cerr`'in her çıkıştan sonra boşaltılması;
    "akım", "tampon", "yazı akımı" tanıtıldı.
  - 26.2: `>>` okunan türe göre durur; `std::cin.ignore()` tek karakter atar, satırın kalanı
    için iki argümanlı biçim.
  - 26.3: durumu üç bit belirler, `goodbit` sıfır değeridir; tablo satırları standarda göre;
    `eofbit` başarısız okumaya değil girdinin sonuna varılmasına bağlı.
  - 26.4: manipülatör tanımı ve başlıkları (`<ios>`, `<iomanip>`, `<ostream>`); alan genişliği
    tanıtıldı, `std::setw`'in uygulandığı işlemler.
  - Kısım genelinde `std::` öneki. Sözlüğe beş terim eklendi.
- Cilt I Kısım 25 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-25.md`):
  - 25.1: atıf 18.6 → 18.5; `BasitAkilli` kopyalanırsa çifte silme (Kısım 13.5).
  - 25.2: kopyalanamazlık bildirim tablosunun sonucu değil, standart kopyalama işlevlerini
    `= delete` ile bildirir; `std::make_unique` gerekçesi C++20'ye göre; yeni Standart Notu —
    C++17 (argümanların karışarak değerlendirilmesi ve sızıntı).
  - 25.3: kontrol bloğu kural değil tanım; standart yönetim bilgilerinin yerini belirtmez,
    `std::make_shared` için tek ayırmayı önerir.
  - 25.4: döngüsel başvuru nesneler arasında; terim tanıtıldı.
  - 25.5: maliyet eşitliği yerine sayaç yok, gösterici ve silici saklanır; "silici"
    tanıtıldı; çifte silme tanımsız davranış; kural "`new` ile oluşturulmamış" nesneye göre.
  - Kısım genelinde `std::` öneki. Standart Notu sayısı 26. Sözlüğe iki terim eklendi.
- Cilt I Kısım 24 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-24.md`):
  - 24.1: "kapanış türü", "kapanış nesnesi" ve "çağrı operatörü" tanıtıldı; "türünü
    yazamazsınız" → türün adı yoktur.
  - 24.2: C++20'de geri dönüş türü ya da `mutable` yazılacaksa parantezler zorunlu; yeni
    Standart Notu — C++23 (parantezsiz yazım).
  - 24.3: "varsayılan yakalama" tanıtıldı, örtülü yakalamaya bağlandı; sarkan referans
    örneğinde "HATA" yorumu → kod geçerli, dönen lambdayı çağırmak tanımsız davranış;
    üye işlevde `[=]` `*this`'i referansla yakalar; yeni Standart Notu — C++20 (`[=]` ile
    örtülü `*this` artık önerilmiyor, `[=, this]`).
  - 24.4: referansla yakalamada `mutable` gerekmemesinin gerekçesi [expr.prim.lambda.capture]/13'e
    göre; kopyanın kapanış nesnesinin veri elemanı olması (/11).
  - 4.4: madde listesi biçimi düzeltildi. Standart Notu sayısı 25. Sözlüğe üç terim eklendi.
- Cilt I Kısım 23 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-23.md`):
  - 23.1: "kap", "algoritma", "iteratör" İngilizce karşılıklarıyla tanıtıldı.
  - 23.2: kategori tablosuna bitişik iteratör eklendi (C++17'de tanımlandı, C++20'de ayrı
    kategori); `std::vector` ve `std::array` bu satıra taşındı; kategori adları tanıtıldı;
    girdi/çıktı tanımı düzeltildi; `iterator_traits` atfı Cilt II 4.11.
  - 23.4: grup adları, karma tablosu, karma işlevi ve kap uyumlandırıcısı tanıtıldı;
    birleşik kaplar "anahtarlarına göre dizili tutar".
  - 23.6: `push_back` sonrası tanımsız davranış yeniden yer ayırmaya bağlandı;
    `std::vector`, `std::list`, `std::map` geçersizleşme kuralları [vector.modifiers],
    [list.modifiers], [associative.reqmts]'e göre tamamlandı.
  - Kısım genelinde kütüphane adlarına `std::` öneki; sözlüğe on terim eklendi.
- Cilt I Kısım 22 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-22.md`):
  - 22.3: şablon parametreleri "dört grup" değil üç biçim (tür, tür olmayan, şablon şablon);
    parametre paketi bunlardan biri `...` ile bildirilince olur; terimler tanıtıldı.
  - 22.4: CTAD'in açılımı; atıf Cilt II 4.7.
  - 22.5: "örnekleme" ve "açık örnekleme" tanıtıldı; örtülü örneklemede yalnızca gereken
    üye işlev tanımlarının üretilmesi [temp.inst]'e göre daraltıldı; "kaynak dosyada
    tanımlarsanız bağlayıcı hatası alırsınız" yerine [temp.pre]/10 (program hatalı, tanı
    gerekmez; açık örnekleme yolu); "üç şeyden biri" Kısım 2.7 ile uyumlandı.
  - 22.6: "standart kütüphanenin tamamı şablonlardan oluşur" → "büyük bölümü"; SFINAE
    açılımı; atıflar Cilt II 7 ve 18. 22.2 atfı Kısım 4.2. Sözlüğe dört terim eklendi.
- Cilt I Kısım 21 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-21.md`):
  - Kısım başlığı "Bileşik Nesneler" → "Composition" (yazar kararı: "bileşik" sözlükte
    aggregate'in karşılığı); 21.2'deki "bileşik nesne" kaldırıldı; composition sözlükte
    çevrilmeyenlere eklendi; iki geçiş metni uyumlandı.
  - 21.3: `std::unique_ptr` elemanlı `Kayit` kopyalanamaz (örtülü kopyalama işlevleri
    silinmiş sayılır); silinme kuralı işlev işlev; derleyicinin yazdığı işlevlerin yerleşik
    türden elemanlarla ilişkisi daraltıldı; kod örneğine kopyalama (sentaks hatası) ve
    taşıma satırları eklendi.
  - 21.4: kod yorumundaki doğrulanamayan "40 işlev" kaldırıldı; arayüzün dışarıya açılması
    `public` kalıtımla sınırlandı.
- Cilt I Kısım 20 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-20.md`):
  - 20.1: "`std::string` Rule of Zero'ya uyar" düzeltildi: kurala uyan, kaynak yönetimini
    `std::string` gibi veri elemanlarına bırakan sınıftır.
  - 20.2: `[]`'in geçerli indis sınırı (`s[s.size()]` boş karakteri verir; oraya başka değer
    yazmak tanımsız davranış); `at` `size()` ve ötesi için `std::out_of_range` gönderir.
  - 20.5: `c_str()` göstericisi ömür bitince geçersiz olur; `const` olmayan üye işlevlerin
    çoğu ya da nesneyi değiştirebilecek bir işlev (`std::getline`) geçersiz kılabilir.
  - 20.6: standart kısa yazıların nerede tutulacağını belirlemez; "gerçeklemeye bağlı" ve
    "tipik olarak 15" kaldırıldı; terim tanıtıldı; `const` referans önerisinin SSO'ya bağlanan
    çıkarımı düzeltildi; atıf Cilt II 11.2. Sözlüğe bir terim eklendi.
- Cilt I Kısım 19 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-19.md`):
  - 19.1: "dinamik tür" ve "statik tür" tanıtıldı; "her ikisi de çok biçimlilik gerektirir"
    daraltıldı (dinamik türü sorgulamak için taban sınıf çok biçimli olmalı; değilse
    `typeid` statik türü verir, `dynamic_cast` ile aşağı dönüşüm sentaks hatası); `vptr`
    gerçekleme ayrıntısı olarak Cilt II 6.1'e bırakıldı.
  - 19.3: `name()` biçimi gerçeklemeden gerçeklemeye değişebilir.
  - 19.4: `dynamic_cast`'in maliyeti standartta belirtilmez; denetim yalnızca aşağı
    dönüşümde. Sözlüğe iki terim eklendi.
- Cilt I Kısım 18 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-18.md`):
  - 18.1: "hata", "hata göndermek", "yakalamak" tanıtıldı. 18.3: "hata nesnesi"; isimlendirilmiş
    nesnenin "ömrü" gerekçesi düzeltildi; standart hata sınıflarının kopyalanması hata
    göndermez; dilimlenme `catch` parametresinde.
  - 18.4: kütüphanenin gönderdikleri standartta yazılanlarla sınırlandı; şema "bir kısmı";
    "ilkel tür" → "yerleşik tür" ve gerekçesi.
  - 18.5: geri sarmanın kapsamı; uygun `catch` yoksa `std::terminate` (geri sarma
    gerçeklemeye bağlı); "yığının geri sarılması" terimi.
  - 18.7: "`throw;` yalnızca `catch` içinde geçerlidir" yanlışı düzeltildi.
  - 18.8: örtülü `noexcept`'in koşulları, `std::terminate`; yeni Standart Notu — C++11
    (gerekçe satırı yok; sayı 23); Cilt II 2.6 atfının zamanı.
  - 18.9: taban sınıf kısımları; devreden kurucu istisnası (Kısım 12.12). Sözlüğe dört terim.
- Cilt I Kısım 17 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-17.md`):
  - Terimler tanıtıldı: kalıtım, taban sınıf, türemiş sınıf (17.1); çok biçimlilik, sanal
    işlev, geçersiz kılma, çok biçimli sınıf (17.6); saf sanal işlev, soyut sınıf, somut
    sınıf (17.8). 17.5 başlığı "gölgeler" oldu (sözlük uyumu).
  - 17.1: kalıtım üyelerin devralınması; is-a yalnızca `public` kalıtımda. 17.2: Cilt II 6.7.
  - 17.4: upcasting gösterici/referans dönüşümü; `private`/`protected` kalıtımda erişim
    ölçütü ("güvenli" ifadesi düzeltildi).
  - 17.5: üye arama; "kendiliğinden" işlev yüklemesi olmaz, `using` ile taşınır.
  - 17.6: geçersiz kılmada niteleyiciler; "`virtual` bildirmek yeterli" yanlışı düzeltildi
    (gösterici/referans, `this`); farklı parametreli işlev gölgeler.
  - 17.7: tanımsız davranış taban göstericisiyle silme koşuluna bağlandı; sızıntı ve
    derleyici uyarısı ifadeleri kaldırıldı.
  - 17.8: saf sanal işlev tanımlanabilir; çok katmanlı soyutluk ölçütü.
  - 17.9: örneğin dayandığı soyut olmayan `Sekil`. Sözlüğe on terim, çevrilmeyenlere bir
    satır eklendi.
- Cilt I Kısım 16 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-16.md`):
  - Terimler tanıtıldı: tür eş ismi, isim alanı, isim alanı eş ismi, global isim alanı,
    `using` bildirimi ve direktifi, isimsiz isim alanı, `inline` isim alanı.
  - 16.1: "`typedef` ile şablon yazılamaz" (Kısım 22, Cilt II 4.10); işlev göstericisi ve dizi
    örneği. 16.2: global isim alanının kapsamı.
  - 16.3: `using` bildiriminde birden çok isim (C++17); başlık dosyası öğüdü isim alanı
    kapsamıyla sınırlandı.
  - 16.4: `static` C++'ta da geçerli; işlevler; koda tür eklendi.
  - 16.5: gerçeklemeye bağlı `sort(v.begin(), v.end())` örneği `getline(std::cin, s1)` ile
    değiştirildi ve nedeni açıklandı; kural operatör ifadelerini kapsar; "operatör
    yüklemeleri nitelenerek çağrılamaz" yanlışı düzeltildi (14.4 ile tutarlı); `friend`
    koşulu; boşa giden Cilt II Kısım 4 atfı → 14.4; `std::` öneki. 16.6: "çoğu bakımdan".
    Sözlüğe dokuz terim eklendi.
- Cilt I Kısım 15 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-15.md`):
  - 15.1: "ömür kategorisi" *(storage duration)* tanıtıldı; statik için "ilk kullanımda"
    yanlışı düzeltildi (blok içinde akış bildirime ilk geldiğinde; blok dışında ertelenmesi
    gerçeklemeye bağlı); `thread_local` satırı; Kısım 3.2, Cilt II 17.5 ve Kısım 27 atıfları;
    dinamik ömrün ölçütü.
  - 15.2: kurucu çağrısı örneğe bağlandı; ilk değer verilmeyen yerleşik tür elemanları;
    `std::malloc`/`std::free`; boş göstericiye `delete`/`delete[]`.
  - 15.3: "derleyicinin bildirmek zorunda olmadığı" kusurlar.
  - 15.4: sıradan `new` ifadesiyle sınırlandı; Kısım 18 atfı; `std::nothrow` ön duyurusu.
  - 15.5: "18.5'te görülmüştü" yön hatası düzeltildi; geri sarma yakalanan hatayla
    sınırlandı; "çıplak `new`"; kaplar (Kısım 23.4).
  - Kısım 3.2 ve 3.3'te "ömür türü" → "ömür kategorisi" (terim uyumu). Sözlüğe bir terim
    eklendi.
- Cilt I Kısım 14 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-14.md`):
  - 14.1: ölçüt operatörün tür için doğal anlamı; 14.2: `operator new`/`delete` (ve dizi
    biçimleri) istisnası, C++23 `static operator()`/`operator[]`; isim alanı atfı.
  - 14.3: "sol operand `this`" yerine `*this`; kullanıcı tanımlı dönüşüm; örneğin dayandığı
    kurucu işlev koda eklendi; yeni Standart Notu — C++20 (`==`/`!=` için yer değiştirmiş
    aday; C++23'te eşleşen `operator!=` koşulu; gerekçe satırı yok; sayı 22).
  - 14.4: `friend` işlevin isim alanı; nitelenmiş çağrıda bulunmaması; "16.5'te demiştik"
    yanlışı düzeltildi.
  - 14.5: "diğerleri türetilir" yanlışı düzeltildi; C++20'de yeniden yazma; `<=>` terimi.
  - 14.6: geri dönüş türleri gelenektir. Sözlüğe bir terim eklendi.
- Cilt I Kısım 13 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-13.md`):
  - 13.1–13.2: "özel üye işlevler" ve "üye üye kopyalama" tanıtıldı; örtülü bildirim,
    varsayılan kurucunun bastırılması, silinmiş sayılma, taban sınıfların önce kopyalanması.
  - 13.3: kopyalayan kurucunun kuralı aynı türden L-Value; "değer döndüren işlevin dönüşü"
    yanlışı düzeltildi (C++17'de PR-Value'dan ilk değer verilirken kurucu çağrılmaz; yerel
    nesnede eleme ya da taşıma, parametrede taşıma).
  - 13.7: taşımanın ölçütü; `noexcept` atfı; kaynağı devralınmış nesnenin geçerli durumu;
    taşıyan atamanın eski kaynağı; seçim kuralı; silinmiş taşıyan işlev.
  - 13.9: Rule of Zero kutusu daraltıldı, `std::` öneki, sanal sonlandırıcı atfı.
  - 13.11: atlanan elemanın ilk değeri; derleyici uyarısı yerine standardın sonucu.
  - 13.12: C++17 zorunlu eleme ve yerel nesnede izinli eleme; "`const` dönüş değeri
    kopyalanmak zorunda" yanlışı düzeltildi (sorun atamada); referansı kullanmak tanımsız
    davranış; Cilt II 3.5 atfı. Sözlüğe bir terim eklendi.
- Cilt I Kısım 12 (klasör klasör tarama, iki panel; iddia tablosu `tarama/2026-11/cilt-1-kisim-12.md`):
  - 12.1–12.5: "başlıca" öğeler; "erişim belirleyicisi" tanıtıldı, `protected` farkı ve `friend`
    istisnası; 12.4'te Kısım 2.3 ile çelişen "bağlam denetimi" yerine yükleme çözümlemesi,
    isim aramanın sırası (önce yerel kapsam), erişilemeyen `private` öğenin koşulu; modül
    istisnası.
  - 12.6–12.9: `this` standardın tanımıyla, gizli parametre gerçeklemenin yöntemi; `const` üye
    işlev kuralı (`mutable`, `const` referans/gösterici, sonlandırıcı); `= default` atfı; açık
    sonlandırıcı çağrısında ömrün bittiği an, `placement new`, sanal sonlandırıcı.
  - 12.10–12.12: listede olmayan elemanın ilk değeri; referans ve `const` elemanlar;
    "devretme" ve "devreden kurucu işlev" tanıtıldı; tanı istenmeyen hata kalıbı; "sınıf içi
    ilk değer kod çalıştırmaz" yanlışı düzeltildi.
  - 12.13–12.18: dönüştüren kurucu işlevin tanımı; `static` veri elemanı istisnaları;
    `static` üye işlevde "nesne belirtmeden"; yalnızca sınıf içinde bildirilen `friend`
    işlevin ADL ile bulunması; geçici nesne ve C++17 PR-Value modeli; içsel tür terimi.
    Sözlüğe dört terim eklendi.
- Cilt I Kısım 11 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-11.md`):
  - 11.1: "bağlayıcı hata verir" yerine standardın sonucu (program hatalı, tanı istenmez);
    `inline` işlevin iki koşulu; ortak başlığın koşulları "çoğunlukla" sağladığı.
  - 11.2: standart satır içi yerleştirmeyi tercih olarak söyler, zorlamaz; terim tanıtıldı.
  - 11.3: liste kapalı değil; adlandırılmış modül istisnası; `consteval`; atıflar.
  - 11.4: "Kısım 12.14'te görmüştük" yanlışı düzeltildi; yapılamayan şey paylaşılan tek
    değişkendi; `inline` değişken kuralı; Standart Notu'na `constexpr` `static` veri
    elemanları eklendi, doğrulanamayan gerekçe satırı kaldırıldı. Sözlüğe bir terim eklendi.
- Cilt I Kısım 10 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-10.md`):
  - 10.2: `std::malloc`; "aşağı dönüşüm" tanıtıldı; yanlış aşağı dönüşüm tanımsız davranış;
    `dynamic_cast` öğüdü taban sınıfın çok biçimliliğine bağlandı.
  - 10.3: "`const` bir bağlantı" yerine "`const T*` ya da `const T&`" ("bağlantı" kitapta dil
    bağlantısı anlamında); meşru kullanım kurala hizalandı.
  - 10.4: "bit örüntüsüne dokunmaz" ve "tanımsız davranışa yakın" kaldırıldı; gösterici ile
    tamsayı eşlemesi gerçeklemeye bağlı, gidiş-dönüş güvencesi; katı örtüşme kuralı.
  - 10.5: sanal işlev koşulu yalnızca aşağı dönüşümde; referanslar; atıflar.
  - 10.6: C tarzı dönüşümün yorumlanma sırası standarttaki gibi. Sözlüğe bir terim eklendi.
- Cilt I Kısım 9 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-09.md`):
  - 9.1–9.3: terim tanıtımı; imzada isim alanı ve sınıf, şablonlarda geri dönüş türü; çağrının
    çözülme sırası standardın kuralı olarak, argümana bağlı arama, erişilemeyen yükleme.
  - 9.4: uygunluğun tanımı; "uygun aday" ve "çift anlamlılık" tanıtıldı; derleyici mesajı
    kaldırıldı.
  - 9.5–9.6: "aynı kategoride çift anlamlılık" yanlışı düzeltildi; ek sıralama kuralları
    (Cilt II 1.1.6); yükseltme genel kural olarak (numaralandırma, geniş karakter türleri);
    tam uyum listesi açık uçlu; `0`/`nullptr` örneği.
  - 9.7: koşulların mantığı ve nicelemesi düzeltildi. 9.8: Kısım 7.3 ile tutarlı.
  - 9.9: isim kodlaması gerçeklemenin yöntemi; `extern "C"` yükleme kuralı;
    `extern "C" { #include }` kalıbı yerine bildirimler. Sözlüğe iki terim eklendi.
- Cilt I Kısım 7 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-07.md`):
  - 7.1, 7.3: işlev yüklemesi, imza ve yükleme çözümlemesi atıfları; "yüklemeyi tetikler"
    yanlışı ve ters kurulmuş neden-sonuç düzeltildi; "sentaks hatası: çift anlamlılık".
  - 7.2: "sentaks hatası"; varsayılan argümanın "bu bildirimi gören tanımda" yeniden
    yazılamayacağı; başlık dosyası öğüdünün gerekçesi.
  - 7.4: seçim derlemede, değer her çağrıda; "farklı dosyalarda farklı davranır" yanlışı
    düzeltildi: varsayılan argüman ODR'ye tabidir, farklı çeviri birimlerinde farklı vermek
    programı hatalı yapar; `inline` işlevler için ek koşul. Yeni Standart Notu — C++20
    (gerekçe satırı yok; sayı 21).
- Cilt I Kısım 5 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-05.md`):
  - 5.1: `enum` tamsayı türü değildir (C'den farklı olarak); türün değerleri
    numaralandırıcılarla sınırlı olmayabilir.
  - 5.2: "derlenir" → "geçerli"; derleyici uyarısı yerine "artık önerilmiyor"un anlamı (gerçek
    sayıyla işlemler de); üçüncü sorun yalnızca temel tür belirtilmediğinde; ileri bildirim
    örneği; "C dilinde temel tür `int` olmak zorundadır" yanlışı düzeltildi.
  - 5.3: `static_cast` atfı; `enum class`'ın ileri bildirilebildiği.
  - 5.4: Standart Notu kutusu düz metne alındı (Standart Notu sayısı 20).
  - 2.6: "ileri bildirim" terimi tanıtıldı. Sözlüğe iki terim eklendi.
- Cilt I Kısım 4 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-04.md`):
  - 4.2: üst düzey `const` tanıtıldı, gösterilen nesnenin `const`luğu örneklendi; `auto&` her
    zaman L-Value referanstır, `int&` R-Value'ya bağlanmaz; `auto&&` ve aralık tabanlı `for`
    atıfları; "her zaman bağımsız kopya" genellemesi düzeltildi.
  - 4.3: "çürüme" terimi; referans kalıplarında çürüme olmaz.
  - 4.4: `size_type` gerçeklemeye bağlıdır; derleyici uyarısı yerine dönüşümün sonucu; lambda,
    şablon ve iteratör atıfları.
  - 4.5: kural cümlesi kendi örneğiyle tutarlı; Standart Notu'nda eşittirsiz yazım ve türün
    tek elemandan çıkarılması.
  - 4.6: sondan yazımın `decltype` ile kullanımına atıf; geri dönüş türü çıkarımının koşulları
    (`return`'süz işlev, özyineleme), başlık dosyasında `inline`. Sözlüğe iki terim eklendi.
- Cilt I Kısım 3 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-03.md`):
  - 3.1: copy-list-initialization tanıtıldı; 3.3: `int()` ifadesi; 3.5: argüman geçirme ve
    değer döndürme de copy-initialization'dır, "tek farkı" yerine "en önemli farkı".
  - 3.7: daraltıcı dönüşümün standarttaki listesi ve sabit ifade istisnası; `char`'ın değer
    aralığı gerçeklemeye bağlıdır; "taşma" yanlışı düzeltildi; "derlenir" → "geçerli".
  - 3.8: kural standardın kuralı olarak; asıl most vexing parse örneği eklendi (örnek, `Diger`
    alan kendi `Kutu` sınıfıyla).
  - 3.9: `std::initializer_list` önceliğinin koşulları, boş küme parantezi, `std::` öneki.
  - 3.10: C++20'de kullanıcının *bildirdiği* kurucu işlev; sınıf içi ilk değer ve referans
    elemanlar; atıf Cilt II 16.6. Sözlüğe üç terim eklendi.
- Cilt I Kısım 2 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-02.md`):
  - 2.1–2.3: Bildirimin yetmediği durumlar; kapsam tablosu (numaralandırma, şablon parametresi,
    işlev parametresi, etiketler); gölgelenmenin istisnaları; argümana bağlı aramaya atıf.
  - 2.4: L-Value/R-Value tarifleri istisnalarıyla; işlev çağrısının üç kategorisi; C/C++ farkı
    kutudan düz metne alındı, atama ve koşul operatörü eklendi; referans bağlamada "tür aynı
    olmak zorundadır" yanlışı düzeltildi; `str.size()` "0 döner" yanlışı düzeltildi; "geçerli ama
    belirtilmemiş".
  - 2.5: Öznesi "gerçekleme"; 2.6: gösterici ve referans gerekçeleri; 2.7: ODR'de tanı istenmez,
    `inline` değişkenler, modüller; 2.8: C++14, basamak ayırıcının yeri, `long long`.
  - Kod yorumları "sentaks hatası"/"geçerli" oldu; sözlük güncellendi; Standart Notu sayısı 21.
- Cilt I Kısım 1 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-01.md`):
  - 1.1: C sürümü (C17) belirtildi; atlama izni Kısım 1.4, 1.5 ve 1.10 ile sınırlandı.
  - 1.2: C'de `bool` `_Bool`'a genişler; `sizeof` sonuçları sayıyla yazılmaz; `<=>` ve çok
    karakterli ya da Türkçe harfli sabitler kuralın dışında; temel karakter kümesi tanıtıldı.
  - 1.3: `const T*` dönüşümü C–C++ farkı değildir (Kısım 6.2).
  - 1.5: `NULL` tanımı gerçeklemeye bağlıdır; örnek `func(0)`/`func(0L)` ile; `nullptr` örtülü
    dönüşümü; boş gösterici sabiti tanıtıldı.
  - 1.6: Tanımsız davranış; örtülü işlev bildirimi C99 ile kalktı.
  - 1.7: Atama ve koşul operatörü eklendi.
  - 1.8: C'de temel tür `int` olmak zorunda değildir; numaralandırıcı ve temel tür tanıtıldı.
  - 1.10: C dil bağlantısı; makrolar `std`'de değildir; küresel kapsam belirtilmemiştir.
  - Sonraki kısımlara verilen atıflar geçmiş zamandan geniş zamana çevrildi.
- Cilt I Kısım 0 (klasör klasör tarama; iddia tablosu `tarama/2026-11/cilt-1-kisim-00.md`):
  - 0.1: İlkeler tasarım hedefi olarak yazıldı; `vptr` gerçekleme olarak anıldı; `std::vector`
    için hız değil bitişik depolama ve sabit zamanlı erişim.
  - 0.2: Standart Notu tanımı `BAKIM.md`'ye uyduruldu.
  - 0.3: Dokuz çeviri aşaması; çeviri birimi tanımı; ODR ve hata mesajı anlatımı yumuşatıldı;
    araç terimleri tanıtıldı.
  - 0.4, 0.5: `inline` `static` veri elemanı; `#pragma once`; `main`'in sonuna ulaşma kuralı.
  - `BAKIM.md`'ye kütüphane adı kuralı, `YOL_HARITASI.md`'ye tarama yöntemi ve akıcılık aşaması
    eklendi.
- Cilt I Kısım 27 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-1-kisim-27.md`):
  - 27.1: `std::terminate` kuralı `joinable()` nesnelerle sınırlandı; taşıyarak atama ve taşınmış
    nesne eklendi.
  - 27.2: Data race koşulları aynı iki erişime bağlandı, "en az biri atomik değil" eklendi;
    "200000 değil" ve gerçekleme anlatımları çıktı (`ThreadSanitizer` adı dahil); `const`
    stratejisine `mutable` istisnası ve standart kütüphane güvencesi eklendi.
  - 27.3: "Program kilitlenir" sonuçlarına ayrıldı; `scoped_lock` (C++17) eklendi.
- Cilt II Kısım 8 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-2-kisim-08.md`):
  - 8.1: "Çöker" yerine tanımsız davranış; sayısal algoritmaların ranges sürümü yok; güvenlik
    kazancı aralığın kendisi geçirildiğinde.
  - 8.2, 8.3, 8.4: Kap uyumlandırıcıları ayrıldı; `sized_range` zincirin dışında; verim
    iddiası varlığı bilinen elemanın aranmasına bağlandı; görünüm tanımı standarda çekildi.
  - 8.5, 8.7: `filter_view` önbelleği ve geçersizleşme; R-Value kap ve `owning_view`; `take`
    altındaki fazladan ilerleme. "İşlevsel programlamadan ödünç" cümlesi doğrulanamadığı için
    çıktı.
  - 8.6, 8.8, 8.10, 8.11: Sözlükteki terimler; `subrange` iteratör ve sentinel paketler;
    `views::common` örneği sorunu gösterecek biçimde değişti; ödünç aralık ölçütü; Standart
    Notu'ndaki "derleme zamanında yakalanır" yanlışı düzeltildi. Sözlüğe "amortize sabit zaman"
    eklendi.
- Cilt II Kısım 18 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-2-kisim-18.md`):
  - 18.1: C++11 gövde listesi N3337'ye göre; `&&` ve `||`; lambda çağrı işleci şartı;
    "gelinmemelidir" kuralı `static`/`thread_local` ve `goto` ile sınırlandı, literal tür
    olmayan yerel değişken ayrıldı.
  - 18.2: Kurucu şartı nesneyi oluşturan, gövdesi yazılmış kurucuya sınırlandı; literal tür
    kavramı ve şartları; C++20 öncesi trivial sonlandırıcı; `mutable` istisnası.
  - 18.3: İvedi çağrı kuralı ivedi işlev bağlamıyla ve değerlendirilmeyen işlenenlerle
    sınırlandı; ivediliğin yayılması anıldı. Sözlüğe "ivedi işlev bağlamı" eklendi.
  - 18.4: "Derleme zamanında olur" ve "`main`'den önce" anlatımları kalktı, Kısım 17.5'e atıf
    verildi; yanlış olan Cilt I 12.14 atfı düzeltildi; tablo "`const` yapar mı" oldu.
- PR-Value Cilt I 2.4.3'te tanıtıldı (GL-Value da anıldı); 12.17 buraya atıf veriyor.
- İki cildin ön metnine standart ufku yazıldı. Cilt II'de C++23'e ilk girilen yerlere, mevcut
  metne dokunulmadan **Standart Notu — C++23** kutuları eklendi: 8.6, 8.11, 9.7, 10.6, 12.6,
  16.3, 18.1. `BAKIM.md`'ye bu kutuların kuralı yazıldı; sözlüğe "açık nesne parametresi"
  eklendi.
- Cilt I ve geçişlerinin `son_kontrol` etiketi cildin ufkuna uyduruldu: `(C++23)` yerine
  `(C++20)`; tarihler değişmedi. `BAKIM.md`'ye etiketin anlamı eklendi.
- Cilt I Kısım 6 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-1-kisim-06.md`):
  - 6.1: `extern const` bildirimi ve varsayılan kurucusuyla ilk değer alan sınıf türleri
    ayrıldı; C'de `const` değişkenin ilk değersiz tanımlanabildiği yazıldı.
  - 6.2: "C'de bu dönüşüm serbesttir" ve "C'de derlenir" yanlıştı; C'de de kısıt ihlalidir.
    Başlık "`const`luğu koruyan iki kural" oldu. Yazı sabitini doğrudan değiştirme sentaks
    hatasıyla sınırlandı; `const_cast` ve C'deki tanımsız davranış eklendi.
  - 6.5: Örtülü iç bağlantı kuralının istisnaları eklendi.
  - 6.6: "Derleyici ... çalıştırmaz" anlatımı standardın diliyle yazıldı; `consteval` eklendi.
- Cilt II Kısım 3 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-2-kisim-03.md`):
  - 3.1: Eliminasyon bağlamları standarda göre (eşyordam parametresi, sabit ifade ve sabit
    ilk değer verme istisnası); aynı türden PR-Value ile ilk değer verme ayrıca anlatıldı.
  - 3.2, 3.4, 3.6: "Derleyiciye ve optimizasyon seviyesine bağlıdır" anlatımları çıktı.
  - 3.3: İlk paragraf 1.1.5'e uyduruldu; kural genelleştirildi; `throw`'da kopyalayan
    kurucu şartı; trivial türlerde ek geçici nesne istisnası; C++17 öncesi yıkım sırası.
  - 3.4: Kurucu seçimi X-Value için yükleme çözümlemesiyle; örtülü taşımanın C++23, C++20 ve
    C++11–17 kuralı (Kısım 1.1.2'nin Standart Notu artık buraya gerçek bir atıf veriyor).
  - 3.5, 3.7: `const T` dönüş türü eliminasyonu değil taşımayı engeller; koşullu dönüş
    kopyalanır; `if`/`return` yazımında NRVO izinli; parametre istisnası.
  - 2.7: Giriş cümlesi iki senaryoyu doğru ayırıyor (ikincisinde taşıyan kurucu çağrılır).
  - Terim sözlüğüne "uygun" *(eligible)* eklendi.
- Cilt II Kısım 2 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-2-kisim-02.md`):
  - 2.1: Bildirilmemiş işlev çağrısının sonucunu kalan yüklemeler belirler; silinmiş olarak
    tanımlanan örtülü ya da ilk bildiriminde `= default` taşıyan işlevlerin yok sayılması.
  - 2.2, 2.6, 2.7: "Derleyici uyarı vermez" cümleleri standarda göre yazıldı.
  - 2.4: Örnekteki fark `is_trivially_copyable`'a değil `is_trivially_default_constructible`'a
    yansır.
  - 2.5: "Aksi belirtilmedikçe" kaydı; ön koşulu olan ve olmayan işlemler ayrımı.
  - 2.6: `vector` kuralı `reserve` ve tek öğeyi sona eklemeyle, kopyalanabilen türlerle
    sınırlandı; örnekteki `Yazi`'ye kopyalayan kurucu eklendi; örtülü `noexcept`.
  - 2.8: `operator=(Yazi)` kopyalayan atama işlevidir ve taşıyan kurucuyu baskılar; örneğe
    taşıyan ve kopyalayan kurucu ile sonlandırıcı eklendi.
- Cilt I Kısım 8 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-1-kisim-08.md`):
  - 8.1: Referans "bir isim" değil; bağlandığı nesneyi belirtir. Geçici bir değere bağlanan
    referans yeni bir geçici nesneye bağlanır.
  - 8.2: İlk değer zorunluluğunun istisnaları (`extern`, veri elemanı, parametre, dönüş
    türü) eklendi. "Geçersiz referans yoktur" yerine boş referans yoktur; referans sarkabilir.
  - 8.3: "İfadenin sonunda" yerine tam ifadenin sonunda; ömrün uzatılması `T&&` için de
    geçerli.
  - 8.4: Türler aynı değil uyumlu olmalı (`const` ekleme, taban sınıf); `const` düşürmek
    sentaks hatası.
  - 8.6: L-Value referans döndüren çağrı L-Value, `T&&` döndüren X-Value; derleyici uyarısı
    anlatımı çıktı; geçici argümana dönen referansın sarkması eklendi.
  - 8.9: "Üçüncü referans türü" yanlıştı; başlık "Şablonlarda `T&&`" oldu.
  - Terim sözlüğüne tam ifade ve boş referans eklendi.
- Cilt II Kısım 15 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-2-kisim-15.md`):
  - 15.1: "Derleyicinin tek yükümlülüğü" yerine soyut makinenin gözlemlenebilir davranışı
    ve tanımsız davranış sınırı; sıralı tutarlılık, koşulunu sağlayan programlarla
    sınırlandı; "en pahalı" gerçekleme gözlemi oldu.
  - 15.2: `std::thread` kuralı bir iş parçacığını temsil eden nesneyle sınırlandı;
    sonuç "`std::terminate` çağrılır" diye verildi.
  - 15.3: `mutex` türleri dört değil altı.
  - 15.4: Yüklemli `wait`'in `while (!pred()) wait(lock);` eşdeğeri ve yalancı uyanma.
  - 15.5: Hata taşımanın "tek yolu" `future` değil; örneğe `<thread>` ve `<utility>`.
  - 15.6: Başlatma ilkesinin değerleri, `deferred`'ın `get`/`wait` ile çalışması,
    ilkesiz çağrıda seçimin gerçeklemede olması, sonlandırıcının yalnızca `async`
    seçildiğinde beklemesi.
  - 15.8: `is_lock_free`/`is_always_lock_free` ayrımı; `atomic_flag`'in "tek kilitsiz
    tür" olması C++20 öncesiyle sınırlandı, C++20 üyeleri eklendi; işleç biçimleri
    `memory_order` almaz; tabloya `acq_rel`, `relaxed`'in değişiklik sırası ve `consume`.
  - 15.9: `par` izindir; vektörleşme kuralı `unseq` için de geçerli; öğe erişim
    işlevinden kaçan hatada `std::terminate`.
  - 15.10: Ayırıcının iç yapısı gerçekleme gözlemi oldu; data race kuralının kapsamı
    global ayırma işlevleriyle sınırlandı; atıf ayırıcı gereksinimlerine (Kısım 17.7).
  - Terim sözlüğüne dokuz terim eklendi.
- Cilt II Kısım 1 (Aşama 2 taraması; iddia tablosu `tarama/2026-10/cilt-2-kisim-01.md`):
  - 1.1.1: "Kimlik" `&`'nin operandı olabilmekle tanımlanıyordu; X-Value'nun kimliği olduğu
    hâlde adresinin alınamadığı yazıldı.
  - 1.1.2, 1.2.5: "İsimler L-Value'dur" değişken adlarıyla sınırlandı; `return`, `co_return`
    ve `throw` istisnası (taşınmaya uygun adlar, C++23'te X-Value) ve Standart Notu — C++23
    kutusu eklendi.
  - 1.1.3: İşlev isimleri için "her zaman" çıktı, statik olmayan üye işlev istisnası
    eklendi; üçlü operatörün kategori kuralı [expr.cond]'a göre yeniden yazıldı.
  - 1.1.5: PR-Value'nun sonuç nesnesi ve materialization durumları standarda göre
    anlatıldı ("materialization olmazsa nesne yoktur" yanlıştı); Standart Notu uyduruldu.
  - 1.1.7: `decltype((e))` iç parantezinin gerekçesi düzeltildi.
  - 1.2.1: Başlık "Üçüncü referans türü" iken "`T&&`'nin şablondaki anlamı" oldu;
    forwarding reference ayrı bir referans türü değil, çıkarım kuralıdır.
  - 1.2.3, 1.2.4, 1.2.7: `T`'nin taşıdığı bilgi, `volatile` R-Value istisnası ve küme
    parantezli liste istisnası düzeltildi.
  - 1.2.5: Mükemmel gönderimin "hiçbir fark bırakmadığı" iddiası kaldırıldı; kalan farklar
    (PR-Value'nun X-Value olarak iletilmesi, `0`, küme listeleri) yazıldı.
- Cilt II Kısım 17 (Aşama 2 taramasının ilk kısmı; iddia tablosu
  `tarama/2026-10/cilt-2-kisim-17.md`):
  - 17.1: `operator new`'ün `malloc`'tan "farkı yoktur" deniyordu; new handler döngüsü,
    `bad_alloc` ve değiştirilebilirlik farkları yazıldı. `delete`'in bırakma işlevi seçimi
    standarda göre anlatıldı.
  - 17.2: Yalnızca `operator new` yüklendiğinde global `operator delete` çağrılır
    ("serbest bırakılamaz" deniyordu); sınıf düzeyindeki boyutlu `operator delete`
    C++14'ten önce de vardı; iki biçim birlikteyse boyutsuz olan seçilir. Örnekteki
    `operator new` artık `bad_alloc` gönderiyor; gerçekleme anlatan "sistem çağrısı"
    cümlesi silindi.
  - 17.5: Dinamik ilk değer vermenin `main`'den önce yapılması gerçeklemeye bağlı
    (ertelenebilir) olarak yazıldı; aynı çeviri birimindeki sıra "tanım sırası" oldu ve
    sırasız/kısmen sıralı istisnaları eklendi; "derleme zamanında dosyaya yazılır" ve
    "derleyici kilit ekler" gibi gerçekleme anlatımları standardın ifadeleriyle değişti.
  - 17.7: Ayırıcının asgari arayüzü tamamlandı (`==`, dönüştüren kurucu, kopyalama/taşıma,
    hata göndermeme); `rebind` varsayılanının koşulu yazıldı.
  - 17.8: `alignof` değerleri, sınıf hizalaması, `max_align_t` ve genişletilmiş hizalama
    standarda göre düzeltildi.
  - Terim sözlüğüne altı terim eklendi.
- Cilt I 23.7: `std::remove` için "silinecek elemanları sona iter" deniyordu. Doğrusu,
  silinmeyecek elemanları başa kaydırması; kabın boyutu değişmez ve mantıksal sondan
  itibaren elemanların değerine güvenilmez. Gerekçe için Cilt II 2.5'e atıf eklendi;
  Cilt II 2.5'e de 23.7'ye geri atıf eklendi.
- Cilt II 16.4: Hem ana metin hem Standart Notu, tek bir `operator<=>` bildiriminin altı
  operatörü birden sağladığını her durum için söylüyordu; bu yalnızca `= default` için
  geçerli. Anlatım yeniden yazma kuralına göre düzeltildi: `<=>` dört ilişkisel
  operatörü, `==` de `!=`'yi karşılar; örtülü `==` yalnızca sınıf hiçbir `operator==`
  bildirmemişse gelir; elle yazılan `<=>`'nin yanına `==` aynı ölçütle yazılmalıdır;
  `==` ile `<=>`'nin tutarlılığı programcıya kalır.
- Kod denetiminin bulduğu, örneğin kendisinin derlenmediği ya da "sentaks hatası" denen
  satırın geçerli olduğu yerler düzeltildi:
  - Cilt I 9.2: `void func(int); void func(const int);` için "sentaks hatası" deniyordu;
    ikisi aynı işlevin geçerli bildirimleridir. Örnek, hatanın ancak ikinci tanımda
    çıktığını gösterecek biçimde yeniden yazıldı. "Göstericilerde `const` imzanın
    parçasıdır" cümlesi gösterilen nesneyle sınırlandı; göstericinin kendi `const`u üst
    düzeydir ve yok sayılır.
  - Cilt I 12.7: `const Myclass cm;` derlenmiyordu (sınıfın kullanıcı tanımlı varsayılan
    kurucu işlevi yok); `const Myclass cm{};` yapıldı.
  - Cilt I 14.4 ve Cilt II 16.1: veri elemanları `private` olan `Kesir`'in kurucu işlevi
    yoktu, `Kesir{...}` derlenmiyordu; kurucu işlev eklendi.
  - Cilt II 13.3: `Der` ve `Der2` taban sınıftan türetilmemişti, `override` geçersizdi;
    kalıtım eklendi.
  - Cilt II 1.2.6: `Myclass` şablon olduğu için `void f4(Myclass&&)` derlenmiyordu;
    parametre `std::string&&` yapıldı. `f2` satırının yorumu da düzeltildi: `T`
    çıkarılır, ama parametre `T&&` biçiminde değildir.
- Kod denetiminin bulduğu son üç sorun düzeltildi:
  - Cilt I 12.12: Kurucu işlevin doğrudan ya da dolaylı olarak kendine devretmesi
    "tanımsız davranış" diye anlatılıyordu; standarda göre derleyicinin bildirmek zorunda
    olmadığı bir hatadır *(ill-formed, no diagnostic required)*. Terim sözlüğe eklendi.
  - Cilt II 1.1.4: İkinci örnekteki ilk değersiz referans bildirimleri `using` eş
    adlarına çevrildi. `decltype`'ın bildirilen türü verdiği durum parantezsiz sınıf
    üyesi erişimini de kapsayacak biçimde yazıldı; "(x) artık bir ifadedir" yorumu
    düzeltildi.
  - Cilt II 16.5: Literal operatör bildirimlerine geri dönüş türü eklendi; izin verilen
    parametre listeleri standarttaki tam listeye göre yazıldı (şablon olmayan biçimler,
    `wchar_t`/`char8_t`/`char16_t`/`char32_t`, varsayılan argüman yasağı).
- Kitap artık derleyici davranışını değil yalnızca C++ standardını anlatıyor. İki Derleyici
  Notu kutusu kaldırıldı:
  - Cilt II 1.1.7: MSVC'nin `std::move(foo)` için X-Value bildirdiği söyleniyordu; güncel
    MSVC doğru sonucu veriyor. Kutunun taşıdığı dil kuralı Cilt II 1.1.3'e istisna olarak
    taşındı: `T` bir işlev türüyse `T&&` döndüren çağrı L-Value üretir. 1.1.7'nin son
    örneğine eksik `<iostream>` eklendi; standart `exp` adını gölgeleyen makro `EXP` oldu.
  - Cilt II 17.6: Clang'ın davranışını anlatan kutu kaldırıldı; standardın hükmü (CWG
    1696) ana metinde duruyor.
- Cilt II 14.6: *Exception Tracker* notlardaki yönteme göre yeniden yazıldı (kurulmakta
  olan elemanı virgül operatörüyle parametrede tutmak). Önceki metin deyimi yanlış
  anlatıyordu. AI hakem panelinden geçti.
- Beş Standart Notu kutusunda aynı satıra taşmış bölümler kendi satırlarına ayrıldı
  (Cilt II 1.1.2, 9.7, 13.3, 14.7, 18.1); metin değişmedi.

### Bakım

- PDF biçimi: bir sayfadan uzun kod bloğu (Cilt II 9.8) xelatex'i durduruyordu. İç içe iki
  kutu tek kutuya indirildi; blok artık sayfalara bölünüyor (`araclar/pdf/baslik.tex`).
- PDF biçimi: metin içindeki uzun kod satır sonunda bölünebiliyor; önceden 41 satır sayfa
  kenarından taşıyordu (`araclar/pdf/kod_bolme.lua`).
- PDF biçimi: Standart Notu kutularının bölümleri ayrı paragraflarda; sayfa üstü başlıkları
  artık büyük harfe çevrilmiyor ("COROUTİNES" gibi yazımlar çıkıyordu).
- Terim sözlüğü: birden çok terim taşıyan 17 satır bölündü; *attribute*, *composition*,
  *static binding*, *dynamic binding* ve *heap* 2. bölüme eklendi; X-Value'nun ilk
  geçtiği yer 2.4.3 olarak düzeltildi. `derle.py` sözlükteki başlık numaralarını,
  yinelenen terimi ve birden çok terimli satırı denetliyor.
- README: Standart Notu kutularının sayısı ve hakem panelinde kararların nasıl verildiği
  güncellendi; küçük TeX dağıtımları için paket listesi eklendi.
- BAKIM.md'deki Standart Notu örneğinin "Neden değişti" satırı önergeye dayandırıldı
  (P0128R1, P0292R2).
- README, Provenans: doğrulama ve hakem paneli süreci eklendi.
- BAKIM.md'deki `std::` öneki kuralı ayrıntılandırıldı (tablo hücreleri, kod yorumları,
  iç isim alanları, üye adları); README "Depo düzeni"ne `tarama/`, `YOL_HARITASI.md` ve
  `CLAUDE.md` eklendi.
- Kod denetiminin başarı sinyali sıkılaştırıldı (Kimi ve ChatGPT incelemeleri):
  - `derle.py --kod`, kod denetimi çalışamazsa (ör. derleyici yok) başarısız döner ve
    `--kati`'yi kod denetimine de aktarır; önceden sonuç ne olursa olsun 0 dönüyordu.
  - Çalıştırılan örneğin çıkış kodu denetlenir: tanımlı davranışlı örnek 0 ile bitmelidir;
    başka bir kod ya da sinyal bekleyen örnek `cikis-N`/`cikis-sinyal` işaretiyle belirtilir.
  - Derleyici farkı artık kendiliğinden muaf değil: çalışma zamanı bulguları hiç muaf
    tutulmaz; derleme farkı yalnızca bloğun özetine ve derleyici sürümüne bağlı gerekçeli
    bir kayıtla geçer ve kayıt aynı bloğun çalışma zamanı bulgusunu kapatmaz
    (`DERLEYICI_FARKI_ISTISNALARI`; Cilt II 17.6 ve Cilt II Kısım 18
    taramasının iki farkı kaydedildi).
  - Kod denetimi iş akışı `tarama/**` değişikliklerinde de çalışır; araç testleri
    (`araclar/testler/`) iş akışında koşar.
- Depo köküne yapay zekâ oturumları için `CLAUDE.md` eklendi.
- Terim sözlüğüne "Kullanılmayan karşılıklar" bölümü eklendi; `derle.py` bu sözcükleri
  uyarır. Kitaptaki 11 "fonksiyon" "işlev" oldu (Cilt I 2.4.1, 2.4.4, 2.4.6 başlığı,
  23.4; Cilt II 1.1.2, 1.1.5, 14.7 başlığı). *hash function* → karma işlevi sözlüğe eklendi.
- Aşama 2 taraması başladı: normatif iddia tabloları `tarama/` altında; kod denetimi
  tablolardaki test kodlarını da derler. İlk tablo Cilt II Kısım 17.
- README'ye Leanpub bağlantısı ve GitHub Releases yönlendirmesi eklendi.
- `BAKIM.md`: standart ufku kuralına kusur raporu istisnası eklendi; sürüm yayımlama
  adımlarına GitHub Release ve tanıtım metinlerindeki sayıların güncellenmesi eklendi.
- `YOL_HARITASI.md` eklendi.
- Terim sözlüğü: *candidate* → aday, *rewritten candidate* → yeniden yazılmış aday,
  *comparison category* → sıralama kategorisi.
- Kod denetimi eklendi (`araclar/kod_denetimi.py`, `derle.py --kod`): kitaptaki her kod
  bloğu Cilt I için C++20, Cilt II için C++23 ile `-pedantic-errors` bayrağıyla derlenir;
  "sentaks hatası" denen satırların tam o satırda hata verdiği doğrulanır, Kısım 1'in C ve
  C++ farkı örnekleri iki dilde sınanır, `main()` içeren örnekler sanitizer ile
  çalıştırılır. Tek başına derlenemeyen 82 bloğun önüne okurun görmediği işaretler kondu
  (bkz. BAKIM.md, "Kod örnekleri"). GitHub Actions'ta GCC ve Clang ile rapor üreten bir iş
  eklendi. Sorunlu blok kalmadığı için iş artık `--kati` ile çalışır.
- Kod denetimi, kodun hemen üstündeki çok satırlı `/* ... */` yorum bloğunu tanır; bloğun
  içindeki "sentaks hatası" gibi işaretler altındaki satıra ait sayılır.

## Sürüm 1.1 — Ekim 2026

### Yapı

- Kitap, her alt başlık ayrı bir dosya olacak biçimde bölündü (`cilt-1-temel/`,
  `cilt-2-ileri/`). Ciltler ve PDF artık `araclar/derle.py` ile bu dosyalardan derleniyor.
  Bölme kayıpsızdır: geçişsiz derleme, bu sayfada sayılan değişiklikler dışında
  Sürüm 1.0'ın metnini harfi harfine verir.
- Kısımlar arasına ve iki cilt arasına geçiş paragrafları eklendi (`gecisler/`). Cilt I
  artık "Cilt I'den Cilt II'ye" başlıklı kısa bir kapanışla bitiyor; Cilt II'nin ön
  metnine, bölümlerinin Cilt I'deki karşılıklarını gösteren bir tablo eklendi.
- Cilt II'de, bölüm dosyaları birleştirilirken kalmış üç fazla yatay çizgi kaldırıldı
  (1.1 ile 1.2 arası, Kısım 2 ve Kısım 6 sonu).

### Düzeltmeler

- Cilt I 6.6: `constexpr` kısıtlarının gevşemesi ile `consteval` ve `constinit` için
  verilen atıf Cilt II Kısım 16'yı gösteriyordu; doğrusu Kısım 18.
- Cilt I 15.5: `operator new` / `operator delete` yüklemesi, `placement new` ve
  `std::set_new_handler` için verilen atıf Cilt II Kısım 16'yı gösteriyordu; doğrusu
  Kısım 17.
- Cilt II 8.7: Kısım 14'te bulunmayan bir "pipeline operator" deyimine yapılan atıf
  kaldırıldı.
- Cilt II ön metni: "karşılığını bilindiği varsayar" → "karşılığının bilindiğini
  varsayar".
- Cilt I 2.5: Tanımsız davranış örneklerindeki `char* p = "merhaba";` satırı C++11'den
  beri sentaks hatasıydı ve 6.2 ile çelişiyordu. Yerine işaretli tamsayı taşması örneği
  kondu.
- Cilt I 6.6: `constexpr` işlevin gövdesinde dinamik bellek ayırmanın ve `static` yerel
  nesnelerin yer alamayacağı söyleniyordu. Bu, C++20 ve C++23 ile gevşeyen kurallarla ve
  Cilt II 18.1 ile çelişiyordu. Paragraf, derleme zamanında yürütülen kodun neleri
  yapamayacağını anlatacak biçimde düzeltildi.
- Cilt I 8.3 ve Cilt II 17.6: Veri elemanı olan referansa bağlanan geçici nesne, C++14
  dahil önceki standart metinlerinin kuralıyla anlatılıyordu; CWG 1696'dan beri ilk değer
  verme listesinde böyle bir bağlama sentaks hatası. İkinci istisnanın kuralı, kurucu
  işlevle ilk değer alan referans veri elemanıyla sınırlandı (küme parantezli bileşik tür
  ilk değer vermesinde, `new` ifadesi dışında, ömür uzar). 17.6'daki örneğin mekanizması
  düzeltildi, geçersiz bağlama ayrı bir örnekle gösterildi ve derleyici farkı için bir
  Derleyici Notu eklendi. 8.3'te *sarkan referans* terimi tanıtıldı.
- Cilt I 25.5: Özel silici, kontrol bloğu ve `enable_shared_from_this` için Cilt II
  Kısım 14'e verilen atıf boşa gidiyordu; artık Cilt II 17.9'a gidiyor. `unique_ptr`'ın
  maliyetinin çıplak göstericiyle aynı olduğu cümlesi varsayılan siliciyle sınırlandı.

### Eklemeler

- Cilt II 17.9 "Özel silici, kontrol bloğu ve `enable_shared_from_this`" eklendi. Cilt I
  25.5'in Cilt II'ye bıraktığı üç konuyu ders notlarına dayanarak anlatır; `shared_from_this`
  için bir Standart Notu (C++17) içerir.
- Cilt II 18.1: `constexpr` işlevlerin gevşeyen kısıtlarının kronolojisine C++23
  paragrafı eklendi (`static`/`thread_local` ve literal olmayan türden değişkenler, `goto`,
  hiç sabit değerlendirilemeyen `constexpr` işlev, literal tür şartının kalkması); Cilt I
  6.6'nın atfı buna göre güncellendi.
- Cilt I 5.2: Farklı iki `enum` türünün değerlerini karşılaştırmanın C++20'den beri artık
  önerilmediği *(deprecated)* eklendi.
- Terim sözlüğü: *control block* → kontrol bloğu, *custom deleter* → özel silici,
  *dangling reference* → sarkan referans, *deprecated* → artık önerilmiyor,
  *literal type* → literal tür, *defect report* → kusur raporu.
- Cilt II ön metnindeki tabloda Kısım 17'nin Cilt I karşılığına Kısım 25 eklendi.

### Bakım

- `BAKIM.md`'ye standart ufku kuralı eklendi: kitap Necati Ergin'in kurslarında izlenen
  standartlara bağlıdır (Cilt I C++20, Cilt II C++23). "C++26 taraması" açık konusu bu
  kararla kaldırıldı.

## Sürüm 1.0 — Eylül 2026

İlk yayım.
