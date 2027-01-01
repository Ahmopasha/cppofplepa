# Tam denetim — Cilt II Kısım 3

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-02-03)

`gecisler/cilt-2-ileri/kisim-02-03.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8237c577 | cümle | Kısım 2.7'de taşımanın da ötesinde bir seçenekten söz edilmişti: nesneyi hiç kopyalamamak ya da taşımamak. | 2.7'nin sonu 'hiç işlem yapmamak' seçeneğinden söz ediyor | uygun |
| ca1aa406 | cümle | Bu bölüm o seçeneği, ne zaman dilin garantisi olduğunu ve ne zaman yalnızca derleyiciye tanınmış bir izin olarak kaldığını ayırarak ele alıyor. | Bölüm tanıtımı; 3.2-3.4 bu ayrımı işliyor | uygun |
| 6f653e01 | cümle | Cilt I, Kısım 13.12'deki değer döndürme kurallarının gerekçesi de buradadır. | 13.12'deki std::move ve const kurallarının gerekçesi 3.5'te; 13.12 de buraya atıf veriyor | uygun |
| 3a33e13e | atıf | Cilt II, Kısım 2.7 | 2.7 anılan seçeneği içeriyor | uygun |
| 6a2c2acb | atıf | Cilt I, Kısım 13.12 | Cilt I 13.12 değer döndürme kurallarını anlatıyor | uygun |

## Kısım 3 — Kopyalama Eliminasyonu

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ecaf3c96 | atıf | Cilt II, Kısım 3 | Kısmın kendi başlığı | uygun |
| 23295fc1 | başlık | Kısım 3 — Kopyalama Eliminasyonu | Terim sözlükte (copy elision) | uygun |

## 3.1 Ne zaman söz konusudur

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-01-ne-zaman-soz-konusudur.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2553f016 | cümle | Kopyalama eliminasyonu, dilin kurallarına göre bir kopyalama veya taşıma yapılması gereken yerde bu işlemin **hiç yapılmamasıdır.** | [class.copy.elision]/1 | doğru |
| 36c827ee | cümle | Nesne, kopyalanacağı yerde doğrudan oluşturulur. | [class.copy.elision]/1: kaynak ve hedef aynı nesnedir | doğru |
| 6e166706 | cümle | Standart, kopyalayan ya da taşıyan kurmanın elenmesine dört bağlamda, belirli koşullarla izin verir: | [class.copy.elision]/1.1-1.4: dört bağlam; CWG2930 (DR, Kasım 2024) listeyi değiştirmiyor | doğru |
| d0085a58 | cümle | `return` deyimlerinde | [class.copy.elision]/1.1 | doğru |
| 0775ba23 | cümle | `throw` ifadelerinde | [class.copy.elision]/1.2 | doğru |
| 8d00f7f1 | cümle | Hatanın yakalandığı `catch` bildiriminde, yakalayıcı nesnenin hata nesnesinden kurulmasında | [class.copy.elision]/1.4; [except.handle]/14.2 | doğru |
| 3f1c9be5 | cümle | Bir *coroutine* (Kısım 9) çağrıldığında parametrelerinin kopyaları oluşturulurken | [class.copy.elision]/1.3: coroutine parametresinin kopyası elenebilir; kopyalar coroutine çağrıldığında oluşur ([dcl.fct.def.coroutine]/13). | doğru |
| af05c856 | cümle | Sabit ifade gerektiren bağlamlarda ve **sabit ilk değer vermede** *(constant initialization)* (bkz. Kısım 17.5) bu izin yoktur. | [class.copy.elision]/1 son cümle ve Note 2 | doğru |
| 93d3149b | cümle | Bunlardan ayrı olarak, C++17'den beri aynı sınıf türünden (cv nitelemesi dışında) bir PR-Value, Kısım 3.3'te anlatılan durumlarda nesneyi doğrudan kurar; bu durumlarda ortada elenecek bir kopya yoktur. | [dcl.init.general]/16.6.1: cv dışında aynı sınıf türünden prvalue hedef nesneye doğrudan ilk değer verir. C++17'den beri geçerli; istisnası 3.3'te söyleniyor ([class.temporary]/3). | doğru |
| 8b069617 | cümle | **Hayata gelmiş iki nesne arasındaki atamada söz konusu değildir.** Atamada taşıma fonksiyonlarını kullanmak maliyeti düşürür, ama ortada zaten iki nesne olduğu için elenecek bir şey yoktur. | [class.copy.elision]/1 yalnızca nesne kurulmasını kapsar, atamayı değil; [class.copy.assign] | doğru |
| 29ac7a9a | cümle | Bu ayrım sürekli karıştırılır. | Gözlem | uygun |
| 5c2dc164 | kod | 3 satır, ilki: `Myclass a = foo();      // a doğrudan kurulur (Kısım 3.3)` | Derlendi; benzer sınıfla çalıştırıldı: ilkinde kopya/taşıma yok, atamada taşıyan atama çağrıldı | uygun |
| f5b4a067 | atıf | Cilt II, Kısım 9 | Giderildi: atıf artık yalnızca coroutine sözcüğünün yanında, kavramı gösteriyor; Kısım 9 coroutine'i tanıtıyor (9.1). | uygun |
| 7a22fb70 | atıf | Cilt II, Kısım 17.5 | 17.5 sabit ilk değer vermeyi anlatıyor | uygun |
| e1e35cd3 | atıf | Cilt II, Kısım 3.3 | 3.3 kuralı ve istisnasını anlatıyor | uygun |
| cc166208 | başlık | 3.1 Ne zaman söz konusudur | Terimler sözlükte | uygun |

