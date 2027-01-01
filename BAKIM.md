# Bakım rehberi

Bu belge iki şeyi anlatır: bir alt başlığın güncelliğinin nasıl kontrol edileceğini ve
kitap yazılırken uyulan kuralları. İkincisi, yapılacak her değişikliğin kitabın geri
kalanıyla uyumlu kalması içindir.

---

## Bir dosyayı kontrol etmek

1. Dosyanın üst bilgisindeki `son_kontrol` alanına bakın. `2026-09 (C++23)`, dosyanın
   Eylül 2026'da, C++23'e kadarki standartlar gözetilerek gözden geçirildiğini söyler.
   Parantez içi cildin ufkudur: Cilt I'de `C++20`, Cilt II'de `C++23` yazılır (bkz. "Standart
   ufku"). Kümülatif ilke gereği Cilt I'deki cümleler C++23'te de doğru kalmalıdır.
2. Metni dilin güncel durumuyla karşılaştırın. Önce `kutular` alanında **Standart Notu**
   geçen dosyalara bakın; bunlar standart değiştiğinde ilk eskiyen yerlerdir. Listenin tamamı, her derlemede
   `cikti/bakim_durumu.md` içinde yeniden üretilir.
3. Değişiklik gerekmiyorsa yalnızca `son_kontrol` alanını güncelleyin:
   `son_kontrol: "2027-03 (C++23)"`.
4. Değişiklik gerekiyorsa aşağıdaki kurallara göre yapın, `son_kontrol`'ü güncelleyin ve
   `DEGISIKLIKLER.md`'ye bir satır ekleyin.
5. `python3 araclar/derle.py --kod` ile derleyin; çıkan uyarıları ve
   `cikti/kod_denetimi.md`'deki sorunlu blokları giderin (bkz. "Kod örnekleri").

Bir dosyayı değiştirdiğinizde, ona atıf yapan dosyalara da bakın. Atıflar "Kısım 12.13"
biçimindedir; dosyanın numarasını depoda aratmak, onu anan yerleri bulmanın en kısa
yoludur.

---

## Doğruluk taraması

Kitabın doğruluğu check-list ile denetlenir. `araclar/denetim_listesi.py` bir kısmın her
cümlesini, tablo satırını, kod bloğunu, kutusunu ve atfını maddeye çevirir; listeler
`tarama/tam-denetim/` altındadır. Maddelere nasıl bakılacağı, sonuçların anlamı ve kaynaklar
`tarama/denetim-yonergesi.md`'de, sıra ve akış `YOL_HARITASI.md`, "Aşama 5"tedir. Temel
kurallar:

1. Neyin denetleneceğini denetleyen seçmez; her madde bir sonuç alır.
2. "Doğru" sonucu, cümlenin bütün parçaları denetlenmeden verilmez.
3. Bir bölümün panelden geçmiş ya da daha önce taranmış olması, onu atlama nedeni sayılmaz.
4. Her kısımda kusur raporu listesine de bakılır (çekirdek dil için CWG, kütüphane için LWG).
5. Denetçi önceki sonuçları görmez; "doğru"ların rastgele onda birine ikinci bir denetçi bakar.

`tarama/<yıl-ay>/` altındaki iddia tabloları önceki yöntemin kaydıdır; yalnızca karşılaştırma
için kullanılır. Yöntem değişti, çünkü o tablolarda bazı cümleler hiç yazılmamış, bazılarının
bir parçası denetlenmemişti. Cilt II Kısım 17'deki deneme bunu gösterdi: check-list bilinen
sorunları yeniden buldu, tablonun "doğru" dediği bir yanlışı da ortaya çıkardı.

---

## Üst bilgi alanları

| Alan | Anlamı |
|---|---|
| `cilt` | `I — Temel` ya da `II — İleri` |
| `kisim` | Dosyanın ait olduğu kısım |
| `baslik` | Dosyadaki başlık |
| `kaynak` | `ders notları`, `derleyen (ders notlarında yok)` ya da `derleyen` (ön metin, geçiş, kapanış kutusu) |
| `kutular` | Dosyadaki Standart Notu kutuları; yoksa alan yazılmaz |
| `son_kontrol` | En son kontrolün ayı ve gözetilen en yeni standart |

Üst bilgi derlenen kitaba girmez; yalnızca depoda görünür. `kutular` alanını kutu
ekleyip çıkardığınızda elle güncelleyin; unutursanız derleme betiği uyarır.

---

## Değişikliğin türüne göre ne yapılır

Kitap yazılırken iki not seti arasındaki çakışmalar altı türe ayrılmıştı. Aynı ayrım,
bakımda karşılaşılan değişiklikler için de geçerlidir:

| Tür | Örnek | Ne yapılır |
|---|---|---|
| Standart değişikliği | C++26 bir kuralı değiştirdi | Eski ve yeni davranış birlikte korunur; **Standart Notu** kutusu açılır |
| Derinlik farkı | Bir konu başka bir kaynakta daha ayrıntılı | Kutu açılmaz; eksik ayrıntı ilgili cilde eklenir |
| Hata | Metinde yanlış bir bilgi ya da atıf | Düzeltilir, `DEGISIKLIKLER.md`'ye yazılır |
| Derleyici farkı | Derleyiciler aynı kodda farklı davranıyor | Kitap derleyiciyi değil standardı anlatır: yalnızca standardın hükmü yazılır. Standart davranışı gerçeklemeye bağlı bırakıyorsa "gerçeklemeye bağlı" denir; derleyici adı ve sürümü metne girmez |
| Terim farkı | Aynı kavram için iki terim | Standart terim birincildir; diğeri ilk geçtiği yerde parantez içinde verilir; `terim_sozlugu.md` güncellenir |
| Bağlam farkı | Aynı konu iki yerde anlatılıyor | Tek yerde anlatılır, diğer yer oraya atıf yapar |

Okur bildirimleri `.github/ISSUE_TEMPLATE/bildirim.yml` formuyla gelir. Formun ilk altı
seçeneği bu tablonun satırlarıdır; tablo değişirse form da güncellenir.

En sık yapılan hata, derinlik farkını standart değişikliği sanmaktır: bir anlatımın eski
olması dilin değiştiği anlamına gelmez. Kutu açmadan önce değişikliğin hangi standartla
geldiğini doğrulayın.

### Standart Notu kutusu

Davranış bir standartla değiştiyse ya da eski yöntem mevcut kod tabanlarında hâlâ
yaygınsa açılır. Bir istisna vardır: Cilt I'in ufku C++20 olduğu için, C++23 ile gelen bir
özelliğin asıl anlatıldığı yere, salt ekleme olsa da **Standart Notu — C++23** kutusu
konur. Özelliğin geçerken anıldığı yerde kutu gerekmez; asıl anlatıldığı yere atıf ya da
"C++23'ten itibaren" sözü yeter (kullanıcı kararı, 2026-12-25). Kutunun biçimi:

```
> **Standart Notu — C++17**
> **C++17 öncesi:** Derleme zamanında dallanmak için tag dispatching, `enable_if` ile
> SFINAE, veya sınıf şablonu özelleştirmesi kullanılırdı.
> **C++17 ile:** `if constexpr` ile doğrudan yazılır.
> **Neden değişti:** Derleme zamanı kararını birden çok *overload* yazmadan,
> *overload resolution*'a ve SFINAE'ye başvurmadan tek bir fonksiyon şablonunda
> verebilmek için (P0128R1; bugünkü söz dizimi P0292R2).
```

### Kod yorumları

Kod örneğindeki yorum satıra sığıyorsa satır sonunda `//` ile yazılır. İkinci satıra
taşacaksa açıklama kodun hemen üstüne blok yorum olarak yazılır:

```
/*
* const nesne ilk değer almalı (bkz. 6.1);
* {} değerle ilk değer verir, x sıfırlanır (bkz. 3.3)
*/
const Myclass cm{};
```

---

## Kod örnekleri

`python3 araclar/kod_denetimi.py` kitaptaki her `cpp` bloğunu derler: Cilt I'i
`-std=c++20`, Cilt II'yi `-std=c++23` ile, `-pedantic-errors` bayrağıyla. Kümülatif ilke
gereği Cilt I'in blokları ikinci kez C++23 ile de denetlenir; düzeltmesi bekleyen blok
araçtaki `KUMULATIF_BEKLEYENLER` listesine gerekçesiyle yazılır. Bloğun parça mı
tam program mı olduğunu araç kendisi bulur; standart başlıkları ekler, gerekirse bloğu bir
fonksiyon gövdesine koyar, aynı dosyadaki önceki bloğu bağlam olarak kullanır. Ayrıca:

- Yorumunda "sentaks hatası", "derlenmez", "çift anlamlılık hatası" geçen ya da
  "hata —" ile başlayan satırların tam o satırda hata verdiğini doğrular. Bilerek hata
  veren bir satırın yorumunu bu kalıplardan biriyle yazın.
- `main()` içeren örnekleri sanitizer ile çalıştırır. Tanımsız davranış gösteren
  örneğin yorumunda "tanımsız" sözcüğü geçmelidir. Tanımlı davranışlı örneğin 0 ile bitmesi
  beklenir; başka bir kodla ya da bir sinyalle (ör. `std::terminate`, başarısız `assert`)
  bitmesi gereken örnek bunu `cikis-N` ya da `cikis-sinyal` işaretiyle belirtir.
- Birden çok derleyiciyle çalışırken (CI: GCC ve Clang) bir blok birinde derlenirken
  sorunlu, öbüründe sorunsuzsa bu bir **derleyici farkıdır**. Fark, standarda bakılarak
  `araclar/kod_denetimi.py` → `DERLEYICI_FARKI_ISTISNALARI`'na gerekçesiyle kaydedilmedikçe
  sorun sayılır. Kayıt bloğun içerik özetine ve derleyicinin ana sürümüne bağlıdır (rapor
  ikisini de yazar); kod ya da derleyici sürümü değişince kayıt geçersiz olur. Çalışma
  zamanı bulguları (sanitizer, çıkış kodu, zaman aşımı) derleyici farkı sayılmaz; kayıt,
  aynı bloğun çalışma zamanı bulgusunu da kapatmaz.
- `derle.py --kod` kod denetimi çalışamazsa (ör. derleyici yok) başarısız döner; `--kati`
  ile sorunlu blok varsa da. Araçların kendi testleri: `python3 -m unittest discover -s
  araclar/testler`.
- `Myclass`, `v`, `s`, `Kesir` gibi tanıtılmadan kullanılan yer tutucu adları
  `araclar/kod_baglami.hpp`'den alır.

Araç bir bloğu kendi başına derleyemiyorsa, bloğun hemen önüne okurun görmeyeceği bir
işaret konur. İşaretler kitabın derlenmiş metnine girmez:

```
<!-- kod: atla -->                  sözde kod; blok derlenmez

<!-- kod: satir-satir -->           her satır ayrı bir örnektir (aynı adı bildiren
                                    seçenekler, ifade listesi); satırlar tek tek
                                    denetlenir

<!-- kod: c -->                     C ve C++ farkı örneği: blok C17 olarak da derlenir

<!-- kod: cikis-sinyal -->           program bilerek bir sinyalle biter (cikis-3: 3 koduyla)

<!-- kod-baglam
class Yazi {
    char* p;
public:
@kod@
};
-->                                 bloğun önüne eklenecek kod; "@kod@" satırı varsa
                                    blok o satırın yerine konur
```

`atla` son çaredir: bağlam yazılabiliyorsa bağlam, satırları birbirinden bağımsızsa
`satir-satir` tercih edilir. Kitabın kendi metnindeki bir hata işaretle örtülmez;
düzeltilir.

---

## Yazım ilkeleri

**Kümülatif ilke.** Cilt I, Cilt II'nin geri almak zorunda kalacağı hiçbir şey söylemez.
Basitleştirme vardır, yanıltma yoktur. Cilt I'e eklenen her cümle bu ölçüte göre
yazılır.

**Bir konu tek yerde anlatılır.** Aynı cilt içinde de geçerlidir. Konuyu anlatan yer
bellidir; onu kullanan diğer yerler oraya atıf yapar.

**Okuyucu o noktaya kadar neyi biliyor?** Bir bölüm, kendisinden önce gelen bölümlerde
anlatılmamış bir kavrama dayanamaz; dayanması gerekiyorsa ileriye atıf verir.

**Bölünemeyen kalem.** Bazı konuların kuralı yeni mezun için, gerekçesi kıdemli için
gereklidir. O durumda kural Cilt I'de, gerekçesi Cilt II'de yer alır ve ikisi birbirine
atıf yapar. Örnek: aralık tabanlı `for` döngüsünde `auto&&` kuralı Cilt I 23.3'te,
nedeni Cilt II 1.2.7'de.

**Standart ufku.** Kitap, Necati Ergin'in kurslarında izlenen standartlara sadık kalır:
Cilt I'in ufku C++20 (C++ kursu), Cilt II'nin ufku C++23'tür (İleri C++ kursu). Ufkun
ötesindeki standartların değişiklikleri kitaba işlenmez. **Kusur raporları** *(defect
report)* eski standartlara da uygulanır: C++23 metnine kadar kabul edilmiş olanlar, Cilt I'de de,
kitaba işlenir. C++23 metninden (N4950) sonra kabul edilen bir kusur raporu yalnızca kitaptaki
cümle derlenen kodla çelişiyorsa işlenir (kullanıcı kararı, 2026-12-25): kitap derlenen bir koda
sentaks hatası diyor ya da derlenmeyen bir kodu geçerli gösteriyorsa (örnek: Cilt II 12.1, CWG
2561). Derleyici burada yalnızca ölçüttür; düzeltmenin dayanağı yine raporun metnidir. Kusur
raporu sayılmamış kütüphane düzeltmeleri işlenmez. Ufuk, hocanın kurs programları
([`necatiergin/kurs_programlari`](https://github.com/necatiergin/kurs_programlari))
yeni bir standardı kapsadığında genişletilir. Kümülatif ilke ufukla birlikte uygulanır:
Cilt I'deki bir cümle, Cilt II'nin ufkunda da doğru kalmalıdır.

**Ders tarihleri ve künyeleri metne girmez.** Kitap bir ders kaydı değil, bir başvuru
kaynağıdır.

**Kütüphane adları.** Metinde standart kütüphane adı her zaman `std::` önekiyle yazılır;
başlıklar ve tablo sütun başlıkları bunun dışındadır. Tablo hücreleri ve kod yorumları
da öneklidir. İç isim alanındaki adlar tam nitelenir (`std::ranges::forward_range`,
`std::views::filter`, `std::execution::par`, `std::memory_order::acquire`). Bir sınıfın
üyeleri (`size()`, `join`, `value_type`) öneksiz yazılır.

**Terimler.** Yeni bir terim ilk geçtiği yerde `**Türkçe karşılık** *(İngilizce terim)*`
biçiminde tanıtılır ve `terim_sozlugu.md`'ye eklenir. Çevrilmeyen terim de tanıtıldığı yerde
kalın, sonraki yerlerde italik yazılır (kullanıcı kararı, 2026-12-25); değer kategorilerinin adları
(L-Value gibi) ve kısaltmalar (RAII, STL, CRTP gibi) düz yazılır. Sözlüğün sonundaki üç soru,
karşılık seçerken sorulacak sorulardır. Sözlüğün 2. bölümü kitabın sonundaki "Terimler"
bölümüne girer: her satıra tek terim yazılır, son sütun terimin tanıtıldığı başlıktır.
Betik birden çok terimli satırı, yinelenen terimi ve var olmayan başlığı uyarır.

**Karar ve başvuru tabloları.** Tablo, konusunun anlatıldığı başlıkta durur; kuralı yeniden
anlatmaz, özetler ve ayrıntısına atıf verir. Okurun arayacağı her tablo
`basvuru_tablolari.md`'ye bir satırla eklenir; kitabın sonundaki "Başvuru Tabloları" bölümü
oradan üretilir. Betik, var olmayan ya da içinde tablo bulunmayan başlığı uyarır. Uzun
hücreli tablolarda ayraç satırındaki çizgi sayıları PDF'teki sütun genişliklerinin oranıdır.

**Diyagramlar.** Çizimin tek kaynağı `diyagramlar/` klasöründeki SVG dosyasıdır; GitHub
onu doğrudan gösterir, PDF için `araclar/svg_tikz.py` TikZ'e çevirir. Bölüm dosyasına tek
satır olarak `![Alternatif metin](../../diyagramlar/ad.svg)` biçiminde konur. Alternatif
metin zorunludur, şekildeki bilgiyi sözle verir ve PDF'te basılmaz; şekli tanıtan cümle
bölümün kendi metninde, şeklin hemen önünde durur. SVG'de yalnızca `g`, `rect`,
`polyline`, `polygon`, `text` ve `title` öğeleri, `#rrggbb` renkleri ve en çok 620 birim
genişlik kullanılır; ok ucu `polygon` ile çizilir. Anlam yalnızca renkle verilmez, yazıyla
da söylenir. Standardın belirlemediği bir düzeni gösteren şeklin tanıtım cümlesi bunu
söyler. Betik; var olmayan, kullanılmayan, alternatif metni olmayan ya da çevrilemeyen
diyagramı bildirir.

**Satır uzunluğu.** Metin satırları yaklaşık 90 karakterde kırılır. Zorunlu değildir;
Markdown satır içi kırılmaları birleştirir.

---

## Numaralandırma

Dosya adındaki numara ile dosyanın ilk satırındaki başlık numarası aynı olmalıdır
(`12-13-...md` → `## 12.13 ...`). Betik ikisinin uyuşmadığı her dosyada derlemeyi
durdurur.

**Sona alt başlık eklemek** kolaydır: bir sonraki numarayla yeni dosya açılır.

**Araya alt başlık eklemek** sonraki bütün alt başlıkların numarasını kaydırır: dosya
adları, başlık satırları ve metin içindeki atıflar birlikte değişmelidir. Betik var
olmayan bir başlığa giden atıfları yakalar; ama numarası kaydığı için artık **başka**
bir başlığı gösteren atıfları yakalayamaz. Bu yüzden numara kaydırmadan önce, kayacak
numaraların geçtiği yerleri depoda aratın.

**Yeni kısım eklemek** için `kisim-NN-ad/` klasörü, içinde `NN-00-kisim-basligi.md`
dosyası açılır ve `gecisler/` altına iki komşu kısımla ilgili geçiş dosyası eklenir.

---

## Geçiş paragrafları

`gecisler/` klasöründeki her dosya iki kısmı birbirine bağlar ve bağlandığı kısmın
başlığının hemen altına, varsa kısım girişinden önce yerleşir. `kisim-08-09.md`,
Kısım 9'un başına girer ve Kısım 8'den geçişi kurar. İki cilt arasındaki geçiş iki
dosyadır: `cilt-1-kapanis.md` Cilt I'in sonuna ayrı bir bölüm olarak, `cilt-2-acilis.md`
Cilt II'nin ön metninin sonuna eklenir.

Bir geçiş paragrafı komşu iki kısmın içeriğine dayanır. Bir kısmın ilk ya da son alt
başlığı değiştiğinde, o kısma giren ve o kısımdan çıkan geçişleri yeniden okuyun.
`cilt-2-acilis.md`'deki tablo, Cilt II kısımlarının Cilt I'deki karşılıklarını
gösterir; kısım eklendiğinde ya da kaldırıldığında güncellenmelidir.

Geçişler kitabın kendi metnini tekrar etmez: kısmın ilk alt başlığının ilk cümlesiyle
aynı şeyi söyleyen bir geçiş, o cümleyi gereksiz kılar.

---

## Sürüm yayımlamak

1. İki ön metin dosyasındaki (`cilt-1-temel/00-on-metin.md`, `cilt-2-ileri/00-on-metin.md`)
   `Derleyen: ... · Sürüm ... · ...` satırını güncelleyin. PDF'in kapağı bu satırdan
   üretilir; iki dosya farklıysa betik uyarır.
2. `DEGISIKLIKLER.md`'de "Yayımlanmamış" başlığını sürüm numarasıyla değiştirin.
3. `python3 araclar/derle.py --pdf --kod` ile derleyin; uyarı ve sorunlu kod bloğu
   kalmadığından emin olun.
4. Leanpub'a `cikti/CPP_Kitabi.pdf`'i yükleyin; içindekiler alanına
   `cikti/leanpub_icindekiler.html`'in içeriğini yapıştırın.
5. GitHub'da `vX.Y` etiketiyle bir Release açıp PDF'i ekleyin.
6. Tanıtım metinlerindeki sayıları güncelleyin: sayfa, kısım ve Standart Notu kutusu
   sayıları GitHub depo açıklamasında, Leanpub tanıtımında ve README'de geçiyor. Kutu
   sayıları `cikti/bakim_durumu.md`'den, sayfa sayısı PDF'ten okunur.

---

## Açık konular

Şu anda açık konu yok.
