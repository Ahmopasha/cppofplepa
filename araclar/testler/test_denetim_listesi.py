"""Tam denetim check-list'inin testleri (araclar/denetim_listesi.py).

1. Kapsama: kitabın her sözcüğü bir maddede ya da başlıkta yer alır; hiçbir satır kaybolmaz.
2. Cümle ayırma: kod yazımının içi ve kısaltmalar bölünmez, bölünen parçalar metni tamamlar.
3. Güncelleme: değişmeyen maddenin işareti korunur, değişen maddeninki düşer, elle yazılan
   bölüm olduğu gibi kalır.
4. Denetim: işaretsiz ya da açık maddesi olan, dayanağı ya da ikinci gözü eksik liste "bitti"
   sayılmaz.
"""
import contextlib
import io
import json
import os
import re
import shutil
import sys
import tempfile
import unittest
from collections import Counter

ARACLAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ARACLAR)

import denetim_listesi as dl  # noqa: E402

ORNEK = """---
baslik: "1.1 Örnek"
---

## 1.1 Örnek

Birinci cümle. İkincisi `a. B` kodunu içerir (bkz. Kısım 1.2). C++17'den beri tanımsızdır.

- **Öğe.** Açıklaması `x | y` ile.
- İkinci öğe

| Ad | Değer |
|---|---|
| `a \\| b` | bir |

<!-- kod: atla -->
```cpp
int x;   // yorum
```

> **Standart Notu — C++17**
> **C++17 öncesi:** Eskisi böyleydi.
> **C++17 ile:** Yenisi böyle.
"""


class TestMaddeler(unittest.TestCase):
    def test_every_word_of_the_book_is_in_an_item(self):
        for ad in dl.butun_adlar():
            for _, yol, liste in dl.kismin_maddeleri(ad):
                metin = re.sub(r"<!--.*?-->", "", dl.govde(dl.oku(os.path.join(dl.KOK, yol))), flags=re.S)
                bloklar = re.findall(r"^\s*(?:> ?)?```.*?^\s*(?:> ?)?```\s*$", metin, re.S | re.M)
                self.assertEqual(len(bloklar), sum(1 for m in liste if m["tur"] == "kod"), yol)
                for b in bloklar:
                    metin = metin.replace(b, " ", 1)
                metin = re.sub(r"\]\([^)]*\.svg\)", "]", metin)
                kitap = Counter(w for w in re.findall(r"\w+", metin) if not w.isdigit())
                listede = Counter(w for m in liste if m["tur"] in ("cümle", "tablo", "not", "şekil", "başlık")
                                  for w in re.findall(r"\w+", m["madde"]))
                self.assertFalse(kitap - listede, f"{yol}: listeye girmeyen sözcük")
                self.assertEqual(len(liste), len({m["ozet"] for m in liste}), f"{yol}: yinelenen özet")

    def test_kinds(self):
        liste = [(t, m) for t, m, _ in dl.maddeler(ORNEK, "1.1", "I")]
        self.assertEqual([m for t, m in liste if t == "cümle"],
                         ["Birinci cümle.", "İkincisi `a. B` kodunu içerir (bkz. Kısım 1.2).",
                          "C++17'den beri tanımsızdır.", "**Öğe.** Açıklaması `x | y` ile.", "İkinci öğe",
                          "**C++17 öncesi:** Eskisi böyleydi.",
                          "**C++17 ile:** Yenisi böyle."])
        self.assertIn(("tablo", "Ad: `a | b`; Değer: bir"), liste)
        self.assertIn(("atıf", "Cilt I, Kısım 1.2"), liste)
        self.assertEqual(sum(1 for t, _ in liste if t == "kod"), 1)
        self.assertEqual(sum(1 for t, _ in liste if t == "not"), 1)

    def test_sentences_rebuild_the_paragraph(self):
        p = "Kod `f(); G()` böyle. Ör. X ile Y. \"Alıntı.\" Sonra… Bitti mi? `a` başlar. (Not.) Son"
        c = dl.cumlelere_ayir(p)
        self.assertEqual(" ".join(c), p)
        self.assertIn("Kod `f(); G()` böyle.", c)
        self.assertIn("`a` başlar.", c)


