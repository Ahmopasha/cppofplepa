# Aşama 4'e geçiş

cppofplepa kitap bakımı, Aşama 4 (Okur tarafı) başlangıcı. Önce `CLAUDE.md`, `BAKIM.md`,
`YOL_HARITASI.md` ("Aşama 4 — Okur tarafı") ve proje belleğini oku (`MEMORY.md`; özellikle
cppofplepa-panel-akisi, iletisim-dili-turkce, cppofplepa-commit-mesaji).

**Onayın sınırı.** Kullanıcı 2026-12-24'te Aşama 4'e yeni bir sohbetle devam etmek
istediğini söyledi. Bu, aşamaya başlama onayıdır. Tek tek işlerin tasarımı, bilgisayara
program kurulması ve commit'ler ayrıca sorulur.

## İlk adım

Yüksek öncelikli iki iş (terim sözlüğü, Issue formu) 2026-12-24'te bitti. Yeni bir oturum
buradan sürer:

1. `git status` ve `git log` ile aşağıdaki durumun hâlâ geçerli olduğunu, GitHub
   Actions'ta son iki işin geçtiğini denetle. Geçmediyse önce onu bildir.
2. Push yapıldıysa Issue formunun GitHub'daki görünüşünü denetle:
   <https://github.com/Ahmopasha/cppofplepa/issues/new/choose>.
3. Sürüm 1.2'yi hazırla (`BAKIM.md`, "Sürüm yayımlamak") ve onaya sun. Orta öncelikli
   işler ondan sonra gelir; her biri için önce kısa bir tasarım önerilir.

## Durum (2026-12-24)

- **Aşama 3 bitti** ve push edildi (`0915ebf`, `47e9566`); GitHub'daki iki iş de geçti.
- **Aşama 4'ün ilk iki işi commit edildi:**
  - `7e4caf9`: terim sözlüğü PDF'te; bir sayfadan uzun kod bloğunun PDF'i durdurması
    düzeltildi.
  - `ca18538`: okur bildirimleri için GitHub formu.
- **Yerel denetimler temiz:** 546 dosya, 52 kısım; 955 kod bloğundan 927'si geçti, 20'si
  atlandı, 8'i derleyicinin kütüphane eksiği, sorunlu blok yok.
- **Kapsam:** iki kurs programında 623 başlık anlatılıyor, 10 kısmen, 8 yok, 1 kullanıcı
  kararıyla dışarıda. "Yok" olanların notlarda karşılığı bulunamadı (`kapsam.md`).
- **Sürüm:** yayındaki sürüm 1.1 (Ekim 2026). Aşama 2 ve 3'ün bütün değişiklikleri ile
  Aşama 4'ün ilk iki işi `DEGISIKLIKLER.md`'de "Yayımlanmamış" başlığında duruyor.
- **Aşama 2'nin aylık ritmi sürüyor** (ayda yaklaşık 8 kısım, `son_kontrol`'ü en eski
  olanlardan). Aşama 4 onun yerine geçmez.

## Aşama 4'ün işleri ve bugünkü durumları

| Öncelik | İş | Bilinen durum |
|---|---|---|
| Yüksek | Terim sözlüğü PDF'te (iki dilli dizin) | **Bitti** (`7e4caf9`) |
| Yüksek | GitHub Issue formu | **Bitti** (`ca18538`); GitHub'daki görünüşü push'tan sonra denetlenecek |
| Orta | Karar ve başvuru tabloları | Dayanacakları bölümler var, tablolar yok (aşağıda) |
| Orta | EPUB | `derle.py`'de `--epub` yok |
| Orta | Web sürümü | GitHub Pages kapalı; MkDocs ya da mdBook seçilmedi |
| Sonra | Kısım sonu soruları | Aşama 1 bittiği için engeli yok; yanıtlar derlenerek doğrulanır |
| Sonra | Diyagramlar | Değer kategorileri, `vptr` yerleşimi, `std::vector` kapasite büyümesi |
| Sürekli | Görünürlük | Duyuruyu ve hocaya soruyu kullanıcı yapar |

### Terim sözlüğü (bitti)

- `terim_sozlugu.md`'nin 2. bölümü (367 terim) kitabın sonundaki "Terimler" bölümüne iki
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

Bir konu tek yerde anlatılır: tablo kuralı yeniden anlatmaz, özetler ve atıf verir. Var
olan dayanaklar: Cilt I 2.4.6 (fonksiyon parametresi seçimi), Kısım 4 (tür çıkarımı),
Kısım 13 (özel üye fonksiyonlar), 23.6 (iteratör geçersizleşmesi; düz metin), 25.5 (akıllı
gösterici seçimi); Cilt II 1.2.3. "Hangi kabı seçmeli?" için ayrı bir başlık yok. Bu
tablolar esaslı metindir: her hücre standarttan doğrulanır ve panelden geçer.

### Sıra için bir öneri

Atıfların kalıcılığı (numaradan bağımsız başlık kimlikleri, YOL_HARITASI Aşama 4'ün son
paragrafı) web sürümünden önce ele alınmalı: web adresleri yayımlandıktan sonra değişirse
dışarıdan verilen bağlantılar kırılır.

## Kullanıcının vereceği kararlar

Bekleyen:

1. **Web ve EPUB için izin.** README, türev çalışmalar için hocaya danışılmasını istiyor;
   yeni yayın biçimlerinin hocanın verdiği izne girip girmediğini kullanıcı bilir.

Verilmiş (2026-12-24):

- PDF bu Mac'te üretilir: pandoc, BasicTeX ve DejaVu kuruldu. BasicTeX'e eklenecek
  paketlerin listesi `README.md`, "Derleme" bölümünde.
- Sürüm 1.2, sözlük ve Issue formundan sonra yayımlanır; orta öncelikli işleri beklemez.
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
  "sonlandırıcı işlev" kalır; *overloading*, *concurrency*, *coroutine*, *asynchronous* ve
  *self-assignment* çevrilmez. Yeni terim sorulurken notlardaki kullanım sayısı verilir.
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
- **`gh` kurulu değil.** Deponun herkese açık bilgileri `api.github.com`'dan okunabilir.
- **Satır sınırı** 90 karakter; Python `len()` ile ölçülür (macOS `awk` bayt sayar).
