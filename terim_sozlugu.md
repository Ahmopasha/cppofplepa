# Terim Sözlüğü

C++ Kitap Projesi · ek belge

Kitapta kullanılan Türkçe karşılıkların dizini. Metinde bir terim ilk geçtiğinde
`**Türkçe karşılık** *(İngilizce terim)*` biçiminde tanıtılır; sonraki kullanımlarda
yalnızca Türkçe karşılık geçer.

---

## 1. Terim seçme ilkeleri

**Standart terim birincildir, ders terimi parantez içinde verilir.** İki terim yaygın
kullanımdaysa, standart metnindeki tercih edilir; dersleri izlemiş okuyucu için diğeri
ilk geçişte eş anlamlı olarak tanıtılır.

Uygulandığı yer: `forwarding reference` birincil, `universal reference` eş anlamlı
(Cilt II 1.2.1). Notlarda ikincisi 30, birincisi 3 kez geçmesine rağmen standart terim
seçildi.

**Yerleşmiş kısaltmalar çevrilmez.** RAII, RTTI, ADL, CTAD, ODR, SFINAE, STL, NVI, CRTP,
UDL, EBO kısaltma olarak bırakıldı; açılımları ilk geçişte verildi.

**Anahtar sözcükler çevrilmez.** `const`, `constexpr`, `mutable`, `inline`, `virtual`,
`friend`, `override`, `final` ve benzerleri kod yazımıyla, tırnak içinde geçer.

**Betimlemeler çevrilmez ama sözlüğe de girmez.** Notlardaki `opaque` gibi, standart
terimi olmayan nitelemeler yerinde bırakıldı (Cilt II 9.2). Bunlar terim değil, anlatım
öğesidir.

**Notlardaki yazım hataları normalize edildi.** `inheritence` → `inheritance`,
`Referance` → `reference`, `Ellision` → `elision`, `Mandotary` → `mandatory`,
`Assigningment` → `assignment`, `Funciton` → `function`, `Kalıyım` → `kalıtım`.

---

## 2. İngilizce → Türkçe

Bu bölümü `araclar/derle.py` okur: satırlar alfabetik sıraya dizilip kitabın sonundaki
"Terimler" bölümüne, "çevrilmedi" ile başlayanlar dışındakiler Türkçe → İngilizce
listeye de girer. Bu yüzden **her satırda tek terim** bulunur ve son sütun var olan bir
başlığı gösterir.

### Temel kavramlar

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| declaration | bildirim | Cilt I 2.1 |
| definition | tanım | Cilt I 2.1 |
| scope | kapsam | Cilt I 2.2 |
| init-statement | başlangıç deyimi | Cilt I 2.2 |
| name lookup | isim arama | Cilt I 2.3 |
| name hiding (shadowing) | gölgelenme | Cilt I 2.2 |
| undefined behavior | tanımsız davranış | Cilt I 2.5 |
| unspecified behavior | belirtilmemiş davranış | Cilt I 2.5 |
| implementation-defined | gerçeklemeye bağlı davranış | Cilt I 2.5 |
| implementation | gerçekleme | Cilt I 0.1 |
| phases of translation | çeviri aşamaları | Cilt I 0.3 |
| preprocessor | önişlemci | Cilt I 0.3 |
| compiler | derleyici | Cilt I 0.3 |
| linker | bağlayıcı | Cilt I 0.3 |
| object file | nesne dosyası | Cilt I 0.3 |
| translation unit | çeviri birimi | Cilt I 0.3 |
| conditional compilation | koşullu derleme | Cilt I 0.6 |
| move constructor | taşıyan kurucu işlev | Cilt I 2.4.7 |
| move assignment operator | taşıyan atama fonksiyonu | Cilt I 2.4.7 |
| binary literal | ikilik sabit | Cilt I 2.8 |
| digit separator | basamak ayırıcı | Cilt I 2.8 |
| raw string literal | ham yazı sabiti | Cilt I 2.8 |
| null pointer constant | boş gösterici sabiti | Cilt I 1.5 |
| basic character set | temel karakter kümesi | Cilt I 1.2 |
| implicit function declaration | örtülü fonksiyon bildirimi | Cilt I 1.6 |
| enumerator | numaralandırıcı | Cilt I 1.8 |
| underlying type | temel tür | Cilt I 1.8 |
| language linkage | dil bağlantısı | Cilt I 1.10 |
| complete type | tamamlanmış tür | Cilt I 2.6 |
| incomplete type | tamamlanmamış tür | Cilt I 2.6 |
| padding | dolgu | Cilt II 17.8 |
| padding bits | dolgu bitleri | Cilt II 11.8 |
| alignment | hizalama | Cilt I 10.4 (ayrıntısı Cilt II 17.8) |
| strict aliasing | katı örtüşme kuralı | Cilt I 10.4 (ayrıntısı Cilt II 11.7) |
| serialization | serileştirme | Cilt I 10.4 |
| inline substitution | satır içi yerleştirme | Cilt I 11.2 |
| deprecated | artık önerilmiyor | Cilt I 5.2 |
| literal type | literal tür | Cilt II 18.1 (ayrıntısı Cilt II 18.2) |
| explicit object parameter | açık nesne parametresi | Cilt I 12.6 (ayrıntısı Cilt II 16.3) |
| defect report | kusur raporu | Cilt II 17.6 |
| attribute | çevrilmedi | Cilt I 31.1 |
| preprocessing directive | yönerge | Cilt I 0.3 |
| source file | kaynak dosya | Cilt I 0.3 |
| header file | başlık dosyası | Cilt I 0.4 |
| include guard | başlık koruması | Cilt I 0.4 |
| macro | makro | Cilt I 0.6 |
| string literal | yazı sabiti | Cilt I 1.2 |
| external linkage | dış bağlantı | Cilt I 1.3 |
| internal linkage | iç bağlantı | Cilt I 1.3 |
| unscoped enumeration | kapsamlandırılmamış `enum` | Cilt I 1.8 |
| tag | etiket | Cilt I 1.9 |
| type deduction | tür çıkarımı | Cilt I 4.1 |
| scoped enumeration | kapsamlandırılmış `enum` | Cilt I 5.3 |
| constant expression | sabit ifade | Cilt I 1.3 (ayrıntısı Cilt I 6.5) |
| specifier | belirteç | Cilt I 11.3 |
| module | modül | Cilt I 0.2 |
| stringizing | çevrilmedi | Cilt II 1.1.7 |