## 3.2 İki tür

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-02-iki-tur.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ad8c6f2c | cümle | Eliminasyonun iki türü vardır ve aralarındaki fark, C++17'nin getirdiği en önemli davranış değişikliğidir. | Ayrımın C++17 ile geldiği doğru (N4140 [class.copy]/31.3 ile N4659 [dcl.init] karşılaştırıldı); 'en önemli' yazarın değerlendirmesi | uygun |
| a8eeb9f1 | tablo | Gerçekleme yapmak zorunda mı; Zorunlu: **Evet** (istisna: Kısım 3.3); Zorunlu olmayan: Hayır | [dcl.init.general]/16.6.1; istisna [class.temporary]/3; [class.copy.elision]/1 'allowed to omit' | doğru |
| 3f893a12 | tablo | Kopyalayan/taşıyan fonksiyon çağrılabilir olmalı mı; Zorunlu: **Hayır** (`throw` hariç); Zorunlu olmayan: **Evet** | [dcl.init.general]/16.6.1 kurucu seçmez; [except.throw]/5; zorunlu olmayanda [dcl.init.general]/16.6.2 ve [dcl.fct.def.delete]/2 | doğru |
| e56f7ff9 | tablo | Statüsü; Zorunlu: Dilin kuralı; Zorunlu olmayan: Standardın izin verdiği optimizasyon | [dcl.init.general]/16.6.1 ile [class.copy.elision]/1 | doğru |
| c1c3ad56 | tablo | Geldiği standart; Zorunlu: C++17; Zorunlu olmayan: Öncesinden beri | N4659 [dcl.init] PR-Value kuralı; N3337 ve N4140 [class.copy]/31 izin | doğru |
| a9ec3192 | cümle | İkinci satır pratikte en çok fark yaratan yerdir. | Değerlendirme | uygun |
| ec589099 | cümle | Zorunlu eliminasyonda ilgili fonksiyonun `delete` edilmiş veya erişilemez olması sorun değildir; zorunlu olmayan eliminasyonda fonksiyon **çağrılabilir olmak zorundadır**, elimine edilecek olsa bile. | [dcl.init.general]/16.6.1-16.6.2, [dcl.fct.def.delete]/2, [over.match.general]/3; throw istisnası anılan tablo satırında yazılı. Test: ikisi de silinmiş sınıf derlendi, silinmiş taşıyanla return n derlenmedi | doğru |
| 8af9e23b | atıf | Cilt II, Kısım 3.3 | 3.3 istisnayı anlatıyor | uygun |
| e7c12367 | başlık | 3.2 İki tür; tablo:  / Zorunlu / Zorunlu olmayan | Başlık ve tablo içerikle uyuşuyor | uygun |

