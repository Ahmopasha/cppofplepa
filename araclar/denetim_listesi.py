#!/usr/bin/env python3
"""C++ Başvuru Kitabı — tam denetimin check-list'i.

Bir kısmın bütün içeriğini maddelere ayırır ve tarama/tam-denetim/ altında bir liste
dosyası üretir. Neyin listeye gireceğini denetleyen seçmez: kitaptaki her cümle, tablo
satırı, kod bloğu ve şekil bir maddedir; atıflar, Standart Notu kutuları ve başlıklar için
ayrıca madde açılır. Kurallar BAKIM.md'de, sıra YOL_HARITASI.md, "Aşama 5"te.

MADDE. Her maddenin özeti (ilk sütun) bölüm numarasından ve metninden hesaplanır. Kitaptaki
cümle değişince özeti de değişir: eski işaret düşer, yeni cümle işaretsiz gelir. Öteki
maddelerin işaretleri korunur.

    cümle    metindeki bir cümle ya da liste öğesi
    tablo    kitap tablosunun bir satırı
    kod      kod bloğu (derlenmesini kod_denetimi.py denetler; burada anlatılanı gösterip
             göstermediğine ve çıktının metinle uyuşup uyuşmadığına bakılır)
    not      Standart Notu kutusunun sürüm ve önerge bilgisi (cümleleri ayrıca listelenir)
    şekil    diyagram ve alternatif metni
    atıf     dosyanın gösterdiği başlık
    başlık   dosyanın başlıkları ve terimleri

SONUÇ. Son sütuna yazılır:

    doğru         normatif iddia; dayanağı yazılmış ve bütün parçaları denetlenmiş
    uygun         normatif iddia içermeyen cümle ya da sorunsuz madde
    düzeltilmeli, eksik, gerçekleme, biçim, sorun
                  düzeltme bekliyor; kitap düzeltilince madde yeniden açılır
    kapatıldı     sorun gerekçesiyle olduğu gibi bırakıldı

"uygun" dışındaki her sonuç "Dayanak" sütununu ister.

DURUM. "sürüyor"; "işaretlendi" (bütün maddeler işaretli, ikinci göz yapılmış, düzeltmeler
bekliyor); "bitti" (düzeltme bekleyen madde de kalmamış).

Kullanım (depo kökünden):
    python3 araclar/denetim_listesi.py cikar II-17     listeyi üret ya da güncelle
    python3 araclar/denetim_listesi.py cikar genel     ön metinler ve cilt geçişleri
    python3 araclar/denetim_listesi.py yazdir II-17    maddeleri sonuçları göstermeden yazdır
                                                       (denetleyene ve ikinci göze verilir)
    python3 araclar/denetim_listesi.py isle II-17 a.json b.json
                                                       {"özet": {"sonuc": "", "dayanak": ""}}
                                                       biçimindeki sonuçları listeye yaz
    python3 araclar/denetim_listesi.py sec II-17       ikinci göz için rastgele seçim yap
    python3 araclar/denetim_listesi.py denetle         bütün listeleri kitapla karşılaştır;
                                                       açık madde ve hataları bildir
    python3 araclar/denetim_listesi.py denetle --kati  liste bozuksa ya da durumu maddeleriyle
                                                       uyuşmuyorsa hata koduyla çık
    python3 araclar/denetim_listesi.py say             kitabın madde sayıları

Yalnızca Python 3.8+ standart kütüphanesi kullanılır.
"""
import argparse
import glob
import hashlib
import json
import os
import random
import re
import sys

import derle

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LISTE_KLASORU = os.path.join(KOK, "tarama", "tam-denetim")
CILTLER = {"I": "cilt-1-temel", "II": "cilt-2-ileri"}
AYRAC = "<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->"
SUTUNLAR = "| Özet | Tür | Madde | Dayanak | Sonuç |"

