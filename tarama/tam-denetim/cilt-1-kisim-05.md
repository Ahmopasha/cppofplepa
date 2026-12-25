# Tam denetim — Cilt I Kısım 5

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-04-05)

`gecisler/cilt-1-temel/kisim-04-05.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a9c79441 | cümle | Bu bölüm, programcının tanımlayabileceği türlerin en basitini ele alıyor. | İddia içermeyen giriş cümlesi; en basit nitelemesi yazarın değerlendirmesi | uygun |
| 13939ae5 | cümle | C'den miras kalan biçiminin sorunları ve C++11'in getirdiği çözüm, dilin tür güvenliğine verdiği önemi de gösteriyor. | C'den devralınan biçimin sorunları ve C++11 çözümü: N2347 bölüm 1-3 (Strongly Typed Enums); [dcl.enum]/2, n3337'de var | doğru |

## Kısım 5 — `enum` ve `enum class`

`cilt-1-temel/kisim-05-enum-ve-enum-class/05-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9993dee5 | atıf | Cilt I, Kısım 5 |  | uygun |
| d9dc49e6 | başlık | Kısım 5 — `enum` ve `enum class` |  | uygun |

## 5.1 Numaralandırma türleri

`cilt-1-temel/kisim-05-enum-ve-enum-class/05-01-numaralandirma-turleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5a3e847d | cümle | `enum`, isimlendirilmiş sabitler, yani numaralandırıcılar (Kısım 1.8) içeren bir tür tanımlar. | [dcl.enum]/1: 'distinct type with named constants'; numaralandırıcı 1.8'de tanıtılmış | doğru |
| 157d084b | kod | 1 satır, ilki: `enum Renk { Kirmizi, Yesil, Mavi };` | Test: iki derleyici, C++20 ve C++23; değerler 0, 1, 2 | uygun |
| 669cbf64 | cümle | Değerler varsayılan olarak sıfırdan başlar ve birer artar. | [dcl.enum]/2 (n4861 ve n4950 aynı): ilk değersizse 0, sonrakiler bir öncekinin bir fazlası | doğru |
| 9c33c3bc | cümle | İstediğiniz sabite değer verebilirsiniz; sonrakiler oradan devam eder. | [dcl.enum]/2; = ile sabit ifade, ardından gelen bir artar | doğru |
| 690f8ddf | kod | 4 satır, ilki: `/*` | Test: static_assert ile 10, 11, 50, 51 | uygun |
| 6cc654df | cümle | Bir `enum` türünün alabileceği değerler numaralandırıcılarla sınırlı olmayabilir. | [dcl.enum]/8: temel tür sabitse temel türün bütün değerleri, değilse en dar bit genişliğinin değerleri | doğru |
| 3925891d | cümle | Her `enum` kendi başına bir türdür; C'den farklı olarak tamsayı türlerinden biri değildir. | [dcl.enum]/1, /5; [basic.fundamental]/11 ve notu (numaralandırmalar integral değildir). C: 6.2.5 (N1570, N2310): enumerated types 'collectively called integer types' | doğru |
| ee10213d | cümle | Ama kapsamlandırılmamış `enum` türleri tamsayı türlerine örtülü olarak dönüşür. | [conv.prom]/3-4, [conv.integral]/1, [dcl.enum]/10 (n4950 /11); kapsamlandırılmış türde yok | doğru |
| 34473f06 | cümle | Bu ikili konum, Kısım 5.2'deki ikinci sorunun kaynağıdır. | 5.2'deki ikinci sorun örtülü dönüşüm; dayanağı ee10213d ile aynı | uygun |
| 76b74d8e | atıf | Cilt I, Kısım 1.8 | 1.8 numaralandırıcıyı tanıtıyor | uygun |
| fc13fe73 | atıf | Cilt I, Kısım 5.2 | 5.2'nin ikinci sorunu tamsayıya örtülü dönüşüm | uygun |
| 4c29d8e0 | başlık | 5.1 Numaralandırma türleri |  | uygun |

## 5.2 Kapsamlandırılmamış `enum`'un üç sorunu

`cilt-1-temel/kisim-05-enum-ve-enum-class/05-02-kapsamlandirilmamis-enum-un-uc-sorunu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 72400bb8 | cümle | **Birinci sorun: numaralandırma sabitlerinin ayrı bir kapsamı yoktur.** Sabitler, `enum` türünün bildirildiği kapsama sızar. | C++20 metninde ([basic.scope.enum]/1, [dcl.enum]/11) doğru, C++23'te değil: N4950 [basic.scope.enum]/1'e göre her numaralandırma kendi kapsamını oluşturur, kapsamlandırılmamış enum'un sabitleri [dcl.enum]/12 gereği dıştaki kapsama 'ayrıca' (also) bağlanır. Kısım 2.2'deki tabloyla ('numaralandırma kapsamı ... dıştaki kapsamda da görünür') çelişiyor; Renk::Kirmizi'nin bu türlerde de geçerli olduğu ([dcl.enum] örneği direction::right) da gizleniyor. 'Sızar' cümlesi doğru. | düzeltilmeli |
| 31eba5f5 | kod | 2 satır, ilki: `enum Renk  { Kirmizi, Yesil, Mavi };` | [basic.scope.declarative]/4, n4950 [basic.scope.scope]/4-5; iki derleyici de reddediyor | uygun |
| e6b7775b | cümle | **İkinci sorun: tamsayı türlerine örtülü dönüşüm vardır.** Ters yön sentaks hatasıdır, ama bu yön serbesttir ve anlamsız karşılaştırmalara izin verir. | [conv.prom]/3-4, [conv.integral]/1; ters yön: [dcl.enum]/10 (n4950 /11) örneği 'color c = 1; // error'; test e3 | doğru |
| 189885fb | kod | 4 satır, ilki: `enum Renk  { Kirmizi, Yesil, Mavi };` | Geçerli ama C++20'den beri artık önerilmiyor; hemen altındaki cümle söylüyor. Test: iki standartta derleniyor, uyarı veriyor | uygun |
| b46222ba | cümle | Farklı iki `enum` türünün değerlerini ya da bir `enum` değerini bir gerçek sayıyla böyle karşılaştırmak ya da aritmetik işlemde birlikte kullanmak C++20'den beri **artık önerilmiyor** *(deprecated)*: kod hâlâ geçerlidir, ama standart bu kullanımın ileride kaldırılabileceğini bildirir. | [expr.arith.conv]/2, [depr.arith.conv.enum]/1 (n4861 D.1, n4950 D.2); 'candidate for removal' tanımı n4861 [depr]/2, n4950 [depr.general]/2; n4659'da kayıt yok | doğru |
| cc43057b | cümle | Tamsayıyla karşılaştırma (`Kirmizi == 0`) ve tamsayıya dönüşüm ise artık önerilmeyenler arasında değildir. | [depr.arith.conv.enum]/1 yalnızca farklı enum türünü ve kayan noktalı türü sayıyor; test: Kirmizi == 0 uyarısız | doğru |
| 231d3ab2 | cümle | **Üçüncü sorun: temel tür belirtilmezse seçim gerçeklemeye kalır.** Kapsamlandırılmamış bir `enum`'un temel türünü belirtmezseniz, bütün sabitleri tutabilen bir tamsayı türünü gerçekleme seçer: temel tür gerçeklemeye bağlıdır, `sizeof` değeri de bu seçime göre değişir. | [dcl.enum]/7 (gerçeklemeye bağlı; ayrıca bir değer int ya da unsigned int'e sığmadıkça int'ten büyük olamaz), boyut eşitliği n4950 [dcl.enum]/9 (CWG2590) | doğru |
| 2c8d4d4d | cümle | Böyle bir `enum` ileri bildirilemez de (Kısım 2.6), çünkü temel türü ancak tanımı görülünce belli olur: | [dcl.enum]/2: opaque-enum-declaration kapsamlandırılmamış türde enum-base'i atlayamaz; temel tür /5-7'ye göre sabitlerin tanımıyla belirlenir | doğru |
| 99233932 | kod | 2 satır, ilki: `enum Renk;            // sentaks hatası: temel tür bilinmiyor` | [dcl.enum]/2-3, [dcl.type.elab]/2; test: ilk satır iki derleyicide hata, ikincisi geçerli | uygun |
| 5d7fd8dd | cümle | C'de de `enum` türünün temel aldığı tamsayı türü gerçeklemeye bağlıdır; C'de `int` olan, numaralandırıcıların türüdür (Kısım 1.8). | C 6.7.2.2p3-4 (N1570 ve N2310 metni aynı; kitapta C = C17, 1.1): sabitler int türünden, temel alınan tür gerçeklemeye bağlı | doğru |
| a4a7dc98 | cümle | C++'ta kapsamlandırılmamış bir `enum`'un numaralandırıcıları, tanımın kapanış süslü parantezinden sonra o `enum` türündendir. | [dcl.enum]/5: kapanış parantezinden sonra her numaralandırıcı kendi numaralandırmasının türündendir; test decltype | doğru |
| ea599745 | atıf | Cilt I, Kısım 2.6 | 2.6 ileri bildirimi ve tamamlanmamış türü anlatıyor | uygun |
| 5ed08ab8 | atıf | Cilt I, Kısım 1.8 | 1.8 C'de numaralandırıcının int olduğunu söylüyor | uygun |
| 67cb6501 | başlık | 5.2 Kapsamlandırılmamış `enum`'un üç sorunu | 'Kapsamlandırılmamış enum' (unscoped enumeration) burada ve ilk geçtiği 1.8'de tanıtılmıyor: İngilizcesi verilmiyor, 'class/struct olmadan bildirilen enum' olduğu söylenmiyor, terim_sozlugu.md'de de yok (1.8 açıklama için buraya gönderiyor). | sorun |

## 5.3 `enum class`

`cilt-1-temel/kisim-05-enum-ve-enum-class/05-03-enum-class.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| fcf94618 | cümle | C++11 üç sorunu birden çözmek için **kapsamlandırılmış** `enum` türlerini ekledi. | n3337 [dcl.enum]/2; N2347 bölüm 1: hedeflenen üç sorun örtülü dönüşüm, temel türün belirtilememesi, kapsam eksikliği | doğru |
| c4505aa6 | kod | 2 satır, ilki: `enum class Renk { Kirmizi, Yesil, Mavi };` | [dcl.enum]/2, /11 (n4950 /12); test: nitelenmemiş ad iki derleyicide hata | uygun |
| 4fe9cfd3 | cümle | Anahtar sözcük `class` olmasına rağmen bu türlerin sınıflarla hiçbir ilgisi yoktur; isim seçimi yanıltıcıdır. | [dcl.enum]/2 (enum class enum-key'dir, tür numaralandırmadır), [basic.compound]/1 sınıfı ve numaralandırmayı ayrı sayıyor; 'yanıltıcı' yazarın görüşü | doğru |
| 256bba55 | cümle | `enum struct` yazımı da aynı anlama gelir. | [dcl.enum]/2: enum class ve enum struct 'semantically equivalent' | doğru |
| 7d649c0b | cümle | Üç sorun da çözülür: | Aşağıdaki üç maddeyle: [dcl.enum]/2, /5, /11; [conv.prom], [conv.integral] yalnızca unscoped | doğru |
| 9cb5ceda | cümle | **Sabitler kendi kapsamlarındadır.** `Renk::Kirmizi` ile `Meyve::Kirmizi` bir arada bulunabilir. | [basic.scope.enum]/1, [dcl.enum]/11 (n4950 /12); test | doğru |
| 72233697 | cümle | **Tamsayı türlerine örtülü dönüşüm yoktur.** Gerçekten istiyorsanız `static_cast` (Kısım 10.2) ile açıkça dönüştürürsünüz: | [dcl.enum]/10 (n4950 /11) notu; açık dönüşüm [expr.static.cast]/9; test e4 | doğru |
| 2b425b01 | kod | 1 satır, ilki: `int x = static_cast<int>(Renk::Yesil);` | [expr.static.cast]/9; test | uygun |
| 41995c06 | cümle | Temel tür belirtilebilir ve **belirtilmezse `int`'tir**. | [dcl.enum]/5: kapsamlandırılmışta belirtilmezse int; test underlying_type | doğru |
| 834093b3 | kod | 1 satır, ilki: `enum class Durum : unsigned char { Bekliyor, Calisiyor };` | Test: iki derleyici, iki standart | uygun |
| 5fea0ecf | cümle | Temel türü her zaman bilindiği için `enum class` türleri ileri bildirilebilir: `enum class Renk;`. | [dcl.enum]/3, /5-6: opaque-enum-declaration, temel tür sabit, tür tamamlanmış; test | doğru |
| 9f12ce28 | cümle | Temel tür belirtme imkânı kapsamlandırılmamış `enum` türlerine de C++11 ile geldi: | n3337 [dcl.enum]/2 (enum-base her iki biçimde); N2347 'pure backward-compatible extensions for existing enums' | doğru |
| 4924e646 | kod | 1 satır, ilki: `enum Renk : unsigned char { Kirmizi, Yesil, Mavi };` | Test: iki derleyici, iki standart | uygun |
| 565ab090 | cümle | **Varsayılan tercihiniz `enum class` olsun.** Kapsamlandırılmamış `enum` kullanmak için bilinçli bir sebebiniz olmalı; tipik olarak eski kodla uyumluluk veya bit bayrakları. | Öneri; bit bayrakları ve eski kod gerekçeleri 14.7 ve 5.2 ile tutarlı | uygun |
| 0c879e33 | atıf | Cilt I, Kısım 10.2 | 10.2 enum class -> int örneğini içeriyor | uygun |
| afa300e3 | başlık | 5.3 `enum class` | 'Kapsamlandırılmış' ilk kez burada kalın yazılıp tanıtılıyor ama İngilizcesi (scoped enumeration) verilmiyor; terim ve olumsuzu terim_sozlugu.md'de yok. | sorun |

## 5.4 `using enum`

`cilt-1-temel/kisim-05-enum-ve-enum-class/05-04-using-enum.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 050f5fcc | cümle | `enum class` kullanmanın maliyeti, her yerde nitelemek zorunda kalmaktır. | Yorum cümlesi; niteleme zorunluluğu [dcl.enum]/11 | uygun |
| 6f3a7f10 | cümle | Uzun bir `switch` bloğunda bu yorucu olur. | P1099R5 bölüm 3 aynı switch gerekçesini veriyor | uygun |
| 4bdd391d | cümle | C++20 bir kolaylık ekledi: | P1099R5 (Temmuz 2019, C++20); [enum.udecl] n4861'de var, n4659'da yok | doğru |
| f7bf92f6 | kod | 9 satır, ilki: `void yazdir(Renk r)` | Test: iki derleyici, C++20 ve C++23; [enum.udecl]/2 | uygun |
| 7c50c657 | cümle | Sabitler yalnızca o kapsamda nitelenmeden kullanılabilir; `enum class`'ın sağladığı diğer güvenceler korunur. | [enum.udecl]/2: her numaralandırıcı için using-declaration gibi; bildirildiği kapsamla sınırlı. Tür ve dönüşüm kuralları değişmiyor ([dcl.enum]/5, /10) | doğru |
| d3eff503 | cümle | Kapsamlandırılmış bir `enum`'un numaralandırıcıları kendi kapsamı (Kısım 2.2) dışında nitelenerek kullanılır. | [basic.scope.enum]/1, [dcl.enum]/11 (n4950 /12) örneği 'a = high; // error' | doğru |
| 384db640 | cümle | C++20'den itibaren `using enum` bildirimiyle bir kapsamda toplu olarak nitelenmeden de kullanılabilir. | [enum.udecl]/2; tek tek almak da C++20'de using Renk::Kirmizi ile mümkün (P1099R5 5.1), cümle 'toplu' diyerek sınırlıyor | doğru |
| fd393f68 | atıf | Cilt I, Kısım 2.2 | 2.2 numaralandırma kapsamını tabloda veriyor | uygun |
| 4881f426 | başlık | 5.4 `using enum` |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 72400bb8: kapsamlandırılmamış `enum`'un sabitine tür adıyla da erişilir

```cpp
enum Renk { Kirmizi, Yesil };
static_assert(Renk::Yesil == Yesil);
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 13939ae5 | C'den miras kalan biçiminin sorunları ve C++11'in getirdiği çözüm, dilin tür güvenliğine verdiği önemi de gösteriyor. |  doğru |
| 5a3e847d | `enum`, isimlendirilmiş sabitler, yani numaralandırıcılar (Kısım 1.8) içeren bir tür tanımlar. |  doğru |
| e6b7775b | **İkinci sorun: tamsayı türlerine örtülü dönüşüm vardır.** Ters yön sentaks hatasıdır, ama bu yön serbesttir ve anlamsız karşılaştırmalara izin verir. |  doğru |
| 72233697 | **Tamsayı türlerine örtülü dönüşüm yoktur.** Gerçekten istiyorsanız `static_cast` (Kısım 10.2) ile açıkça dönüştürürsünüz: |  doğru |
| a4a7dc98 | C++'ta kapsamlandırılmamış bir `enum`'un numaralandırıcıları, tanımın kapanış süslü parantezinden sonra o `enum` türündendir. |  doğru |
| ee10213d | Ama kapsamlandırılmamış `enum` türleri tamsayı türlerine örtülü olarak dönüşür. |  doğru |
| 5fea0ecf | Temel türü her zaman bilindiği için `enum class` türleri ileri bildirilebilir: `enum class Renk;`. |  doğru |
| 6cc654df | Bir `enum` türünün alabileceği değerler numaralandırıcılarla sınırlı olmayabilir. |  doğru |
| 669cbf64 | Değerler varsayılan olarak sıfırdan başlar ve birer artar. |  doğru |
| 41995c06 | Temel tür belirtilebilir ve **belirtilmezse `int`'tir**. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-05.md`'deki 18 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
