# Yol haritası

Kitabın bakımı ve geliştirilmesi için sıradaki işler. Sıra, getiriye göre: önce doğruluk,
sonra otomatik denetim, sonra okurun kullanımı, en son yeni içerik. Bir aşama bitince ilgili
maddeler işaretlenir; plan değişirse bu dosya güncellenir.

Bu planın dayanağı Ekim 2026'da yapılan bir değerlendirmedir. Somut tespitler depodan,
GitHub'dan ve Leanpub sayfasından doğrulandı.

---

## Aşama 0 — Hemen yapılacaklar

- [x] **Cilt I 23.7:** "`std::remove`, silinecek elemanları sona iter" yanlış. `remove`
  korunan elemanları başa taşır; yeni mantıksal son ile eski son arasının içeriği
  belirsizdir. Düzeltme panelden geçer.
- [x] **Cilt II 16.4:** Standart Notu, "tek bir `operator<=>` bildirimi altısını birden
  üretir" diyor. Bu yalnızca `= default` için doğru; elle yazılan `<=>` `==` üretmez. Ana
  metinle uyumlu hâle getirilir. Düzeltme panelden geçer.
- [x] **README:** Başa Leanpub bağlantısı (<https://leanpub.com/cppofplepa>).
- [x] **GitHub depo açıklaması:** "226 sayfa" Leanpub'daki 235 ile tutmuyordu; sayfa
  sayısı açıklamadan çıkarıldı.
- [x] **GitHub konu etiketleri ve Website alanı:** `cpp`, `cpp20`, `cpp23`, `turkish`,
  `book`; Website: <https://leanpub.com/cppofplepa>.
- [x] **Leanpub tanıtımı:** GitHub bağlantısı sondaki noktayı adrese katıyor
  (`…/cppofplepa.`); düzeltilir.
- [x] **BAKIM.md, standart ufku:** "Kusur raporları hariç" notu eklenir. Kusur raporları
  (DR) eski standartlara da uygulanır ve derleyiciler onları eski `-std` kiplerine işler;
  ufkun ötesinde kabul edilmiş bir DR kitabın ufkunu da ilgilendirebilir (örnek: Sürüm
  1.1'deki CWG 1696 düzeltmesi).
- [x] **BAKIM.md, sürüm yayımlamak:** "Tanıtım metinlerindeki sayıları (sayfa, kısım,
  kutu) güncelle" adımı eklenir. `derle.py` bu sayıları `bakim_durumu.md`'ye yazdırabilir.

`v1.0` etiketi verilmez: Sürüm 1.0'ın birebir karşılığı olan bir commit yok, depo kitabın
alt başlıklara bölünmesinden sonra açıldı. Bu geçmişi DEGISIKLIKLER.md anlatıyor.

---

## Aşama 1 — Kod denetimi

Kitabın en çok hata barındıran ve en hızlı eskiyen kısmı kod örnekleridir. Şu anki denetim
yapısaldır (başlık numaraları, atıflar, kutu listeleri); kodu derlemez.

- [x] **Örneklerin işaretlenmesi.** Bloğun türünü (parça, tam program, bilerek hata
  veren satır, tanımsız davranış) araç kendisi bulur: parçaları bir işlev gövdesine
  koyar, aynı dosyadaki önceki bloğu ve `araclar/kod_baglami.hpp`'deki yer tutucu adları
  bağlam olarak kullanır, hata satırlarını ve "tanımsız" yorumlarını okur. Okurun
  görmeyeceği HTML yorumu yalnızca bunun yetmediği 112 blokta var (`kod-baglam`,
  `kod: satir-satir`, `kod: c`; bkz. BAKIM.md, "Kod örnekleri"). `kod: atla` yalnızca iki
  blokta kaldı: bir sözde yazım (Cilt I 24.2) ve bilerek hatalı bir program (Cilt I
  12.12).
- [x] **`derle.py --kod`.** `araclar/kod_denetimi.py` her bloğu ayrı bir dosyaya çıkarır;
  Cilt I'i `-std=c++20`, Cilt II'yi `-std=c++23` ile, `-pedantic-errors` bayrağıyla
  derler. Yerelde Clang, GitHub Actions'ta GCC 14 ve Clang 18 kullanılır.
  `-pedantic-errors` olmadan derleyiciler birçok geçersiz yapıyı yalnızca uyarıyla
  geçirir (Sürüm 1.1'de düzeltilen `char* p = "merhaba";` bunun örneğiydi).
- [x] **Bilerek hata veren satırların doğrulanması.** `// sentaks hatası` ile işaretli
  satırlar çıkarılınca kalan kodun sorunsuz derlendiği, satırlar tek tek geri konunca her
  birinin tam o satırda hata verdiği denetlenir. Satır hem ad alanı düzeyinde hem işlev
  gövdesinde sınanır; böylece test yanlış nedenle (ör. yanlış yerleşim ya da eksik bir
  bildirim) geçmez. Derleyicinin mesajı raporda kitabın açıklamasının yanında durur.
- [x] **C ve C++ farkı örnekleri.** Kısım 1'deki "C'de geçerli, C++'ta değil" örnekleri
  hem C17 hem C++ derleyicisinde sınanır.
- [x] **Sanitizer.** `main()` içeren örnekler `-fsanitize=address,undefined` (iş
  parçacığı kullananlar `-fsanitize=thread`) ile çalıştırılır: "tanımsız" denen örnek
  gerçekten öyle mi, "doğru" denen örnek gizlice tanımsız mı.
- [x] **Kademeli devreye alma.** İlk raporda 504 bloğun 10'u sorunluydu; hepsi kitap
  metnindeki hatalardı ve panelden geçerek düzeltildi (Cilt I 9.2, 12.7, 12.12, 14.4;
  Cilt II 1.1.4, 1.2.6, 13.3, 16.1, 16.5). Sorunlu blok kalmayınca `kod-denetimi.yml`
  `--kati` ile çalışmaya başladı (2026-10-22).
- [x] ~~**Derleyici Notu testleri.**~~ Kaldırıldı (2026-10-21). Kitap artık derleyici
  davranışını değil yalnızca standardı anlatıyor; iki Derleyici Notu kutusu kaldırıldı,
  testleri ve aylık iş akışı da onlarla birlikte gitti (bkz. BAKIM.md, "Derleyici farkı").

---

## Aşama 2 — Sürekli teknik doğruluk taraması

- [x] **Ritim.** (2026-12-25'te durdu; yerini Aşama 5'teki bitirme planı aldı.) Her ay,
  `son_kontrol` tarihi en eski olan yaklaşık 8 kısım taranır; bütün
  kısımlar (2026-12'de 52) yaklaşık altı ayda bir dolaşılır. İlk turda riskli konulardan
  başlanır: nesne ömrü, referanslar, taşıma, `constexpr`, ranges, *concurrency*.
- [x] **Klasör klasör tarama (kullanıcı kararı, 2026-11).** İlk turun on kısmından sonra Cilt I
  Kısım 0'dan başlanır, Cilt II'ye geçilir, işlenmiş kısımlar atlanır. Tek geçiştir: açık nokta
  bırakılmaz, tarama için geri dönülmez. Her klasörde normatif iddialar, atıflar, terimler ve
  biçim taranır. Anlatım yalnızca üç durumda düzeltilir: okurun bilmediği kavrama açıklamasız
  dayanma, tanıtılmamış terim, anlatılanı göstermeyen örnek. Taranan dosyaların `son_kontrol`'ü
  değişmeseler de güncellenir. Tamamlandı (2026-12-02): 46 kısım tarandı, tarama sonu işleri
  `tarama/2026-12/tarama-sonu.md`'de.
- [x] **Yöntem.** Yapay zekâya "bu bölüm doğru mu?" diye sorulmaz; dosyadaki her normatif
  iddia ("tanımsız davranıştır", "geçersizdir", "C++17'den beri") bir tabloya dökülür,
  her birine standarttaki bölüm adı ve iddiayı sınayan kısa bir kod eklenir. Kodlar
  Aşama 1'deki denetimden geçer. Kanıtı olmayan ya da derleyiciyle çelişen iddialar
  incelenir. Tablolar `tarama/<yıl-ay>/cilt-N-kisim-NN.md` dosyalarındadır; içlerindeki
  test kodlarını kod denetimi de derler. İlk tablo: Cilt II Kısım 17 (2026-10). Klasör
  taramasında bütün kısımlara uygulandı (2026-10 – 2026-12). Tabloların uyduğu kurallar:
  BAKIM.md, "Doğruluk taraması".
- [x] **Kümülatif ilke sorusu.** Cilt I dosyalarında: "Bu dosyadaki hangi cümle C++23'te ya
  da Cilt II'deki anlatım karşısında yanlış kalır?"
- [x] **Bulguların işlenmesi.** Esaslı her düzeltme AI hakem panelinden (`cpp-kitap`
  ölçütü) geçer. Hakemlerin internet erişimi olmadığı için standart iddiaları birincil
  kaynaktan (önerge, cppreference) ve kod derlenerek panelin dışında doğrulanır. Gözden
  geçirme, metni yazan oturumdan bağımsız bir oturumda yapılır.
- [x] **Depo köküne `CLAUDE.md`.** BAKIM.md'yi gösterir; üstüne yalnızca yapay zekâya özgü
  kuralları ekler: kanıtsız iddia yok, her normatif iddiaya bir test kodu, derlenmeyen
  kod "derlendi" diye yazılmaz.
- [x] **Terim uyarısı.** `derle.py`, terim sözlüğünde tercih edilmeyen karşılıkları uyarı
  olarak bildirir. İlk adım: kitapta 8 dosyada geçen 11 "fonksiyon" (616 "işlev"in
  yanında; biri `02-04-06-fonksiyon-parametresini-nasil-secersiniz.md` dosya adında).
  Yapıldı (2026-10-22): `terim_sozlugu.md`'nin 6. bölümü kullanılmayan karşılıkları
  listeler, `derle.py` bunları uyarır; 11 geçiş "işlev" oldu, iki dosya yeniden adlandırıldı.
  Karşılık 2026-12-22'de "fonksiyon"a çevrildi; "kurucu işlev" ve "sonlandırıcı işlev" kaldı.

---

## Aşama 3 — Kapsam tablosu ve Sürüm 1.2 içeriği

- [x] **`kapsam.md`.** Dört sütun: hocanın kurs programı, ders notları, kitaptaki dosya,
  durum (anlatılıyor / kısmen / yok / bilinçli olarak dışarıda). Yapıldı (2026-12-03); her
  eklemeden sonra güncelleniyor. Güncel durum (2026-12-23): C++ programı 384 anlatılıyor,
  4 kısmen, 1 yok; İleri C++ programı 239 anlatılıyor, 6 kısmen, 7 yok, 1 dışarıda.
- [x] **Önce notlarda olup kitapta olmayan konular.** Kaynağı ders notları olduğu için
  provenans değişmez. Notlardaki geçiş sayılarıyla (satır):

  | Konu | C++ notları | İleri C++ notları | Kitapta |
  |---|---|---|---|
  | `std::chrono` | 60 | 91 | eklendi: Cilt I Kısım 28 (2026-12) |
  | `std::regex` | 112 | 86 | eklendi: Cilt I Kısım 30 (2026-12) |
  | `<random>` | 59 | 27 | eklendi: Cilt I Kısım 29 (2026-12) |
  | Attribute'lar (`[[nodiscard]]` …) | 32 | 40 | eklendi: Cilt I Kısım 31 (2026-12) |
  | `decltype(auto)` | — | 41 | eklendi: Cilt II 1.2.8 (2026-12) |
  | Semaforlar, `std::call_once` | — | 21 / 14 | eklendi: Cilt II 15.11–15.12 (2026-12) |

  Bu tablo terim aramasıyla çıkarıldı; `kapsam.md` notlar → kitap yönünde, yazım varyantlarıyla
  yeniden doğrulanır. Taramada görülen ek konular: koşullu derleme (Cilt I 0.6'da eklendi).
  Bilerek dışarıda bırakılan konu varsa tabloda öyle işaretlenir. Tamamlandı (2026-12);
  konuların yerleri `kapsam.md`'de, "A. Notlarda var, kitapta yok ya da eksik" başlığında.
- [x] **Kitapta kısmen anlatılan konular.** `kapsam.md`'de "kısmen" çıkan konular da bu
  aşamaya girer (kullanıcı kararı, 2026-12-03): ders notlarındaki konu kitapta eksik
  kalmaz, notlardakiyle aynı ya da yakın derinlikte anlatılır. En büyük grup STL'dir
  (kaplar, algoritmalar, iteratörler; Cilt I Kısım 23 başta genel bakış düzeyindeydi).
  BAKIM.md'deki türüyle bu bir derinlik farkıdır: kutu açılmaz, eksik ayrıntı ilgili cilde
  eklenir. Notlardaki anlatım standartla çelişiyorsa standart esas alınır. Tamamlandı
  (2026-12). Yapılanlar: Cilt I 0.6 koşullu derleme, 2.2 ilk değer vermeli `if`/`switch`,
  4.6 birden çok `return`, 4.7 yapısal bağlama, 8.8 diziye gösterici, 17.6 `final`, 17.11
  türemiş sınıfta kopyalama, 17.12 kalıtımla alınan kurucu işlevler, 18.4 ve 18.10 hata
  sınıfları ve `std::set_terminate`, 18.11 `assert`, 20.2, 22.2–22.4, Kısım 23'ün
  derinleştirilmesi (23.2, 23.8–23.28: kaplar, uyumlandırıcılar, algoritmalar,
  `std::string`, `std::pair`, `std::tuple`, `std::initializer_list`, `std::bitset`), 7.5
  `std::source_location`, 23.29 `<bit>` ve C++20'nin öteki küçük değişiklikleri (3.7,
  12.11, 14.5, 15.2, 16.6, 23.17), 26.9 biçimsiz giriş–çıkış, Kısım 32 çağrılabilir
  nesneler; Cilt II 2.3 *move-only* sınıflar, 2.9 `std::exchange`, 4.4 ve 4.7 diziler, 4.5
  paket açma desenleri, 4.12 çıkış iteratörü yazmak, 4.14 yapısal bağlamanın arayüzü, 4.15
  `template<auto>`, 4.16 şablonlarda `friend`, 4.17 `std::index_sequence`, 6.10 çoklu
  kalıtım, 8.6 görünümler, 11.2 komut satırı argümanları, 11.8 `std::bit_cast` ve
  `std::endian`, 12.7–12.9 lambdalar, 13.2 dinamik hata belirtimi, 13.6
  `std::nested_exception`, 14.2 *fast pimpl*, 14.9 fabrika fonksiyonları ve *Singleton*,
  14.10 *strong type*, 14.11 SOLID ilkeleri, 15.1–15.3, 15.8, 15.13–15.14 (*concurrency*),
  16.7 koşullu `explicit`, 18.5 sabit ifadede tanımsız davranış.
- [x] **Sonra yalnızca hocanın güncel programında olanlar.** Yer kararı (kullanıcı,
  2026-12-23): konular Cilt II'de kendi kısımlarına, *flat container*'lar yeni Cilt II
  Kısım 19'a yazılır. Yapılanlar (2026-12): 11.9 `std::expected` (11.4'te
  `std::optional`'ın aynı adlı fonksiyonları), 13.7 `std::stacktrace`, 18.6 `if consteval`
  ve `std::is_constant_evaluated`, 16.8 çok boyutlu `operator[]`, 11.10 `std::mdspan`,
  Kısım 19 `std::flat_map` ve `std::flat_set`; programdaki öteki konulardan 9.8 (*task*
  türü, *cooperative multitasking*), 14.12–14.16 (deyimler), 15.3 livelock. Kalan yok.
  Bunlar "derleyen (ders notlarında yok)" kaynağıyla yazılır ve README'deki provenans
  tablosuna eklenir.
- [x] **Yöntem.** Her yeni alt başlık notlardan çıkarılır, kod örnekleri derlenir ve
  `cpp-kitap` ölçütüyle panelden geçer (Sürüm 1.1'deki Cilt II 17.9 gibi).

---

## Aşama 4 — Okur tarafı

**Kapandı** (kullanıcı kararı, 2026-12-25). Yazılacak işlerin hepsi Sürüm 1.2 ve 1.3 ile
yayımlandı. Görünürlük maddesi sürer; web sürümü okur isterse yeniden açılır.

| Öncelik | İş | Not |
|---|---|---|
| Yüksek | Terim sözlüğünü PDF'e eklemek (iki dilli dizin) | Sözlük depodaydı ama kitapta yoktu. Okur çoğu zaman İngilizce terimle ("copy elision") arar. **Yapıldı (2026-12-24):** kitabın sonunda, iki yönlü "Terimler" bölümü |
| Yüksek | GitHub Issue formu | BAKIM.md'deki altı değişiklik türü açılır liste olarak; dosya yolu ya da başlık numarası alanı. **Yapıldı (2026-12-24):** `.github/ISSUE_TEMPLATE/bildirim.yml` |
| Orta | Karar ve başvuru tabloları | "Hangi kabı seçmeli?", "değer mi, referans mı, gösterici mi?", iteratör geçersizleşmesi, özel üye fonksiyonlar, tür çıkarımı. **Bitti, panelden geçti (2026-12-24):** dört yeni tablo ve kitabın sonunda "Başvuru Tabloları" listesi; özel üye fonksiyonların tablosu zaten vardı |
| Okur isterse | Web sürümü (MkDocs Material ya da mdBook, GitHub Pages) | Kendiliğinden başlanmaz (karar aşağıda). Her alt başlık zaten ayrı dosya; arama ve kalıcı adres gelir. Her sayfaya dosya yolunu dolduran "bu sayfada hata bildir" bağlantısı |
| Sonra | Diyagramlar | Değer kategorileri, `vptr` yerleşimi, `vector` kapasite büyümesi. **Bitti, panelden geçti (2026-12-25):** bunlara `std::shared_ptr` kontrol bloğu ve sanal kalıtım eklendi; beş şekil |
| Sürekli | Görünürlük | Türkçe C++ toplulukları ve LinkedIn'de duyuru; hocaya kitabı öğrencileriyle paylaşmak isteyip istemeyeceğini sormak |

**EPUB yapılmayacak, web sürümü okur isterse yapılacak** (kullanıcı kararı, 2026-12-25). C
ve C++ kitaplarının yayın biçimlerine bakıldı: ücretsiz kitaplarda yalnızca PDF sunmak
kabul gören bir yol, EPUB ise seyrek. Leanpub programlama kitaplarında yalnızca PDF'i
yeterli buluyor; sitedeki bütün kitaplarda indirenlerin %90'ından fazlası PDF'i,
%20'sinden azı EPUB'u almış. Uzun kod satırları da küçük ekranda bozuluyor. Web sürümünün
kazancı arama motorlarında bulunmak ve başlıklara bağlantı verebilmektir; kitap o zamana
kadar GitHub'da tarayıcıdan okunabilir.

**Kısım sonu soruları yapılmayacak** (kullanıcı kararı, 2026-12-25). Yaklaşık 200 soru
kitabı 60–90 sayfa uzatır ve her taramada yeniden denetlenmesi gerekirdi. Kitap bir
başvuru kitabıdır; konular zaten derlenerek denetlenen örneklerle anlatılıyor.

Atıfların kalıcılığı bu aşamada ele alınmadı; web sürümü yapılırsa ondan önce ele alınır.
Alt başlıklara numaradan bağımsız kimlikler vermek, araya başlık eklenince bir atfın var
olan ama yanlış bir başlığa gitmesini önler (BAKIM.md, "Numaralandırma").

---

## Aşama 5 — Tam denetim ve düzenli bakım

**Kapandı** (kullanıcı kararı, 2027-01-02). Kitap içerik olarak tamamlandı, Sürüm 1.4 ile
yayımlandı. "Kitap tamamlandıktan sonra" kuralı ve bakım takvimi yürürlükte kalır. Akıcılık ayrı
bir aşamadır; kapsamı kullanıcıyla konuşulmadan başlamaz.

### Bitirme planı

**Durum: tamamlandı (2027-01-02).** Sürüm 1.4 yayımlandı, aşağıdaki altı ölçüt sağlandı. Plan
2026-12-25'te onaylanmıştı (kullanıcı); Aşama 2'deki aylık ritmin yerini aldı.

**Amaç.** Kitabı içerik olarak tamamlamak (kullanıcının hedefi, 2026-12-25). Bunun için
kitabın tamamı bir kez, baştan ve eski sonuçlara güvenmeden denetlenir. Akıcılık bu planın
dışındadır; ayrı bir aşamadır.

#### Ne zaman bitmiş sayılır

1. 52 kısmın, iki ön metnin ve bütün geçişlerin check-list'inde işaretsiz madde kalmadı.
2. "Doğru" ya da "uygun" olmayan her madde düzeltildi ya da gerekçesiyle kapatıldı.
3. Bütün kod blokları sorunsuz; Cilt I'inkiler hem C++20 hem C++23 ile.
4. `kapsam.md`'deki 8 `yok` ve 10 `kısmen` satırı kullanıcı kararıyla kapandı.
5. Terim sözlüğü, başvuru tabloları ve ciltler arası atıflar bir bütün olarak denetlendi.
6. Son sürüm yayımlandı, PDF gözle kontrol edildi, açık okur bildirimi kalmadı.

**Sonuç (2027-01-02): hepsi sağlandı.** 4. ölçütte `kapsam.md`'de 2 `yok` ve 11 `kısmen` satır
duruyor; bunlar "bunların dışında yeni konu eklenmez" kararıyla (kullanıcı, 2026-12-25) olduğu
gibi kaldı.

Denetim, kitapta hiç hata kalmadığını kanıtlamaz. Her cümleye bakıldığını, neye dayanarak
"doğru" dendiğini ve kimin ikinci kez baktığını gösterir.

#### Check-list

`araclar/denetim_listesi.py` bir kısmın bütün cümlelerini, tablo satırlarını, kod bloklarını,
kutularını ve atıflarını listeler; neyin listeye gireceğini denetleyen seçmez.
Listeler `tarama/tam-denetim/cilt-N-kisim-NN.md` dosyalarında durur; içlerindeki test
kodlarını kod denetimi de derler. Betik işaretsiz madde kalan kısmı bitmiş saymaz. Bir cümle
sonradan değişirse yalnızca onun işareti düşer.

| Madde | Neye bakılır | Ne yazılır |
|---|---|---|
| Normatif cümle, tablo satırı | Bütün parçaları standartta var mı? Cilt I'deyse C++23'te de doğru mu? Kusur raporu değiştirmiş mi? | Standarttaki bölüm, sınanabiliyorsa test kodu, sonuç |
| Açıklama | Yanıltıyor mu? Okurun henüz görmediği bir kavramı bildiğini varsayıyor mu? | Uygun ya da sorun |
| Kod bloğu | Derleniyor mu, çıktısı metinle aynı mı, anlatılanı gösteriyor mu? | Uygun ya da sorun |
| Standart Notu | Sürüm ve önerge doğru mu? "Neden değişti" doğrulanabiliyor mu? | Önerge, sonuç |
| Atıf | Gösterilen başlık o konuyu gerçekten anlatıyor mu? | Uygun ya da sorun |
| Terim | Sözlüğe uyuyor mu, ilk geçtiği yerde tanıtılmış mı? | Uygun ya da sorun |

Akıcı olmayan yer görülürse dokunulmaz, listenin sonuna not edilir; akıcılık aşaması oradan
başlar.

#### Bir kısım nasıl biter

1. Liste çıkarılır ve bütün maddeler işaretlenir. Eski iddia tablosu bu sırada açılmaz.
2. Eski tabloyla karşılaştırılır; ayrılan her sonuç yeniden denetlenir.
3. **İkinci göz:** "doğru" denen iddiaların rastgele seçilmiş onda biri (en az on tanesi)
   ayrı bir oturumda, ilk sonuç gösterilmeden yeniden denetlenir. Bir hata çıkarsa o kısmın
   bütün "doğru"ları yeniden denetlenir.
4. Düzeltmeler yazılır ve panelden geçer; önemsiz olanlar panele gitmez (`CLAUDE.md`).
5. Kitaba işlenir. `son_kontrol` ve `DEGISIKLIKLER.md` güncellenir, denetimler çalıştırılır.
6. Kısım özetlenir ve denetimler temizse commit edilir; onay beklenmez (kullanıcı kararı,
   2026-12-25). Her kısım ayrı commit'tir; push kullanıcıdadır.

#### İki geçiş: önce işaretleme, sonra düzeltme

Panel hakem sınamasını bekledi, işaretleme beklemedi; sınama 2026-12-31'de geçti. Aynı iş iki kez
yapılmasın diye her kısım ikiye bölünür:

| Geçiş | Adımlar | Ne zaman | Commit |
|---|---|---|---|
| İşaretleme | 1–3: liste, karşılaştırma, ikinci göz | Şimdi, kitap sırasıyla | Kısım başına bir; kitap metni değişmez |
| Düzeltme | 4–6: metin, panel, kitaba işleme | Sınama geçtikten sonra, yine kitap sırasıyla | Kısım başına bir |

- İşaretlemede sorunlu maddeye yalnızca neyin yanlış olduğu ve dayanağı yazılır; yeni cümle
  yazılmaz. Cümle panelden hemen önce, öteki kısımların sonuçları da bilinirken yazılır.
- Düzeltilen cümlenin işareti düşer ve yalnızca o madde yeniden denetlenir. Bu, sınama daha
  erken yapılsaydı da gerekecekti; ek iş değildir.
- Sınama geçmezse yalnızca düzeltme geçişi bekler, işaretler geçerli kalır.
- Panel sınamadan önce çalıştırılmadı: o günkü üç hakem de Claude'du, sonucu yeni hakemlerle
  yinelemek gerekirdi.

#### Sıra

Kitabın kendi sırası izlenir: her kısım öncekilere dayanır ve okurun neyi bildiği ancak bu
sırayla görülür. Sayılar betiğindir (`denetim_listesi.py say`, 2026-12-25); toplam 8.332 madde.
"Öteki" sütunu atıf, başlık, şekil ve Standart Notu maddeleridir.

| Adım | Kapsam | Cümle | Tablo satırı | Kod bloğu | Öteki | Toplam | Durum |
|---|---|---|---|---|---|---|---|
| 0 | Hazırlık: betik, Cilt I'in C++23 denetimi, hakem sınaması | — | — | — | — | — | bitti: betik, C++23 denetimi ve hakem sınaması (geçti, 2026-12-31) |
| 1 | Deneme: Cilt II 17 | 155 | 2 | 19 | 37 | 213 | 17 düzeltildi (51 madde, 2027-01-01) |
| 2 | Cilt I 0–2 | 251 | 18 | 45 | 90 | 404 | 0–2 düzeltildi (48 madde, 2027-01-01) |
| 3 | Cilt I 3–6 | 208 | 4 | 42 | 99 | 353 | 3–6 düzeltildi (31 madde, 2026-12-31) |
| 4 | Cilt I 7–11 | 233 | 22 | 42 | 132 | 429 | 7–11 düzeltildi (41 madde, 2026-12-31) |
| 5 | Cilt I 12–14 | 278 | 6 | 49 | 124 | 457 | 12–14 düzeltildi (52 madde, 2027-01-01) |
| 6 | Cilt I 15–19 | 349 | 4 | 54 | 134 | 541 | 15–19 düzeltildi (30 madde, 2027-01-01) |
| 7 | Cilt I 20–22 | 150 | 0 | 34 | 69 | 253 | 20–22 düzeltildi (17 madde, 2027-01-01) |
| 8 | Cilt I 23 | 789 | 50 | 129 | 229 | 1.197 | 23 düzeltildi (37 madde, 2026-12-31) |
| 9 | Cilt I 24–27 | 202 | 4 | 35 | 75 | 316 | 24–27 düzeltildi (18 madde, 2026-12-31) |
| 10 | Cilt I 28–32 | 373 | 46 | 67 | 70 | 556 | 28–32 düzeltildi (23 madde, 2026-12-31); iddia tablosu hiç olmadı |
| 11 | Cilt II 1–3 | 360 | 38 | 48 | 89 | 535 | 1–3 düzeltildi (52 madde, 2027-01-01) |
| 12 | Cilt II 4–6 | 474 | 25 | 87 | 137 | 723 | 4–6 düzeltildi (55 madde, 2027-01-01) |
| 13 | Cilt II 7–10 | 322 | 54 | 53 | 96 | 525 | 7–10 düzeltildi (40 madde, 2027-01-01) |
| 14 | Cilt II 11–13 | 412 | 0 | 76 | 106 | 594 | 11–13 düzeltildi (24 madde, 2027-01-01) |
| 15 | Cilt II 14–15 | 550 | 33 | 83 | 129 | 795 | 14–15 düzeltildi (35 madde, 2027-01-01) |
| 16 | Cilt II 16 ve 18 | 198 | 6 | 35 | 61 | 300 | 16 ve 18 düzeltildi (30 madde, 2027-01-01) |
| 17 | Cilt II 19 | 38 | 5 | 6 | 11 | 60 | 19 düzeltildi (2 madde, 2027-01-01); iddia tablosu hiç olmadı |
| 18 | Kitap geneli: ön metinler, sözlük, başvuru tabloları, ciltler arası atıflar, `kapsam.md` | 29 | 19 | 0 | 33 | 81 | düzeltildi (2027-01-01): ön metinler ve cilt geçişleri 12, `kapsam.md` 60, sözlük 83, başvuru tabloları 17 bulgu |
| 19 | Son sürüm | — | — | — | — | — | yayımlandı: Sürüm 1.4 (2027-01-02, etiket `v1.4`, 506 sayfa); PDF gözle denetlendi, açık okur bildirimi yok |

Geçiş paragrafı, başına geldiği kısımla birlikte denetlenir; sayılar onu da içerir.

**Akış (kullanıcı kararı, 2026-12-25):** bir adım bitince commit edilir ve sonrakine geçilir.
Yalnızca kullanıcıya sorulacak bir şey varsa durulur; denemeden, Cilt I'den ve Cilt II'den
sonra kısa bir durum özeti verilir. Cilt I bitince ara sürüm sorulur.
**Denemenin sonucu (2026-12-25).** Üç denetçi, eski tabloyu görmeden 213 maddeyi işaretledi.

- Bilinen 15 sorunun 14'ü yeniden bulundu. 15.'yi (48. satır) denetçi aynı kaynakla inceledi,
  sorun saymadı; oturum onu "gerçekleme" olarak işledi.
- Eski tablonun "doğru" dediği bir yanlış bulundu: 17.4'te hiçbir şey yapmayan handler'ın
  sonucu sonsuz döngü değil, tanımsız davranıştır ([res.on.functions]/2.2).
- "Doğru" denen 103 iddianın hepsine ikinci kez bakıldı. Yanlış bilgi çıkmadı, altısında hafif
  eksik bulundu.
- Süre: işaretleme 8,5, ikinci göz 4, yeniden denetim 8 dakika (denetçiler aynı anda çalışınca).
- Düzeltme bekleyen 51 madde, sınamadan sonraki düzeltme geçişinde ele alınacak.

**Cilt I'in düzeltmeleri bitti (2027-01-01).** 297 maddenin hepsi kapandı; kısım başına bir commit var.

- Metin on panel çalışmasından geçti (24 tur), değişen maddeler bağımsız olarak yeniden denetlendi.
- İki çalışmanın son turunda Codex hakemi kullanım sınırına takıldı; kalan iki hakemle kapandı. Codex'in
  görmediği altı yer `duz-c1-son` çalışmasında üç hakemle yeniden okundu (2 tur, 2027-01-01): 8.3, 26.4
  ve 31.1'de üç küçük düzeltme çıktı, 24.3, 26.7 ve 30.1 değişmedi.
- Son çalışma (`duz-c1-ek`), kabul edilen dört küçük düzeltme uygulanmadan yanlışlıkla kapatıldı.
  Dördü kitaba editörün verdiği metinle elle işlendi ve sonra denetlendi.

**Cilt II'nin ve kitap genelinin düzeltmeleri bitti (2027-01-01).** 289 + 12 maddenin hepsi kapandı;
kısım başına bir commit var.

- Metin on iki panel çalışmasından geçti; değişen maddeler bağımsız denetçilerce yeniden okundu.
- Dört turda bir ya da iki hakem kullanım sınırına takıldı. Her çalışma, üç hakemin de katıldığı en az
  bir turla kapandı.
- İki terim kullanıcıya soruldu: kısıtlı çok biçimlilik (6.9) ders notlarındaki teknik için kullanılıyor;
  `{}` *format specifier*, `std::bind`'daki *placeholder* oldu.
- `kapsam.md`, sözlük ve başvuru tabloları aynı geçişte güncellendi.

**İşaretleme geçişinin sonucu (2026-12-25).** İki cildin 52 kısmı, ön metinleri ve cilt geçişleri
işaretlendi: 8.330 tekil maddenin 598'inde düzeltme gerekiyordu (Cilt I 297, Cilt II 289, ön metinler
12). 17'si yanlış cümle; ötekiler çoğunlukla söylenmeyen bir istisna, tanıtılmamış bir terim ya da
yanlış yere giden bir atıf.

- **Eski tabloyla karşılaştırma** (2. adım) çoğu kısımda commit'ten önce yapılmamıştı; sonradan 45
  kısım için birlikte yapıldı. 1.087 eski satırda 49 ayrılık çıktı: 15 çelişkinin hepsinde yeni
  denetim haklı, 9 yerde eski sorun duruyordu, 25 bulgu eski bir kararı etkiliyor.
- Karşılaştırmanın "doğru" bir iddiayı düşürdüğü üç kısımda (Cilt I 11, Cilt II 1 ve 18) kalan 220
  "doğru" yeniden denetlendi; 24 madde daha işaretlendi, çoğu hafif.
- **Sınırı:** Bu üç kısmın ikinci gözü temizdi. Onda birlik örnek ciddi yanlışları yakalamak içindir;
  başka kısımlarda da hafif eksikler kalmış olabilir.
- **Kitap geneli dosyalar:** `kapsam.md`, sözlük ve başvuru tabloları satır satır denetlendi
  (`tarama/kapsam-sozluk-denetimi.md`). `kapsam.md`'nin "anlatılıyor" dediği dokuz konu kitapta
  eksik ya da çok yetersiz çıktı. Bu dosyalar düzeltme geçişinin sonunda bir kerede güncellendi.
- Dokuz madde kullanıcı kararıyla kapatıldı: sekizinin tek dayanağı C++23'ten sonraki bir kusur
  raporuydu, biri (Cilt I 7.2) basitleştirme olarak kaldı.
  Yukarıdaki sayılar bu karardan sonrasınındır.
- Düzeltmeden önce kullanıcıya sorulacaklar `tarama/duzeltme-sorulari.md`'de toplandı ve
  2026-12-25'te karara bağlandı; yalnızca ara sürüm sorusu Cilt I bitince sorulacak.

#### Kararlar (kullanıcı, 2026-12-25)

| Konu | Karar |
|---|---|
| Aylık 8 kısımlık tarama | Durdu; yerini bu sıra aldı |
| Eski panel kararları | Gerekçesi ortadan kalkan 11 satır (15 madde) geri alındı; "bu kadarı yeterli mi" sorulan on satırdan dokuzu düzeltilecek; `tarama/duzeltme-sorulari.md`, 2 |
| Kitabın kendi hakkındaki sözleri | "Cilt II'de geri alınmaz" sözü kalır, onu bozan I 12.6 ve 12.7 düzeltilir; öteki üç söz yumuşatılır; `tarama/duzeltme-sorulari.md`, 4 |
| Terimler | İki karşılığı olan kavramlarda tek karşılık kalır (ör. tutamaç, indis, son ek); İngilizcesi verilmeyen terimler tanıtılır; `tarama/duzeltme-sorulari.md`, 5 |
| Yeni konu | Eklenmez. Denetimin bulduğu eksikler soruldu: kurs programındaki on bir konu (ör. `operator>>`, `std::shared_future`) var olan bölümlere kısaca eklenir, ötekiler (ör. 17.1'de hizalı `new`) bir iki cümleyle giderilir; `tarama/duzeltme-sorulari.md`, 3 |
| Cilt I örnekleri | C++23 ile de derlenir. 8.6 düzeltilene kadar (4. adım) o blok yalnızca uyarı verir |
| Kurs programları | Otomatik iş kurulmaz, ayda bir elle bakılır |
| Ara sürüm | Yalnızca Cilt I bitince sorulur; onun dışında tek sürüm en sonda |

Check-list'in kuralları `BAKIM.md`, "Doğruluk taraması"nda, denetçinin yönergesi
`tarama/denetim-yonergesi.md`'dedir.

#### Kitap tamamlandıktan sonra

Kitaba yalnızca üç durumda dokunulur: okur bildirimi gelirse; yeni bir kusur raporuyla
kitaptaki bir cümle derlenen kodla çelişir duruma gelirse; hocanın programı yeni bir standardı
kapsarsa (kullanıcı kararıyla). Akıcılık aşaması bundan bağımsızdır.

### Bakım takvimi

| Ne zaman | Ne |
|---|---|
| Her değişiklikte | `python3 araclar/derle.py --kati`; ilgili kod örneklerinin derlenmesi; değişen dosyaya atıf yapan yerlerin okunması; esaslı metinler için panel |
| Ayda bir | Okur bildirimleri; hocanın `KURS_PROGRAMLARI` deposundaki iki programın elle takibi |
| Her sürümde | Sürüm satırı, DEGISIKLIKLER.md, `vX.Y` etiketi, PDF'li GitHub Release, Leanpub yüklemesi, tanıtım metinlerindeki sayıların eşleşmesi, PDF'in gözle kontrolü |
| Üç ayda bir | Kapsam tablosu, kaynak bağlantıları, panelin modelleri (`./panel.sh preflight`) |

---

## Akıcılık gözlemi

Tarama, doğru ama akıcı olmayan anlatıma dokunmaz. Kitabın akıcılığı Aşama 5'ten sonra ayrı bir
aşama olarak yeniden gözlenir; adı ve kapsamı başlarken kararlaştırılır. Geçiş belgesi
`ASAMA-6-GECIS.md`'dir ("Aşama 6" geçici addır).

Tam denetimin check-list'lerinde akıcılık için tek kayıt var (Cilt II 9.2); aşama hazır bir
listeyle değil, kendi okumasıyla başlar.

---

## Çalışma ilkeleri

- Kitabın kuralları BAKIM.md'dedir; bu dosya yalnızca sırayı ve kapsamı tutar.
- Standart ufku değişmez: Cilt I C++20, Cilt II C++23. Kusur raporlarının kuralı BAKIM.md,
  "Standart ufku"nda.
- Panele yalnızca esaslı metin gider; tek kelimelik düzeltmeler, tablo satırları ve tarih
  alanları gitmez.
- Panel brief'lerindeki alıntılar güncel tutulur; eski bir alıntı hakemleri yanlış bulguya
  götürür.
- Uzunluk sınırları cömert konur; onaylanan eklemeler metni uzatır.