## 3.3 Zorunlu eliminasyon

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-03-zorunlu-eliminasyon.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fc56f6ca | cümle | Kısım 1.1.5'te anlatıldığı gibi, C++17 ile PR-Value artık bir nesne değil, bir nesneye ilk değer vermek için kullanılan bir reçetedir. | [basic.lval]/1.2. İşlecin operandı bölümü burada kısaltılmış; tam tanım atıf verilen 1.1.5'te, bağlamda yanıltmıyor | doğru |
| 270116b3 | cümle | Aynı türden (cv nitelemesi dışında) bir nesneye ilk değer verdiğinde onu doğrudan kurar; standart arada başka bir nesne gerektirmez. | [dcl.init.general]/16.6.1; 'gerektirmez' [class.temporary]/3 iznine yer bırakıyor | doğru |
| 27bf414c | cümle | Zorunlu eliminasyon bu tanımın doğrudan sonucudur: elenecek bir kopyalama yoktur, çünkü kopyalanacak ikinci bir nesne hiç oluşmamıştır. | [dcl.init.general]/16.6.1 | doğru |
| 3b35d1b2 | cümle | Bu yüzden bir optimizasyon değil, dilin kuralıdır. | [dcl.init.general]/16.6.1; [class.copy.elision]/1 bu durumu artık saymıyor | doğru |
| 907e2cc2 | cümle | Kural geri dönüş değeriyle sınırlı değildir: aynı sınıf türünden (cv nitelemesi dışında) bir PR-Value, küme parantezi içine alınmadan (`{foo()}` biçiminde yazılmadan), bir değişkene `=` ya da yuvarlak parantezle ilk değer verdiğinde veya değerle alınan bir fonksiyon parametresine argüman olarak geçirildiğinde de o değişkeni ya da parametreyi doğrudan kurar. | [dcl.init.general]/16.6.1. Küme parantezinin dışlanması [dcl.init.list]/3.7 ve açık CWG 2311 ile uyumlu; kopyalanamayan türle dört biçim iki derleyicide derlendi. | doğru |
| b8488d43 | cümle | `Myclass m = foo();` ve `Myclass m = Myclass{};` böyledir. | [dcl.init.general]/16.6.1; iki başlatıcı da aynı türden prvalue'dur, kopyalanamayan türle iki derleyicide derlendi. | doğru |
| e1fa1a5c | cümle | `throw Myclass{};` ifadesinde de hata nesnesi PR-Value'dan doğrudan kurulur, ama kopyalayan kurucunun silinmemiş ve erişilebilir olması yine gerekir. | [except.throw]/5: nesne L-Value sayılarak seçilen kurucu da silinmemiş ve erişilebilir olmalı; CWG2775 (DR, Mart 2024) koşulu const L-Value'dan kopyalama olarak koruyor. Derleyiciler denetlemiyor, dayanak standarttır | doğru |
| ee184928 | cümle | Doğrudan kurma kuralının bir istisnası vardır: türün en az bir **uygun** *(eligible)*, yani silinmemiş, varsa kısıtları sağlanan ve aynı türden daha kısıtlı bir eşi bulunmayan kopyalayan ya da taşıyan kurucusu varsa, bunların hepsi *trivial* ve sonlandırıcısı *trivial* ya da silinmişse, gerçekleme fonksiyon parametresi ya da dönüş nesnesi için ek bir geçici nesne oluşturabilir. | Hafif: 'aynı türden daha kısıtlı bir eşi bulunmayan' koşulu N4950 [special]/6.3'ün sözüdür, ama CWG2595 (DR, Kasım 2023) onu düzeltti: yalnızca kısıtları sağlanan daha kısıtlı eş sayılır. Metindeki koşula göre, daha kısıtlı eşinin kısıtı sağlanmayan bir kurucu uygun sayılmaz; oysa düzeltilmiş kurala göre uygundur. Cümlenin geri kalanı [class.temporary]/3 ile uyuşuyor (CWG2886 sonrası da). Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2595), işlenmeyecek. | kapatıldı |
| 63f01914 | cümle | Kuralın en sık görüldüğü iki yer şunlardır. | Giriş | uygun |
| a2ab2910 | cümle | Geri dönüş ifadesi aynı türden bir PR-Value ise: | [stmt.return]/2; [dcl.init.general]/16.6.1 | doğru |
| 5fc3b530 | kod | 5 satır, ilki: `Myclass foo()` | Derlendi; test: hiç kopya ya da taşıma yok | uygun |
| 6a53558a | cümle | `Myclass` sınıfının kopyalayan ve taşıyan kurucu işlevleri silinmiş olsa bile bu kod derlenir. | [dcl.init.general]/16.6.1; ikisi de silinmiş sınıfla iki derleyicide derlendi | doğru |
| cfcbe773 | cümle | Aynı türden bir PR-Value, `call-by-value` parametreye argüman olarak geçirilirse: | [expr.call]/6; [dcl.init.general]/16.6.1 | doğru |
| ea3af7f2 | kod | 2 satır, ilki: `void func(Myclass ax);` | Derlendi; benzeri silinmiş kuruculu sınıfla sınandı | uygun |
| 2b3b5652 | cümle | C++17 öncesindeki beklenti dört adımdı: geçici nesne oluşur, parametreye kopyalanır ya da taşınır, parametre yıkılır, geçici nesne yıkılır. | N4140 [expr.call]/4 (parametre dönüşte yok olur), [class.temporary]/3; 'beklenti' sözcüğü elemenin izinli olduğunu ([class.copy]/31.3) dışlamıyor | doğru |
| 4b733adf | cümle | Gerçekleşen iki adımdır: parametre nesnesi doğrudan oluşur ve yıkılır. | [dcl.init.general]/16.6.1; [class.temporary]/2 Example 1 | doğru |
| 1572643f | atıf | Cilt II, Kısım 1.1.5 | 1.1.5 PR-Value tanımını ve doğrudan kurmayı anlatıyor | uygun |
| 2c11a84c | başlık | 3.3 Zorunlu eliminasyon; Unnamed Return Value Optimization; Unmaterialized Object Passing | 'uygun (eligible)' sözlükte; iki alt başlık İngilizce optimizasyon adı | uygun |

