cppofplepa kitap bakımı, Aşama 3 başlangıcı. Önce CLAUDE.md, BAKIM.md, YOL_HARITASI.md
(özellikle "Aşama 3 — Kapsam tablosu ve Sürüm 1.2 içeriği") ve proje belleğini oku
(MEMORY.md; özellikle cppofplepa-kaynak-notlar, cppofplepa-panel-akisi,
cppofplepa-cpp26-tarama).

## Durum (2026-12-02)

- Aşama 2'nin klasör klasör taraması bitti: 46 kısım tarandı. Tarama notları
  `tarama/2026-10`, `tarama/2026-11` ve `tarama/2026-12/tarama-sonu.md`'de.
- Tarama sonu işleri bitti:
  - ea26820: `std::` öneki, operatör terimi, son_kontrol, README.
  - de86b66: normatif düzeltmeler; panelden geçti.
  - 55ccd8b: BAKIM.md'deki Standart Notu örneği P0128R1'e dayandırıldı; README
    provenansına hakem paneli eklendi.
  - b364f58: YOL_HARITASI'nda klasör tarama işaretlendi.
- Push kullanıcıda; bu commit'ler push edilmemiş olabilir, `git status` ile bak.
- Aşama 2'nin aylık ritim maddesi sürüyor; Aşama 3 onun yerine geçmez.
- Kitapta otuz Standart Notu kutusu var (README'deki sayı).

## Aşama 3'te ilk iş: `kapsam.md` envanteri

YOL_HARITASI'ndaki tanım: dört sütun. Hocanın kurs programı, ders notları, kitaptaki dosya,
durum (anlatılıyor / kısmen / yok / bilinçli olarak dışarıda).

- **Yön:** notlar → kitap. Kurulumdaki analiz müfredat → notlar yönündeydi.
- **Kaynaklar** (herkese açık, depoda yok; curl ile çekilir):
  - C++ notları: https://raw.githubusercontent.com/Ahmopasha/TheCodes/refs/heads/main/src/lecture_notes/cpp/10.%20bütün%20kitap.txt
  - İleri C++ notları: https://raw.githubusercontent.com/Ahmopasha/TheCodes/refs/heads/main/src/lecture_notes/advanced_cpp/14.%20bütün%20kitap.txt
  - Kurs programları: https://github.com/necatiergin/kurs_programlari
- **Yazım varyantları:** notlarda yazım varyantları var (ör. `inheritence`). Terim sayımı
  tek başına kanıt değildir; her eşleşme bağlamıyla doğrulanır.
- **Aday konular:** YOL_HARITASI'ndaki ilk aday tablo terim aramasıyla çıkarıldı ve yeniden
  doğrulanacak: `std::chrono`, `std::regex`, `<random>`, attribute'lar, `decltype(auto)`,
  semaforlar / `std::call_once`. Taramada görülen ek konu: koşullu derleme (Cilt I'de yok).
- **Dışarıda bırakma:** Kurulum konuşmasında bilinçli bir dışarıda bırakma kararı yok. Bir
  konu bilerek dışarıda kalacaksa kararı kullanıcı verir.

## Sonraki adımlar (YOL_HARITASI sırasıyla)

1. **Notlarda olup kitapta olmayan konular.** Kaynak ders notları olduğu için provenans
   değişmez. Her yeni alt başlık notlardan çıkarılır, kod örnekleri derlenir ve
   `cpp-kitap` ölçütüyle panelden geçer.
2. **Yalnızca hocanın güncel programında olanlar:** `std::expected`, `std::mdspan`,
   `std::flat_map`/`std::flat_set`, `std::stacktrace`, `if consteval`, çok boyutlu
   `operator[]`. Bunlar `kaynak: "derleyen (ders notlarında yok)"` ile yazılır ve README
   provenans tablosuna eklenir.

## Kurallar (kullanıcının sözüyle ve CLAUDE.md'den)

- Kapı kararlarını kullanıcı verir. decisions.yaml'a onay olmadan yazılmaz. Kullanıcı
  "Kabul" demeden `panel.sh finish` çalıştırılmaz.
- Commit gövdesinde değişiklik özeti olur; sonuna şu satır eklenir:
  `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`
- Push'u kullanıcı yapar (GitHub Desktop); kimlik bilgisi girilmez.
- Kanıtsız iddia yazılmaz; her normatif iddiaya test kodu yazılır. Derleyici adı metne
  girmez. Ufuk: Cilt I C++20, Cilt II C++23; C++26 yok (eski kiplere uygulanan kusur
  raporları hariç).
- Commit öncesi `python3 araclar/derle.py --kati --kod` uyarısız ve sorunlu bloksuz biter.
  `son_kontrol` alanları ve DEGISIKLIKLER.md güncellenir.
- Yeni metinde `std::` öneki kuralı ve terim_sozlugu.md geçerli. Kod yorumu satıra
  sığıyorsa satır sonunda yazılır; sığmıyorsa üstte `/* * */` bloğu kullanılır.
- Aşama 4'e geçmeden ve bir konuyu kitaba eklemeden önce kullanıcıya sorulur.

## Teknik notlar

- **Standart kaynakları:**
  - `timsong-cpp.github.io/cppwp/n4950/<etiket>` (n4659, n3337 de var).
  - Önergeler wg21.link'ten çekilir. open-std.org zaman zaman zaman aşımı veriyor.
- **Python ortamı:** panel betiklerinde yaml için `~/ai-panel/.venv/bin/python3` kullanılır.
  Homebrew python3'te yaml yok.
- **Panel komutları:**
  - Kota sınırında editör 429 alırsa aynı `./panel.sh continue <klasör>` yeniden
    çalıştırılır.
  - Uzun panel komutları run_in_background ile başlatılır.
- **Satır uzunluğu:** sınır 90 karakter, python `len()` ile denetlenir (macOS awk bayt
  sayar).

İlk adım olarak notları indir, `kapsam.md` için yöntem ve sütun önerisini kullanıcıya sun,
onay gelmeden dosyayı yazma.
