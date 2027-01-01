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
10. Diyagramlar: yol var olan bir SVG'yi gösterir ve alternatif metin taşır; kullanılmayan ya da
    PDF'e çevrilemeyen SVG bildirilir; PDF'te şeklin yerini TikZ çizimi alır.
11. "kod: satir-satir" işaretli blokta her satır tek başına denetlenir: aynı adı bildiren satırlar
    geçer, bozuk satır ve hata vermesi beklenip derlenen satır sorun sayılır. "= /* ... */;"
    yer tutucusu bir değer yerine geçer.
12. Kümülatif ilke: Cilt I'in blokları C++23 ile de denetlenir; düzeltme bekleyen kayıt bloğun
    özetine bağlıdır, çalışma zamanı bulgusunu kapatmaz ve kitapta karşılığı olmalıdır.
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
import svg_tikz  # noqa: E402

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


class TestTabloKodu(unittest.TestCase):
    """Tablodaki kodun dikey çizgisi PDF'e ters bölüsüz geçer; öteki satırlara dokunulmaz."""

    def test_tablo_hucresi(self):
        self.assertEqual(derle.tablo_kodunu_duzelt(r"| `x\|y` | `x` ya da `y` |"), "| `x|y` | `x` ya da `y` |")

    def test_dokunulmayanlar(self):
        for metin in (r"| a \| b | c |", r"Metinde `x\|y` kalıbı.", "```\n| `x\\|y` |\n```"):
            self.assertEqual(derle.tablo_kodunu_duzelt(metin), metin)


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

    def test_horizontal_rule_uses_own_command(self):
        r = subprocess.run(derle.pandoc_komutu("-", "-") + ["-t", "latex"], input="Metin.\n\n---\n\nMetin.",
                           cwd=KOK, capture_output=True, text=True, check=True)
        self.assertIn(r"\ayiricicizgi", r.stdout)
        self.assertNotIn(r"\rule{0.5\linewidth}", r.stdout)

    def test_diagram_becomes_tikz(self):
        klasor = tempfile.mkdtemp(prefix="pdf-")
        try:
            derle.diyagramlari_yaz([{"govde": f"![a](diyagramlar/{ad})"}
                                    for ad in os.listdir(derle.DIYAGRAM_KLASORU)], klasor)
            with open(os.path.join(klasor, "a.md"), "w", encoding="utf-8") as f:
                f.write("".join(f"![Alternatif](diyagramlar/{ad})\n\n"
                                for ad in sorted(os.listdir(derle.DIYAGRAM_KLASORU)) if ad.endswith(".svg")))
            r = subprocess.run(derle.pandoc_komutu("a.md", "-") + ["-t", "latex"], cwd=klasor,
                               capture_output=True, text=True, check=True)
            self.assertIn(r"\begin{tikzpicture}", r.stdout)
            self.assertNotIn("includegraphics", r.stdout)
            self.assertNotIn("Alternatif", r.stdout)
            r = subprocess.run(derle.pandoc_komutu("a.md", "a.pdf"), cwd=klasor, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr[-1500:])
        finally:
            shutil.rmtree(klasor, ignore_errors=True)


class TestDiyagramlar(unittest.TestCase):
    SVG = '<svg xmlns="http://www.w3.org/2000/svg"><title>t</title>{}</svg>'

    def hatalar(self, metin):
        bulunan = []
        eski, derle.hata = derle.hata, bulunan.append
        try:
            yol = os.path.join(KOK, "cilt-1-temel", "kisim-23-stl", "x.md")
            return derle.diyagram_yollarini_duzelt(metin, yol), bulunan
        finally:
            derle.hata = eski

    def test_path_must_be_an_existing_svg_with_alt_text(self):
        self.assertEqual(self.hatalar("a\n\n![ad](../../diyagramlar/vector-buyumesi.svg)\n"),
                         ("a\n\n![ad](diyagramlar/vector-buyumesi.svg)\n", []))
        for kotu in ("![ad](../../diyagramlar/yok.svg)", "![ad](../diyagramlar/vector-buyumesi.svg)",
                     "![](../../diyagramlar/vector-buyumesi.svg)", "![ad](https://example.com/a.svg)"):
            self.assertEqual(len(self.hatalar(kotu)[1]), 1, kotu)

    def test_unused_and_unconvertible_files_are_reported(self):
        klasor = tempfile.mkdtemp(prefix="diyagram-")
        uyarilar, hatalar = [], []
        eski = derle.uyar, derle.hata
        derle.uyar, derle.hata = uyarilar.append, hatalar.append
        try:
            for ad, icerik in (("a.svg", ""), ("b.svg", "<circle/>")):
                with open(os.path.join(klasor, ad), "w", encoding="utf-8") as f:
                    f.write(self.SVG.format(icerik))
            derle.diyagramlari_yaz([{"govde": "![ad](diyagramlar/b.svg)"}], os.path.join(klasor, "c"), klasor)
        finally:
            derle.uyar, derle.hata = eski
            shutil.rmtree(klasor, ignore_errors=True)
        self.assertEqual((len(uyarilar), len(hatalar)), (1, 1))
        self.assertIn("a.svg", uyarilar[0])
        self.assertIn("<circle>", hatalar[0])

    def test_svg_to_tikz(self):
        tikz = svg_tikz.cevir(self.SVG.format(
            '<g font-size="10" fill="#010203"><text x="1" y="2" text-anchor="middle">a_b--{c}</text>'
            '<rect x="1" y="2" width="3" height="4" fill="none" stroke="#ff0000" stroke-dasharray="5 4"/></g>'))
        self.assertIn(r"a\_b-{}-{}\{c\}", tikz)
        self.assertIn("anchor=base,", tikz)
        self.assertIn("text={rgb,255:red,1;green,2;blue,3}", tikz)
        self.assertIn("(1,2) rectangle (4,6)", tikz)
        self.assertNotIn("fill=", tikz)
        for kotu in ('<circle r="1"/>', '<rect x="0" y="0" width="1" height="1" opacity="0.5"/>',
                     '<rect x="0" y="0" width="1" height="1" fill="red"/>',
                     '<text x="0" y="0">a<tspan>b</tspan></text>'):
            with self.assertRaises(ValueError, msg=kotu):
                svg_tikz.cevir(self.SVG.format(kotu))


