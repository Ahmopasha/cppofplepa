# Aşama 4'e geçiş

**Aşama 4 2026-12-25'te kapandı** (kullanıcı kararı). Bu belge aşamanın kaydı olarak
durur; kurallar ve teknik notlar geçerliliğini korur.

cppofplepa kitap bakımı, Aşama 4 (Okur tarafı) başlangıcı. Önce `CLAUDE.md`, `BAKIM.md`,
`YOL_HARITASI.md` ("Aşama 4 — Okur tarafı") ve proje belleğini oku (`MEMORY.md`; özellikle
cppofplepa-panel-akisi, iletisim-dili-turkce, cppofplepa-commit-mesaji).

**Onayın sınırı.** Kullanıcı 2026-12-24'te Aşama 4'e yeni bir sohbetle devam etmek
istediğini söyledi. Bu, aşamaya başlama onayıdır. Tek tek işlerin tasarımı, bilgisayara
program kurulması ve commit'ler ayrıca sorulur.

## İlk adım

Aşamanın yazılacak işleri bitti; Sürüm 1.2 2026-12-24'te, Sürüm 1.3 2026-12-25'te
yayımlandı. Yeni bir oturum buradan sürer:

1. `git status` ve `git log` ile aşağıdaki durumun hâlâ geçerli olduğunu, GitHub
   Actions'ta son iki işin geçtiğini denetle. Geçmediyse önce onu bildir.
2. **Karar ve başvuru tabloları** bitti (2026-12-24): standarttan doğrulandı, panelden
   geçti, tek commit olarak `main`'de. **Diyagramlar** da bitti (2026-12-25).
3. EPUB ve kısım sonu soruları yapılmayacak, web sürümü okur isterse yapılacak
   ("Kullanıcının vereceği kararlar"). Aşama 4'te yazılacak içerik kalmadı.
4. Süren işler `YOL_HARITASI.md`, "Aşama 5 — Düzenli bakım takvimi"nde: aylık doğruluk
   taraması ve okur bildirimleri. Akıcılık gözden geçirmesine (aynı dosya, "Akıcılık
   gözlemi") kullanıcı onayı olmadan başlanmaz.

## Durum (2026-12-25)

- **Aşama 3 bitti** ve push edildi (`0915ebf`, `47e9566`); GitHub'daki iki iş de geçti.
- **Aşama 4'te push edilenler** (GitHub'daki iki iş `e1fc5f6` için geçti):
  - `7e4caf9`: terim sözlüğü PDF'te; bir sayfadan uzun kod bloğunun PDF'i durdurması
    düzeltildi.
  - `ca18538`: okur bildirimleri için GitHub formu.
  - `04c414c`: PDF biçimi (taşan satırlar, Standart Notu kutuları, sayfa başlıkları).
  - `fbb34db`: Sürüm 1.2; `v1.2` etiketi bu commit'te.
  - `1b0337e`: karar ve başvuru tabloları.
  - `11998d8`: diyagramlar; EPUB ve web kararı.
  - `e1fc5f6`: *dangling* terimleri; atlanan 18 kod bloğunun derlenmesi.
  - `1898b86`: Sürüm 1.3; `v1.3` etiketi bu commit'te.
- **Yerel denetimler temiz:** 546 dosya, 52 kısım; 963 kod bloğundan 955'i geçti, 2'si
  atlandı, 6'sı bu Mac'teki Clang'ın kütüphane eksiği, sorunlu blok yok. O 6 blok GCC 16
  ile derlendi ("Teknik notlar").
- **Kapsam:** iki kurs programında 623 başlık anlatılıyor, 10 kısmen, 8 yok, 1 kullanıcı
  kararıyla dışarıda. "Yok" olanların notlarda karşılığı bulunamadı (`kapsam.md`).
- **Sürüm:** yayındaki sürüm 1.3 (Aralık 2026, 484 sayfa). GitHub Release'deki PDF yerel
  dosyayla aynı; Leanpub'da PDF, içindekiler ve tanıtım metni yenilendi. Sonraki
  değişiklikler `DEGISIKLIKLER.md`'nin başında yeni bir "Yayımlanmamış" başlığına yazılır.
  Tek iş için ara sürüm çıkarılmaz (kullanıcı kararı, 2026-12-24).
- **Aşama 2'nin aylık ritmi sürüyor** (ayda yaklaşık 8 kısım, `son_kontrol`'ü en eski
  olanlardan). Aşama 4 onun yerine geçmez.

## Aşama 4'ün işleri ve bugünkü durumları

