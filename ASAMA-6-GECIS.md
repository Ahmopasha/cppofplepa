# Aşama 6'ya geçiş

cppofplepa kitap bakımı: akıcılık gözden geçirmesi ve düzenli bakım. "Aşama 6" geçici bir
addır; adı ve kapsamı kullanıcı kararlaştırır. Önce `CLAUDE.md`, `BAKIM.md`,
`YOL_HARITASI.md` ("Aşama 5" ve "Akıcılık gözlemi") ve proje belleğini oku (`MEMORY.md`;
özellikle cppofplepa-tarama-kapsami, cppofplepa-panel-akisi, cppofplepa-ci-sonucu,
iletisim-dili-turkce).

**Onayın sınırı.** Kullanıcı sıradaki adımları yeni bir sohbette sürdürmek istediğini söyledi
(2027-01-02). Bu, sohbete başlama onayıdır. Akıcılığın kapsamı konuşulup onaylanmadan kitap
metnine dokunulmaz.

## İlk adım

1. `git status` ve `git log` ile "Durum" bölümünün hâlâ geçerli olduğunu, GitHub Actions'taki
   son işlerin geçtiğini denetle. Geçmediyse önce onu bildir.
2. Açık okur bildirimi var mı bak (GitHub issue'ları). Varsa akıcılıktan önce o ele alınır.
3. "Akıcılık: kullanıcıya sorulacaklar" tablosunu kullanıcıyla konuş. Öneriler karar değildir.
4. Kapsam onaylanınca tek kısımlık denemeyle başla; sonucu göstermeden sonrakine geçme.

## Yapılacaklar listesi

**Bitti**

- [x] Tam denetim: 8.330 madde; 598'i düzeltildi ya da gerekçesiyle kapatıldı.
- [x] Sürüm 1.4: GitHub Release ve Leanpub.
- [x] 1.1 sürümünün GitHub sayfasına yeni sürüme yönlendiren not.
- [x] LinkedIn duyurusu: 4 Ocak 2027 Pazartesi 08.00'e zamanlandı (kullanıcı).
- [x] Aşama 5 kapandı (kullanıcı kararı, 2027-01-02).

**Sırada**

- [ ] Akıcılık gözden geçirmesi: kapsamını konuşmak, sonra deneme (Cilt II Kısım 9).

**Kullanıcıda, isteğe bağlı**

- [ ] Necati Ergin'e kitabı öğrencileriyle paylaşmak isteyip istemeyeceğini sormak.

**Düzenli bakım** (kendiliğinden başlamaz, kullanıcı haber verir)

| Ne zaman | İş | Bugünkü durum |
|---|---|---|
| Ayda bir | Okur bildirimleri | 2027-01-02'de açık bildirim yok |
| Ayda bir | Hocanın iki kurs programı | 2027-01-02'de bakıldı, değişmemiş (`b77c888`, `093000c`) |
| Üç ayda bir | Kapsam tablosu, kaynak bağlantıları, panelin modelleri | İlk sefer Mart 2027 |
| Her sürümde | `BAKIM.md`, "Sürüm yayımlamak" | Yayındaki sürüm 1.4 |

## Durum (2027-01-02)

- **Yayında:** Sürüm 1.4 (`f4a7ba6`, etiket `v1.4`, 506 sayfa). GitHub'daki PDF yerel dosyayla
  birebir aynı; Leanpub'da tanıtım ve içindekiler denetlendi, oradaki PDF buradan görülemiyor.
- **Son push:** `5169de3`; GitHub'daki denetimler geçti. Bu belgenin commit'i push bekliyor
  olabilir.
- **Kitap:** 52 kısım, 412 alt başlık, 508 terim, 57 Standart Notu kutusu; kod blokları
  dışında yaklaşık 92.000 sözcük (Cilt I 50.000, Cilt II 42.000; tablolar dahil).
- **Denetimler:** 1602 kod bloğunda sorun yok; 53 check-list'in hepsi kapalı.
- **Panel:** asıl hakemler (Gemini, Codex, Claude) görevde, en az iki hakem şart. Kimi kapalı;
  yalnızca istenirse son sınav hakemi olarak açılır. Aşama 5'te Codex ve Gemini ara ara
  kullanım sınırına takıldı.
- `DEGISIKLIKLER.md`'de "Yayımlanmamış" başlığı yok; ilk değişiklikle en üste açılır.

## Kitaba ne zaman dokunulur?

Akıcılık aşaması dışında yalnızca üç durumda (`YOL_HARITASI.md`, "Kitap tamamlandıktan
sonra"): okur bildirimi gelirse; yeni bir kusur raporuyla kitaptaki bir cümle derlenen kodla
çelişir duruma gelirse; hocanın programı yeni bir standardı kapsarsa (kullanıcı kararıyla).
Yeni konu eklenmez.

## Akıcılık gözden geçirmesi

**Verilmiş kararlar.** Ayrı bir aşamadır; doğruluk taraması akıcılığa dokunmadı (kullanıcı,
2026-11-01). Adı ve kapsamı başlarken kararlaştırılır. Kitabı baştan yazmak hiç
kararlaştırılmadı.

**Hazır bir liste yok.** Tam denetimde akıcı olmayan yerler check-list'lerin "Akıcılık
notları" bölümüne yazılacaktı; 53 listede tek kayıt var. Bu, kitabın geri kalanının akıcı
olduğunu göstermez: denetçiler doğruluğa bakıyordu. Aşama kendi okumasıyla başlamalı.

**Tek kayıt:** Cilt II 9.2'deki "Bunun bir sonucu, *coroutine* olup olmamanın arayüzden
görünmemesidir" cümlesi. "Bunun" araya giren `co_yield` paragrafına bağlanıyor; neyi
gösterdiği belirsiz (`tarama/tam-denetim/cilt-2-kisim-09.md`).

### Akıcılık: kullanıcıya sorulacaklar

| Soru | Öneri (karar değil) |
|---|---|
| Adı | "Aşama 6 — Akıcılık" |
| Ne düzeltilir? | Yalnızca okuru durduran yer: belirsiz gönderme, iç içe uzun cümle, kopuk geçiş, çeviri kokan ifade. Akıcı metne dokunulmaz |
| Ne değişmez? | Teknik iddialar, kod, terimler, başlıklar ve numaraları, hocanın anlatım sırası |
| Nereden başlanır? | Tek kısımlık deneme: Cilt II Kısım 9 (9 dosya, yaklaşık 1.900 sözcük; tek kayıt da orada). Önce/sonra örnekleri görülür, kapsam ondan sonra kesinleşir |
| Kim bulur? | Metni düzeltmeyecek iki bağımsız denetçi, birbirinin sonucunu görmeden; her bulgu alıntı ve "okur burada neden durur" gerekçesiyle |
| Kitabın ne kadarı? | Denemede bulunan yerlerin sayısına göre: bütün kitap ya da yalnızca en çok okunan kısımlar |
| Panel | Yeniden yazılan metin esaslı değişikliktir, panele gider. `cpp-kitap` ölçütü üslup bulgularını "minor" sayar; brief'e akıcılık için ayrı başarısızlık ölçütü yazmak gerekebilir. Ölçüt dosyası kullanıcı onayı olmadan değişmez |
| `son_kontrol` | Yalnızca akıcılık için değişen dosyada güncellenmez; alan içerik denetiminin tarihidir |
| Sürüm | Aşama bitince tek sürüm; ara sürüm çıkarılmaz |

### Düzeltirken

- **Anlam kaymasın.** Cümleler tam denetimden geçti; yeniden yazılan cümle yeni bir iddiadır.
  Değişen cümlenin check-list'teki işareti düşer: `python3 araclar/denetim_listesi.py cikar II-9`
  ile liste yenilenir, düşen maddeler metni yazmayan bir denetçiyle yeniden işaretlenir,
  `python3 araclar/denetim_listesi.py denetle --kati` 53/53 vermelidir.
- **Koşullar düşmesin.** "Çoğunlukla", "C++20'den itibaren", "bu örnekte" gibi sözcükler uzun
  cümleyi kısaltırken ilk giden, ama doğruluğu taşıyan sözcüklerdir.
- **Atıf ve terim yerleri.** Bir terim ilk geçtiği yerde tanıtılır; cümle taşınırsa sözlükteki
  "tanıtıldığı yer" de denetlenir.
- **Her kısım ayrı commit.** Soru yoksa sonraki kısma geçilir; "Dur ve sor" koşulları geçerli.

## Kurallar ve teknik notlar

`ASAMA-4-GECIS.md`'nin "Kurallar" ve "Teknik notlar" bölümleri geçerli; iki ayrıntısı eskidi:
commit için artık onay beklenmez (kullanıcı, 2026-12-25) ve hakemlerin geçici düzeni bitti
(2026-12-31). En sık gerekenler:

- Kullanıcıya yazılan her metin Türkçe. Push kullanıcıda; sürüm yayımlamak ayrıca sorulur.
- **Commit'ten önce:** `python3 araclar/derle.py --kati --kod`,
  `python3 -m unittest discover -s araclar/testler` ve `git diff --check` temiz.
- **`araclar/` değiştiyse** testler pandoc'suz ortamda da çalıştırılır: GitHub'daki makinede
  pandoc yok. 2027-01-01'de bir test bu yüzden orada kaldı, Release bir push gecikti.
- **Release, GitHub'daki iki denetim geçmeden açılmaz.** Kod denetimi yaklaşık 35 dakika
  sürer. Herkese açık API saatte 60 isteğe izin verir; sonuç iki dakikada birden sık
  yoklanmaz.
- **`g++-16`** bu Mac'te altı blokta sorun gösterir ve altısı da beklenir: Cilt II 13.6
  (kurulumdaki kütüphane karışması), 13.7'nin üç bloğu (`<stacktrace>` yok) ve kayıtlı iki
  derleyici farkı (Cilt II 17.6, `tarama/tam-denetim/cilt-1-kisim-31.md`).
- **Panel komutları zincirlenmez:** önce `decisions.yaml`'ın dolduğu görülür, sonra `continue`,
  onun çıkış kodundan sonra `finish`. Kapanan çalışma yeniden açılamıyor.
- **Dur ve sor:** editörün önerisinden ayrılma, kitap geneli karar, birincil kaynaktan
  doğrulanamayan iddia, kritik kayıt, önceki bir kararın geri alınması.
- **Bağımsız gözden geçirme:** metni yazan oturum aynı metni kendisi gözden geçirmiş sayılmaz.
- **Leanpub'daki "Author's Note"** yazarın sürüm geçmişindeki kendi notudur; yayın adımlarına
  kısa bir öneri baştan yazılır. Okura giden alan "Release Notes"tur.
- `~/ai-panel`'deki izlenmeyen `DAGITIM-YOL-HARITASI.md` ve `calismalar/_yardimci/`'ye
  dokunulmaz; ayarları ve ölçütleri kullanıcı istemedikçe değişmez.