### Değer kategorileri ve referanslar

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| value category | değer kategorisi | Cilt I 2.4.1 |
| L-Value | çevrilmedi | Cilt I 2.4.2 |
| R-Value | çevrilmedi | Cilt I 2.4.2 |
| X-Value | çevrilmedi | Cilt I 2.4.3 |
| PR-Value | çevrilmedi | Cilt I 2.4.3 |
| GL-Value | çevrilmedi | Cilt I 2.4.3 |
| reference collapsing | referans çökmesi | Cilt II 1.2.2 |
| forwarding reference *(universal reference)* | çevrilmedi | Cilt I 8.9 (ayrıntısı Cilt II 1.2.1) |
| perfect forwarding | mükemmel gönderim | Cilt I 23.5 (ayrıntısı Cilt II 1.2.5) |
| perfect returning | çevrilmedi | Cilt II 1.2.8 |
| nested exception | çevrilmedi | Cilt II 13.6 |
| stack trace | çevrilmedi | Cilt II 13.7 |
| flat container | çevrilmedi | Cilt II 19.1 |
| layout (mdspan) | yerleşim | Cilt II 11.10 |
| lifetime extension | ömrün uzatılması | Cilt I 8.3 |
| dangling reference | çevrilmedi; bağlandığı nesnenin ömrü bitmiş referans | Cilt I 8.2 |
| dangling pointer | çevrilmedi; gösterdiği nesne yok edilmiş gösterici | Cilt I 15.3 |
| dangling iterator | çevrilmedi; gösterdiği eleman artık var olmayan iteratör | Cilt II 8.10 |
| full-expression | tam ifade | Cilt I 8.3 |
| null reference | boş referans | Cilt I 8.2 |
| materialization | çevrilmedi | Cilt II 1.1.5 |
| result object | çevrilmedi | Cilt II 1.1.5 |
| reference | referans | Cilt I 2.4.1 |
| temporary object | geçici nesne | Cilt I 2.4.5 (ayrıntısı Cilt I 12.17) |
| primary value category | birincil kategori | Cilt II 1.1.1 |
| mixed value category | bileşik kategori | Cilt II 1.1.1 |
| move-eligible | taşınmaya uygun | Cilt II 1.1.2 |

### Sınıflar ve kalıtım

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| data member | veri elemanı | Cilt I 12.2 |
| member function | üye fonksiyon | Cilt I 12.2 |
| type member | tür üyesi | Cilt I 12.2 |
| nested type | içsel tür | Cilt I 12.18 |
| constructor | kurucu işlev | Cilt I 3.1 (ayrıntısı Cilt I 12.8) |
| destructor | sonlandırıcı işlev | Cilt I 12.9 |
| access specifier | erişim belirleyicisi | Cilt I 12.3 |
| delegation | devretme | Cilt I 12.12 |
| delegating constructor | devreden kurucu işlev | Cilt I 12.12 |
| converting constructor | dönüştüren kurucu işlev | Cilt I 12.13 |
| inherited constructor | kalıtımla alınan kurucu işlev | Cilt I 17.12 |
| target constructor | hedef kurucu işlev | Cilt I 12.12 |
| ill-formed, no diagnostic required | derleyicinin bildirmek zorunda olmadığı hata | Cilt I 31.2 |
| special member functions | özel üye fonksiyonlar | Cilt I 13.1 |
| shallow copy | sığ kopyalama | Cilt I 13.5 |
| deep copy | derin kopyalama | Cilt I 13.5 |
| memberwise copy | üye üye kopyalama | Cilt I 13.2 |
| object slicing | nesne dilimlenmesi | Cilt I 17.9 |
| upcasting | çevrilmedi | Cilt I 17.4 |
| downcasting | aşağı dönüşüm | Cilt I 10.2 |
| diamond formation | elmas formasyonu | Cilt II 6.11 |
| virtual inheritance | sanal kalıtım | Cilt II 6.11 |
| covariant return type | çevrilmedi | Cilt II 6.4 |
| final overrider | son geçersiz kılan | Cilt II 6.1 |
| vtable | çevrilmedi (gerçekleme kavramı) | Cilt II 6.1 |
| vptr | çevrilmedi (gerçekleme kavramı) | Cilt I 0.1 (ayrıntısı Cilt II 6.1) |
| empty base optimization | çevrilmedi | Cilt II 6.8 |
| standard-layout class | standart düzenli sınıf | Cilt II 6.8 |
| aggregate | bileşik tür | Cilt I 3.10 |
| narrowing conversion | daraltıcı dönüşüm | Cilt I 3.7 |
| most vexing parse | en can sıkıcı ayrıştırma | Cilt I 3.8 |
| default member initializer | sınıf içi ilk değer | Cilt I 3.2 (ayrıntısı Cilt I 12.11) |
| bit-field | bit alanı | Cilt I 3.7 (ayrıntısı Cilt I 12.11) |
| top-level const | üst düzey `const` | Cilt I 4.2 |
| decay | çürüme | Cilt I 4.3 |
| structured binding | yapısal bağlama | Cilt I 0.2 (ayrıntısı Cilt I 4.7, arayüzü Cilt II 4.14) |
| tuple-like | çevrilmedi | Cilt II 4.14 |
| pointer to array | diziye gösterici | Cilt I 8.8 |
| array of unknown bound | boyutu belirtilmemiş dizi | Cilt II 4.4 |
| forward declaration | ileri bildirim | Cilt I 2.6 |
| floating-point type | gerçek sayı türü | Cilt I 3.7 |
| default-initialization | çevrilmedi | Cilt I 3.1 |
| value-initialization | çevrilmedi | Cilt I 3.1 |
| direct-initialization | çevrilmedi | Cilt I 3.1 |
| copy-initialization | çevrilmedi | Cilt I 3.1 |
| direct-list-initialization | çevrilmedi | Cilt I 3.1 |
| copy-list-initialization | çevrilmedi | Cilt I 3.1 |
| indeterminate value | belirsiz değer (çöp değer) | Cilt I 3.2 |
| default constructor | varsayılan kurucu işlev | Cilt I 3.2 (ayrıntısı Cilt I 12.8) |
| member initializer list | kurucu işlev ilk değer verme listesi | Cilt I 12.10 |
| encapsulation | kapsülleme | Cilt I 12.16 |
| copy constructor | kopyalayan kurucu işlev | Cilt I 13.1 |
| copy assignment operator | kopyalayan atama fonksiyonu | Cilt I 13.1 |
| Big-Three | çevrilmedi | Cilt I 13.6 |
| Big-Five | çevrilmedi | Cilt I 13.8 |
| Rule of Zero | çevrilmedi | Cilt I 13.9 |
| is-a relationship | is-a ilişkisi | Cilt I 17.1 |
| has-a relationship | has-a ilişkisi | Cilt I 17.1 |
| improper inheritance | çevrilmedi | Cilt I 17.10 |
| conversion function | tür dönüştürme operatör fonksiyonu | Cilt I 2.4.5 |
| virtual dispatch | sanal gönderim | Cilt II 6.1 |
| virtual constructor | sanal kurucu işlev | Cilt II 6.5 |
| restricted polymorphism | kısıtlı çok biçimlilik | Cilt II 6.9 |
| multiple inheritance | çoklu kalıtım | Cilt II 6.10 |
| fragile base class problem | çevrilmedi | Cilt II 6.12 |