## 3.4 NRVO — hâlâ bir optimizasyon

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-04-nrvo-hala-bir-optimizasyon.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 155e00e6 | cümle | Geri dönüş ifadesi **isimlendirilmiş yerel bir nesne** ise durum farklıdır. | Geçiş cümlesi; koşullar hemen sonraki cümlede veriliyor ([class.copy.elision]/1.1). | uygun |
| 28ca0e45 | cümle | Standart burada eliminasyona yalnızca izin verir; bunun için nesne otomatik ömürlü olmalı, `volatile` olmamalı ve türü (cv nitelemesi dışında) fonksiyonun geri dönüş türüyle aynı olmalıdır. | [class.copy.elision]/1.1: volatile olmayan, otomatik ömürlü, cv dışında dönüş türüyle aynı türden nesne; "is allowed to omit" yalnızca izindir. | doğru |
| 534b8e94 | cümle | Fonksiyon parametreleri (Kısım 3.5) ve `catch` bildiriminde tanıtılan değişken bu iznin dışındadır. | [class.copy.elision]/1.1: "other than a function parameter or a variable introduced by the exception-declaration of a handler". | doğru |
| c9fb97ad | kod | 5 satır, ilki: `Myclass bar()` | Derlendi; test: eleme açıkken 0, kapalıyken 1 taşıma | uygun |
| 70801544 | cümle | Buna **Named Return Value Optimization** denir ve **zorunlu değildir.** | [class.copy.elision]/1: gerçeklemeye yalnızca izin verilir, zorunluluk yoktur. | doğru |
| f95906d9 | cümle | Sonuçları: | Listeye giriş | uygun |
| 97dfab78 | cümle | Gerçekleme bu eliminasyonu yapmak zorunda değildir; standart yapılıp yapılmayacağını belirtmez. | [class.copy.elision]/1 | doğru |
| 087b0125 | cümle | Dönüş nesnesini kuracak kurucu **çağrılabilir olmak zorundadır**, eliminasyon yapılacak olsa bile. | [dcl.init.general]/16.6.2, [over.match.general]/3, [dcl.fct.def.delete]/2; [class.copy.ctor]/12 Note 5; N4861 [class.copy.elision]/3 notu bunu açıkça söylüyordu | doğru |
| 158453c1 | cümle | Kurucu, X-Value olan `mx` için *overload resolution* ile seçilir: X-Value'yu kabul eden bir taşıyan kurucu *overload resolution*'a katılıyorsa o, katılmıyorsa (bildirilmemişse ya da Kısım 2.1'deki gibi yok sayılıyorsa) ya da nesne `const` olduğu için `T&&`'ye bağlanamıyorsa X-Value'yu kabul eden kopyalayan kurucu seçilir. | [expr.prim.id.unqual]/3-4; [dcl.init.general]/16.6.2; [over.match.funcs.general]/9; test: const yerelde ve yok sayılan taşıyanda kopyalayan seçildi | doğru |
| 4df8fb32 | cümle | X-Value'yu kabul eden taşıyan kurucu açıkça silinmişse seçilen odur ve kopyalayan kurucu olsa bile sentaks hatasıdır. | [dcl.fct.def.delete]/2; iki derleyicide C++20 ve C++23'te hata | doğru |
| c9543c77 | cümle | NRVO yapılmadığında bu kurucu çağrılır. | [dcl.init.general]/16.6.2.1 | doğru |
| 1fea92d8 | cümle | Adın `std::move` yazılmadan R-Value olarak ele alınmasına **örtülü taşıma** *(implicit move)* denir; seçilen kurucu taşıyan kurucu olmayabilir. | [expr.prim.id.unqual]/4 ve P2266R3 (Simpler implicit move). const yerel nesnede kopyalayan kurucunun seçildiği eliminasyon kapatılarak sınandı. | doğru |
| 849cdad3 | cümle | Örtülü taşıma sayesinde `return mx;`, `return std::move(mx);` ile aynı kurucuyu seçer; üstelik NRVO'yu engellemez (Kısım 3.5). | [expr.prim.id.unqual]/4.1: iki ifade de aynı türden X-Value; [class.copy.elision]/1.1 eleme için ad ister | doğru |
| c9156f70 | cümle | C++23'ten itibaren `return` deyimindeki taşınmaya uygun ad (Kısım 1.1.2) bir X-Value'dur. | N4950 [expr.prim.id.unqual]/3-4.1; N4861'de yok (P2266R3) | doğru |
| 9acd0720 | cümle | C++20'de bu ad bir L-Value'dur; kurucu önce ad R-Value sayılarak seçilir, bu *overload resolution* başarısız olursa ad L-Value sayılarak yeniden seçilir. | N4861 [class.copy.elision]/3; test: X(X&) kuruculu sınıf C++20'de derlendi, C++23'te derlenmedi | doğru |
| 1acbd829 | cümle | C++11–17'de bu kurala ek bir koşul vardı. | N3337 ve N4140 [class.copy]/32, N4659 [class.copy.elision]/3: seçilen kurucunun ilk parametresi nesnenin türüne R-Value referans olmalıydı; N4861'de kalktı | doğru |
| d28cf6a4 | atıf | Cilt II, Kısım 3.5 | 3.5 std::move'un NRVO'yu engellemesini anlatıyor | uygun |
| 9f1e9cda | atıf | Cilt II, Kısım 2.1 | 2.1 yok sayılan silinmiş taşıyanı anlatıyor | uygun |
| 673a901b | atıf | Cilt II, Kısım 1.1.2 | 1.1.2 taşınmaya uygun adı tanımlıyor | uygun |
| c05bf2a5 | başlık | 3.4 NRVO — hâlâ bir optimizasyon | Giderildi: 3.4'te "örtülü taşıma (implicit move)" diye tanıtılıyor, sözlükte Cilt II 3.4 olarak var; 1.1.2'deki ilk anış 3.4'e ileri atıf veriyor. | uygun |

## 3.5 Eliminasyonu engelleyen yazımlar

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-05-eliminasyonu-engelleyen-yazimlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8297336e | cümle | Üçü de iyi niyetle yazılır, üçü de zarar verir; biri eliminasyonu değil taşımayı engeller. | [class.copy.elision]/1.1 (cv yok sayılır, bu yüzden const T elemeyi engellemez); [expr.cond]/5 | doğru |
| d9175154 | cümle | İlk ikisinin kuralı Cilt I, Kısım 13.12'de; burada sebepleri. | Cilt I 13.12 ilk iki yazımın kuralını (return std::move, const dönüş türü) içeriyor ve nedenleri için 3.5'i gösteriyor. | uygun |
| ff3816ad | cümle | **`return std::move(mx);`** — Dönüş ifadesi artık yerel nesnenin *ismi* değil, bir fonksiyon çağrısıdır. | [class.copy.elision]/1.1: operand bir nesnenin adı olmalı | doğru |
| a99590e6 | cümle | NRVO'nun ön koşulu ortadan kalkar, eliminasyon yapılamaz ve taşıyan kurucu işlev çağrılır. | [class.copy.elision]/1.1; [dcl.init.general]/16.6.2; test: 1 taşıma | doğru |
| 549ce162 | cümle | Hiçbir şey yapmamak, taşımaktan ucuzdur. | Yorum | uygun |
| 8d86e307 | cümle | **Geri dönüş türünü `const T` yapmak** — Eliminasyonu engellemez: `Myclass m = foo();` yine zorunlu eliminasyondur, `foo` içindeki `return mx;` de NRVO'ya uygundur. | [class.copy.elision]/1.1 ve [dcl.init.general]/16.6.1: cv nitelemesi yok sayılır; test: const dönüşte 0 kopya/taşıma | doğru |
| 60810cc9 | cümle | Engellediği şey taşımadır: `const T` bir değer `T&&` parametresine bağlanamaz. | [dcl.init.ref]/4-5: const T, T&& ile reference-compatible değil | doğru |
| 0b182c03 | cümle | `m = foo();` gibi bir atamada taşıyan atama yerine `const T&` parametreli kopyalayan atama seçilir (Kısım 2.7). | [over.match.viable]/4; test: kopyalayan atama çağrıldı | doğru |
| 47705076 | cümle | **Birden fazla yerel nesneden koşullu dönüş** — `return b ? a : c;` deyiminin operandı bir nesnenin adı değil, bir koşul ifadesidir. | [expr.cond]; [class.copy.elision]/1.1 | doğru |
| 9d7f6285 | cümle | Bu yüzden NRVO uygulanamaz. | [class.copy.elision]/1.1 | doğru |
| e2da228d | cümle | Örtülü taşıma da aynı nedenle uygulanmaz; ifade bir L-Value olduğu için dönüş nesnesi kopyalanarak kurulur. | [expr.prim.id.unqual]/4.1 yalnızca id-expression; [expr.cond]/5: iki L-Value aynı türden ise sonuç L-Value; test: 1 kopya, yalnızca taşınabilir türde hata | doğru |
| 27e9514f | kod | 5 satır, ilki: `Myclass baz(bool b)` | Derlendi; test: 1 kopya | uygun |
| c7e36946 | cümle | Aynı mantığı `if (b) return a; return c;` biçiminde yazarsanız her `return` bir ad döndürür: standart iki dönüş için de NRVO'ya izin verir, yapılmazsa örtülü taşıma çalışır. | [class.copy.elision]/1.1; [expr.prim.id.unqual]/4.1; test: 1 taşıma | doğru |
| 3df098a2 | cümle | İki ek durum, tuzak olmasa da bilinmelidir. | Giriş | uygun |
| ad8d8ccc | cümle | **Değerle alınan parametreyi döndürmek**: parametre de otomatik ömürlüdür, ama standart parametreleri NRVO'dan açıkça dışlar; örtülü taşıma ise çalışır. | [class.copy.elision]/1.1 'other than a function parameter'; [basic.stc.auto]/1; [expr.prim.id.unqual]/4.1; test: 1 taşıma | doğru |
| 024b9321 | cümle | **Bir veri elemanını döndürmek**: ne NRVO ne örtülü taşıma uygulanır; nesne hâlâ sahibine aittir, dolayısıyla kopyalanır. | [expr.prim.id.unqual]/4: veri elemanı otomatik ömürlü değişken değildir, ifade L-Value'dur; [class.copy.elision]/1.1; test: 1 kopya | doğru |
| 889c8652 | cümle | Kaynağını gerçekten devretmek istiyorsanız burada `std::move` yazmak doğrudur. | Öğüt; std::move X-Value verir, taşıyan kurucu seçilebilir | uygun |
| 1efeb6ae | atıf | Cilt I, Kısım 13.12 | Giderildi: cümle artık yalnızca ilk iki yazım için 13.12'yi gösteriyor; ikisi de orada anlatılıyor. | uygun |
| 4ae570b4 | atıf | Cilt II, Kısım 2.7 | 2.7 const dönüş ve kopyalayan atamayı anlatıyor | uygun |
| 0a708cd9 | başlık | 3.5 Eliminasyonu engelleyen yazımlar | Üç yazımdan const T elemeyi engellemiyor; bölümün ilk cümlesi bunu açıkça söylüyor | uygun |

## 3.6 Yan etkili kopyalama fonksiyonları

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-06-yan-etkili-kopyalama-fonksiyonlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2cacec29 | cümle | Eliminasyon, kopyalayan veya taşıyan kurucu işlevin **hiç çağrılmaması** demektir. | [class.copy.elision]/1 | doğru |
| 2e738d80 | cümle | O fonksiyonun gövdesinde gözlemlenebilir bir yan etki varsa, o yan etki de gerçekleşmez. | [class.copy.elision]/1: yan etkileri olsa bile elenebilir | doğru |
| 995f1a48 | kod | 6 satır, ilki: `class Sayac {` | İki derleyiciyle derlendi | uygun |
| 8925e3c2 | cümle | Bu sınıfta zorunlu eliminasyon bağlamlarında sayaç hiç artmaz. | [dcl.init.general]/16.6.1; kopyalayan kurucu trivial olmadığı için [class.temporary]/3 izni yok; test: 0 | doğru |
| 95e81d2f | cümle | NRVO bağlamlarında artıp artmayacağını standart belirtmez: eliminasyona izin verir, ama zorunlu kılmaz. | [class.copy.elision]/1 | doğru |
| 6b256481 | cümle | Kural: **kopyalayan ve taşıyan kurucuların ve onlarla eşleşen sonlandırıcı çağrılarının sayısına programın doğruluğunu bağlamayın.** | Öğüt; dayanağı [class.copy.elision]/1 (kurucu ve sonlandırıcı yan etkileri) | uygun |
| 9bd2c735 | cümle | Bu fonksiyonlarda günlükleme, sayaç ya da global durum güncellemesi, programın davranışını gerçeklemenin eliminasyon tercihine bağımlı hâle getirebilir. | [class.copy.elision]/1 | doğru |
| 85d36ec0 | cümle | Öğretim amaçlı kodda bu fonksiyonlara yazdırma koymak yaygındır ve yararlıdır; üretim kodunda değildir. | Öğüt | uygun |
| eac16b04 | başlık | 3.6 Yan etkili kopyalama fonksiyonları | Başlık içerikle uyuşuyor | uygun |

## 3.7 Özet

`cilt-2-ileri/kisim-03-kopyalama-eliminasyonu/03-07-ozet.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 254832af | tablo | Bağlam: `return Myclass{...};`; Tür: zorunlu; Fonksiyon çağrılabilir olmalı mı: hayır | [stmt.return]/2; [dcl.init.general]/16.6.1; test edildi | doğru |
| 2c8d7a7a | tablo | Bağlam: `func(Myclass{});`; Tür: zorunlu; Fonksiyon çağrılabilir olmalı mı: hayır | [expr.call]/6; [dcl.init.general]/16.6.1; test edildi | doğru |
| 0c39c0a2 | tablo | Bağlam: `Myclass m = foo();`; Tür: zorunlu; Fonksiyon çağrılabilir olmalı mı: hayır | [dcl.init.general]/16.6.1; test edildi | doğru |
| 485d9005 | tablo | Bağlam: `throw Myclass{};`; Tür: zorunlu; Fonksiyon çağrılabilir olmalı mı: **evet** (kopyalayan kurucu silinmemiş ve erişilebilir olmalı) | [except.throw]/5; CWG2775 | doğru |
| c1f91c5c | tablo | Bağlam: `return mx;` (otomatik ömürlü yerel nesne); Tür: NRVO, zorunlu değil; Fonksiyon çağrılabilir olmalı mı: **evet** | [class.copy.elision]/1.1; [dcl.init.general]/16.6.2 | doğru |
| 66b6aa9f | tablo | Bağlam: `return b ? a : c;` (`a`, `c` yerel nesne); Tür: eliminasyon yok, **kopyalama**; Fonksiyon çağrılabilir olmalı mı: evet | [expr.cond]/5; [expr.prim.id.unqual]/4.1; yalnızca taşınabilir türle hata verdi | doğru |
| 17ad0f3c | tablo | Bağlam: `return std::move(mx);`; Tür: eliminasyon yok, taşıma var; Fonksiyon çağrılabilir olmalı mı: evet | [class.copy.elision]/1.1; test: 1 taşıma | doğru |
| 9f1cdbfd | tablo | Bağlam: `m = foo();` (`foo` `const Myclass` döndürür); Tür: söz konusu değil; taşıyan yerine **kopyalayan atama**; Fonksiyon çağrılabilir olmalı mı: evet | [dcl.init.ref]/5; [class.copy.assign]; test: kopyalayan atama | doğru |
| c5a837f1 | tablo | Bağlam: `b = foo();` (atama); Tür: söz konusu değil; Fonksiyon çağrılabilir olmalı mı: evet | [class.copy.elision]/1 atamayı kapsamaz; [over.match.general]/3; test: taşıyan atama | doğru |
| 0cbea422 | başlık | 3.7 Özet; tablo: Bağlam / Tür / Fonksiyon çağrılabilir olmalı mı | Başlık ve sütunlar içerikle uyuşuyor | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| c7e36946 | Aynı mantığı `if (b) return a; return c;` biçiminde yazarsanız her `return` bir ad döndürür: standart iki dönüş için de NRVO'ya izin verir, yapılmazsa örtülü taşıma çalışır. |  doğru |
| 66b6aa9f | Bağlam: `return b ? a : c;` (`a`, `c` yerel nesne); Tür: eliminasyon yok, **kopyalama**; Fonksiyon çağrılabilir olmalı mı: evet |  doğru |
| 485d9005 | Bağlam: `throw Myclass{};`; Tür: zorunlu; Fonksiyon çağrılabilir olmalı mı: **evet** (kopyalayan kurucu silinmemiş ve erişilebilir olmalı) |  doğru |
| 8b069617 | **Hayata gelmiş iki nesne arasındaki atamada söz konusu değildir.** Atamada taşıma fonksiyonlarını kullanmak maliyeti düşürür, ama ortada zaten iki nesne olduğu için elenecek bir şey yoktur. |  doğru |
| 8d00f7f1 | Hatanın yakalandığı `catch` bildiriminde, yakalayıcı nesnenin hata nesnesinden kurulmasında |  doğru |
| d68e611f | `Myclass m = foo();` ve `Myclass m = Myclass{};` da böyledir. |  doğru |
| a8eeb9f1 | Gerçekleme yapmak zorunda mı; Zorunlu: **Evet** (istisna: Kısım 3.3); Zorunlu olmayan: Hayır |  doğru |
| 95e81d2f | NRVO bağlamlarında artıp artmayacağını standart belirtmez: eliminasyona izin verir, ama zorunlu kılmaz. |  doğru |
| ff3816ad | **`return std::move(mx);`** — Dönüş ifadesi artık yerel nesnenin *ismi* değil, bir fonksiyon çağrısıdır. |  doğru |
| 2c8d7a7a | Bağlam: `func(Myclass{});`; Tür: zorunlu; Fonksiyon çağrılabilir olmalı mı: hayır |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-2-kisim-03.md`'deki 20 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 3 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

Dikkat, ed648916: aynı kural II-1 113e867d ile II-3 270116b3 ve ec1e91aa'da da geçiyor; dördüne
birlikte bakılmalı.

## Akıcılık notları