SONUCLAR = {"doğru", "uygun", "düzeltilmeli", "eksik", "gerçekleme", "biçim", "sorun", "kapatıldı"}
KAPALI = {"doğru", "uygun", "kapatıldı"}
DURUMLAR = ("sürüyor", "işaretlendi", "bitti")
IDDIA_TURLERI = {"cümle", "tablo", "not"}
IKINCI_GOZ_ORANI, IKINCI_GOZ_EN_AZ = 0.10, 10

# "uygun" (normatif iddia yok) denen cümlede bunlardan biri geçiyorsa bir kez daha bakılır.
NORMATIF = re.compile(
    r"tanımsız|belirsiz|geçersiz|sentaks hatası|derlenmez|garanti|standart (der|ister|söyle)|"
    r"zorunda|C\+\+\d\d|gerçeklemeye bağlı|\bhata verir|çift anlamlı", re.I)

# ---------------------------------------------------------------------------
# Kitabın maddelere ayrılması
# ---------------------------------------------------------------------------

def oku(yol):
    with open(yol, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n").lstrip("\ufeff")


def govde(metin):
    """Üst bilgiyi atar."""
    if metin.startswith("---\n"):
        son = metin.find("\n---\n", 4)
        if son >= 0:
            return metin[son + 5:]
    return metin


KISALTMA = re.compile(r"\b(?:bkz|ör|örn|vb|vs|vd|yy|No|s|m|md|[A-ZÇĞİÖŞÜ])$")


def cumlelere_ayir(metin):
    """Tek satıra indirilmiş paragrafı cümlelere böler. Kod yazımının içi bölünmez.

    Emin olunmayan yerde bölmez: birleşik kalan iki cümle tek maddede denetlenir, hiçbiri
    kaybolmaz."""
    maske = re.sub(r"(`+)(.+?)\1", lambda m: "K" * len(m.group(0)), metin)
    parcalar, bas = [], 0
    for m in re.finditer(r"[.?!…][\"”»')*_]*(?=\s+[\"“«'(*_]*[A-ZÇĞİÖŞÜK0-9])", maske):
        if maske[m.start()] == "." and KISALTMA.search(maske[bas:m.start()]):
            continue
        parcalar.append(metin[bas:m.end()].strip())
        bas = m.end()
    parcalar.append(metin[bas:].strip())
    sonuc = []
    for p in filter(None, parcalar):
        # "**Etiket.** Açıklama" tek maddedir.
        if sonuc and re.fullmatch(r"\*\*[^*]+\*\*", sonuc[-1]):
            sonuc[-1] += " " + p
        else:
            sonuc.append(p)
    return sonuc


def hucreler(satir):
    """Tablo satırının hücreleri; \\| ve kod içindeki kaçışlı çizgi korunur."""
    satir = satir.strip()
    satir = satir[1:] if satir.startswith("|") else satir
    satir = re.sub(r"(?<!\\)\|\s*$", "", satir)
    return [h.strip().replace("\\|", "|") for h in re.split(r"(?<!\\)\|", satir)]


def maddeler(metin, bolum, cilt):
    """Dosya gövdesini [(tür, metin, özetlenen)] listesine çevirir; hiçbir satır atlanmaz."""
    sonuc, basliklar = [], []
    satirlar = re.sub(r"<!--.*?-->", "", govde(metin), flags=re.S).split("\n")
    isaretler = re.findall(r"<!--\s*kod.*?-->", govde(metin), flags=re.S)

    def paragraf(tampon):
        if tampon:
            for c in cumlelere_ayir(re.sub(r"\s+", " ", " ".join(tampon)).strip()):
                sonuc.append(("cümle", c, c))
            tampon.clear()

    tampon, i, tablo = [], 0, None
    while i < len(satirlar):
        s = satirlar[i]
        kutuda = re.match(r"^\s*>\s?", s)
        ic = s[kutuda.end():] if kutuda else s
        duz = ic.strip()
        if not duz.startswith("|"):
            tablo = None
        if duz.startswith("```"):
            paragraf(tampon)
            j = i + 1
            while j < len(satirlar) and not satirlar[j].strip().lstrip("> ").startswith("```"):
                j += 1
            kod = "\n".join(satirlar[i + 1:j]).rstrip()
            ilk = next((x.strip() for x in kod.split("\n") if x.strip()), "")
            n = len([x for x in kod.split("\n") if x.strip()])
            sonuc.append(("kod", f"{n} satır, ilki: `{ilk}`".replace("``", "` `"), duz + "\n" + kod))
            i = j + 1
            continue
        if not duz or re.fullmatch(r"[-*_]{3,}", duz):
            paragraf(tampon)
        elif re.match(r"#{1,6}\s", duz):
            paragraf(tampon)
            basliklar.append(duz.lstrip("#").strip())
        elif duz.startswith("|"):
            paragraf(tampon)
            h = hucreler(duz)
            if tablo is None:
                tablo = h
                basliklar.append("tablo: " + " / ".join(h))
            elif not all(re.fullmatch(r":?-+:?", x) for x in h):
                yazi = "; ".join(f"{b}: {x}" if b else x for b, x in zip(tablo + [""] * len(h), h) if x)
                sonuc.append(("tablo", yazi, yazi))
        elif re.match(r"!\[.*\]\(.*\)$", duz):
            paragraf(tampon)
            alt, hedef = re.match(r"!\[(.*)\]\((.*)\)$", duz).groups()
            cizim = os.path.join(KOK, "diyagramlar", os.path.basename(hedef))
            ek = oku(cizim) if os.path.isfile(cizim) else ""
            sonuc.append(("şekil", f"{os.path.basename(hedef)}: {alt}", duz + ek))
        else:
            if kutuda and re.match(r"\*\*Standart Notu", duz):
                paragraf(tampon)
                sonuc.append(("not", duz.replace("**", ""), duz))
                i += 1
                continue
            # Liste öğesi ve kutudaki **Etiket:** satırı yeni maddeden başlar.
            if re.match(r"(?:[-*+]|\d+[.)])\s", duz) or (kutuda and re.match(r"\*\*[^*]+:?\*\*", duz)):
                paragraf(tampon)
                duz = re.sub(r"^(?:[-*+]|\d+[.)])\s+", "", duz)
            tampon.append(duz)
        i += 1
    paragraf(tampon)

    for a in atiflar("\n".join(satirlar), bolum, cilt):
        sonuc.append(("atıf", a, a))
    if basliklar:
        yazi = "; ".join(basliklar)
        sonuc.append(("başlık", yazi, yazi))
    if isaretler:
        # Kod denetiminin işaretleri okura görünmez; değişince kod maddeleri yeniden açılmalı.
        ozet = hashlib.sha256("\n".join(isaretler).encode("utf-8")).hexdigest()[:8]
        sonuc = [(t, m, o + ozet) if t == "kod" else (t, m, o) for t, m, o in sonuc]
    return sonuc


def atiflar(metin, bolum, cilt):
    """Metnin gösterdiği başlıklar, ilk geçiş sırasıyla ve yinelenmeden (çözümleme derle.py'nin)."""
    gorulen = []
    for parca, varsayilan in derle.atif_parcalari(metin, cilt):
        for m in derle.ATIF.finditer(parca):
            for yer in [m.group(2)] + re.findall(r"\d+(?:\.\d+)*", m.group(3) or ""):
                ad = f"Cilt {m.group(1) or varsayilan}, Kısım {yer}"
                if ad != f"Cilt {cilt}, Kısım {bolum}" and ad not in gorulen:
                    gorulen.append(ad)
    return gorulen


def bolum_no(yol):
    m = re.match(r"(\d+)-(\d+)(?:-(\d+))?-", os.path.basename(yol))
    return ".".join(str(int(x)) for x in m.groups() if x) if m else os.path.splitext(os.path.basename(yol))[0]


def kisim_dosyalari(ad):
    """Listenin kapsadığı dosyalar: kısma giren geçiş ve kısmın bütün başlıkları."""
    if ad == "genel":
        return [os.path.join(KOK, x) for x in
                ("cilt-1-temel/00-on-metin.md", "gecisler/ciltler-arasi/cilt-1-kapanis.md",
                 "cilt-2-ileri/00-on-metin.md", "gecisler/ciltler-arasi/cilt-2-acilis.md")]
    m = re.fullmatch(r"(I|II)-(\d+)", ad)
    if not m:
        raise SystemExit(f"HATA: '{ad}' anlaşılmadı (ör. I-8, II-17, genel)")
    cilt, no = CILTLER[m.group(1)], int(m.group(2))
    klasorler = glob.glob(os.path.join(KOK, cilt, f"kisim-{no:02d}-*", ""))
    if len(klasorler) != 1:
        raise SystemExit(f"HATA: Cilt {m.group(1)} Kısım {no} bulunamadı")
    gecis = os.path.join(KOK, "gecisler", cilt, f"kisim-{no - 1:02d}-{no:02d}.md")
    return ([gecis] if os.path.isfile(gecis) else []) + sorted(glob.glob(klasorler[0] + "*.md"))


def butun_adlar():
    adlar = []
    for kod, cilt in CILTLER.items():
        for d in sorted(glob.glob(os.path.join(KOK, cilt, "kisim-*", ""))):
            adlar.append(f"{kod}-{int(re.search(r'kisim-(\d+)-', d).group(1))}")
    return adlar + ["genel"]


def kismin_maddeleri(ad):
    """[(bölüm başlığı, dosya yolu, [madde sözlüğü])]"""
    sonuc = []
    for yol in kisim_dosyalari(ad):
        metin, bolum = oku(yol), bolum_no(yol)
        cilt = "II" if "cilt-2" in os.path.relpath(yol, KOK) else "I"
        m = re.search(r"^#+\s+(.*)$", govde(metin), re.M)
        baslik = m.group(1).strip() if m else f"Geçiş ({bolum})"
        sayac, liste = {}, []
        for tur, yazi, ozetlenen in maddeler(metin, bolum, cilt):
            anahtar = (tur, ozetlenen)
            sayac[anahtar] = sayac.get(anahtar, 0) + 1
            ham = "\x00".join([bolum, tur, ozetlenen, str(sayac[anahtar])])
            liste.append({"ozet": hashlib.sha256(ham.encode("utf-8")).hexdigest()[:8],
                          "tur": tur, "madde": yazi, "dayanak": "", "sonuc": ""})
        sonuc.append((baslik, os.path.relpath(yol, KOK).replace(os.sep, "/"), liste))
    return sonuc


# ---------------------------------------------------------------------------
# Liste dosyası
# ---------------------------------------------------------------------------

def liste_yolu(ad):
    if ad == "genel":
        return os.path.join(LISTE_KLASORU, "genel.md")
    kod, no = ad.split("-")
    return os.path.join(LISTE_KLASORU, f"cilt-{len(kod)}-kisim-{int(no):02d}.md")


def yoldan_ad(yol):
    m = re.fullmatch(r"cilt-([12])-kisim-(\d+)\.md", os.path.basename(yol))
    if m:
        return f"{'I' * int(m.group(1))}-{int(m.group(2))}"
    if os.path.basename(yol) != "genel.md":
        raise SystemExit(f"HATA: {os.path.relpath(yol, KOK)} bir liste adı değil")
    return "genel"


def kacir(metin):
    return metin.replace("|", "\\|")


def listeyi_oku(yol):
    """(durum, {özet: madde}, elle yazılan bölüm, ikinci göz satırları)"""
    metin = oku(yol)
    ust, _, elle = metin.partition(AYRAC)
    m = re.search(r"^\*\*Durum:\*\* (\w+)", ust, re.M)
    kayitlar = {}
    for s in ust.split("\n"):
        h = hucreler(s) if s.startswith("|") else []
        if len(h) == 5 and re.fullmatch(r"[0-9a-f]{8}", h[0]):
            kayitlar[h[0]] = dict(zip(("ozet", "tur", "madde", "dayanak", "sonuc"), h))
    goz = {}
    for s in elle.split("\n"):
        h = hucreler(s) if s.startswith("|") else []
        if len(h) >= 2 and re.fullmatch(r"[0-9a-f]{8}", h[0]):
            goz[h[0]] = h[-1]
    return (m.group(1) if m else ""), kayitlar, elle, goz


def ad_metni(ad):
    return "Ön metinler ve cilt geçişleri" if ad == "genel" else "Cilt {} Kısım {}".format(*ad.split("-"))


ELLE_SABLONU = """
## Test kodları

## İkinci göz

## Akıcılık notları
"""


def listeyi_yaz(ad, durum, bolumler, elle):
    satirlar = [f"# Tam denetim — {ad_metni(ad)}", "",
                "Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca \"Dayanak\" ve \"Sonuç\"",
                "sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.", "",
                f"**Durum:** {durum}", ""]
    for baslik, yol, liste in bolumler:
        satirlar += [f"## {baslik}", "", f"`{yol}`", "", SUTUNLAR, "|---|---|---|---|---|"]
        satirlar += ["| " + " | ".join(kacir(m[k]) for k in ("ozet", "tur", "madde", "dayanak", "sonuc")) + " |"
                     for m in liste]
        satirlar.append("")
    return "\n".join(satirlar) + AYRAC + "\n" + (elle.lstrip("\n") and "\n" + elle.lstrip("\n"))


def cikar(ad):
    yol = liste_yolu(ad)
    durum, eski, elle = "sürüyor", {}, ELLE_SABLONU
    if os.path.isfile(yol):
        durum, eski, elle, _ = listeyi_oku(yol)
    bolumler, korunan, toplam = kismin_maddeleri(ad), 0, 0
    for _, _, liste in bolumler:
        for m in liste:
            toplam += 1
            k = eski.pop(m["ozet"], None)
            if k and (k["sonuc"] or k["dayanak"]):
                m["dayanak"], m["sonuc"] = k["dayanak"], k["sonuc"]
                korunan += 1
    if durum != "sürüyor" and any(not m["sonuc"] for _, _, l in bolumler for m in l):
        durum = "sürüyor"
    os.makedirs(LISTE_KLASORU, exist_ok=True)
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(listeyi_yaz(ad, durum or "sürüyor", bolumler, elle))
    print(f"{os.path.relpath(yol, KOK)}: {toplam} madde, işareti korunan {korunan}, "
          f"kitapta artık olmayan {len(eski)}")
    for k in eski.values():
        if k["sonuc"]:
            print(f"  düşen: {k['ozet']} ({k['sonuc']}) {k['madde'][:90]}")


def yazdir(ad):
    for baslik, yol, liste in kismin_maddeleri(ad):
        print(f"\n## {baslik}\nDosya: {yol}\n")
        for m in liste:
            print(f"- {m['ozet']} [{m['tur']}] {m['madde']}")


def isle(ad, dosyalar):
    """JSON'daki sonuçları listeye yazar. Dolu bir maddeyi değiştirmez; hepsi ya da hiçbiri."""
    yol = liste_yolu(ad)
    if not os.path.isfile(yol):
        raise SystemExit(f"HATA: liste yok (denetim_listesi.py cikar {ad})")
    durum, kayitlar, elle, _ = listeyi_oku(yol)
    bolumler = kismin_maddeleri(ad)
    maddeler = {m["ozet"]: m for _, _, l in bolumler for m in l}
    for ozet, m in maddeler.items():
        k = kayitlar.get(ozet, m)
        m["dayanak"], m["sonuc"] = k["dayanak"], k["sonuc"]
    hatalar, yeni = [], 0
    for dosya in dosyalar:
        for ozet, v in json.loads(oku(dosya)).items():
            sonuc, dayanak = v["sonuc"].strip(), " ".join(v.get("dayanak", "").split())
            m = maddeler.get(ozet)
            if m is None:
                hatalar.append(f"{ozet}: kitapta böyle bir madde yok")
            elif sonuc not in SONUCLAR:
                hatalar.append(f"{ozet}: '{sonuc}' tanınan bir sonuç değil")
            elif m["sonuc"] and (m["sonuc"], m["dayanak"]) != (sonuc, dayanak):
                hatalar.append(f"{ozet}: listede zaten '{m['sonuc']}' yazıyor")
            else:
                yeni += not m["sonuc"]
                m["sonuc"], m["dayanak"] = sonuc, dayanak
    if hatalar:
        raise SystemExit("HATA: hiçbir şey yazılmadı\n  " + "\n  ".join(hatalar))
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(listeyi_yaz(ad, durum, bolumler, elle))
    print(f"{os.path.relpath(yol, KOK)}: {yeni} madde işlendi, "
          f"işaretsiz {sum(1 for m in maddeler.values() if not m['sonuc'])}")


# ---------------------------------------------------------------------------
# Denetim ve ikinci göz
# ---------------------------------------------------------------------------

def listeyi_denetle(ad):
    """(hatalar, uyarılar, sayaç) döndürür. Hata: liste kitapla uyuşmuyor ya da bozuk."""
    durum, kayitlar, _, goz = listeyi_oku(liste_yolu(ad))
    guncel = {m["ozet"]: m for _, _, l in kismin_maddeleri(ad) for m in l}
    hatalar, uyarilar = [], []
    eksik, fazla = set(guncel) - set(kayitlar), set(kayitlar) - set(guncel)
    if eksik or fazla:
        hatalar.append(f"liste güncel değil: {len(eksik)} yeni, {len(fazla)} kitapta olmayan madde "
                       f"(denetim_listesi.py cikar {ad})")
    sayac = {"toplam": len(guncel), "kapalı": 0, "açık": 0, "işaretsiz": 0}
    for ozet, m in guncel.items():
        k = kayitlar.get(ozet, m)
        if not k["sonuc"]:
            sayac["işaretsiz"] += 1
            continue
        if k["sonuc"] not in SONUCLAR:
            hatalar.append(f"{ozet}: '{k['sonuc']}' tanınan bir sonuç değil")
        elif k["sonuc"] != "uygun" and not k["dayanak"]:
            hatalar.append(f"{ozet}: '{k['sonuc']}' için dayanak yazılmamış")
        elif k["sonuc"] == "uygun" and m["tur"] == "not":
            hatalar.append(f"{ozet}: Standart Notu 'uygun' olamaz; sürüm ve önerge doğrulanıp 'doğru' yazılır")
        elif k["sonuc"] == "uygun" and m["tur"] in IDDIA_TURLERI and not k["dayanak"] \
                and NORMATIF.search(m["madde"]):
            uyarilar.append(f"{ozet}: normatif görünüyor ama 'uygun' denmiş: {m['madde'][:80]}")
        sayac["kapalı" if k["sonuc"] in KAPALI else "açık"] += 1
    if durum not in DURUMLAR:
        hatalar.append(f"durum '{durum}' tanınmıyor ({', '.join(DURUMLAR)})")
    if durum in ("işaretlendi", "bitti"):
        if sayac["işaretsiz"]:
            hatalar.append(f"'{durum}' denmiş, ama {sayac['işaretsiz']} işaretsiz madde var")
        if durum == "bitti" and sayac["açık"]:
            hatalar.append(f"'bitti' denmiş, ama {sayac['açık']} açık madde var")
        if not goz:
            hatalar.append(f"'{durum}' denmiş, ama ikinci göz yapılmamış (denetim_listesi.py sec {ad})")
        elif any(not v for v in goz.values()):
            hatalar.append(f"'{durum}' denmiş, ama ikinci gözün {sum(1 for v in goz.values() if not v)} maddesi boş")
    return hatalar, uyarilar, dict(sayac, durum=durum)


def denetle(kati):
    adlar = [yoldan_ad(y) for y in sorted(glob.glob(os.path.join(LISTE_KLASORU, "*.md")))]
    bozuk, biten = 0, 0
    for ad in adlar:
        hatalar, uyarilar, s = listeyi_denetle(ad)
        print(f"{ad_metni(ad)}: {s['durum']}; {s['toplam']} madde, kapalı {s['kapalı']}, "
              f"açık {s['açık']}, işaretsiz {s['işaretsiz']}")
        for x in hatalar:
            print("  HATA: " + x)
        for x in uyarilar:
            print("  uyarı: " + x)
        bozuk += len(hatalar)
        biten += s["durum"] == "bitti" and not hatalar
    print(f"Biten: {biten} / {len(butun_adlar())} liste")
    return 1 if kati and bozuk else 0


def sec(ad):
    """'doğru' denen iddiaların rastgele onda birini (en az on) ikinci göz bölümüne yazar."""
    yol = liste_yolu(ad)
    if not os.path.isfile(yol):
        raise SystemExit(f"HATA: liste yok (denetim_listesi.py cikar {ad})")
    _, kayitlar, elle, goz = listeyi_oku(yol)
    if goz:
        raise SystemExit("HATA: seçim zaten yapılmış; yeniden seçmek için İkinci göz tablosunu silin")
    if any(not k["sonuc"] for k in kayitlar.values()):
        raise SystemExit("HATA: işaretsiz madde var; seçim bütün maddeler işaretlenince yapılır")
    aday = sorted((k for k in kayitlar.values() if k["sonuc"] == "doğru"), key=lambda k: k["ozet"])
    n = min(len(aday), max(IKINCI_GOZ_EN_AZ, -(-len(aday) * IKINCI_GOZ_ORANI // 1)))
    secilen = random.SystemRandom().sample(aday, int(n))
    # İlk sonuç ve dayanağı bilerek yazılmaz.
    tablo = "\n".join(["| Özet | Madde | İkinci sonuç |", "|---|---|---|"]
                      + [f"| {k['ozet']} | {kacir(k['madde'])} |  |" for k in secilen])
    if "## İkinci göz\n" not in elle:
        elle = elle.rstrip("\n") + "\n\n## İkinci göz\n"
    elle = elle.replace("## İkinci göz\n", "## İkinci göz\n\n" + tablo + "\n", 1)
    metin = oku(yol)
    with open(yol, "w", encoding="utf-8", newline="\n") as f:
        f.write(metin.partition(AYRAC)[0] + AYRAC + elle)
    print(f"{len(aday)} 'doğru' iddiadan {len(secilen)} tanesi seçildi: {os.path.relpath(yol, KOK)}")


def say():
    genel = {}
    for ad in butun_adlar():
        s = {}
        for _, _, liste in kismin_maddeleri(ad):
            for m in liste:
                s[m["tur"]] = s.get(m["tur"], 0) + 1
                genel[m["tur"]] = genel.get(m["tur"], 0) + 1
        print(f"{ad}: {sum(s.values())} — " + ", ".join(f"{k} {v}" for k, v in s.items()))
    print(f"Toplam: {sum(genel.values())} — " + ", ".join(f"{k} {v}" for k, v in genel.items()))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description="Tam denetimin check-list'i")
    alt = ap.add_subparsers(dest="komut", required=True)
    for ad, aciklama in (("cikar", "listeyi üret ya da güncelle"), ("yazdir", "maddeleri sonuçsuz yazdır"),
                         ("sec", "ikinci göz için rastgele seç")):
        alt.add_parser(ad, help=aciklama).add_argument("kisim", nargs="+", help="ör. I-8, II-17, genel")
    a = alt.add_parser("isle", help="JSON'daki sonuçları listeye yaz")
    a.add_argument("kisim", help="ör. I-8, II-17, genel")
    a.add_argument("dosya", nargs="+")
    alt.add_parser("denetle", help="listeleri kitapla karşılaştır").add_argument("--kati", action="store_true")
    alt.add_parser("say", help="kitabın madde sayıları")
    arg = ap.parse_args()
    if arg.komut in ("cikar", "yazdir", "sec"):
        for k in arg.kisim:
            {"cikar": cikar, "yazdir": yazdir, "sec": sec}[arg.komut](k)
    elif arg.komut == "isle":
        isle(arg.kisim, arg.dosya)
    elif arg.komut == "say":
        say()
    else:
        sys.exit(denetle(arg.kati))


if __name__ == "__main__":
    main()