| Öncelik | İş | Bilinen durum |
|---|---|---|
| Yüksek | Terim sözlüğü PDF'te (iki dilli dizin) | **Bitti** (`7e4caf9`) |
| Yüksek | GitHub Issue formu | **Bitti** (`ca18538`); GitHub formu tanıyor |
| Orta | Karar ve başvuru tabloları | **Bitti** (2026-12-24), panelden geçti (aşağıda) |
| — | EPUB | **Yapılmayacak** (kullanıcı kararı, 2026-12-25) |
| Okur isterse | Web sürümü | Kendiliğinden başlanmaz (kullanıcı kararı, 2026-12-25) |
| — | Kısım sonu soruları | **Yapılmayacak** (kullanıcı kararı, 2026-12-25) |
| Sonra | Diyagramlar | **Bitti** (2026-12-25), panelden geçti (aşağıda) |
| Sürekli | Görünürlük | Duyuruyu ve hocaya soruyu kullanıcı yapar |

### Terim sözlüğü (bitti)

- `terim_sozlugu.md`'nin 2. bölümü (369 terim) kitabın sonundaki "Terimler" bölümüne iki
  alfabetik liste olarak girer: İngilizce → Türkçe ve Türkçe → İngilizce. "çevrilmedi"
  satırları yalnızca birincide bulunur.
- Her satırda tek terim olur; son sütundaki numaralar PDF'te başlığa giden bağlantılardır.
  Betik var olmayan başlığı, yinelenen terimi ve birden çok terimli satırı uyarır.
- Sözlük yalnızca birleşik kitaba girer, `CILT_I.md` ve `CILT_II.md`'ye girmez.
- Başlık kimlikleri (`c1-2-4-1` gibi) numaradan üretilir; web sürümü için kalıcı değildir.

### Issue formu (bitti)

- `.github/ISSUE_TEMPLATE/bildirim.yml`: `BAKIM.md`'deki altı tür ile "Başka / emin
  değilim", kitaptaki yer, açıklama, okunan sürüm. Boş issue açma kapalı.
- Cilt I'in ön metni ve `README.md` forma yönlendirir.

### Karar ve başvuru tabloları

- Dört yeni tablo: Cilt I 4.2 (`auto` kalıpları), 8.7 (parametre seçimi), 23.4 (kap
  seçimi), 23.6 (iteratör geçersizleşmesi). Özel üye fonksiyonların tablosu zaten vardı
  (Cilt I 13.1, Cilt II 2.2).
- Kitabın sonundaki "Başvuru Tabloları" bölümü `basvuru_tablolari.md`'den üretilir.
- Kaynaklar ve test kodları: `tarama/2026-12/cilt-1-karar-tablolari.md`.
- Cilt I 23.8'e `assign` ve `=` sonrasında iteratörlerin durumu eklendi (kullanıcı
  kararı).
- Panel çalışması: `2026-12-24_karar-tablolari`, beş tur, 41 kayıt (31 kabul, 10 ret). Üç
  hakem de Claude modeliydi (Gemini ve Codex kotası doluydu).

### Diyagramlar

- Beş şekil: Cilt I 23.8 ve 25.3, Cilt II 1.1.1, 6.1 ve 6.11.
- Kaynak `diyagramlar/*.svg`; PDF çevirisi `araclar/svg_tikz.py`. Ayrı program gerekmez.
  Yazım kuralları `BAKIM.md`, "Diyagramlar".
- Kaynaklar ve test kodları: `tarama/2026-12/cilt-1-diyagramlar.md`,
  `cilt-2-diyagramlar.md`.
- Panel çalışması: `2026-12-25_diyagramlar`, iki tur. Üç hakem de Claude modeliydi.

### Sıra için bir öneri