### Fonksiyonlar ve şablonlar

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| function overloading | çevrilmedi | Cilt I 9.1 |
| overload | çevrilmedi | Cilt I 9.1 |
| operator overloading | çevrilmedi | Cilt I 14.1 |
| three-way comparison operator | üç yollu karşılaştırma operatörü | Cilt I 14.5 (ayrıntısı Cilt II 16.4) |
| hash function | karma fonksiyonu | Cilt I 23.4 |
| overload resolution | çevrilmedi | Cilt I 2.3 (ayrıntısı Cilt I 9.3) |
| viable function | uygun aday | Cilt I 9.4 |
| ambiguity | çift anlamlılık | Cilt I 1.5 (ayrıntısı Cilt I 9.4) |
| exact match | tam uyum | Cilt I 9.6 |
| candidate | aday | Cilt I 9.3 |
| rewritten candidate | yeniden yazılmış aday | Cilt II 16.4 |
| comparison category | sıralama kategorisi | Cilt II 16.4 |
| contextual conversion to bool | `bool`'a bağlamsal dönüşüm | Cilt II 16.1 |
| ref-qualifier | referans niteleyicisi | Cilt II 16.2 |
| user-provided | kullanıcının sağladığı | Cilt II 2.1 |
| promotion | yükseltme | Cilt I 9.6 |
| conversion | sıradan dönüşüm | Cilt I 9.6 |
| name mangling | çevrilmedi | Cilt I 9.9 |
| instantiation | örnekleme | Cilt I 22.5 (ayrıntısı Cilt II 4.2) |
| explicit instantiation | açık örnekleme | Cilt I 22.5 (ayrıntısı Cilt II 4.2) |
| specialization | özelleştirme *(iki anlamlı, bkz. Cilt II 4.2)* | Cilt II 4.2 |
| type parameter | tür parametresi | Cilt I 22.3 |
| non-type template parameter | tür olmayan parametre | Cilt I 22.3 |
| template template parameter | şablon şablon parametresi | Cilt I 22.3 |
| parameter pack | parametre paketi | Cilt I 22.3 (ayrıntısı Cilt II 4.5) |
| default template argument | varsayılan şablon argümanı | Cilt I 22.3 |
| partial ordering (of function templates) | kısmi sıralama | Cilt I 22.2 |
| more specialized | daha özel | Cilt I 22.2 |
| member template | üye şablon | Cilt I 22.4 |
| pack expansion | paket açma | Cilt II 4.5 |
| pattern (pack expansion) | desen | Cilt II 4.5 |
| fold expression | katlama ifadesi | Cilt II 4.6 |
| deduction guide | çevrilmedi | Cilt II 4.7 |
| dependent name | bağımlı isim | Cilt I 23.17 (Cilt II 4.9) |
| non-dependent name | bağımsız isim | Cilt II 4.9 |
| alias template | eş isim şablonu | Cilt II 4.10 |
| variable template | değişken şablonu | Cilt II 4.10 |
| immediate context | doğrudan bağlam | Cilt II 4.8 |
| structural type | yapısal tür | Cilt II 4.1 |
| implicit instantiation | örtülü örnekleme | Cilt I 22.5 (ayrıntısı Cilt II 4.2) |
| explicit specialization | tam özelleştirme | Cilt II 4.3 |
| partial specialization | kısmi özelleştirme | Cilt II 4.4 |
| primary template | asıl şablon | Cilt II 4.4 |
| function parameter pack | fonksiyon parametre paketi | Cilt II 4.5 |
| stream iterator | akım iteratörü | Cilt II 4.12 |
| insert iterator | ekleme iteratörü | Cilt I 23.19 (Cilt II 4.12) |
| stable (sorting) | kararlı (sıralama) | Cilt I 23.20 |
| partitioning | bölümleme | Cilt I 23.20 |
| partition point | bölme noktası | Cilt I 23.20 |
| binary search | ikili arama | Cilt I 23.21 |
| binary tree | ikili ağaç | Cilt I 23.22 |
| heap (data structure) | çevrilmedi | Cilt I 23.22 |
| non-deduced context | çıkarılmayan bağlam | Cilt II 5.7 |
| metafunction | meta fonksiyon | Cilt II 5.1 |
| tag dispatching | çevrilmedi | Cilt II 5.2 |
| concept | kavram | Cilt II 7.1 |
| requires-clause | `requires` cümlesi | Cilt II 7.2 |
| templated | şablonlu | Cilt II 7.2 |
| requires-expression | `requires` ifadesi | Cilt II 7.4 |
| subsumption | kapsama | Cilt II 7.7 |
| partial ordering by constraints | kısıt sıralaması | Cilt II 7.7 |
| trailing return type | sondan yazılan geri dönüş türü | Cilt I 4.6 |
| default argument | varsayılan argüman | Cilt I 7.1 |
| call-by-value | çevrilmedi | Cilt I 8.5 |
| call-by-reference | çevrilmedi | Cilt I 8.5 |
| signature | imza | Cilt I 9.2 |
| standard conversion | standart dönüşüm | Cilt I 9.5 |
| user-defined conversion | kullanıcı tanımlı dönüşüm | Cilt I 9.5 |
| ellipsis conversion | variadic dönüşüm | Cilt I 9.5 |
| cast operator | tür dönüştürme operatörü | Cilt I 10.1 |
| function object | fonksiyon nesnesi | Cilt I 14.5 |
| prefix | ön ek | Cilt I 2.4.4 |
| suffix (postfix) | son ek | Cilt I 14.6 |
| template | şablon | Cilt I 0.2 (ayrıntısı Cilt I 22.1) |
| generic programming | jenerik programlama | Cilt I 22.1 |
| template argument deduction | şablon argüman çıkarımı | Cilt I 22.2 |
| explicit instantiation declaration | açık örnekleme bildirimi | Cilt II 4.2 |
| variadic template | çevrilmedi | Cilt II 4.5 |
| unary fold | tekli katlama | Cilt II 4.6 |
| binary fold | ikili katlama | Cilt II 4.6 |
| CTAD | çevrilmedi, açılımı verilir | Cilt I 22.4 (ayrıntısı Cilt II 4.7) |
| SFINAE | çevrilmedi, açılımı verilir | Cilt I 22.6 (ayrıntısı Cilt II 4.8) |
| CRTP | çevrilmedi, açılımı verilir | Cilt II 4.16 (ayrıntısı Cilt II 6.13) |
| unevaluated operand | değerlendirilmeyen bağlam | Cilt II 5.5 |
| constraint | kısıt | Cilt II 7.1 |
| atomic constraint | atomik kısıt | Cilt II 7.7 |
| primary expression | birincil ifade | Cilt II 7.2 |
| requirement | gereklilik | Cilt II 7.4 |
| simple requirement | basit gereklilik | Cilt II 7.4 |
| type requirement | tür gerekliliği | Cilt II 7.4 |
| compound requirement | bileşik gereklilik | Cilt II 7.4 |
| nested requirement | iç içe gereklilik | Cilt II 7.4 |
| abbreviated function template | kısaltılmış şablon sözdizimi | Cilt II 7.5 |
| user-defined literal | kullanıcı tanımlı literal | Cilt II 16.5 |
| literal operator | literal operatörü | Cilt II 16.5 |
| raw literal operator | ham biçim | Cilt II 16.5 |