@unittest.skipUnless(DERLEYICI, "C++ derleyicisi yok")
class TestSatirSatir(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.gecici = tempfile.mkdtemp(prefix="satir-satir-")
        cls.der = kd.Derleyici(DERLEYICI, cls.gecici)
        bos = os.path.join(cls.gecici, "bos.hpp")
        open(bos, "w").close()
        cls.der.onsoz_bayraklari["c++23"] = ["-include", bos]

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.gecici, ignore_errors=True)

    def denetle(self, satirlar, baglam="void ornek()\n{\n@kod@\n}", isaretler=("satir-satir",)):
        return kd.blogu_denetle(self.der, dict(blok(satirlar, isaretler), baglam=baglam), [])

    def test_lines_are_checked_one_by_one(self):
        satirlar = ["int x;      // birinci biçim", "int x{};", "", "int x = 5;"]
        self.assertEqual(self.denetle(satirlar)["durum"], "gecti")
        self.assertEqual(self.denetle(satirlar, isaretler=())["durum"], "derlenmedi")

    def test_line_outside_context_falls_back_to_body_or_class(self):
        lambda_baglami = "int a = 1;\nauto l =\n@kod@\n;"
        self.assertEqual(self.denetle(["int a = 10, b = 20;", "[] { }"], lambda_baglami)["durum"], "gecti")
        self.assertEqual(self.denetle(["explicit operator double() const;"])["durum"], "gecti")

    def test_broken_line_is_reported(self):
        self.assertEqual(self.denetle(["int x;", "int x = yok_boyle_ad;"])["durum"], "derlenmedi")

    def test_error_line_must_fail(self):
        s = self.denetle(["int x = 5;", "int* x = 5;   // sentaks hatası"])
        self.assertEqual((s["durum"], len(s["dogrulanan"])), ("gecti", 1))
        s = self.denetle(["int x = 5;    // sentaks hatası"])
        self.assertEqual(s["durum"], "hata-satiri-sorunu")

    def test_placeholder_value(self):
        self.assertEqual(self.denetle(["int* p = /* ... */;", "int* q = p;"], "", ())["durum"], "gecti")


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


class TestKumulatifIlke(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bloklar = kd.bloklari_topla()

    def test_volume_one_blocks_are_also_checked_as_cpp23(self):
        cilt1 = [b for b in self.bloklar if b["yol"].startswith("cilt-1-temel/") and b["dil"] == "cpp"]
        ilk = {(b["yol"], b["satir"]) for b in cilt1 if b["std"] == "c++20" and not b.get("ikinci")}
        ikinci = {(b["yol"], b["satir"]) for b in cilt1 if b["std"] == "c++23" and b.get("ikinci")}
        self.assertTrue(ilk)
        self.assertEqual(ilk, ikinci)
        self.assertFalse([b for b in self.bloklar if b.get("ikinci") and b not in cilt1])
        adlar = [kd.blok_adi(b) for b in cilt1]
        self.assertEqual(len(adlar), len(set(adlar)), "iki deneme ayni gecici dosyayi kullanmamali")

    def test_pending_record_is_tied_to_block_content(self):
        b = dict(blok(["int x;"]), ikinci=True)
        kayit = {"yol": b["yol"], "ozet": kd.blok_ozeti(b), "gerekce": "bekliyor"}
        for x, k, beklenen in ((b, kayit, False), (b, dict(kayit, ozet="eski"), True),
                               (dict(b, ikinci=False), kayit, True)):
            s = {"durum": "derlenmedi", "kip": "birim", "hatalar": [(1, "hata")]}
            kd.bekleyenleri_isle({"clang++": [(x, s)]}, [k])
            self.assertEqual(kd.sorunlu_mu(s), beklenen)
        s = {"durum": "hata-satiri-sorunu", "bozmayanlar": [],
             "calisma": {"beklenti": "tanımlı", "durum": "uyari", "uyari": "runtime error"}}
        kd.bekleyenleri_isle({"clang++": [(b, s)]}, [kayit])
        self.assertTrue(kd.sorunlu_mu(s), "kayit calisma zamani bulgusunu kapatmamali")

    def test_pending_records_exist_in_book(self):
        var = {(b["yol"], kd.blok_ozeti(b)) for b in self.bloklar if b.get("ikinci")}
        for k in kd.KUMULATIF_BEKLEYENLER:
            self.assertIn((k["yol"], k["ozet"]), var, "metin degisti: kaydi KUMULATIF_BEKLEYENLER'den silin")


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
