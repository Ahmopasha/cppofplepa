# Aşama 5'e geçiş

**Aşama 5 2027-01-02'de kapandı** (kullanıcı kararı). Bu belge aşamanın kaydı olarak durur;
bakım takvimi `YOL_HARITASI.md`, "Aşama 5"tedir.

cppofplepa kitap bakımı, Aşama 5 (Tam denetim ve düzenli bakım) başlangıcı. Önce `CLAUDE.md`,
`BAKIM.md`, `YOL_HARITASI.md` ("Aşama 2", "Aşama 5" ve "Akıcılık gözlemi") ve proje
belleğini oku (`MEMORY.md`; özellikle cppofplepa-panel-akisi, cppofplepa-tarama-kapsami,
ai-panel-model-guncelleme, iletisim-dili-turkce).

Bu sohbette yapılacaklar (kullanıcı, 2026-12-25):

1. Hakem programlarının sınanması (31 Aralık'ta, kullanıcı haber verince)
2. Doğruluk taraması (2026-12-25'ten beri: kitabın tam denetimi, bitirme planı)
3. Akıcılık gözden geçirmesi (ayrı bir aşama; adı ve kapsamı başlarken kararlaştırılır)
4. Aşama 5'in öteki düzenli işleri

**Onayın sınırı.** Kullanıcı bu işleri yeni bir sohbette yapmak istediğini söyledi. Bu,
başlama onayıdır. Akıcılık işinin kapsamı ve bilgisayara program kurulması ayrıca sorulur.

## İlk adım

1. `git status` ve `git log` ile aşağıdaki durumun hâlâ geçerli olduğunu, GitHub
   Actions'taki son işlerin geçtiğini denetle. Geçmediyse önce onu bildir.
2. **1. iş kullanıcının haberini bekler** (kullanıcı kararı, 2026-12-25; öngörülen tarih
   31 Aralık 2026). O zamana kadar 2. işin panel gerektirmeyen kısmı (iddia tablosu,
   kaynak, test kodu) ya da 3. işin kapsam konuşması yapılabilir.
3. "Kullanıcının vereceği kararlar"da açık kalanları sor.

Önerilen sıra: 1 → 4'teki küçük kurulum → 2 → 3. Tarama ve akıcılık metinleri panele
gider; panelin sağlam olduğu önce görülmeli. Bir kısmın doğruluğu akıcılığından önce ele
alınır: yanlış çıkacak bir cümleyi akıcı yapmak boşa emektir.

## Durum (2026-12-25)

> **Güncelleme (2027-01-02):** kitabın tam denetimi bitti ve Sürüm 1.4 yayımlandı (`f4a7ba6`,
> etiket `v1.4`, 506 sayfa). LinkedIn duyurusu 4 Ocak 2027'ye zamanlandı. Sıradaki iş akıcılık
> gözden geçirmesi: `ASAMA-6-GECIS.md`. Aşağıdakiler aşamanın başındaki durumdur.

- **Aşama 4 kapandı**, Sürüm 1.3 yayında (`1898b86`, etiket `v1.3`, 484 sayfa). Son commit
  `d8585f2`; push edildi, GitHub'daki denetimler geçti. Aşamanın kaydı `ASAMA-4-GECIS.md`.
- **Kitap:** 52 kısım, 492 dosya, kod blokları dışında yaklaşık 84.000 sözcük.
- **Okur bildirimi yok:** GitHub'da açılmış issue bulunmuyor.
- **Kurs programları değişmedi:** iki dosyanın son commit'i `kapsam.md`'dekiyle aynı
  (`b77c888`, `093000c`).
- `DEGISIKLIKLER.md`'de "Yayımlanmamış" başlığı yok; ilk değişiklikle en üste açılır.

## 1. Hakem programlarının sınanması

**Sonuç (2026-12-31): geçti.** Gemini, Codex (`gpt-6.3-astra`) ve Kimi cevap verdi; 200 testin
hepsi geçti (agy 1.6.7, claude 2.1.357, codex 0.180.0, kimi 2.9.0). Panelin asıl hakemleri
(Gemini, Codex, Claude) döndü. Aşağıdaki bölüm sınamadan önceki kayıttır.

**Tarih:** 31 Aralık 2026; kullanıcı o gün haber verecek, haber gelmeden başlanmaz
(kullanıcı kararı, 2026-12-25). Zamanlanmış görev (`cppofplepa-asama3-bitir`) aynı gün
kapatıldı; metni eskidir, yeniden açılmaz.

**Kotalar (kullanıcının bildirdiği, 2026-12-25):** Gemini açık. Codex 27 Aralık 05.23'e
kadar dolu. Kimi ve Kimi Code ücretsiz düzeyde, kotaları açık; ücretli düzeye geçiş maaş
gününe bağlı. Kimi'nin ayarlı modelinin (`k3.1-pro`) ücretsiz düzeyde çalışıp çalışmadığı
denenmedi.

**Geçici hakemler:** `config.yaml`'daki `bitis` 31 Aralık 00.00'a alındı (kullanıcı kararı,
2026-12-25); o andan sonra Gemini ve Codex kendiliğinden döner. Panel sınamayı bekler. Daha
önce gerekirse kullanıcıya sorulur: o zamana kadar üç hakemin üçü de Claude'dur.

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

## 2. Tam denetim (bitirme planı)

Kullanıcı 2026-12-25'te onayladı. Ölçütler, check-list'in kuralları, kısım başına düzen ve
sıra `YOL_HARITASI.md`, "Aşama 5"te; burada yinelenmiyor. Aylık sekiz kısımlık tarama durdu.
Kısım 17'nin iddia tablosu (`tarama/2026-12/cilt-2-kisim-17.md`) denemede karşılaştırma için
kullanılacak.

## 3. Akıcılık gözden geçirmesi

**Verilmiş kararlar:** ayrı bir aşamadır; tarama akıcılığa dokunmaz (kullanıcı,
2026-11-01). Adı ve kapsamı başlarken kararlaştırılır. Kitabı baştan yazmak hiç
kararlaştırılmadı.

**Bu aşamaya bırakılmış tek kayıt:** Cilt II 9.2'de "Bunun bir sonucu" cümlesinin neye
gönderme yaptığı belirsiz (`tarama/2026-11/cilt-2-kisim-09.md`, "Açık kalan").

Başlarken kullanıcıya sorulacaklar ve öneriler (hiçbiri karar değildir):

| Soru | Öneri |
|---|---|
| Adı | "Aşama 6 — Akıcılık"; bitirme planından sonra |
| Ne düzeltilir? | Yalnızca okuru durduran yer: belirsiz gönderme, iç içe uzun cümle, kopuk geçiş, çeviri kokan ifade. Akıcı metne dokunulmaz |
| Ne değişmez? | Teknik iddialar, kod, terimler, başlık numaraları; hocanın anlatım sırası |
| Nereden başlanır? | Tek kısımlık bir deneme: Cilt II Kısım 9 (kayıtlı sorun orada). Önce/sonra örnekleri görülür, kapsam ondan sonra kesinleşir |
| Panel | Yeniden yazılan metin esaslı değişikliktir, panele gider. `cpp-kitap` ölçütü üslup bulgularını yalnızca "minor" sayar; akıcılık için brief'e ayrı başarısızlık ölçütü yazmak gerekebilir. Ölçüt dosyası kullanıcı onayı olmadan değiştirilmez |
| `son_kontrol` | Yalnızca akıcılık için değişen dosyada güncellenmez; alan içerik denetiminin tarihidir |

## 4. Aşama 5'in öteki işleri

| Ne zaman | İş | Bugünkü durum |
|---|---|---|
| Ayda bir | Okur bildirimleri (GitHub issue'ları) | Bildirim yok |
| Ayda bir | Hocanın iki kurs programının takibi | 2026-12-25'te elle bakıldı, değişmemiş. Otomatik iş kurulmayacak (kullanıcı kararı, 2026-12-25) |
| Üç ayda bir | Kapsam tablosu, kaynak bağlantıları, panelin modelleri | İlk sefer Mart 2027 |
| Her sürümde | `BAKIM.md`, "Sürüm yayımlamak" | Yayındaki sürüm 1.4 (2027-01-02) |
| Araçlara dokununca | `actions/upload-artifact` (`kod-denetimi.yml`) | Yapıldı: `v7`'ye geçildi, GitHub'da çalıştı (2027-01-01) |
| Sürekli | Duyurular; hocaya kitabı öğrencileriyle paylaşmayı sormak | Kullanıcı yapar |

## Kullanıcının vereceği kararlar

1. **Zamanlanmış görev:** karar verildi (2026-12-25), görev kapatıldı.
2. **Kurs programlarının takibi:** karar verildi (2026-12-25), ayda bir elle bakılır.
3. **Akıcılık aşamasının adı ve kapsamı:** 3. bölümdeki tablo.

## Kurallar ve teknik notlar

`ASAMA-4-GECIS.md`'nin "Kurallar" ve "Teknik notlar" bölümleri aynen geçerli; burada
yinelenmiyor. En sık gerekenler:

- Kullanıcıya yazılan her metin Türkçe. Push kullanıcıda; commit için onay
  beklenmez (kullanıcı kararı, 2026-12-25).
- **Commit'ten önce:** `python3 araclar/derle.py --kati --kod`,
  `python3 -m unittest discover -s araclar/testler` ve `git diff --check` temiz.
- **Dur ve sor:** editörün önerisinden ayrılma, kitap geneli karar, birincil kaynaktan
  doğrulanamayan iddia, kritik kayıt, önceki bir kararın geri alınması.
- **Bağımsız gözden geçirme:** metni yazan oturum aynı metni kendisi gözden geçirmiş
  sayılmaz.
- Tek iş için ara sürüm çıkarılmaz (kullanıcı kararı, 2026-12-24). Yayından önce neyin
  dışarıda kaldığı kullanıcıya açıkça söylenir.
