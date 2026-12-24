"""Kitap araçlarının başarı sinyali için regresyon testleri.

Çalıştırma (depo kökünden): python3 -m unittest discover -s araclar/testler

1. derle.py --kod, kod denetimi çalışamazsa (derleyici yok) başarısız döner; --kati'yi aktarır.
2. Çalıştırılan örneğin çıkış kodu beklentiyle karşılaştırılır (varsayılan 0; cikis-N, cikis-sinyal).
3. Derleyici farkı: çalışma zamanı bulgusu muaf tutulmaz; derleme farkı yalnızca bloğun özetine
   ve derleyici sürümüne bağlı gerekçeli kayıtla geçer. Kayıt, aynı sonuçtaki çalışma zamanı
   bulgusunu kapatmaz.
4. Terim uyarısı: "İstisna" sütunundaki öbek satır sonunda bölünse de uyarı vermez, başka
   kullanım uyarı verir; bırakılan öbek de satır sonunda bölünse bile yakalanır.
5. Leanpub içindekiler listesinde italik ve kod yazımı HTML'e çevrilir.
6. Terim sözlüğü: Türk alfabesiyle sıralanır, çevrilmeyen terim yalnızca birinci listeye girer,
   başlık numaraları birleşik kitapta var olan başlıklara bağlanır; hatalı satır uyarı verir.
7. Başvuru tabloları listesi: her yer var olan ve içinde tablo bulunan bir başlığı gösterir.
8. Standart Notu kutusunda her etiket yeni paragraftan başlar; öteki kutular değişmez.
9. PDF biçimi bir sayfadan uzun kod bloğunu sayfalara böler; metin içindeki uzun kod satır
   sonunda bölünebilir, başlıktaki ve kısa kod olduğu gibi kalır (pandoc ve xelatex varsa).
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ARACLAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KOK = os.path.dirname(ARACLAR)
sys.path.insert(0, ARACLAR)

import derle  # noqa: E402
import kod_denetimi as kd  # noqa: E402

DERLEYICI = shutil.which("clang++") or shutil.which("g++")


def blok(satirlar, isaretler=(), yol="cilt-2-ileri/ornek.md", satir=10):
    return {"yol": yol, "satir": satir, "dil": "cpp", "std": "c++23", "isaretler": set(isaretler),
            "satirlar": list(satirlar), "baglam": ""}


class TestDerleCikisKodu(unittest.TestCase):
    def test_missing_compiler_fails_build(self):
        bos = tempfile.mkdtemp(prefix="bos-path-")
        cikti = tempfile.mkdtemp(prefix="derle-cikti-")
        try:
            r = subprocess.run([sys.executable, os.path.join(ARACLAR, "derle.py"), "--kod", "--cikti", cikti],
                               cwd=KOK, capture_output=True, text=True, env=dict(os.environ, PATH=bos))
            self.assertNotEqual(r.returncode, 0, r.stdout[-500:])
            self.assertIn("derleyici bulunamadı", r.stdout)
            self.assertIn("kod denetimi basarisiz", r.stdout)
        finally:
            shutil.rmtree(bos, ignore_errors=True)
            shutil.rmtree(cikti, ignore_errors=True)

    def test_kati_is_passed_to_code_check(self):
        with open(os.path.join(ARACLAR, "derle.py"), encoding="utf-8") as f:
            self.assertIn('*(["--kati"] if arg.kati else [])', f.read())


class TestTerimUyarisi(unittest.TestCase):
    def uyarilar(self, govde):
        bulunan = []
        eski, derle.uyar = derle.uyar, bulunan.append
        try:
            derle.terimleri_denetle([{"yol": os.path.join(KOK, "ornek.md"), "govde": govde}])
        finally:
            derle.uyar = eski
        return len(bulunan)

    def test_exception_phrases_are_allowed(self):
        for metin in ("Kurucu işlevler çalışır.", "taşıyan kurucu\nişlevin", "> **sonlandırıcı\n> işlev**",
                      "```cpp\nint x;   // işlev\n```", "fonksiyon"):
            self.assertEqual(self.uyarilar(metin), 0, metin)

    def test_other_uses_are_reported(self):
        for metin in ("üye işlev", "İşlev çağrılır.", "kurucu ve atama işlevi", "kurucunun işlevi"):
            self.assertEqual(self.uyarilar(metin), 1, metin)

    def test_phrase_split_over_lines_is_reported(self):
        for metin in ("fonksiyon yüklemesi", "fonksiyon\nyüklemesi", "> *yükleme\n> çözümlemesi*"):
            self.assertEqual(self.uyarilar(metin), 1, metin)
        self.assertEqual(self.uyarilar("Aralık verilen yükleme göre bölünür; aşırı yüksek bir değer."), 0)


class TestLeanpubBasligi(unittest.TestCase):
    def test_inline_markup_becomes_html(self):
        self.assertEqual(derle.satir_ici_html("Kısım 31 — *Attribute*'lar"), "Kısım 31 — <em>Attribute</em>'lar")
        self.assertEqual(derle.satir_ici_html("`void*` ve `T*`"), "<code>void*</code> ve <code>T*</code>")


def terim(ing, tr="karşılık", yer="Cilt I 2.1", satir=1):
    return {"ing": ing, "tr": tr, "yer": yer, "satir": satir}


class TestTerimSozlugu(unittest.TestCase):
    NUMARALAR = {"I": {"2", "2.1", "2.4.1"}, "II": {"9.8"}}

    def uyarilar(self, *terimler):
        bulunan = []
        eski, derle.uyar = derle.uyar, bulunan.append
        try:
            derle.terim_yerlerini_denetle(terimler, self.NUMARALAR)
        finally:
            derle.uyar = eski
        return bulunan

    def test_turkish_alphabet_order(self):
        dogru = ["akım", "akım iteratörü", "alt", "C yazısı", "çürüme", "dağılım", "gerçekleme", "gölgelenme",
                 "ısı", "iteratör", "`requires` cümlesi", "saf", "şablonlu", "uygun", "üye"]
        self.assertEqual(sorted(reversed(dogru), key=derle.siralama_anahtari), dogru)
        self.assertEqual(derle.siralama_anahtari("İkili"), derle.siralama_anahtari("ikili"))

    def test_english_capital_i_sorts_as_i(self):
        metin = derle.terimler_bolumu([terim("IIFE"), terim("identifier"), terim("hint"), terim("iterator")])
        self.assertEqual(re.findall(r"^\| (\w+) \| karşılık", metin, re.M), ["hint", "identifier", "IIFE", "iterator"])

    def test_untranslated_terms_are_only_in_first_list(self):
        ilk, ikinci = derle.terimler_bolumu([
            terim("scope", "kapsam"), terim("deadlock", "çevrilmedi"),
            terim("vptr", "çevrilmedi (gerçekleme kavramı)")]).split("## Türkçe → İngilizce")
        for ing in ("scope", "deadlock", "vptr"):
            self.assertIn(f"| {ing} |", ilk)
        self.assertIn("| kapsam | scope |", ikinci)
        self.assertNotIn("deadlock", ikinci)
        self.assertNotIn("vptr", ikinci)

    def test_places_become_links(self):
        self.assertEqual(derle.yer_baglantilari("Cilt I 2.4.1 (ayrıntısı Cilt II 9.8)"),
                         "[Cilt\u00a0I\u00a02.4.1](#c1-2-4-1) (ayrıntısı [Cilt\u00a0II\u00a09.8](#c2-9-8))")
        self.assertEqual(derle.yer_baglantilari("Cilt I 2.1, 2.4.1"),
                         "[Cilt\u00a0I\u00a02.1](#c1-2-1), [2.4.1](#c1-2-4-1)")

    def test_headings_get_ids_outside_code(self):
        self.assertEqual(derle.basliklari_indir("# Kısım 2 — Ad\n## 2.1 Ad\n### Ara başlık\n```\n# 2.1 x\n```", "II"),
                         "## Kısım 2 — Ad {#c2-2}\n### 2.1 Ad {#c2-2-1}\n#### Ara başlık\n```\n# 2.1 x\n```")

    def test_bad_rows_are_reported(self):
        self.assertEqual(self.uyarilar(terim("scope"), terim("task", yer="Cilt I 2 (Cilt II 9.8)")), [])
        for kotu in (terim("deep / shallow copy"), terim("x", yer="Cilt I 2.9"), terim("x", yer="Cilt II 2.1"),
                     terim("x", yer="2.1"), terim("x", yer="—")):
            self.assertEqual(len(self.uyarilar(kotu)), 1, kotu)
        self.assertEqual(len(self.uyarilar(terim("Scope"), terim("scope", satir=2))), 1)

    def test_every_link_in_book_has_one_target(self):
        cikti = tempfile.mkdtemp(prefix="derle-cikti-")
        try:
            subprocess.run([sys.executable, os.path.join(ARACLAR, "derle.py"), "--cikti", cikti],
                           cwd=KOK, capture_output=True, check=True)
            with open(os.path.join(cikti, "kitap_birlesik.md"), encoding="utf-8") as f:
                metin = f.read()
        finally:
            shutil.rmtree(cikti, ignore_errors=True)
        hedefler = re.findall(r"^#+ .* \{#(c[12]-[\d-]+)\}$", metin, re.M)
        self.assertEqual(len(hedefler), len(set(hedefler)))
        baglantilar = set(re.findall(r"\]\(#([^)]+)\)", metin))
        self.assertGreater(len(baglantilar), 100)
        self.assertEqual(baglantilar - set(hedefler), set())


class TestBasvuruTablolari(unittest.TestCase):
    CILTLER = [{"kod": "I", "on_metin": {"govde": ""}, "kisimlar": [{
        "baslik": None, "kapanis": None, "bolumler": [
            {"ust": {"anahtar": "2.1", "govde": "## 2.1 Ad\n\n| a | b |\n|---|---|\n| 1 | 2 |"},
             "cocuklar": [{"anahtar": "2.1.1", "govde": "### 2.1.1 Ad\n\nmetin"}], "kapanis": None}]}]}]

    def uyarilar(self, yer):
        bulunan = []
        eski, derle.uyar = derle.uyar, bulunan.append
        try:
            derle.tablo_yerlerini_denetle([{"ad": "x", "yer": yer, "satir": 1}], self.CILTLER)
        finally:
            derle.uyar = eski
        return bulunan

    def test_places_must_contain_a_table(self):
        self.assertEqual(self.uyarilar("Cilt I 2.1"), [])
        for yer, parca in (("Cilt I 2.1.1", "tablo yok"), ("Cilt I 2.9", "başlık yok"),
                           ("2.1", "başlık yok"), ("—", "biçiminde")):
            self.assertEqual(len(self.uyarilar(yer)), 1, yer)
            self.assertIn(parca, self.uyarilar(yer)[0])

    def test_list_links_to_headings(self):
        self.assertIn("| Hangi kap? | [Cilt\u00a0I\u00a023.4](#c1-23-4) |",
                      derle.tablolar_bolumu([{"ad": "Hangi kap?", "yer": "Cilt I 23.4", "satir": 1}]))


class TestStandartNotuKutusu(unittest.TestCase):
    def test_labels_start_new_paragraphs(self):
        kutu = ("> **Standart Notu — C++20**\n> **C++20 öncesi:** Bir\n> **kalın** sözcük.\n"
                "> **C++20 ile:** İki.\n> **Neden değişti:** Üç.\n\nMetin.\n")
        self.assertEqual(derle.kutu_bolumlerini_ayir(kutu),
                         "> **Standart Notu — C++20**\n>\n> **C++20 öncesi:** Bir\n> **kalın** sözcük.\n"
                         ">\n> **C++20 ile:** İki.\n>\n> **Neden değişti:** Üç.\n\nMetin.\n")

    def test_other_quotes_are_untouched(self):
        for metin in ("> **Cilt II'ye geçiş**\n> **Kısım 4:** metin\n", "**C++20 öncesi:** metin\n"):
            self.assertEqual(derle.kutu_bolumlerini_ayir(metin), metin)


@unittest.skipUnless(shutil.which("pandoc") and shutil.which("xelatex"), "pandoc ya da xelatex yok")
class TestPdfBicimi(unittest.TestCase):
    def test_code_block_longer_than_a_page(self):
        klasor = tempfile.mkdtemp(prefix="pdf-")
        try:
            with open(os.path.join(klasor, "a.md"), "w", encoding="utf-8") as f:
                f.write("Metin.\n\n```cpp\n" + "int x = 0;   // yorum\n" * 150 + "```\n")
            r = subprocess.run(derle.pandoc_komutu("a.md", "a.pdf"), cwd=klasor, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        finally:
            shutil.rmtree(klasor, ignore_errors=True)


    def test_long_inline_code_can_break(self):
        metin = "## `std::chrono::system_clock`\n\n`std::chrono::system_clock` ve `std::move`"
        r = subprocess.run(derle.pandoc_komutu("-", "-") + ["-t", "latex"], input=metin, cwd=KOK,
                           capture_output=True, text=True, check=True)
        metin = " ".join(r.stdout.split())
        self.assertIn(r"{\texttt{std::chrono::system\_clock}}", metin)
        self.assertIn(r"\texttt{std::}\penalty300{}\texttt{chrono::}\penalty300{}\texttt{system\_}"
                      r"\penalty300{}\texttt{clock} ve \texttt{std::move}", metin)


class TestBeklenenCikis(unittest.TestCase):
    def test_markers(self):
        self.assertEqual(kd.beklenen_cikis(set()), 0)
        self.assertEqual(kd.beklenen_cikis({"cikis-3"}), 3)
        self.assertEqual(kd.beklenen_cikis({"cikis-sinyal"}), "sinyal")
        self.assertTrue(kd.cikis_uygun(0, 0))
        self.assertFalse(kd.cikis_uygun(1, 0))
        self.assertTrue(kd.cikis_uygun(-6, "sinyal"))
        self.assertFalse(kd.cikis_uygun(0, "sinyal"))

    @unittest.skipUnless(DERLEYICI, "C++ derleyicisi yok")
    def test_nonzero_exit_is_a_problem_unless_expected(self):
        gecici = tempfile.mkdtemp(prefix="kod-test-")
        try:
            der = kd.Derleyici(DERLEYICI, gecici)
            der.onsoz_hazirla("c++23")
            for isaret, sorunlu in (((), True), (("cikis-1",), False)):
                b = blok(["int main()", "{", "    return 1;", "}"], isaret)
                [(_, s)] = kd.dosyayi_denetle(der, [b])
                self.assertEqual(s["calisma"]["kod"], 1)
                self.assertEqual(kd.sorunlu_mu(s), sorunlu, isaret)
                if sorunlu:
                    self.assertEqual(s["calisma"]["durum"], "beklenmeyen-cikis")
        finally:
            shutil.rmtree(gecici, ignore_errors=True)


class TestDerleyiciFarki(unittest.TestCase):
    def sonuclar(self, sorunlu_s, b=None):
        b = b or blok(["int x;"])
        return b, {"g++-14": [(b, sorunlu_s)], "clang++-18": [(b, {"durum": "gecti"})]}

    ANAHTAR = {"g++-14": "g++ 14", "clang++-18": "clang++ 18"}

    def test_runtime_finding_is_never_exempted(self):
        s = {"durum": "gecti", "calisma": {"beklenti": "tanımlı", "durum": "uyari", "uyari": "runtime error"}}
        _, ss = self.sonuclar(s)
        kd.derleyici_farklarini_isle(ss, self.ANAHTAR, istisnalar=[])
        self.assertEqual(s["durum"], "gecti")
        self.assertTrue(kd.sorunlu_mu(s), "baska derleyicinin temiz sonucu sanitizer bulgusunu kapatmamali")

    def test_compile_difference_needs_registered_exception(self):
        s = {"durum": "derlenmedi", "kip": "birim", "hatalar": [(1, "hata")]}
        b, ss = self.sonuclar(s)
        kd.derleyici_farklarini_isle(ss, self.ANAHTAR, istisnalar=[])
        self.assertEqual(s["durum"], "derleyici-farki")
        self.assertTrue(kd.sorunlu_mu(s), "kayitsiz fark kati kapidan gecmemeli")
        self.assertIn(s["fark_anahtar"]["ozet"], kd.sorun_ozeti(s))

    def test_matching_exception_passes_and_stale_one_does_not(self):
        b = blok(["int x;"])
        kayit = {"yol": b["yol"], "ozet": kd.blok_ozeti(b), "derleyici": "g++ 14", "gerekce": "GCC sapiyor."}
        s = {"durum": "derlenmedi", "kip": "birim", "hatalar": [(1, "hata")]}
        _, ss = self.sonuclar(s, b)
        kd.derleyici_farklarini_isle(ss, self.ANAHTAR, istisnalar=[kayit])
        self.assertFalse(kd.sorunlu_mu(s))
        self.assertEqual(s["istisna"], "GCC sapiyor.")
        for degisen in (dict(kayit, ozet="eski"), dict(kayit, derleyici="g++ 15")):
            s = {"durum": "derlenmedi", "kip": "birim", "hatalar": [(1, "hata")]}
            _, ss = self.sonuclar(s, b)
            kd.derleyici_farklarini_isle(ss, self.ANAHTAR, istisnalar=[degisen])
            self.assertTrue(kd.sorunlu_mu(s), f"kod ya da surum degisince kayit gecersiz: {degisen}")


    def test_exception_does_not_cover_runtime_finding_in_same_result(self):
        b = blok(["int x;"])
        kayit = {"yol": b["yol"], "ozet": kd.blok_ozeti(b), "derleyici": "g++ 14", "gerekce": "GCC sapiyor."}
        for calisma in ({"durum": "uyari", "uyari": "runtime error: load of null pointer"},
                        {"durum": "zaman-asimi"},
                        {"durum": "beklenmeyen-cikis", "ayrinti": ["çıkış kodu 1, beklenen 0"]}):
            s = {"durum": "hata-satiri-sorunu", "bozmayanlar": [("x", "derlendi")],
                 "calisma": dict(calisma, beklenti="tanımlı")}
            _, ss = self.sonuclar(s, b)
            kd.derleyici_farklarini_isle(ss, self.ANAHTAR, istisnalar=[kayit])
            self.assertEqual(s["durum"], "derleyici-farki")
            self.assertEqual(s["istisna"], "GCC sapiyor.")
            self.assertTrue(kd.sorunlu_mu(s), f"istisna calisma zamani bulgusunu kapatmamali: {calisma}")
            self.assertTrue(kd.sorun_ozeti(s).startswith("çalıştırma:"), kd.sorun_ozeti(s))
            rapor = kd.rapor({"g++-14": [(b, s)], "clang++-18": [(b, {"durum": "gecti"})]}, 1)
            self.assertIn("### Sorunlu bloklar", rapor)


class TestCIKapsami(unittest.TestCase):
    def test_tarama_changes_trigger_code_check(self):
        with open(os.path.join(KOK, ".github", "workflows", "kod-denetimi.yml"), encoding="utf-8") as f:
            metin = f.read()
        for olay in ("push:", "pull_request:"):
            satir = metin.split(olay, 1)[1].split("paths:", 1)[1].split("\n", 1)[0]
            self.assertIn('"tarama/**"', satir, olay)
            self.assertIn('".github/workflows/kod-denetimi.yml"', satir, olay)


if __name__ == "__main__":
    unittest.main()