### Kaynak yönetimi ve hata yönetimi

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| stack unwinding | yığının geri sarılması | Cilt I 18.5 |
| storage duration | ömür kategorisi | Cilt I 3.2 (ayrıntısı Cilt I 15.1) |
| type alias | tür eş ismi | Cilt I 16.1 |
| namespace | isim alanı | Cilt I 16.2 |
| namespace alias | isim alanı eş ismi | Cilt I 16.2 |
| global namespace | global isim alanı | Cilt I 2.2 |
| using declaration | `using` bildirimi | Cilt I 16.3 |
| using directive | `using` direktifi | Cilt I 16.3 |
| unnamed namespace | isimsiz isim alanı | Cilt I 16.4 |
| argument-dependent name lookup (ADL) | argümana bağlı isim arama | Cilt I 9.3 (ayrıntısı Cilt I 16.5) |
| inline namespace | `inline` isim alanı | Cilt I 16.6 |
| inheritance | kalıtım | Cilt I 17.1 |
| base class | taban sınıf | Cilt I 17.1 |
| derived class | türemiş sınıf | Cilt I 17.1 |
| composition | çevrilmedi | Cilt I 17.1 |
| polymorphism | çok biçimlilik | Cilt I 17.6 |
| virtual function | sanal fonksiyon | Cilt I 17.6 |
| static binding | çevrilmedi | Cilt I 17.6 |
| dynamic binding (late binding) | çevrilmedi | Cilt I 17.6 |
| overriding | geçersiz kılma | Cilt I 17.6 |
| polymorphic class | çok biçimli sınıf | Cilt I 17.6 |
| identifier with special meaning | özel anlamlı isim | Cilt I 17.6 |
| pure virtual function | saf sanal fonksiyon | Cilt I 17.8 |
| abstract class | soyut sınıf | Cilt I 17.8 |
| concrete class | somut sınıf | Cilt I 17.8 |
| exception | hata | Cilt I 18.1 |
| throw (an exception) | hata göndermek | Cilt I 18.1 |
| catch (an exception) | yakalamak | Cilt I 18.1 |
| exception object | hata nesnesi | Cilt I 18.3 |
| dynamic type | dinamik tür | Cilt I 19.1 |
| RTTI (run-time type information) | çevrilmedi | Cilt I 19.1 |
| static type | statik tür | Cilt I 17.10 (ayrıntısı Cilt I 19.1) |
| small string optimization | küçük yazı optimizasyonu | Cilt I 20.6 |
| basic guarantee | temel garanti | Cilt II 13.1 |
| strong guarantee | güçlü garanti | Cilt II 13.1 |
| nothrow guarantee | hata göndermeme garantisi | Cilt II 13.1 |
| potentially-throwing expression | hata gönderebilen ifade | Cilt II 13.2 |
| dynamic exception specification | dinamik hata belirtimi | Cilt II 13.2 |
| function-try-block | fonksiyon `try` bloğu | Cilt II 13.5 |
| moved-from object | kaynağı devralınmış nesne | Cilt I 2.4.7 |
| self-assignment | çevrilmedi | Cilt I 13.11 |
| self-move assignment | çevrilmedi | Cilt II 2.5 |
| copy elision | kopyalama eliminasyonu | Cilt I 0.2 (ayrıntısı Cilt II 3.1) |
| pessimizing move | çevrilmedi | Cilt II 2.7 |
| move-only | çevrilmedi | Cilt I 23.13 (Cilt II 2.3) |
| control block | kontrol bloğu | Cilt I 25.3 |
| deleter | silici | Cilt I 25.5 (ayrıntısı Cilt II 17.9) |
| reference cycle | döngüsel başvuru | Cilt I 25.4 |
| custom deleter | özel silici | Cilt II 17.9 |
| move semantics | taşıma semantiği | Cilt I 0.2 |
| move | taşıma | Cilt I 13.7 |
| memory leak | bellek sızıntısı | Cilt I 15.3 |
| double free | çift serbest bırakma | Cilt I 13.11 (ayrıntısı Cilt I 15.3) |
| exception handling | hata yönetimi (kısım başlığında çevrilmedi) | Cilt I 18.1 |
| terminate handler | çevrilmedi | Cilt I 18.10 |
| smart pointer | akıllı gösterici | Cilt I 0.2 (ayrıntısı Cilt I 25.1) |
| implicit move | örtülü taşıma | Cilt II 3.4 |
| trivial (special member function) | çevrilmedi | Cilt II 2.4 |
| static initialization | statik ilk değer verme | Cilt II 17.5 |
| dynamic initialization | dinamik ilk değer verme | Cilt II 17.5 |
| placement new | çevrilmedi | Cilt II 17.3 |
| new handler | çevrilmedi | Cilt II 17.4 |
| pool allocator | havuz ayırıcı | Cilt II 17.2 |

