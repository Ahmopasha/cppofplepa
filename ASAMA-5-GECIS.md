# Aşama 5'e geçiş

cppofplepa kitap bakımı, Aşama 5 (Düzenli bakım takvimi) başlangıcı. Önce `CLAUDE.md`,
`BAKIM.md`, `YOL_HARITASI.md` ("Aşama 2", "Aşama 5" ve "Akıcılık gözlemi") ve proje
belleğini oku (`MEMORY.md`; özellikle cppofplepa-panel-akisi, cppofplepa-tarama-kapsami,
ai-panel-model-guncelleme, iletisim-dili-turkce).

Bu sohbette yapılacaklar (kullanıcı, 2026-12-25):

1. Hakem programlarının sınanması (27 Aralık 05.40'tan sonra)
2. Aylık doğruluk taraması (Aşama 5'in aylık işi)
3. Akıcılık gözden geçirmesi (ayrı bir aşama; adı ve kapsamı başlarken kararlaştırılır)
4. Aşama 5'in öteki düzenli işleri

**Onayın sınırı.** Kullanıcı bu işleri yeni bir sohbette yapmak istediğini söyledi. Bu,
başlama onayıdır. Akıcılık işinin kapsamı, bilgisayara program kurulması ve commit'ler
ayrıca sorulur.

## İlk adım

1. `git status` ve `git log` ile aşağıdaki durumun hâlâ geçerli olduğunu, GitHub
   Actions'taki son işlerin geçtiğini denetle. Geçmediyse önce onu bildir.
2. Tarihe bak. **27 Aralık 2026 05.40'tan önceyse** 1. iş başlayamaz (Gemini ve Codex
   kotaları dolu). O zamana kadar 2. işin panel gerektirmeyen kısmı (iddia tablosu,
   kaynak, test kodu) ya da 3. işin kapsam konuşması yapılabilir.
3. "Kullanıcının vereceği kararlar"ın ilkini sor (zamanlanmış görev).

Önerilen sıra: 1 → 4'teki küçük kurulum → 2 → 3. Tarama ve akıcılık metinleri panele
gider; panelin sağlam olduğu önce görülmeli. Bir kısmın doğruluğu akıcılığından önce ele
alınır: yanlış çıkacak bir cümleyi akıcı yapmak boşa emektir.

## Durum (2026-12-25)

- **Aşama 4 kapandı**, Sürüm 1.3 yayında (`1898b86`, etiket `v1.3`, 484 sayfa). Son commit
  `d8585f2`; push edildi, GitHub'daki denetimler geçti. Aşamanın kaydı `ASAMA-4-GECIS.md`.
- **Kitap:** 52 kısım, 492 dosya, kod blokları dışında yaklaşık 84.000 sözcük.
- **Okur bildirimi yok:** GitHub'da açılmış issue bulunmuyor.
- **Kurs programları değişmedi:** iki dosyanın son commit'i `kapsam.md`'dekiyle aynı
  (`b77c888`, `093000c`).
- `DEGISIKLIKLER.md`'de "Yayımlanmamış" başlığı yok; ilk değişiklikle en üste açılır.

## 1. Hakem programlarının sınanması

**Zamanlanmış görev:** `cppofplepa-asama3-bitir`, 27 Aralık 05.40'ta kendi oturumunda
çalışacak biçimde açık. Metnindeki 1–5. adımlar eskidir (o işler `0915ebf` ve `47e9566`
ile bitti); bellekteki cppofplepa-cpp23-ikinci-grup notu yalnızca sınamanın yapılmasını
söylüyor. Kapatılmadan saati geçtiyse önce o oturumun sonucuna bak; sınama yapılmışsa
yineleme (kota harcar).

Adımlar:

1. `cd ~/ai-panel && ./panel.sh preflight`. Beklenen: `gemini` ve `openai` listede,
   "Gecici hakemler etkin" satırı yok. `gpt-6.3-astra` için "desteklenmiyor" derse dur
   ve kullanıcıya sor; eski modele (`gpt-6.2-astra`) kendin dönme.
2. `./panel.sh dogrula` (arka planda; kota harcar). Hakem programlarının kurulu
   sürümlerinde yalıtımı sınar. 25 Aralık'ta kurulu olanlar: agy 1.6.3, claude 2.1.357,
   codex 0.180.0, kimi 2.11.0. Kimi 24 Aralık'ta preflight'ta hata vermişti ("Prompt turn
   ended with reason: failed"; nedeni bilinmiyor).
3. Bir test kalırsa düzeltmeye kalkışma, çıktısını bildir. Kota hatasında yineleme.
4. Geçerse: `~/ai-panel/CLAUDE.md`'deki "henüz doğrulanmadı" notunu düzelt,
   `config.yaml`'daki süresi dolan `gecici_hakemler` bloğunu kaldır, yalnızca bu
   dosyalarla yerel commit yap. O depodaki izlenmeyen `DAGITIM-YOL-HARITASI.md` ve
   `calismalar/_yardimci/` bu işin parçası değildir; dokunma.
5. Bellekte biten notları sil: ai-panel-gecici-hakemler, ai-panel-model-guncelleme,
   cppofplepa-cpp23-ikinci-grup (`MEMORY.md` satırlarıyla).

## 2. Aylık doğruluk taraması

Kural `YOL_HARITASI.md`, "Aşama 2": her ay `son_kontrol`'ü en eski olan yaklaşık 8 kısım.
Önceki tur 2026-12-02'de bitti. `son_kontrol`'ü `2026-10` olan 56 dosyanın hepsi şu dokuz
kısımda; bu yüzden ilk tur için dokuzu birden öneriliyor (Ekim turundaki sırayla):

| Kısım | Dosya | Ekim'den kalan | Önceki tablo (`tarama/2026-10/`) |
|---|---|---|---|
| Cilt II 17 — Nesne Ömrü ve Bellek Yönetimi | 10 | 5 | `cilt-2-kisim-17.md` |
| Cilt II 1 — Değer Kategorileri ve Referans Semantiği | 18 | 14 | `cilt-2-kisim-01.md` |
| Cilt I 8 — Referanslar | 10 | 8 | `cilt-1-kisim-08.md` |
| Cilt II 2 — Taşıma Semantiği ve Bildirim Kuralları | 10 | 6 | `cilt-2-kisim-02.md` |
| Cilt II 3 — Kopyalama Eliminasyonu | 8 | 8 | `cilt-2-kisim-03.md` |
| Cilt I 6 — Sabitler | 7 | 6 | `cilt-1-kisim-06.md` |
| Cilt II 18 — Derleme Zamanı Hesaplamanın Evrimi | 7 | 5 | `cilt-2-kisim-18.md` |
| Cilt II 8 — Ranges ve Views | 12 | 2 | `cilt-2-kisim-08.md` |
| Cilt I 27 — *Concurrency*'ye Giriş | 5 | 2 | `cilt-1-kisim-27.md` |

Kısım başına düzen (önceki turdaki gibi):

1. Normatif iddialar tabloya dökülür: iddia, standarttaki bölüm, test kodu, sonuç. Yeni
   dosya `tarama/<yıl-ay>/cilt-N-kisim-NN.md`. Önceki tablo başlangıç noktasıdır, kanıt
   yerine geçmez.
2. Özellikle bakılacaklar (öneri): önceki taramadan sonra değişen metin (`git log -p`), o
   zamandan beri kabul edilen kusur raporları, tabloya girmemiş iddialar.
3. Düzeltmeler panelden geçer (`cpp-kitap` ölçütü). Anlatım yalnızca üç durumda
   düzeltilir: açıklamasız kavram, tanıtılmamış terim, anlatılanı göstermeyen örnek.
4. Taranan dosyaların `son_kontrol`'ü değişmeseler de güncellenir; `DEGISIKLIKLER.md`
   yazılır, denetimler çalıştırılır.
5. Tur kararları gerekçeleriyle özetlenir; commit ve sonraki kısım kullanıcı onayını
   bekler. Her kısım ayrı commit'tir.

## 3. Akıcılık gözden geçirmesi

**Verilmiş kararlar:** ayrı bir aşamadır; tarama akıcılığa dokunmaz (kullanıcı,
2026-11-01). Adı ve kapsamı başlarken kararlaştırılır. Kitabı baştan yazmak hiç
kararlaştırılmadı.

**Bu aşamaya bırakılmış tek kayıt:** Cilt II 9.2'de "Bunun bir sonucu" cümlesinin neye
gönderme yaptığı belirsiz (`tarama/2026-11/cilt-2-kisim-09.md`, "Açık kalan").

Başlarken kullanıcıya sorulacaklar ve öneriler (hiçbiri karar değildir):

| Soru | Öneri |
|---|---|
| Adı | "Aşama 6 — Akıcılık"; Aşama 5 süreklidir, bitmesi beklenmez |
| Ne düzeltilir? | Yalnızca okuru durduran yer: belirsiz gönderme, iç içe uzun cümle, kopuk geçiş, çeviri kokan ifade. Akıcı metne dokunulmaz |
| Ne değişmez? | Teknik iddialar, kod, terimler, başlık numaraları; hocanın anlatım sırası |
| Nereden başlanır? | Tek kısımlık bir deneme: Cilt II Kısım 9 (kayıtlı sorun orada). Önce/sonra örnekleri görülür, kapsam ondan sonra kesinleşir |
| Panel | Yeniden yazılan metin esaslı değişikliktir, panele gider. `cpp-kitap` ölçütü üslup bulgularını yalnızca "minor" sayar; akıcılık için brief'e ayrı başarısızlık ölçütü yazmak gerekebilir. Ölçüt dosyası kullanıcı onayı olmadan değiştirilmez |
| `son_kontrol` | Yalnızca akıcılık için değişen dosyada güncellenmez; alan içerik denetiminin tarihidir |

## 4. Aşama 5'in öteki işleri

| Ne zaman | İş | Bugünkü durum |
|---|---|---|
| Ayda bir | Okur bildirimleri (GitHub issue'ları) | Bildirim yok |
| Ayda bir | Hocanın iki kurs programının takibi | 2026-12-25'te elle bakıldı, değişmemiş. Yol haritasındaki "değiştiğinde issue açan zamanlanmış iş" **kurulmadı** (karar bekliyor) |
| Üç ayda bir | Kapsam tablosu, kaynak bağlantıları, panelin modelleri | İlk sefer Mart 2027 |
| Her sürümde | `BAKIM.md`, "Sürüm yayımlamak" | Yayındaki sürüm 1.3 |
| Araçlara dokununca | `actions/upload-artifact@v4` (`kod-denetimi.yml`) | GitHub, eski Node.js sürümü için uyarıyor; denetim çalışıyor |
| Sürekli | Duyurular; hocaya kitabı öğrencileriyle paylaşmayı sormak | Kullanıcı yapar |

## Kullanıcının vereceği kararlar

1. **Zamanlanmış görev:** sınama bu sohbette yapılacaksa 27 Aralık görevi kapatılsın mı?
   Öneri: kapatılsın; metni eski, iki oturum aynı kotayı harcamasın. Açık kalırsa sınamayı
   o yapar, bu sohbet sonucunu devralır.
2. **Kurs programlarının takibi:** otomatik iş kurulsun mu? Öneri: aylık taramanın başında
   elle bakmak yeterli (iki dosya, son değişiklik Eylül 2026); o zaman yol haritasındaki
   satır buna göre düzeltilir.
3. **Akıcılık aşamasının adı ve kapsamı:** 3. bölümdeki tablo.

## Kurallar ve teknik notlar

`ASAMA-4-GECIS.md`'nin "Kurallar" ve "Teknik notlar" bölümleri aynen geçerli; burada
yinelenmiyor. En sık gerekenler:

- Kullanıcıya yazılan her metin Türkçe. Push kullanıcıda; commit her iş için onayıyla.
- **Commit'ten önce:** `python3 araclar/derle.py --kati --kod`,
  `python3 -m unittest discover -s araclar/testler` ve `git diff --check` temiz.
- **Dur ve sor:** editörün önerisinden ayrılma, kitap geneli karar, birincil kaynaktan
  doğrulanamayan iddia, kritik kayıt, önceki bir kararın geri alınması.
- **Bağımsız gözden geçirme:** metni yazan oturum aynı metni kendisi gözden geçirmiş
  sayılmaz.
- Tek iş için ara sürüm çıkarılmaz (kullanıcı kararı, 2026-12-24). Yayından önce neyin
  dışarıda kaldığı kullanıcıya açıkça söylenir.