class TestAtiflar(unittest.TestCase):
    def test_reference_split_inside_a_box_keeps_its_volume(self):
        metin = "> hata kodunu döndürür (Cilt I,\n> Kısım 18.1).\n\nBkz. Cilt I,\nKısım 2.1 ve 3.4.\n"
        self.assertEqual(dl.atiflar(metin, "11.9", "II"),
                         ["Cilt I, Kısım 18.1", "Cilt I, Kısım 2.1", "Cilt I, Kısım 3.4"])


class TestListe(unittest.TestCase):
    def setUp(self):
        self.gecici = tempfile.mkdtemp(prefix="denetim-")
        self.kitap = os.path.join(self.gecici, "kitap", "01-01-ornek.md")
        os.mkdir(os.path.dirname(self.kitap))
        self.yaz(self.kitap, ORNEK)
        self.eski = dl.LISTE_KLASORU, dl.kisim_dosyalari, dl.KOK
        dl.LISTE_KLASORU, dl.kisim_dosyalari, dl.KOK = self.gecici, lambda ad: [self.kitap], self.gecici
        self.liste = dl.liste_yolu("I-1")
        self.calistir(dl.cikar, "I-1")

    def tearDown(self):
        dl.LISTE_KLASORU, dl.kisim_dosyalari, dl.KOK = self.eski
        shutil.rmtree(self.gecici, ignore_errors=True)

    @staticmethod
    def yaz(yol, metin):
        with open(yol, "w", encoding="utf-8") as f:
            f.write(metin)

    @staticmethod
    def calistir(f, *a):
        with contextlib.redirect_stdout(io.StringIO()):
            return f(*a)

    def isaretle(self, sonuc=lambda m: ("[bölüm]/1", "doğru")):
        satirlar = dl.oku(self.liste).split("\n")
        for i, s in enumerate(satirlar):
            h = dl.hucreler(s) if s.startswith("|") else []
            if len(h) == 5 and re.fullmatch(r"[0-9a-f]{8}", h[0]):
                h[3], h[4] = sonuc(dict(tur=h[1], madde=h[2]))
                satirlar[i] = "| " + " | ".join(dl.kacir(x) for x in h) + " |"
        self.yaz(self.liste, "\n".join(satirlar))

    def hatalar(self):
        return " / ".join(dl.listeyi_denetle("I-1")[0])

    def test_changed_sentence_loses_its_mark_and_others_keep_theirs(self):
        self.isaretle()
        self.yaz(self.liste, dl.oku(self.liste).replace("## Test kodları\n", "## Test kodları\n\nelle yazılan\n"))
        self.yaz(self.kitap, ORNEK.replace("Birinci cümle.", "Birinci cümle değişti."))
        self.assertIn("güncel değil", self.hatalar())
        self.calistir(dl.cikar, "I-1")
        _, kayitlar, elle, _ = dl.listeyi_oku(self.liste)
        self.assertEqual([k["madde"] for k in kayitlar.values() if not k["sonuc"]], ["Birinci cümle değişti."])
        self.assertIn("elle yazılan", elle)
        once = dl.oku(self.liste)
        self.calistir(dl.cikar, "I-1")
        self.assertEqual(dl.oku(self.liste), once, "değişiklik yokken liste aynı kalmalı")

    def test_code_mark_drops_when_code_changes(self):
        self.isaretle()
        self.yaz(self.kitap, ORNEK.replace("int x;   // yorum", "int x;   // başka yorum"))
        self.calistir(dl.cikar, "I-1")
        acik = [k["tur"] for k in dl.listeyi_oku(self.liste)[1].values() if not k["sonuc"]]
        self.assertEqual(acik, ["kod"])

    def test_finished_needs_every_item_evidence_and_second_look(self):
        def bitir():
            self.yaz(self.liste, dl.oku(self.liste).replace("**Durum:** sürüyor", "**Durum:** bitti"))
        bitir()
        self.assertIn("işaretsiz", self.hatalar())
        self.isaretle(lambda m: ("", "doğru"))
        self.assertIn("dayanak yazılmamış", self.hatalar())
        self.isaretle(lambda m: ("standartta yok", "eksik"))
        self.assertIn("açık madde", self.hatalar())
        self.isaretle()
        self.assertIn("ikinci göz yapılmamış", self.hatalar())
        self.calistir(dl.sec, "I-1")
        self.assertIn("ikinci gözün 10 maddesi boş", self.hatalar())
        self.yaz(self.liste, dl.oku(self.liste).replace(" |  |", " | aynı |"))
        self.assertEqual(self.hatalar(), "")
        self.assertEqual(self.calistir(dl.denetle, True), 0)

    def test_marked_allows_open_items_but_needs_second_look(self):
        self.isaretle(lambda m: ("[bölüm]/1", "doğru") if m["tur"] != "kod" else ("çıktı yanlış", "sorun"))
        self.yaz(self.liste, dl.oku(self.liste).replace("**Durum:** sürüyor", "**Durum:** işaretlendi"))
        self.assertIn("ikinci göz yapılmamış", self.hatalar())
        self.calistir(dl.sec, "I-1")
        self.yaz(self.liste, dl.oku(self.liste).replace(" |  |", " | aynı |"))
        self.assertEqual(self.hatalar(), "")
        self.yaz(self.kitap, ORNEK.replace("Birinci cümle.", "Birinci cümle değişti."))
        self.calistir(dl.cikar, "I-1")
        self.assertEqual(dl.listeyi_oku(self.liste)[0], "sürüyor")

    def test_results_are_written_all_or_none(self):
        def json_yaz(veri):
            yol = os.path.join(self.gecici, "sonuc.json")
            self.yaz(yol, json.dumps(veri, ensure_ascii=False))
            return [yol]
        ilk, ikinci = list(dl.listeyi_oku(self.liste)[1])[:2]
        once = dl.oku(self.liste)
        for bozuk in ({"00000000": {"sonuc": "doğru", "dayanak": "x"}}, {ikinci: {"sonuc": "tamam", "dayanak": "x"}}):
            with self.assertRaises(SystemExit):
                dl.isle("I-1", json_yaz({ilk: {"sonuc": "uygun"}, **bozuk}))
            self.assertEqual(dl.oku(self.liste), once)
        self.calistir(dl.isle, "I-1", json_yaz({ilk: {"sonuc": "eksik", "dayanak": "a | b\nc"}}))
        kayit = dl.listeyi_oku(self.liste)[1][ilk]
        self.assertEqual((kayit["sonuc"], kayit["dayanak"]), ("eksik", "a | b c"))
        with self.assertRaises(SystemExit):
            dl.isle("I-1", json_yaz({ilk: {"sonuc": "doğru", "dayanak": "x"}}))

    def test_printed_items_hide_results(self):
        self.isaretle(lambda m: ("gizli dayanak", "doğru"))
        cikti = io.StringIO()
        with contextlib.redirect_stdout(cikti):
            dl.yazdir("I-1")
        self.assertIn("Birinci cümle.", cikti.getvalue())
        self.assertNotIn("gizli dayanak", cikti.getvalue())

    def test_second_look_hides_first_result(self):
        self.isaretle(lambda m: ("gizli dayanak", "doğru"))
        self.calistir(dl.sec, "I-1")
        self.assertNotIn("gizli dayanak", dl.oku(self.liste).split(dl.AYRAC)[1])

    def test_normative_sentence_marked_as_plain_is_reported(self):
        self.isaretle(lambda m: ("önerge", "doğru") if m["tur"] == "not" else ("", "uygun"))
        hatalar, uyarilar, _ = dl.listeyi_denetle("I-1")
        self.assertEqual(hatalar, [])
        self.assertTrue(any("C++17'den beri tanımsızdır." in u for u in uyarilar))
        self.isaretle(lambda m: ("", "uygun"))
        self.assertIn("Standart Notu 'uygun' olamaz", self.hatalar())


if __name__ == "__main__":
    unittest.main()