### STL ve kütüphane

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| container | kap | Cilt I 23.1 |
| algorithm | algoritma | Cilt I 23.1 |
| iterator | iteratör | Cilt I 23.1 |
| input iterator | girdi iteratörü | Cilt I 23.2 |
| output iterator | çıktı iteratörü | Cilt I 23.2 |
| forward iterator | ileri iteratör | Cilt I 23.2 |
| bidirectional iterator | çift yönlü iteratör | Cilt I 23.2 |
| random access iterator | rastgele erişimli iteratör | Cilt I 23.2 |
| contiguous container | bitişik kap | Cilt I 23.24 |
| contiguous iterator | bitişik iteratör | Cilt I 23.2 |
| reverse iterator | ters iteratör | Cilt I 23.2 |
| sequence container | sıralı kap | Cilt I 23.4 |
| associative container | birleşik kap | Cilt I 23.4 |
| unordered associative container | sırasız birleşik kap | Cilt I 23.4 |
| hash table | karma tablosu | Cilt I 23.4 |
| bucket | kova | Cilt I 23.15 |
| collision (hashing) | çakışma | Cilt I 23.15 |
| load factor | yük faktörü | Cilt I 23.15 |
| rehashing | kovaların yeniden düzenlenmesi | Cilt I 23.15 |
| key equality predicate | eşitlik karşılaştırıcısı | Cilt I 23.15 (Cilt II 14.7) |
| container adaptor | kap uyumlandırıcısı | Cilt I 23.4 |
| stack (container adaptor) | yığın | Cilt I 23.16 |
| last in, first out (LIFO) | son giren ilk çıkar | Cilt I 23.16 |
| first in, first out (FIFO) | ilk giren ilk çıkar | Cilt I 23.16 |
| allocator | bellek ayırıcı | Cilt I 23.8 |
| swappable | takas edilebilir | Cilt I 23.11 |
| equivalence (keys) | eşdeğerlik | Cilt I 23.13 |
| equality | eşitlik | Cilt I 23.13 |
| strict weak ordering | katı zayıf sıralama | Cilt I 23.13 |
| hint (insert position) | ipucu | Cilt I 23.13 |
| node handle | düğüm tutamacı | Cilt I 23.13 |
| tuple | demet | Cilt I 23.26 (Cilt II 4.13) |
| predicate | yüklem | Cilt I 23.18 |
| two's complement | ikiye tümleyen gösterimi | Cilt I 23.29 |
| rotate (bits) | dairesel kaydırma | Cilt I 23.29 |
| sentinel | çevrilmedi | Cilt II 8.3 |
| range | aralık | Cilt I 23.7 (ayrıntısı Cilt II 8.2) |
| view | görünüm | Cilt II 8.4 |
| range adaptor | aralık uyumlandırıcısı | Cilt II 8.6 |
| range factory | aralık fabrikası | Cilt II 8.6 |
| projection | izdüşüm | Cilt II 8.9 |
| borrowed range | ödünç aralık | Cilt II 8.10 |
| amortized constant time | amortize sabit zaman | Cilt II 8.2 |
| lazy evaluation | tembel değerlendirme | Cilt II 8.5 |
| proxy | vekil nesne | Cilt I 23.3 |
| vocabulary types | çevrilmedi | Cilt II 11.1 |
| monadic | çevrilmedi | Cilt II 11.4 |
| formatted I/O | biçimli giriş–çıkış | Cilt I 26.2 |
| unformatted I/O | biçimsiz giriş–çıkış | Cilt I 26.9 |
| binary mode | ikili kip | Cilt I 26.9 |
| text mode | metin kipi | Cilt I 26.9 |
| stream | akım | Cilt I 26.1 |
| buffer | tampon | Cilt I 26.1 |
| null-terminated string | C yazısı | Cilt I 20.2 |
| string stream | yazı akımı | Cilt I 26.1 |
| manipulator | manipülatör | Cilt I 26.4 |
| field width | alan genişliği | Cilt I 26.4 |
| epoch | başlangıç noktası | Cilt I 28.3 |
| random number engine | rastgele sayı motoru | Cilt I 29.1 |
| distribution (random numbers) | dağılım | Cilt I 29.1 |
| state (random number engine) | durum | Cilt I 29.1 |
| seed | tohum | Cilt I 29.1 |
| regular expression | düzenli ifade | Cilt I 30.1 |
| match (regular expression) | eşleşme | Cilt I 30.1 |
| sub-expression (regular expression) | alt ifade | Cilt I 30.1 |
| back reference | geri başvuru | Cilt I 30.1 |
| grammar (regular expression) | dilbilgisi | Cilt I 30.1 |
| quantifier | nicelik | Cilt I 30.1 |
| character class | karakter sınıfı | Cilt I 30.1 |
| word boundary | kelime sınırı | Cilt I 30.1 |
| flag (regular expression) | bayrak | Cilt I 30.1 |
| sub-match (std::sub_match) | alt eşleşme | Cilt I 30.2 |
| STL | çevrilmedi, açılımı verilir | Cilt I 0.2 (ayrıntısı Cilt I 23.1) |
| iterator invalidation | iteratör geçersizleşmesi | Cilt I 23.6 |
| callable | çağrılabilir | Cilt I 23.7 |
| reallocation | yeniden yer ayırma | Cilt I 23.8 |
| pair | çift | Cilt I 23.13 (ayrıntısı Cilt I 23.25) |
| least significant bit | en düşük anlamlı bit | Cilt I 23.28 |
| most significant bit | en yüksek anlamlı bit | Cilt I 23.29 |
| tick | tik | Cilt I 28.2 |
| time point | zaman noktası | Cilt I 28.3 |
| nondeterministic | belirlenimci olmayan | Cilt I 29.1 |
| pipeline (range adaptors) | boru hattı | Cilt II 8.7 |
| format specifier (`{}`; standarttaki adı replacement field) | çevrilmedi | Cilt II 10.2 |
| visitor | ziyaretçi | Cilt II 11.5 |

