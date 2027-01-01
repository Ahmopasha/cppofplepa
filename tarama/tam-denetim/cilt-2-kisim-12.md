# Tam denetim — Cilt II Kısım 12

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-11-12)

`gecisler/cilt-2-ileri/kisim-11-12.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4dbbaa69 | cümle | `std::variant` ile çalışırken ziyaretçi olarak çoğu zaman bir lambda yazılır ve bu lambdanın her türü kabul etmesi gerekir. | [variant.visit]/5: ziyaretçi her seçenek türüyle geçerli bir çağrı vermelidir | doğru |
| d42bd2a4 | cümle | Bu bölüm, Cilt I'de kullanımı anlatılan lambda ifadelerinin ileri biçimlerini ve derleyicinin onlar için ürettiği kodu ele alıyor. | İddia yok; Kısım 12'nin içeriğiyle uyuşuyor | uygun |

## Kısım 12 — İleri Lambda Teknikleri

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e29133c3 | atıf | Cilt II, Kısım 12 | Kısım başlığı atfı; Kısım 12 geçişin söylediği konu | uygun |
| 6286128c | başlık | Kısım 12 — İleri Lambda Teknikleri | Kısım başlığı | uygun |

## 12.1 Kapanış türünün anatomisi

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-01-kapanis-turunun-anatomisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 29522275 | cümle | Cilt I Kısım 24.1'de lambdanın derleyiciye isimsiz bir sınıf yazdırdığı söylenmişti. | Cilt I 24.1: "derleyiciye isimsiz bir sınıf yazdırır" | uygun |
| 31ce8392 | cümle | O sınıfa **kapanış türü** *(closure type)* denir. | [expr.prim.lambda.closure]/1; Cilt I 24.1 ve sözlükle tutarlı. | doğru |
| bf988052 | cümle | Şu lambdaya bakalım: | Örneği tanıtan cümle, iddia yok. | uygun |
| 7c27ba67 | kod | 2 satır, ilki: `int a = 10;` | Derlendi (GCC, Clang, C++23) | uygun |
| 7a3d96c3 | cümle | Kapanış türünün kabaca karşılığı şudur. | Bağlayıcı cümle; "kabaca" diyor | uygun |
| b800cfee | cümle | Gerçek türün ve veri elemanlarının adı yoktur; `Kapanis` ve `a` adları yalnızca okunsun diye verildi: | [expr.prim.lambda.closure]/1 (unnamed class type), [expr.prim.lambda.capture]/10 (unnamed non-static data member) | doğru |
| 392a1353 | kod | 6 satır, ilki: `class Kapanis {` | [expr.prim.lambda.closure]/3, /5: const operator(); [expr.prim.lambda.capture]/10. Derlendi; lambda ile aynı sonucu verdi | uygun |
| 9b263fe3 | cümle | Buradan üç sonuç çıkar. | Ardından üç kalın başlık geliyor | uygun |
| bee68593 | cümle | **Kopyalanarak yakalanan değişkenler veri elemanına dönüşür.** Gövdede böyle bir değişkenin adı, kapanış nesnesindeki adsız veri elemanını gösterir. | [expr.prim.lambda.capture]/10, /11. Odr-kullanımı olmayan adlar özgün varlığı gösterir (/11 Not 7); sıradan kullanımda sonuç değişmediği için sadeleştirme sayıldı | doğru |
| 8c353e59 | cümle | Referansla yakalanan bir değişken için veri elemanı bildirilip bildirilmediği belirtilmemiştir; gövdedeki ad, dışarıdaki değişkenin kendisini gösterir. | [expr.prim.lambda.capture]/12 (unspecified whether ... declared); gövdedeki ad dönüştürülmez (/11 yalnızca kopya için) | doğru |
| fd636705 | cümle | Cilt I Kısım 24.3'teki *dangling reference* tehlikesinin sebebi budur: değişken bir referans değilse ve ömrü bittikten sonra lambda çağrılırsa ad ömrü bitmiş bir nesneyi gösterir ve ona erişmek tanımsız davranıştır. | [expr.prim.lambda.capture]/16 Not 10; [basic.life]/6-7 | doğru |
| 66115271 | cümle | Yakalanan değişken bir referanssa ad, bağlı olduğu nesneyi gösterir; belirleyici olan o nesnenin ömrüdür. | [expr.prim.lambda.capture]/13 ve Not 8 | doğru |
| 70147bc8 | cümle | **`operator()` varsayılan olarak `const`'tur.** `mutable` yazılırsa (Kısım 12.2) `const` değildir. | [expr.prim.lambda.closure]/5: mutable yoksa const; öteki istisnalar sonraki cümlede. | doğru |
| cf38be4e | cümle | C++23'te `const` olmadığı iki hâl daha vardır: parametre listesinde `this` ile bildirilen bir parametrenin bulunması (Kısım 12.6) ve lambdanın `static` ile bildirilmesi (`[](int x) static { return x * 2; }`). | [expr.prim.lambda.closure]/5: açık nesne parametresi varsa const değildir, static ise statik üye fonksiyondur; N4861'de ikisi de yok. | doğru |
| 11934a19 | cümle | Sonuncusunda çağrı operatörü statik üye fonksiyondur; bu yüzden yakalama listesi boş olmalıdır; `static`, `mutable` ile ya da `this` ile bildirilen bir parametreyle birlikte de yazılamaz. | [expr.prim.lambda.general]/4 üç yasağı da koyar; gerekçe P1169R4 3.2 ile uyuşuyor. Dört ihlal iki derleyicide hata verdi ([=] dâhil). | doğru |
| e62f5530 | not | Standart Notu — C++23 | Sürüm ve önerge doğru: static N4950 [expr.prim.lambda.general] dil bilgisinde var, N4861'de yok; P1169R4 gerekçeyi içeriyor. | doğru |
| 6902f9f1 | cümle | **C++23 öncesi:** Lambdanın çağrı operatörü statik olamazdı. | N4861 [expr.prim.lambda]/3 yalnızca mutable, constexpr ve consteval'e izin verir. | doğru |
| 86036317 | cümle | **C++23 ile:** Yakalama listesi boş lambda `static` ile bildirilebilir. | [expr.prim.lambda.general]/4 ve [expr.prim.lambda.closure]/5; iki derleyicide derlendi. | doğru |
| 5742f3b0 | cümle | **Neden değişti:** Çağrı operatörünün kullanmadığı nesne argümanının geçirilmesi gerekmesin diye (P1169R4). | P1169R4 2 ve 3: kullanılmayan this göstericisi için fazladan yazmaç harcanmasın, gereksiz nesne parametresi yükü kalksın. | doğru |
| 539234a1 | cümle | **Her lambda ifadesinin kapanış türü ayrıdır.** İki lambda birebir aynı yazılmış olsa bile türleri farklıdır. | [expr.prim.lambda.closure]/1: unique ... class type; test is_same | doğru |
| 5d003cb5 | cümle | Türün adı olmadığı için onu yazarak bildirim yapılamaz; kapanış nesnesini tutan değişken `auto` ile bildirilir ya da tür `decltype` ile alınır. | [expr.prim.lambda.closure]/1 (unnamed); auto ya da decltype ile alınır | doğru |
| 0a906552 | cümle | Yakalama listesi boş olan ve `this` ile bildirilen bir parametresi bulunmayan (Kısım 12.6) bir lambda, aynı parametre ve dönüş türlerine sahip bir fonksiyon göstericisine örtülü olarak dönüşür: | [expr.prim.lambda.closure]/8 ve CWG 2561 (DR, Haziran 2024): açık nesne parametresi varsa dönüşüm yok. İki derleyici de bunu reddediyor. | doğru |
| 92ce8df4 | kod | 1 satır, ilki: `int (*fp)(int) = [](int x) { return x * 2; };     // yakalama listesi boş: geçerli` | Derlendi; yorum doğru ([expr.prim.lambda.closure]/8) | uygun |
| 31c6221b | cümle | Bu dönüşüm aynı koşullarla genelleştirilmiş lambdalarda (Kısım 12.4) da vardır. | [expr.prim.lambda.closure]/9 ve CWG 2561: genelleştirilmiş lambdada da aynı iki koşulla dönüşüm fonksiyonu şablonu var. | doğru |
| 3b51c517 | cümle | Yakalama listesi doluysa, gövde hiçbir şey yakalamasa bile (`[=]` gibi), dönüşüm yoktur; veri taşıyabilen bir nesne fonksiyon göstericisine sığmaz. | [expr.prim.lambda.closure]/8-9 "no lambda-capture"; `[=]` bir lambda-capture'dır ([expr.prim.lambda.capture] dilbilgisi). Test: `[=]` reddedildi. "Sığmaz" yazarın açıklaması, standarda atfedilmiyor | doğru |
| 7e1b7016 | cümle | Yakalama listesi boş lambdaların öbür özellikleri Kısım 12.8'dedir. | 12.8 varsayılan kurma, atama ve değerlendirilmeyen operand konularını anlatıyor | uygun |
| 668b37f9 | atıf | Cilt I, Kısım 24.1 | 24.1 isimsiz sınıf ve kapanış türünü anlatıyor | uygun |
| d6f0506d | atıf | Cilt I, Kısım 24.3 | 24.3 dangling reference tehlikesini örnekle anlatıyor | uygun |
| 951ad2f8 | atıf | Cilt II, Kısım 12.2 | 12.2 mutable'ı anlatıyor | uygun |
| 9fbdb7b7 | atıf | Cilt II, Kısım 12.6 | 12.6 `this` ile bildirilen parametreyi gösteriyor | uygun |
| b846c8b3 | atıf | Cilt II, Kısım 12.4 | 12.4 genelleştirilmiş lambdayı anlatıyor | uygun |
| d4fe9455 | atıf | Cilt II, Kısım 12.8 | 12.8 stateless lambda özelliklerini anlatıyor | uygun |
| 8a46631f | başlık | 12.1 Kapanış türünün anatomisi | Terimler sözlükle uyumlu (kapanış türü, kapanış nesnesi) | uygun |

## 12.2 `mutable` ve çağrı operatörünün `const`luğu

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-02-mutable-ve-cagri-operatorunun-const-lugu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 33640099 | cümle | Cilt I Kısım 24.4'te verilen kuralın gerekçesi Kısım 12.1'deki anatomiden doğrudan okunur: derleyicinin ürettiği `operator()` fonksiyonu **`const`'tur.** | [expr.prim.lambda.closure]/5; Cilt I 24.4 kuralı kopyalayarak yakalama için veriyor, orada tek etken const | doğru |
| 1e8284a5 | kod | 5 satır, ilki: `class Kapanis {` | Kasıtlı hata; const üyede ++a reddedilir ([expr.pre.incr]/1: modifiable lvalue); iki derleyicide denendi | uygun |
| 58028165 | cümle | `mutable` yazmak, o `const`luğu kaldırır: | [expr.prim.lambda.closure]/5: mutable yoksa ve yalnızca o zaman const | doğru |
| 8ff3aaba | kod | 1 satır, ilki: `auto f = [a]() mutable { return ++a; };` | Derlendi | uygun |
| 0b2458af | kod | 5 satır, ilki: `class Kapanis {` | Derlendi; yorum doğru | uygun |
| 178a342a | cümle | Üç sonuç çıkar. | Ardından üç kalın başlık geliyor | uygun |
| 1803e25f | cümle | **Değişiklik kapanış nesnesinde kalıcıdır.** Aynı kapanış nesnesi ikinci kez çağrıldığında, birinci çağrının bıraktığı değerden devam eder. | [expr.prim.lambda.capture]/10-11: ad kapanış nesnesinin üyesini gösterir; test 1, 2 | doğru |
| 098c06d4 | cümle | Kapanış nesnesi durum taşır. | [expr.prim.lambda.capture]/10 | doğru |
| ad382adb | cümle | Aşağıdaki `[n = 0]` yazımı ilk değerli yakalamadır (Kısım 12.3). | İleri atıf; 12.3 ilk değerli yakalamayı anlatıyor | uygun |
| 2333dcc3 | kod | 3 satır, ilki: `auto f = [n = 0]() mutable { return ++n; };` | Çalıştırıldı: 1, 2 | uygun |
| 51e222f6 | cümle | **Dışarıdaki değişken etkilenmez.** Yukarıdaki `[a]() mutable` örneğinde yakalama kopyalama olduğu için değişen şey kapanış nesnesinin veri elemanıdır; dışarıdaki `a` aynı kalır. | [expr.prim.lambda.capture]/10, /15: ayrı veri elemanı | doğru |
| 5dca25bb | cümle | **Referansla yakalamada `mutable` gerekmez.** Gövdedeki ad bir veri elemanını değil, dışarıdaki değişkenin kendisini gösterir (Kısım 12.1, Cilt I Kısım 24.4); çağrı operatörünün `const` olması onu etkilemez. | [expr.prim.lambda.capture]/12-13; Cilt I 24.4 aynı şeyi söylüyor | doğru |
| 436b6190 | kod | 3 satır, ilki: `int a = 10;` | Çalıştırıldı: 11 | uygun |
| 49889207 | cümle | Yakalama listesi boş olmayan `mutable` bir lambda, `const` bir kapanış nesnesi üzerinden çağrılamaz; liste boş ve lambda genelleştirilmemişse çağrı, fonksiyon göstericisine dönüşüm (Kısım 12.1) üzerinden yapılabilir. | [expr.prim.lambda.closure]/5, /8; [over.call.object]/2 (surrogate call). Test: dolu listede ret, boş ve genelleştirilmemişte kabul | doğru |
| bf6c6323 | cümle | Genelleştirilmiş lambdada bu yola güvenmeyin: orada tür dönüştürme operatör fonksiyonu bir şablondur ve standart, çağrı sırasında böyle bir şablonun hesaba katılıp katılmadığını belirtmez. | [over.call.object]/2 yalnızca dönüşüm fonksiyonlarını anar, şablon için susar; CWG 2189 bu yüzden hâlâ açık. İki derleyici const nesnede çağrıyı reddetti. | doğru |
| 2c7688d3 | cümle | Durum taşıyan bir lambdayı algoritmalara geçirirken de dikkat edin: standart algoritmalar, aksi belirtilmedikçe fonksiyon nesnelerini serbestçe kopyalayabilir; kopyalanırsa her kopya kendi durumunu taşır. | [algorithms.requirements]/9 Not 2 | doğru |
| eb26aa2e | atıf | Cilt I, Kısım 24.4 | 24.4 kuralı ve referansla yakalamayı anlatıyor | uygun |
| 16a8f1d4 | atıf | Cilt II, Kısım 12.1 | 12.1 anatomiyi ve göstericiye dönüşümü anlatıyor | uygun |
| d2ef4c81 | atıf | Cilt II, Kısım 12.3 | 12.3 ilk değerli yakalamayı anlatıyor | uygun |
| 2c3e5a7f | başlık | 12.2 `mutable` ve çağrı operatörünün `const`luğu | Terim sorunu yok | uygun |

## 12.3 İlk değerli yakalama

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-03-ilk-degerli-yakalama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e4b58b99 | cümle | C++14, yakalama listesinde **yeni bir değişken tanımlamayı** mümkün kıldı. | N4140 [expr.prim.lambda]/11 init-capture; N3337'de yok | doğru |
| 3487fa15 | cümle | Bu yazıma **ilk değerli yakalama** *(init-capture)* denir: `[ad = ifade]` biçimindeki yakalama, `auto ad = ifade;` ile bildirilmiş bir değişkeni yakalamak gibi davranır. | [expr.prim.lambda.capture]/6: "auto init-capture ;" | doğru |
| d9b158fa | kod | 2 satır, ilki: `auto p = std::make_unique<Myclass>();` | Derlendi; yorum doğru | uygun |
| 8f6a6fc2 | cümle | Cilt I Kısım 24.3'teki yakalama biçimleri mevcut bir değişkeni ya da nesneyi yalnızca kopyalayabiliyor veya referansla alabiliyordu; taşımak mümkün değildi. | N3337 [expr.prim.lambda] yalnızca kopya ve referans yakalama verir; Cilt I 24.3 aynı biçimleri sayıyor | doğru |
| 1f31dc1f | cümle | `std::unique_ptr` gibi kopyalanamaz bir türü kopyalayarak yakalamak sentaks hatasıdır; referansla yakalamak ise sahipliği lambdaya geçirmez. | [expr.prim.lambda.capture]/15 doğrudan ilk değer verme, silinmiş kopyalayan kurucu; test: ret | doğru |
| fd58bc0a | cümle | Sahipliği kapanış nesnesine taşımanın yolu ilk değerli yakalamadır. | [expr.prim.lambda.capture]/6 Not 2 (x = std::move(x)) | doğru |
| 78b22802 | cümle | İkinci kullanımı, kapanış nesnesine **bir ifadenin sonucunu** koymaktır: | [expr.prim.lambda.capture]/6 | doğru |
| e8dc5dfc | kod | 2 satır, ilki: `auto f = [n = v.size()] { return n; };          // n'nin türü v.size()'ın türü` | Derlendi; n'nin türü test edildi (is_same) | uygun |
| c628ba6b | cümle | Sınıf üye fonksiyonunda `this` yerine nesnenin kopyasını yakalamak da bu yolla yapılırdı; C++17'den itibaren `[*this]` yazımı daha kısa. | N4659 [expr.prim.lambda.capture] dilbilgisinde `* this` var, N4140'ta yok; iki yazım da derlendi | doğru |
| 1811c321 | cümle | Bir parametre paketini taşıyarak yakalamak: Kısım 12.9. | 12.9 taşıyarak paket yakalamayı anlatıyor | uygun |
| 3752bac7 | atıf | Cilt I, Kısım 24.3 | 24.3 yakalama biçimlerini sayıyor | uygun |
| a76d0866 | atıf | Cilt II, Kısım 12.9 | 12.9 `...args = std::move(args)` yazımını anlatıyor | uygun |
| b1510373 | başlık | 12.3 İlk değerli yakalama | init capture: ilk değerli yakalama, sözlükte 12.3 | uygun |

## 12.4 Genelleştirilmiş lambda

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-04-genellestirilmis-lambda.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 09b104cd | cümle | C++14, lambda parametresinin türü olarak `auto` yazmayı mümkün kıldı. | N4140 [expr.prim.lambda]/5; N3337'de yok | doğru |
| 14bad4e5 | cümle | Böyle bir lambdaya **genelleştirilmiş lambda** *(generic lambda)* denir. | [expr.prim.lambda.general]/6 | doğru |
| 8972c308 | kod | 4 satır, ilki: `auto topla = [](auto a, auto b) { return a + b; };` | Derlendi | uygun |
| 1c1b73c2 | cümle | Bu, `operator()` fonksiyonunu bir **şablon** hâline getirir; kapanış türü tek, çağrı operatörü şablondur. | [expr.prim.lambda.closure]/1 (tek sınıf türü), /3 (function call operator template) | doğru |
| 36e67f7f | cümle | En sık kullanıldığı yer `std::visit` ziyaretçileridir (bkz. Kısım 11.5): | Kullanım gözlemi, normatif iddia değil; 11.5 konuyu anlatıyor | uygun |
| 7ba1d2cb | kod | 1 satır, ilki: `std::visit([](const auto& d) { std::cout << d; }, v);` | Derlendi, çalıştırıldı | uygun |
| b3561751 | cümle | Mükemmel gönderim yapmak isterseniz `auto&&` ve `std::forward<decltype(x)>(x)` yazımı kullanılır (bkz. Kısım 1.2.7): | [dcl.type.auto.deduct]/3, [temp.deduct.call]/3; Kısım 1.2.7 aynı yazımı veriyor | doğru |
| 0ab9426e | kod | 1 satır, ilki: `auto ilet = [](auto&&... args) { hedef(std::forward<decltype(args)>(args)...); };` | Derlendi | uygun |
| 4dc802f3 | cümle | C++20, şablon parametre listesini açıkça yazmayı da mümkün kıldı: | N4861 [expr.prim.lambda] dilbilgisinde template-parameter-list var, N4659'da yok | doğru |
| aba86aaf | kod | 1 satır, ilki: `auto f = []<typename T>(const std::vector<T>& v) { return v.size(); };` | Derlendi | uygun |
| 4250cdd2 | cümle | Bu da genelleştirilmiş bir lambdadır. | [expr.prim.lambda.general]/6: "or if the lambda has a template-parameter-list" | doğru |
| 4f328526 | cümle | `T`'ye adıyla erişilir ve argümanın bir `std::vector` olması şart koşulur; `[](const auto& c)` gibi bir `auto` parametrede öğe türüne ise örneğin `decltype` ile (`typename std::decay_t<decltype(c)>::value_type`) ulaşılır; `std::vector` şartı kendiliğinden konmaz. | [temp.deduct.call]; std::vector<int> ve std::set<int> ile denendi: decay_t yolu ikisinde de derlenir | doğru |
| 0cbbe8e3 | cümle | Şablon parametresi çağrıdaki argümanlardan çıkarılamıyorsa açıkça verilmelidir. | [temp.arg.explicit]/4. Varsayılan şablon argümanı ve sondaki paket istisnası Cilt I 22.3'te anlatılmış; burada yanıltmıyor | doğru |
| cb82c8bb | cümle | Şablon olan, kapanış türü değil çağrı operatörüdür; açık argüman bu yüzden `operator()` adının yanına yazılır: | [expr.prim.lambda.closure]/3; [temp.arg.explicit]/1 | doğru |
| e8d891bd | kod | 2 satır, ilki: `auto sifirlar = []<std::size_t N>() { return std::array<int, N>{}; };` | Derlendi; tür is_same ile doğrulandı | uygun |
| a5df12b7 | cümle | Lambda, türü şablon parametresine bağlı bir `fn` parametresiyle gelmişse çağrı `fn.template operator()<20>()` biçiminde yazılır (Kısım 4.9). | [temp.names]: bağımlı üye şablonunda `template` gerekir; test derlendi | doğru |
| 5fcd12ca | atıf | Cilt II, Kısım 11.5 | 11.5 std::visit'i genelleştirilmiş lambda ile gösteriyor | uygun |
| 5cd2e246 | atıf | Cilt II, Kısım 1.2.7 | 1.2.7 auto&& ve std::forward<decltype(r)>(r) yazımını anlatıyor | uygun |
| bfef4ab7 | atıf | Cilt II, Kısım 4.9 | 4.9 bağımlı üye şablonunda `template` zorunluluğunu anlatıyor | uygun |
| a234c331 | başlık | 12.4 Genelleştirilmiş lambda | generic lambda: genelleştirilmiş lambda, sözlükte 12.4 | uygun |

## 12.5 Hemen çağrılan lambda

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-05-hemen-cagrilan-lambda.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7a9429c3 | cümle | Bir lambda, tanımlandığı yerde hemen çağrılabilir. | [expr.prim.lambda.general]/2: lambda ifadesi PR-Value kapanış nesnesi verir; [over.call] | doğru |
| 8132dcf6 | cümle | Buna **hemen çağrılan lambda** *(IIFE, immediately invoked function expression)* denir. | Terim tanıtımı; sözlükte 12.5 | uygun |
| 1f6f5fb8 | kod | 6 satır, ilki: `const auto pozitif_toplam = [] {` | Derlendi, çalıştırıldı; sondaki () yorumu doğru | uygun |
| 68c13af0 | cümle | Kullanım amacı, karmaşık mantıkla hesaplanan bir değeri **`const` olarak** tanımlamaktır. | Kullanım tavsiyesi | uygun |
| a012fb66 | cümle | Hesaplama birden çok deyim gerektiriyorsa, lambda olmadan ya ara değişkenler kapsamda kalır ya da ayrı bir fonksiyon yazarsınız; hemen çağrılan lambda hesaplamayı ilk değer ifadesinin içinde tutar. | Yöntem karşılaştırması; yanıltmıyor | uygun |
| 378a6f72 | cümle | Hesaplama tek bir ifadeye sığıyorsa lambda gerekmez; koşula göre seçim için koşul operatörü (`?:`) yeter. | Tavsiye; ?: Cilt I konusu | uygun |
| 7a2c8f3e | başlık | 12.5 Hemen çağrılan lambda | Terim sözlükte | uygun |

## 12.6 Özyinelemeli lambda

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-06-ozyinelemeli-lambda.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d0d533d8 | cümle | Lambda, `auto f = ...` bildiriminin ilk değer ifadesindeyse kendini `f` adıyla çağıramaz; bu C++23'te de böyledir: `f`'nin adı ilk değer ifadesinde bilinir, ama türü henüz çıkarılmamıştır; türü çıkarılmamış bir değişkeni adlandırmak sentaks hatasıdır. | [dcl.spec.auto.general]/11 (undeduced placeholder type named by an expression: ill-formed); [basic.scope.pdecl]/1; test: iki derleyici reddetti | doğru |
| 3fe03811 | cümle | Eski çözüm `std::function` kullanmaktır; ama `std::function` *type erasure*'a dayanır (bkz. Kısım 14.3): çağrı bir sarmalayıcı üzerinden yapılır ve standart sarmalayıcının dinamik bellek kullanıp kullanmayacağını zorunlu kılmaz; küçük çağrılabilir nesnelerde dinamik bellekten kaçınılmasını yalnızca önerir. | [func.wrap.func.con] "Recommended practice: ... should avoid ... small callable objects"; Kısım 14.3 ile uyumlu | doğru |
| 6e8ff8da | kod | 3 satır, ilki: `std::function<int(int)> fak = [&fak](int n) {` | Çalıştırıldı: fak(5) = 120 | uygun |
| 0fed7df4 | cümle | C++23'te `this` ile bildirilen bir parametre, yani açık nesne parametresi (bkz. Kısım 16.3), lambdaya kendisine doğrudan erişmenin yolunu verir: | [expr.prim.lambda.closure]/3 Örnek 1 (fact) ve [dcl.fct]; 16.3 konuyu anlatıyor. Örnek iki derleyicide 120 verdi. | doğru |
| a03c1059 | kod | 3 satır, ilki: `auto fak = [](this auto&& self, int n) -> int {` | Çalıştırıldı: 120; [expr.prim.lambda.closure]/3 Örnek 1 ile aynı biçim | uygun |
| 96d686b2 | cümle | `self`, kapanış nesnesinin kendisidir. | [expr.prim.lambda.closure]/4; auto&& bağlandığı için kopya oluşmaz | doğru |
| 2e0d2438 | cümle | Dönüş türü burada yazılmalıdır: yazılmazsa `self(n - 1)` çağrısı henüz çıkarılmamış dönüş türünü kullanır ve `fak(5)` çağrısı sentaks hatası olur. | [dcl.spec.auto.general]/11-12; test: çağrı olmadan derlenir, fak(5) reddedilir | doğru |
| a1d5cea8 | cümle | Özyinelemesiz `return` deyimi önce gelirse (`if (n <= 1) return 1;`) dönüş türü ondan çıkarılır ve yazmak gerekmez. | [dcl.spec.auto.general]/11 Örnek 4 (sum); test: 120 | doğru |
| cb66011a | not | Standart Notu — C++23 | C++23; açık nesne parametresi N4861'de yok, N4950 [dcl.fct]/6'da var (P0847R7) | doğru |
| 75cd063d | cümle | **C++23 öncesi:** Açık nesne parametresi yoktur; lambda kendisini doğrudan çağıramaz, yukarıdaki gibi dolaylı bir çözüm gerekir. | Açık nesne parametresi N4861 [dcl.fct]'te yok; [dcl.spec.auto.general]/11: türü çıkarılmamış değişkeni adlandırmak sentaks hatasıdır. | doğru |
| dee5b710 | cümle | **C++23 ile:** Lambda, `this` ile bildirilen açık nesne parametresi üzerinden kendisine erişebilir (Kısım 16.3). | [expr.prim.lambda.closure]/3-4; Kısım 16.3 | doğru |
| 5f5328e4 | atıf | Cilt II, Kısım 14.3 | 14.3 type erasure mekanizmasını ve std::function'ı anlatıyor | uygun |
| fc2fe4f1 | atıf | Cilt II, Kısım 16.3 | 16.3 `this` ile bildirilen parametreyi anlatıyor | uygun |
| 4cebf34c | başlık | 12.6 Özyinelemeli lambda | Terim sorunu yok; açık nesne parametresi sözlükte 12.6 | uygun |

## 12.7 `constexpr` lambda

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-07-constexpr-lambda.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f854d794 | cümle | C++17'den itibaren bir lambdanın çağrı operatörü, `constexpr` fonksiyon koşullarını (Kısım 18.1) sağlıyorsa siz yazmasanız da `constexpr`'dır. | N4659 [expr.prim.lambda.closure]/4 ("or it satisfies the requirements for a constexpr function"); N4950 /5 (constexpr-suitable); N4140'ta yok | doğru |
| 73479722 | cümle | Böyle bir lambda, sabit ifade gereken yerlerde çağrılabilir: | [expr.const]/5.3; [expr.prim.lambda.closure]/5 Örnek 3 | doğru |
| 0bfd70fa | kod | 5 satır, ilki: `auto kare = [](int x) { return x * x; };      // constexpr yazılmadı` | Derlendi: kare(5) == 25, dizi 9 elemanlı | uygun |
| c66fecc1 | cümle | `constexpr`, istenirse parametre listesinden sonra açıkça da yazılır: `[](int x) constexpr { return x * x; }`. | [expr.prim.lambda.general] dilbilgisi: lambda-specifier `constexpr` | doğru |
| 12849507 | cümle | Bu yazım niyeti gösterir; öbür `constexpr` fonksiyonlarda olduğu gibi, çağrının derleme zamanında yapılacağını garanti etmez. | [dcl.constexpr]/4 Not 4-5; [expr.const] | doğru |
| cafce97b | cümle | `noexcept` anlamına da gelmez: `noexcept(kare(5))` ifadesinin değeri `false`'tur (Kısım 13.2). | [except.spec]/6, [expr.unary.noexcept]; test: static_assert(!noexcept(kare(5))). Kısım 13.2 ile uyumlu | doğru |
| 2dc73743 | cümle | Çağrının sabit ifade olması, yürütülen koda da bağlıdır. | [expr.const]/5 | doğru |
| f4240787 | cümle | Statik ömürlü bir sayaç tutan lambda çalışma zamanında çağrılabilir, ama çağrısı sabit ifade olamaz (Kısım 18.1): | [expr.const]/5.2 (sabit ifadede kullanılamayan statik değişkenin bildiriminden geçmek); [dcl.constexpr]/3 Örnek 2 | doğru |
| 989c8b1e | kod | 6 satır, ilki: `auto sayac = [](int x) {` | İki derleyici: ilk çağrı geçerli, static_assert reddedildi | uygun |
| d1fccaba | cümle | **Yakalanan bir değer sabit ifadede, o ifadenin dışında oluşturulmuş bir kapanış nesnesinden okunacaksa o nesne `constexpr` olmalıdır.** Yakalanan değer kapanış nesnesinin içindedir (Kısım 12.1). | [expr.const]/4, /5.9; [expr.prim.lambda.closure]/6 Örnek 4 (two) | doğru |
| 45621a33 | cümle | `kare` hiçbir şey yakalamadığı için `constexpr` bildirilmeden kullanılabildi; yakaladığı değeri kapanış nesnesinden okuyan bir lambdanın önceden oluşturulmuş nesnesinde ise bu bildirim gerekir. | [expr.const]/5.9; [expr.prim.lambda.closure]/6 Örnek 4 | doğru |
| be67c327 | cümle | Kapanış nesnesi aynı değerlendirme içinde geçici ya da yerel nesne olarak oluşturuluyorsa `constexpr` bildirilmesi gerekmez: | [expr.const]/5.9.2 (ömrü E'nin değerlendirmesi içinde başlayan nesne); [expr.prim.lambda.closure]/6 Örnek 4; yerel ve geçici nesne denendi | doğru |
| f5da3b45 | kod | 9 satır, ilki: `constexpr auto carpan(int k)` | İki derleyici: uc_kat ve carpan(4)(5) geçerli, dort_kat reddedildi | uygun |
| 3df0f505 | cümle | En yararlı olduğu iki yer şunlardır. | Bağlayıcı cümle | uygun |
| 99799a90 | cümle | Birincisi, `constexpr` bir fonksiyonun içinde algoritmalara geçirilen koşul ve karşılaştırmalardır; `<algorithm>` içindeki algoritmaların çoğu C++20'den itibaren `constexpr`'dır. | N4861 [algorithm.syn] bildirimlerinin çoğu constexpr, N4659'da değil; istisnalar yürütme ilkeli biçimler, shuffle, stable_sort vb. | doğru |
| e3a5406c | cümle | İkincisi, hemen çağrılan lambdayla (Kısım 12.5) derleme zamanında hesaplanan tablolardır: | Kullanım örneği; 12.5 atfı yerinde | uygun |
| 01e9d14d | kod | 7 satır, ilki: `constexpr auto kareler = [] {` | Derlendi: kareler[7] == 49 | uygun |
| 8f64a4d4 | cümle | C++20'den itibaren `constexpr` yerine `consteval` de yazılabilir. | N4861 [expr.prim.lambda]/3: mutable, constexpr, or consteval; N4659'da consteval yok | doğru |
| 8725301c | cümle | Çağrı operatörü o zaman ivedi fonksiyon (Kısım 18.3) olur ve yalnızca derleme zamanında çağrılabilir: | [expr.prim.lambda.closure]/5 (immediate function); [expr.const]/15 | doğru |
| 9d21e40c | kod | 4 satır, ilki: `auto kup = [](int x) consteval { return x * x * x; };` | İki derleyici: kup(3) = 27, kup(n) reddedildi | uygun |
| fa4de582 | atıf | Cilt II, Kısım 18.1 | 18.1 constexpr koşullarını ve static değişken kuralını anlatıyor | uygun |
| fa843fc2 | atıf | Cilt II, Kısım 13.2 | 13.2 noexcept operatörünü anlatıyor | uygun |
| 3f20d94c | atıf | Cilt II, Kısım 12.1 | 12.1 yakalananın veri elemanı olduğunu anlatıyor | uygun |
| 0aeebaac | atıf | Cilt II, Kısım 12.5 | 12.5 hemen çağrılan lambda | uygun |
| a9091f08 | atıf | Cilt II, Kısım 18.3 | 18.3 consteval ve ivedi fonksiyon | uygun |
| f98f358e | başlık | 12.7 `constexpr` lambda | Terim sorunu yok | uygun |

## 12.8 *Stateless lambda* ve *positive lambda*

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-08-stateless-lambda-ve-positive-lambda.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 94b7c74e | cümle | Yakalama listesi boş (`[]`) olan lambdaya **stateless lambda** denir. | Terim tanımı (standartta "no lambda-capture"; P0624R2 "stateless lambda"); sözlükte 12.8 | uygun |
| 58da889d | cümle | Belirleyici olan listenin boş olmasıdır: gövdesi hiçbir şey yakalamasa da `[=]` ya da `[&]` ile yazılan lambda bu gruba girmez. | [expr.prim.lambda.closure]/8-9, /14 "lambda-capture" varlığına bakar; `[=]`, `[&]` birer lambda-capture'dır | doğru |
| ce612123 | cümle | *Stateless lambda*, öbür lambdalarda bulunmayan üç özellik taşır: fonksiyon göstericisine dönüşür (`this` ile bildirilen parametresi yoksa; Kısım 12.1), varsayılan olarak kurulabilir ve atanabilir. | [expr.prim.lambda.closure]/8-9 (CWG 2561 koşuluyla) ve /14: yakalama varsa varsayılan kurucu işlev yok, kopyalayan atama silinmiş. | doğru |
| 3c6b2b89 | cümle | Fonksiyon göstericisine dönüşüm, hedef tür yazıldığında kendiliğinden yapılır. | [expr.prim.lambda.closure]/8, /12 (non-explicit); [conv] | doğru |
| 4f355630 | cümle | Hedef türün yazılmadığı yerde lambda kapanış türünden bir nesne olarak kalır. | [expr.prim.lambda.general]/2; hedef tür yoksa dönüşüm yapılmaz | doğru |
| a3d15d73 | cümle | Göstericiye dönüşebilen ve genelleştirilmemiş bir lambdanın önüne tekli `+` operatörü konursa dönüşüm orada da yapılır; bu yazıma **positive lambda** denir: | [expr.unary.op]/7 ve [over.built]: T* operator+(T*) adayı dönüşümü zorlar. Genelleştirilmiş ve yakalamalı lambdada iki derleyici de hata verdi. | doğru |
| c8e7e3a4 | kod | 2 satır, ilki: `auto f = [](int x) { return x * 2; };      // f: kapanış türünden` | Derlendi; türler yorumlardaki gibi | uygun |
| 29a9e5a3 | cümle | Tekli `+` operatörünün operandı aritmetik, kapsamlandırılmamış `enum` ya da gösterici türünden olabilir. | [expr.unary.op]/7 | doğru |
| 3d13b569 | cümle | Kapanış türü bunlardan biri değildir; ifade ancak lambda fonksiyon göstericisine dönüştürülürse geçerli olur, `+` da göstericinin değerini olduğu gibi verir. | [expr.unary.op]/7 ("the result is the value of the argument"), [over.built]/6 | doğru |
| 1745d7c7 | cümle | En çok şablonlarda işe yarar. | Bağlayıcı cümle | uygun |
| 66b6dc61 | cümle | Parametrenin türü argümandan çıkarılacaksa lambdanın göstericiye dönüşümü denenmez: | [temp.deduct.call]/4 (izin verilen farklar arasında kullanıcı tanımlı dönüşüm yok); [temp.arg.explicit]/7 (dönüşüm yalnızca çıkarıma katılmayan parametrede) | doğru |
| 1c777113 | kod | 7 satır, ilki: `template<typename T>` | Çalıştırıldı: 20 20; T'nin türü is_pointer ile doğrulandı | uygun |
| 59456588 | cümle | `+` olmadan her lambda ayrı bir özelleştirme üretir; `+` ile, aynı türden göstericiye dönüşen lambdalar tek özelleştirmeyi paylaşır. | [expr.prim.lambda.closure]/1; [temp.type] | doğru |
| 0dcfd474 | cümle | Parametre `R (*)(P)` biçimindeyse ve `R` ile `P` argümandan çıkarılacaksa dönüşüm çağrıdan önce açıkça yapılmalıdır; en kısa yolu `+` yazmaktır: | [temp.deduct.call]/4; test | doğru |
| 31aef7ad | kod | 4 satır, ilki: `template<typename R, typename P>` | İki derleyici: ilki 42, ikincisi reddedildi | uygun |
| b7dd0167 | cümle | İkinci kullanımı, farklı lambdaları aynı türden bir değişkende tutmaktır. | Bağlayıcı cümle; iddiası sonraki cümlede | uygun |
| 2c953dc4 | cümle | Kapanış türleri ayrı olduğu için bir lambda, başka bir lambdayla oluşturulmuş değişkene atanamaz; fonksiyon göstericisine atanabilir: | [expr.prim.lambda.closure]/1, /8, /14; test: iki derleyici atamayı reddetti | doğru |
| 308ac03e | kod | 5 satır, ilki: `auto islem = +[](int x) { return x * 2; };` | Çalıştırıldı: 10, sonra 6 | uygun |
| 18164210 | cümle | Yakalama listesi boş olmayan lambdada bu dönüşüm olmadığından `+` sentaks hatasıdır. | [expr.prim.lambda.closure]/8; [expr.unary.op]/7; test: ret | doğru |
| 11190af6 | cümle | Genelleştirilmiş lambdada da öyledir: hangi parametre türünün istendiği belli değildir. | [over.built]/6 her T için aday verir, [expr.prim.lambda.closure]/9 şablon her birine dönüşebilir: seçim belirsiz; test: ret | doğru |
| 517103cb | cümle | Orada hedef türü yazın: `int (*q)(int) = [](auto x) { return x; };`. | [expr.prim.lambda.closure]/9-10 Not 4; test derlendi | doğru |
| 722c6ad2 | cümle | C++20'den itibaren *stateless lambda*'nın kapanış türü varsayılan olarak kurulabilir, aynı kapanış türünden nesneler de birbirine atanabilir. | N4861 [expr.prim.lambda.closure]/13, N4950 /14; P0624R2 | doğru |
| e420ae53 | cümle | Asıl yararı, ölçütünün (Cilt I, Kısım 23.13) ya da silicisinin (Kısım 17.9) türünü şablon argümanı olarak alan sınıflardadır; ölçüt ya da silici nesnesini sınıf kendisi kurabilir: | [associative.reqmts.general] X u; [unique.ptr.single.ctor]/1, /5 (is_default_constructible_v<D>) | doğru |
| 2af7cf5f | kod | 3 satır, ilki: `auto buyuk = [](int a, int b) { return a > b; };` | Çalıştırıldı: 3 2 1 | uygun |
| 1c0007ee | cümle | Atama ise bu sınıfların nesneleri birbirine atanırken işe yarar; örneğin silicisi lambda türünden olan `std::unique_ptr` nesnelerinin taşıyarak atanması, silicinin de atanabilir olmasını gerektirir. | [unique.ptr.single.asgn]/1: is_move_assignable_v<D>; test derlendi | doğru |
| dd6e45c6 | cümle | Yakalama listesi boş olmayan lambdanın nesneleri birbirine atanamaz, kapanış türü varsayılan olarak da kurulamaz; orada nesne verilmelidir: | [expr.prim.lambda.closure]/14; test: is_default_constructible, is_copy/move_assignable false | doğru |
| 526fbc07 | kod | 6 satır, ilki: `void dene(int m)` | İki derleyici: t geçerli, z reddedildi | uygun |
| b110eb42 | cümle | C++20'den itibaren lambda ifadesi, `decltype` ve `sizeof` gibi değerlendirilmeyen bağlamlarda (Kısım 5.5) ve şablon argümanlarında da yazılabilir. | P0315R4, N4659 [expr.prim.lambda]/2'deki yasağı kaldırdı; 5.5 değerlendirilmeyen bağlamı tanıtıyor. decltype, sizeof ve şablon argümanı C++20 ve C++23'te derlendi. | doğru |
| a2595380 | cümle | Varsayılan olarak kurulabilmeyle birleşince lambda, kullanılacağı türün içine yazılabilir: | [expr.prim.lambda.closure]/14 ve P0315R4 birlikte | doğru |
| cffac513 | kod | 4 satır, ilki: `using MutlakSira = decltype([](int a, int b) { return std::abs(a) < std::abs(b); });` | Çalıştırıldı: -3 -5 9 12 | uygun |
| bd0caa93 | cümle | `using` ile ad vermek yalnızca okunurluk için değildir. | Açıklaması sonraki cümlede | uygun |
| 0aa16ed5 | cümle | Her lambda ifadesinin türü ayrı olduğundan (Kısım 12.1) aynı lambda iki yerde yazılırsa iki ayrı tür oluşur: | [expr.prim.lambda.closure]/1; test is_same | doğru |
| 08dfdbab | kod | 3 satır, ilki: `std::set<int, decltype([](int a, int b) { return a > b; })> x;` | static_assert iki derleyicide de geçti | uygun |
| b70d8de7 | cümle | Bu ayrımı bilerek kullanan bir örnek ve başlık dosyalarındaki sonucu Kısım 14.10'dadır. | 14.10 hem örneği hem başlık dosyası uyarısını içeriyor | uygun |
| aa0f9803 | not | Standart Notu — C++20 | C++20; P0624R2 ve P0315R4 numaraları doğru, değişiklikler N4659/N4861 karşılaştırmasıyla uyumlu. Gerekçe satırı ayrı maddede (948e55d7) | doğru |
| b866f03e | cümle | **C++20 öncesi:** Kapanış türünün varsayılan kurucu işlevi yoktu, kopyalayan atama fonksiyonu da silinmişti. | N4659 [expr.prim.lambda.closure]/11: "no default constructor and a deleted copy assignment operator" | doğru |
| 7582f231 | cümle | Ölçüt nesnesi elle verilirdi: `std::set<int, decltype(buyuk)> s(buyuk);`. | N4659 [associative.reqmts]; ölçüt kurucuya verilir | doğru |
| 5959de56 | cümle | Lambda ifadesi değerlendirilmeyen bağlamda, şablon argümanında, `using` ile yapılan tür eş ismi bildiriminde ve `typedef` bildiriminde yazılamazdı. | N4659 [expr.prim.lambda]/2 dört yeri de sayar. Beşinci yer (fonksiyon bildiriminin gövde dışı) anılmıyor, ama cümle listenin tam olduğunu söylemiyor. | doğru |
| c19bb7fb | cümle | **C++20 ile:** *Stateless lambda* varsayılan olarak kurulur ve atanır; lambda ifadesi bu yerlerde de yazılabilir (P0315R4). | [expr.prim.lambda.closure]/14 (P0624R2) ve P0315R4; C++17'de hata veren örnekler C++20'de derlendi. | doğru |
| 3f6c7192 | cümle | **Neden değişti:** Varsayılan olarak kurma ve atama, lambda aynı işi yapan bir fonksiyon nesnesinin kullanıldığı yerlerde kullanılabilsin diye eklendi (P0624R2). | P0624R2 2 ve 3: lambda ile fonksiyon nesnesi olabildiğince birbirinin yerine kullanılabilmeli. | doğru |
| 1fc7bdb4 | atıf | Cilt II, Kısım 12.1 | 12.1 dönüşümü ve türün tekliğini anlatıyor | uygun |
| 2fbba5c2 | atıf | Cilt I, Kısım 23.13 | 23.13 ölçüt türünün şablon argümanı olduğunu anlatıyor | uygun |
| 3bbf3bf6 | atıf | Cilt II, Kısım 17.9 | 17.9 silicinin şablon parametresi olduğunu anlatıyor | uygun |
| 626fb38b | atıf | Cilt II, Kısım 5.5 | 5.5 decltype ve sizeof operandlarını değerlendirilmeyen bağlam olarak anıyor | uygun |
| 61ecd8ab | atıf | Cilt II, Kısım 14.10 | 14.10 "Etiket yerine lambda" ve başlık dosyası uyarısı | uygun |
| d44bdaa2 | başlık | 12.8 *Stateless lambda* ve *positive lambda*; *Positive lambda*; Varsayılan olarak kurma ve atama; `decltype` içinde lambda | stateless lambda ve positive lambda sözlükte "çevrilmedi" | uygun |

## 12.9 Lambdada paket açma

`cilt-2-ileri/kisim-12-ileri-lambda-teknikleri/12-09-lambdada-paket-acma.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 53b6fa8b | cümle | Bir parametre paketi (Kısım 4.5) lambdada da kullanılabilir: paket yakalanır, gövdede açılır. | [expr.prim.lambda.capture]/17; [temp.variadic]/5 | doğru |
| 9b158620 | cümle | `[args...]` bütün elemanları kopyalayarak, `[&args...]` referansla yakalar; `[=]` ve `[&]` da gövdede kullanılan paketi yakalar: | [expr.prim.lambda.capture]/7, /10, /12, /17; test: [=] ve [&] ile paket yakalandı | doğru |
| 21acd882 | kod | 6 satır, ilki: `template<typename... Ts>` | Çalıştırıldı | uygun |
| d001d4c0 | cümle | **Paket taşınarak da yakalanabilir.** Taşımak için ilk değerli yakalama (Kısım 12.3) gerekir. | [expr.prim.lambda.capture]/6, /17: simple-capture yalnızca kopya ya da referans | doğru |
| 59d2f26d | cümle | C++20'den itibaren ilk değerli yakalama da bir paket olabilir; `...`, yakalamanın adından önce yazılır: | N4861 [expr.prim.lambda.capture] dilbilgisi "...opt identifier initializer"; N4659 /17 yasaklıyordu | doğru |
| 46cb0830 | kod | 10 satır, ilki: `template<typename F, typename... Ts>` | Çalıştırıldı: 42 | uygun |
| a0461113 | cümle | `...args = std::move(args)`, paketin her elemanı için bir ilk değerli yakalama üretir. | [temp.variadic]/3 | doğru |
| 7c2c4ded | cümle | Soldaki `args` bu yakalamaların oluşturduğu yeni paketin adıdır; gövdedeki `args...` onu açar. | [expr.prim.lambda.capture]/6 Not 2, /17; [temp.variadic]/3-4 | doğru |
| 33b5bdd2 | cümle | Referansla yakalamada `&` en başa gelir: `[&...xs = args]`. | [expr.prim.lambda.capture] dilbilgisi "& ...opt identifier initializer" (CWG2378, P2095R0); test derlendi | doğru |
| 717c5c7b | cümle | Çağrı operatörü `const` olduğu için (Kısım 12.1) kopyalanarak ya da taşınarak yakalanan paketin elemanları gövdede `const`'tur. | [expr.prim.lambda.closure]/5; [expr.prim.id.unqual]/3; test: decltype((a)) const | doğru |
| bc71d4f6 | cümle | Elemanlar adlarıyla anıldığı için de çağrıya L-Value olarak geçer. | [expr.prim.id.unqual]/3: değişken adı L-Value | doğru |
| 5c4aa2f8 | cümle | Lambda yalnızca bir kez çağrılacaksa ve argümanlar çağrılana taşınacaksa `mutable` yazılır, paket `std::move(args)...` ile açılır. | [expr.prim.lambda.closure]/5; test: mutable ve std::move(args)... ile std::unique_ptr değer parametresine taşındı | doğru |
| 319b80db | not | Standart Notu — C++20 | C++20; P0780R2 numarası doğru | doğru |
| 27a0b396 | cümle | **C++20 öncesi:** İlk değerli yakalama paket olamazdı. | N4659 [expr.prim.lambda.capture]/17: "An init-capture followed by an ellipsis is ill-formed" | doğru |
| 0352088b | cümle | Paketi taşıyarak yakalamak için argümanlar bir demete konur, gövdede `std::apply` ile (Kısım 4.13) açılırdı: `[f, t = std::make_tuple(std::move(args)...)] { return std::apply(f, t); }`. | P0780R2 aynı çözümü veriyor; test: 42. [tuple.apply] | doğru |
| 99f1f412 | cümle | **C++20 ile:** `[f, ...args = std::move(args)] { return std::invoke(f, args...); }` yazılır. | N4861 [expr.prim.lambda.capture]/17; test | doğru |
| 7c107d6c | cümle | **Neden değişti:** Paketi kopyalayarak ya da referansla yakalamak kolayken taşıyarak yakalamanın demet gerektirmesi, basit bir sarmalayıcıyı bile okunmaz hâle getiriyordu (P0780R2). | P0780R2, "Motivation": kopyada "easy to write and read", taşımada std::tuple ve std::apply; "all semblance of comprehension goes out the window" | doğru |
| 91ea1a05 | cümle | **Lambdanın kendi parametresi de paket olabilir.** `auto...` ile bildirilen parametre her argümanın türünü ayrı çıkarır; açma ve katlama (Kısım 4.6) fonksiyon şablonlarındaki gibidir: | [dcl.fct]/22, /25; [expr.prim.lambda.closure]/3; [temp.variadic]/5 | doğru |
| 1a477871 | kod | 2 satır, ilki: `auto topla = [](auto... xs) { return (xs + ...); };` | Çalıştırıldı: 6.5 | uygun |
| 2432ead5 | cümle | **Lambda, açılan desenin içinde de yer alabilir.** Katlama ifadesinin deseni tek bir ifadedir; her eleman için birden çok deyim yürütülecekse desen olarak hemen çağrılan bir lambda (Kısım 12.5) yazılır: | [expr.prim.fold]/1: işlenen cast-expression, yani tek ifade | doğru |
| 390859f7 | kod | 9 satır, ilki: `template<typename... Ts>` | İki derleyicide çalıştırıldı | uygun |
| ef9e8073 | cümle | `numarala("elma", 3.5)` iki satır yazar: `1: elma` ve `2: 3.5`. | Çıktı aynen doğrulandı | uygun |
| 8b80fd4b | cümle | Lambdanın gövdesindeki `args`, her açılımda paketin bir elemanıdır. | [temp.variadic]/8 | doğru |
| 21f62be4 | atıf | Cilt II, Kısım 4.5 | 4.5 parametre paketini anlatıyor | uygun |
| c5feca95 | atıf | Cilt II, Kısım 12.3 | 12.3 ilk değerli yakalama | uygun |
| 8b577290 | atıf | Cilt II, Kısım 12.1 | 12.1 operator() const kuralını veriyor | uygun |
| 2dcbc7a0 | atıf | Cilt II, Kısım 4.13 | 4.13 std::apply'ı anlatıyor | uygun |
| 7ea765d0 | atıf | Cilt II, Kısım 4.6 | 4.6 katlama ifadelerini anlatıyor | uygun |
| 6d31f414 | atıf | Cilt II, Kısım 12.5 | 12.5 hemen çağrılan lambda | uygun |
| df2aaef8 | başlık | 12.9 Lambdada paket açma | pack expansion: paket açma, sözlükte | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 3a8eb096: C++23'te lambda `static` de olabilir

```cpp
auto kare = [](int x) static { return x * x; };
int (*p)(int) = kare;
int y = kare(3);
```

### Test 2 — 54207784, 23abcd06, 65f20070: açık nesne parametreli lambda göstericiye dönüşmez (CWG 2561)

```cpp
auto bos = [](int n) { return n; };
auto fak = [](this auto self, int n) -> int { return n < 2 ? 1 : n * self(n - 1); };

int (*p)(int) = bos;
int (*q)(int) = fak;      // sentaks hatası
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 3d13b569 | Kapanış türü bunlardan biri değildir; ifade ancak lambda fonksiyon göstericisine dönüştürülürse geçerli olur, `+` da göstericinin değerini olduğu gibi verir. |  doğru |
| f17737f3 | Lambda ifadesi değerlendirilmeyen operandda, şablon argümanında, `using` ile yapılan tür eş ismi bildiriminde ve `typedef` bildiriminde yazılamazdı. |  doğru |
| a0461113 | `...args = std::move(args)`, paketin her elemanı için bir ilk değerli yakalama üretir. |  doğru |
| f854d794 | C++17'den itibaren bir lambdanın çağrı operatörü, `constexpr` fonksiyon koşullarını (Kısım 18.1) sağlıyorsa siz yazmasanız da `constexpr`'dır. |  doğru |
| 7c107d6c | **Neden değişti:** Paketi kopyalayarak ya da referansla yakalamak kolayken taşıyarak yakalamanın demet gerektirmesi, basit bir sarmalayıcıyı bile okunmaz hâle getiriyordu (P0780R2). |  doğru |
| 8725301c | Çağrı operatörü o zaman ivedi fonksiyon (Kısım 18.3) olur ve yalnızca derleme zamanında çağrılabilir: |  doğru |
| 4dbbaa69 | `std::variant` ile çalışırken ziyaretçi olarak çoğu zaman bir lambda yazılır ve bu lambdanın her türü kabul etmesi gerekir. |  doğru |
| 722c6ad2 | C++20'den itibaren *stateless lambda*'nın kapanış türü varsayılan olarak kurulabilir, aynı kapanış türünden nesneler de birbirine atanabilir. |  doğru |
| bc71d4f6 | Elemanlar adlarıyla anıldığı için de çağrıya L-Value olarak geçer. |  doğru |
| 33b5bdd2 | Referansla yakalamada `&` en başa gelir: `[&...xs = args]`. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-2-kisim-12.md`'deki 35 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 3 ayrılık çıktı.

- **Eski kararı etkiliyor**, 3a8eb096 (satır 5; yeni denetim haklı): Yeni liste, `const` olmayan
  çağrı operatörü sayımında `static` lambdayı eksik buluyor. Eski tablo kuralı kaynak sütununda
  anmış, ama brief'te "bu metinde kapsam dışı" diye bilerek dışarıda bırakmıştı. Cümle iki hâli
  sayıp bıraktığı için C++23'te eksik okunuyor.
- **Eski kararı etkiliyor**, 54207784 (satır 7; yeni denetim haklı): Yeni liste, açık nesne
  parametreli lambdanın göstericiye dönüşmediğini eksik sayıyor (23abcd06 ve 65f20070 aynı
  eksik). Panelde CWG2561 bilinerek "dar bir durum, amaç dışı" diye reddedilmişti. Kusur
  raporundan sonra bu lambdalarda dönüşüm fonksiyonu hiç yok; eski "cümle harfiyen doğru"
  gerekçesi yalnızca N4950 metnine göre tutuyor.
- **İki denetim çelişiyor**, 83ff78eb ("İşlem" paragrafı; yeni denetim haklı): Eski denetim
  "Genelleştirilmiş lambdada bu yol yoktur, çünkü dönüşüm fonksiyonu bir şablondur" cümlesini
  standart kuralı olarak yazdırmış; yeni liste "gerçekleme" diyor. Standart, dönüşüm fonksiyonu
  şablonlarının çağrıda aday üretip üretmediğini açıkça söylemiyor. Derleyicilerin reddettiği
  doğru, ama hüküm açık bir kusur kaydına dayanıyor.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