Web sürümü yapılırsa atıfların kalıcılığı (numaradan bağımsız başlık kimlikleri,
YOL_HARITASI Aşama 4'ün son paragrafı) ondan önce ele alınmalı: web adresleri
yayımlandıktan sonra değişirse dışarıdan verilen bağlantılar kırılır.

## Kullanıcının vereceği kararlar

Bekleyen karar yok.

Verilmiş (2026-12-25):

- **Aşama 4 kapandı.** Sürüm 1.3'ün yayımlanmasından sonra.
- **EPUB yapılmayacak; web sürümü okur isterse yapılacak.** Gerekçesi `YOL_HARITASI.md`,
  "Aşama 4".
- **Kısım sonu soruları yapılmayacak.** Gerekçesi aynı yerde.
- **"Sarkan" yerine *dangling*:** *dangling reference*, *dangling pointer* ve *dangling
  iterator* çevrilmez (`terim_sozlugu.md`, 3 ve 6).

Verilmiş (2026-12-24):

- **Web ve EPUB için izin yeterli.** Hocanın izni kitabın çeşitli platformlarda ücretsiz
  paylaşılmasını kapsıyor. Ücretli satış, basım ya da çeviri bu iznin dışındadır; öyle bir
  durumda hocaya yeniden sorulur.
- PDF bu Mac'te üretilir: pandoc, BasicTeX ve DejaVu kuruldu. BasicTeX'e eklenecek
  paketlerin listesi `README.md`, "Derleme" bölümünde.
- Sürüm 1.2, orta öncelikli işler beklenmeden yayımlandı.
- Karar tabloları kendi konularının yanında durur, kitabın sonunda bağlantılı listeleri
  olur; bütün iş tek commit'tir.
- README'deki eskimiş iki cümle (kutu sayısı, panel kararları) güncellendi.
- `ASAMA-3-GECIS.md` depoda kalır.

## Kurallar

`CLAUDE.md` ve `BAKIM.md` geçerli. En sık gerekenler:

- **Dil:** kullanıcıya yazılan her metin Türkçe. Yanıt gereken mesaj, soruyla ve
  seçenekleriyle biter.
- **Push** kullanıcıda (GitHub Desktop). Kimlik bilgisi girilmez, kimlik bilgisi dosyaları
  okunmaz.
- **Commit** her iş için kullanıcı onayıyla, doğrudan `main`'e. İleti: Türkçe başlık,
  değişikliklerin özeti olan gövde, son satırda oturumun `Co-Authored-By` satırı.
- **Commit'ten önce:** `python3 araclar/derle.py --kati --kod` uyarısız ve sorunlu
  bloksuz, `python3 -m unittest discover -s araclar/testler` ve `git diff --check` temiz;
  `DEGISIKLIKLER.md` güncel.
- **Panel** (`~/ai-panel`, `cpp-kitap` ölçütü) yalnızca esaslı kitap metni içindir. Betik,
  Issue formu ve biçim işleri panele gitmez; onlar testle doğrulanır.
- **Dur ve sor:** editörün önerisinden ayrılma, kitap geneli karar (terim, kapsam, yer),
  birincil kaynaktan doğrulanamayan iddia, kritik kayıt, önceki bir kararın geri alınması.
- **Terimler:** `terim_sozlugu.md`. "fonksiyon" yazılır, yalnızca "kurucu işlev" ve
  "sonlandırıcı işlev" kalır; *overloading*, *concurrency*, *coroutine*, *asynchronous*,
  *self-assignment* ve *dangling reference* çevrilmez. Yeni terim sorulurken notlardaki
  kullanım sayısı verilir.
- **Ufuk:** Cilt I C++20, Cilt II C++23. Derleyici adı ve davranışı metne girmez.

## Teknik notlar

- **Standart metni:** `https://timsong-cpp.github.io/cppwp/n4950/<etiket>` (C++20 için
  `n4861`); önergeler `https://wg21.link/<numara>`.
- **Hakemler:** 27 Aralık 2026 05.40'a kadar Gemini ve Codex'in yerine Opus 5.6 ve Sonnet
  5.6 çalışıyor; sonra eskiler kendiliğinden döner. O zamana kadar panelin bütün hakemleri
  Claude modelidir; özette söylenir.
- **Zamanlanmış görev:** 27 Aralık 05.40'ta ayrı bir oturum hakem programlarının yeni
  sürümlerini sınayacak (`./panel.sh preflight`, `./panel.sh dogrula`). O sırada panele
  yeni iş verme; sonucunu bekle.
- **Panel betikleri** yaml için `~/ai-panel/.venv/bin/python3` ister. Uzun panel komutları
  arka planda çalıştırılır.
- **GCC 16 bu Mac'te kurulu** (Homebrew, `g++-16`; kullanıcı onayı, 2026-12-25). Clang'ın
  kütüphanesinde bulunmayan parçalar onunla denetlenir:
  `python3 araclar/kod_denetimi.py --derleyici g++-16 --calistirma`. Dört blok beklenen
  nedenle sorunlu görünür: Cilt II 13.7'nin üç bloğu (macOS paketinde `<stacktrace>`
  kapalı; `-D_GLIBCXX_HAVE_STACKTRACE=1` ile derleniyor) ve Cilt II 17.6 (kayıtlı
  derleyici farkı).
- **`gh` kurulu değil.** Deponun herkese açık bilgileri `api.github.com`'dan okunabilir.
- **Bu Mac'te PDF:** gereken paketlerin hepsi kurulu; `--pdf` 2026-12-24'te sınandı.
  `xelatex` bulunamazsa `PATH`'e `/Library/TeX/texbin` eklenir.
- **Leanpub:** yüklenen PDF eskisinin yerine kendiliğinden geçer. "Publish" sayfası
  okurlara sürüm notu e-postası göndermek içindir; gönderme kararı kullanıcınındır.
  "Author's Note" alanı yazarın sürüm geçmişinde kendine bıraktığı nottur; kısa yazılır.
- **Yayın metinleri:** Release açıklaması ayrı bir dosyada hazırlanır (`cikti/`); başka
  notlarla aynı dosyada olunca tamamı yapıştırılabiliyor.
- **Satır sınırı** 90 karakter; Python `len()` ile ölçülür (macOS `awk` bayt sayar).