### Lambda ve çağrılabilirler

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| capture | yakalama | Cilt I 24.3 |
| capture default | varsayılan yakalama | Cilt I 24.3 |
| closure type | kapanış türü | Cilt I 24.1 (ayrıntısı Cilt II 12.1) |
| closure object | kapanış nesnesi | Cilt I 24.1 |
| stateless lambda | çevrilmedi | Cilt II 12.8 |
| positive lambda | çevrilmedi | Cilt II 12.8 |
| function call operator | çağrı operatörü | Cilt I 14.5 (ayrıntısı Cilt I 24.1) |
| init-capture | ilk değerli yakalama | Cilt II 12.3 |
| generic lambda | genelleştirilmiş lambda | Cilt I 0.2 (ayrıntısı Cilt II 12.4) |
| IIFE | hemen çağrılan lambda | Cilt II 12.5 |
| pointer to member | üye göstericisi | Cilt I 32.3 |
| placeholder (std::bind) | çevrilmedi | Cilt I 32.4 |

### Concurrency

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| thread | iş parçacığı | Cilt I 27.1 |
| concurrency | çevrilmedi | Cilt I 27 |
| concurrent | çevrilmedi | Cilt I 27 |
| data race | çevrilmedi | Cilt I 27.2 |
| race condition | yarış koşulu | Cilt I 27.2 |
| deadlock | çevrilmedi | Cilt I 27.2 (ayrıntısı Cilt II 15.3) |
| livelock | çevrilmedi | Cilt II 15.3 |
| guarded suspension | çevrilmedi | Cilt II 15.4 |
| busy wait | meşgul bekleme | Cilt II 15.4 |
| spurious wakeup | yalancı uyanma | Cilt II 15.4 |
| sequential consistency | sıralı tutarlılık | Cilt II 15.1 |
| sequenced-before | çevrilmedi | Cilt II 15.1 |
| synchronizes-with | çevrilmedi | Cilt II 15.1 |
| happens-before | çevrilmedi | Cilt II 15.1 |
| abstract machine | soyut makine | Cilt II 15.1 |
| observable behavior | gözlemlenebilir davranış | Cilt II 15.1 |
| memory model | bellek modeli | Cilt II 15.1 |
| launch policy | başlatma ilkesi | Cilt II 15.6 |
| lock-free | kilitsiz | Cilt II 15.8 |
| hosted implementation | barındırılan gerçekleme | Cilt II 15.8 |
| execution policy | çalıştırma ilkesi | Cilt II 15.9 |
| vectorization-unsafe | vektörleşmeye uygun olmayan | Cilt II 15.9 |
| element access function | öğe erişim fonksiyonu | Cilt II 15.9 |
| semaphore | semafor | Cilt II 15.12 |
| counting semaphore | sayaçlı semafor | Cilt II 15.12 |
| binary semaphore | ikili semafor | Cilt II 15.12 |
| critical section | kritik bölge | Cilt II 15.12 |
| thread pool | iş parçacığı havuzu | Cilt II 15.14 |
| cache line | önbellek satırı | Cilt II 17.8 |
| false sharing | yanlış paylaşım | Cilt II 17.8 |
| constant initialization | sabit ilk değer verme | Cilt II 3.1 (ayrıntısı Cilt II 17.5) |
| eligible (special member function) | uygun | Cilt II 3.3 |
| zero-initialization | sıfırla ilk değer verme | Cilt II 17.5 |
| One Definition Rule (ODR) | çevrilmedi | Cilt I 0.3 (ayrıntısı Cilt I 2.7) |
| odr-use | ODR kullanımı | Cilt II 17.5 |
| ordered (initialization) | sıralı | Cilt II 17.5 |
| partially-ordered (initialization) | kısmen sıralı | Cilt II 17.5 |
| unordered (initialization) | sırasız | Cilt II 17.5 |
| interface dependency | arayüz bağımlılığı | Cilt II 17.5 |
| extended alignment | genişletilmiş hizalama | Cilt II 17.8 |
| coroutine | çevrilmedi | Cilt II 9.1 |
| coroutine state | çevrilmedi | Cilt II 9.4 |
| coroutine frame | çevrilmedi | Cilt II 9.4 |
| asynchronous | çevrilmedi | Cilt II 9.1 |
| task (coroutine) | çevrilmedi | Cilt II 9.8 |
| cooperative multitasking | çevrilmedi | Cilt II 9.8 |
| scheduler | zamanlayıcı | Cilt II 9.8 |
| final suspend point | son askıya alma noktası | Cilt II 9.4 |
| awaitable | beklenebilir | Cilt II 9.5 |
| format string | biçim dizgisi | Cilt II 10.1 |
| locale | yerel ayar | Cilt I 30.1 (ayrıntısı Cilt II 10.3) |
| locale-specific form | yerel ayara özgü biçim | Cilt II 10.3 |
| ordinary literal encoding | sıradan yazı sabiti kodlaması | Cilt II 10.6 |
| fixed underlying type | temel türü belli | Cilt II 11.7 |
| similar types | benzer türler | Cilt II 11.7 |
| trivially copyable | çevrilmedi | Cilt II 11.8 |
| little-endian | çevrilmedi | Cilt II 11.8 |
| big-endian | çevrilmedi | Cilt II 11.8 |
| immediate function | ivedi fonksiyon | Cilt II 18.3 |
| immediate function context | ivedi fonksiyon bağlamı | Cilt II 18.3 |
| manifestly constant-evaluated | derleme zamanında değerlendirildiği kesin olan | Cilt II 18.6 |
| atomic | atomik | Cilt I 27.2 (ayrıntısı Cilt II 15.8) |
| generator (coroutine) | üreteç | Cilt II 9.1 |
| handle (coroutine) | tutamaç | Cilt II 9.4 |
| total order | toplam sıra | Cilt II 15.1 |
| value computation | değer hesabı | Cilt II 15.1 |
| stop request | durma isteği | Cilt II 15.2 |
| vectorization | vektörleşme | Cilt II 15.9 |

### Deyimler

| İngilizce | Türkçe | Tanıtıldığı yer |
|---|---|---|
| idiom | deyim (*statement* de "deyim"dir; hangisinin kastedildiği bağlamdan anlaşılır) | Cilt II 14.1 |
| container idiom | kap deyimi | Cilt II 14.12 |
| gather | çevrilmedi | Cilt II 14.13 |
| named parameter | çevrilmedi | Cilt II 14.14 |
| fluent API | çevrilmedi | Cilt II 14.14 |
| virtual friend | çevrilmedi | Cilt II 14.16 |
| policy class | ilke sınıfı | Cilt II 14.8 |
| program-defined type | program tanımlı tür | Cilt II 14.7 |
| user-defined type | kullanıcı tanımlı tür | Cilt I 12.1 |
| binary compatibility | ikili uyumluluk | Cilt II 14.2 |
| mixin | çevrilmedi | Cilt II 14.8 |
| named constructor | çevrilmedi | Cilt II 14.9 |
| factory function | fabrika fonksiyonu | Cilt II 14.9 |
| strong type | çevrilmedi | Cilt II 14.10 |
| Singleton | çevrilmedi | Cilt II 14.9 |
| Meyers singleton | çevrilmedi | Cilt II 17.5 |
| NVI (Non-Virtual Interface) | çevrilmedi | Cilt II 6.6 |
| SOLID ve ilkelerinin adları (Single Responsibility, Open–Closed, Liskov Substitution, Interface Segregation, Dependency Inversion) | çevrilmedi | Cilt II 14.11 |
| type erasure | çevrilmedi | Cilt II 6.13 (ayrıntısı Cilt II 14.3) |
| RAII | çevrilmedi, açılımı verilir | Cilt I 18.6 |
| Pimpl (pointer to implementation) | çevrilmedi | Cilt II 14.2 |
| Fast Pimpl | çevrilmedi | Cilt II 14.2 |
| Attorney-Client | çevrilmedi | Cilt II 14.2 |
| Hidden Friend | çevrilmedi | Cilt II 14.2 |
| Thread-Safe Interface | çevrilmedi | Cilt II 14.2 |
| Strategy | çevrilmedi | Cilt II 14.3 |
| Polymorphic Exception | çevrilmedi | Cilt II 14.3 |
| Overloader | çevrilmedi | Cilt II 14.4 |
| ADL Fallback | çevrilmedi | Cilt II 14.4 |
| Return Type Resolver | çevrilmedi | Cilt II 14.4 |
| Scope Guard | çevrilmedi | Cilt II 14.5 |
| Nifty Counter | çevrilmedi | Cilt II 14.5 |
| Exception Tracker | çevrilmedi | Cilt II 14.6 |
| Exception Dispatcher | çevrilmedi | Cilt II 14.6 |
| designated initialization | belirteçli ilk değer verme | Cilt II 14.14 (ayrıntısı Cilt II 16.6) |

---

## 3. Çevrilmeyen terimler ve gerekçeleri

| Terim | Neden çevrilmedi |
|---|---|
| L-Value, R-Value, PR-Value, X-Value, GL-Value | Standart metnindeki kısaltmalar; Türkçeleştirmek beş kategorinin ilişkisini gizler |
| upcasting | Yerleşik; "yukarı dönüştürme" karşılığı yaygın değil |
| static binding, dynamic binding (late binding) | Yerleşik; Cilt I 17.6 (yazar kararı) |
| sentinel | Ranges bağlamında teknik bir rol adı; "nöbetçi" yanıltıcı olurdu |
| data race | Yarış koşulundan ayrılması gereken teknik bir terim; "veri yarışı" ikisini birbirine yaklaştırır |
| deadlock | Ders notlarında çevrilmeden kullanılıyor; "ölümcül kilitlenme" bırakıldı (kullanıcı kararı, 2026-12-23) |
| concurrency, coroutine, asynchronous, task, cooperative multitasking, self-assignment, self-move assignment | İngilizce adlarıyla kullanılır (kullanıcı kararı, 2026-12-23). *Concurrency* ve *coroutine* standardın da kullandığı adlardır; notlarda "eşzamanlılık" ve "eşyordam" hiç geçmiyor |
| mixin, type erasure, deduction guide | Literatürde İngilizce dolaşıyor; çevirisi arama yapmayı zorlaştırır |
| materialization, result object | C++17 tanımına ait; standart metnine bağlı kalındı |
| pessimizing move | Kalıbın adı; betimleme değil |
| vocabulary types | Bir tür ailesinin adı, kavram değil |
| composition | Yerleşik; "bileşik" aggregate'in karşılığı (Cilt I 3.10), çakışmayı önlemek için çevrilmedi; Cilt I 17.1, 21 (yazar kararı) |
| move-only | Ders notlarında çevrilmeden kullanılıyor; ilk geçtiği yerde (Cilt I 23.13) "kopyalanamaz ama taşınabilir" diye açıklanır (kullanıcı kararı, 2026-12-23) |
| heap (veri yapısı ve algoritmaları) | "yığın" `std::stack`'in karşılığı (Cilt I 23.16); çakışmayı önlemek için çevrilmedi; Cilt I 23.22 (yazar kararı, 2026-12-13) |
| attribute | Ders notlarında çevrilmeden kullanılıyor; metinde *heap* gibi italik yazılır (*attribute*'lar); Cilt I 31.1 (kullanıcı kararı, 2026-12-22) |
| function overloading, operator overloading, overload resolution, overload | Ders notlarında çevrilmeden kullanılıyor; "yükleme" bırakıldı. Kavram *overloading*, tek tek fonksiyonlar *overload*, eylem *overload* etmek diye, italik yazılır; Cilt I 9, 14 (kullanıcı kararı, 2026-12-23) |
| dangling reference, dangling pointer, dangling iterator | Ders notlarında hep İngilizce geçiyor, "sarkan" hiç yok; *dangling reference* ve *dangling iterator* standardın da kullandığı adlardır. Metinde italik yazılır; görünüm gibi türler için "*dangling* hâle gelir" denir (kullanıcı kararı, 2026-12-25) |
| placeholder (`std::bind`), format specifier (`std::format`) | Ders notlarındaki adlar; "yer tutucu" iki ayrı kavrama birden karşılık geldiği için bırakıldı. *Placeholder*, `std::bind`'da `_1`, `_2` adlarıdır (Cilt I 32.4). *Format specifier*, `{}` alanının bütünüdür; standart bu alana *replacement field* der, *format-specifier* adını ise yalnızca iki noktayla başlayan bölümüne verir. Kitapta o bölüm için ayrı bir ad kullanılmaz, "biçim" denir (Cilt II 10.2; kullanıcı kararı, 2027-01-01) |

---

## 4. Kayda geçen terim kararları

Kitabın yazımı sırasında verilen terim kararları.

| Karar | İlgili yer |
|---|---|
| `forwarding reference` birincil, `universal reference` eş anlamlı | Cilt II 1.2.1 |
| `L-Value Referance` yazımı `reference` olarak normalize edildi | Cilt I 2.4 |
| `specialization` iki anlamlı; açıklanarak bırakıldı, tek anlama indirgenmedi | Cilt II 4.2 |
| `opaque` betimlemesi çevrilmedi, sözlüğe alınmadı | Cilt II 9.2 |
| `requires requires` yazımı kitapta hiç kullanılmadı | Cilt II 7.4 |
| Deyim numaraları (notlardaki 1–21) kitaba taşınmadı | Cilt II 14.1 |
| *function* → fonksiyon; yalnızca "kurucu işlev" ve "sonlandırıcı işlev" kalır. Notlardaki kullanım böyle: "fonksiyon" ağır basıyor, "üye fonksiyon" ve "sanal fonksiyon" var, "kurucu fonksiyon" hiç yok (kullanıcı kararı, 2026-12-22) | DEGISIKLIKLER.md, 2026-12 |

---

## 5. Sözlüğün bakımı

Yeni bir terim eklenirken üç soru sorulur:

1. Standart metninde bir karşılığı var mı? Varsa o birincil olur.
2. Türkçe karşılık, terimi arayan okuyucunun kaynağa ulaşmasını zorlaştırıyor mu?
   Zorlaştırıyorsa çevrilmez.
3. Aynı kavram kitapta başka bir adla geçiyor mu? Geçiyorsa biri seçilip diğeri
   düzeltilir.

Üçüncü soru için 2027-01'de bütün sözlük kitapla karşılaştırıldı; iki karşılığı olan
kavramlarda tek karşılık bırakıldı.

---

## 6. Kullanılmayan karşılıklar

Aşağıdaki sözcükler kitapta yerine sağdaki karşılık kullanılmak üzere bırakıldı.
`araclar/derle.py`, kod blokları dışında bunlardan birini görürse uyarır; "İstisna"
sütunundaki öbekler uyarı vermez.

| Kullanılmaz | Yerine | İstisna |
|---|---|---|
| işlev | fonksiyon | kurucu işlev, sonlandırıcı işlev |
| ölümcül kilitlenme | deadlock | |
| fonksiyon yükleme | function overloading | |
| operatör yükleme | operator overloading | |
| yükleme çözümleme | overload resolution | |
| aşırı yükle | overload, overloading | |
| aşırı yük çözümleme | overload resolution | |
| eşzamanlılık | concurrency | |
| eşzamanlı | concurrent | |
| eşyordam | coroutine | |
| eşzamansız | asynchronous | |
| kendine atama | self-assignment | |
| sarkan | dangling (reference, pointer, iterator) | |
| sarkma | dangling | |
| sarkar | dangling hâle gelir | |
