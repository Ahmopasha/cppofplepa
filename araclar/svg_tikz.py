"""Kitabın diyagramlarını (diyagramlar/*.svg) PDF için TikZ koduna çevirir.

Diyagramın tek kaynağı SVG'dir: GitHub onu doğrudan gösterir, PDF ise buradaki çeviriyi
kullanır. Böylece PDF üretmek için ayrı bir dönüştürücü program gerekmez ve yazılar kitabın
yazı tipiyle basılır.

SVG'nin yalnızca diyagramlarda kullanılan küçük bir bölümü desteklenir: g, rect, polyline,
polygon, text, title. Desteklenmeyen bir öğe ya da nitelik sessizce atlanmaz, ValueError verir.
"""
import re
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
PUNTO = 0.72        # bir SVG biriminin PDF'teki karşılığı (pt)
MIRAS = {"font-family", "font-size", "font-weight", "fill", "stroke", "stroke-width",
         "stroke-dasharray", "text-anchor"}
KENDI = {"g": set(), "rect": {"x", "y", "width", "height", "rx"}, "polyline": {"points"},
         "polygon": {"points"}, "text": {"x", "y"}}
YASLAMA = {"start": "base west", "middle": "base", "end": "base east"}
OZEL = {"\\": r"\textbackslash{}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}",
        "-": "-{}", **{c: "\\" + c for c in "{}_&#%$"}}


def renk(deger):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", deger):
        raise ValueError(f"renk '#rrggbb' biçiminde olmalı: {deger!r}")
    return "{rgb,255:red,%d;green,%d;blue,%d}" % tuple(int(deger[i:i + 2], 16) for i in (1, 3, 5))


def bicim(n):
    secenek = []
    if n.get("fill", "#000000") != "none":
        secenek.append("fill=" + renk(n.get("fill", "#000000")))
    if n.get("stroke", "none") != "none":
        secenek.append("draw=" + renk(n["stroke"]))
        secenek.append(f"line width={float(n.get('stroke-width', 1)) * PUNTO:.2f}pt")
        if "stroke-dasharray" in n:
            dolu, bos = (float(s) * PUNTO for s in n["stroke-dasharray"].split())
            secenek.append(f"dash pattern=on {dolu:.2f}pt off {bos:.2f}pt")
    return ",".join(secenek)


def noktalar(metin):
    return [f"({float(x):g},{float(y):g})" for x, y in (c.split(",") for c in metin.split())]


def yazi(n, metin):
    boy = float(n.get("font-size", 16)) * PUNTO
    yazi_tipi = r"\ttfamily" if "mono" in n.get("font-family", "").lower() else r"\sffamily"
    if n.get("font-weight") == "bold":
        yazi_tipi += r"\bfseries"
    metin = "".join(OZEL.get(c, c) for c in metin)
    return (f"\\node[anchor={YASLAMA[n.get('text-anchor', 'start')]},inner sep=0pt,outer sep=0pt,"
            f"text={renk(n.get('fill', '#000000'))}] at ({float(n['x']):g},{float(n['y']):g}) "
            f"{{\\fontsize{{{boy:.2f}}}{{{boy * 1.2:.2f}}}\\selectfont{yazi_tipi} {metin}}};")


def cevir_oge(oge, miras):
    ad = oge.tag.replace(SVG, "")
    if ad == "title":
        return []
    if ad not in KENDI:
        raise ValueError(f"desteklenmeyen öğe: <{ad}>")
    fazla = set(oge.attrib) - MIRAS - KENDI[ad]
    if fazla:
        raise ValueError(f"<{ad}> öğesinde desteklenmeyen nitelik: {', '.join(sorted(fazla))}")
    n = {**miras, **oge.attrib}
    if ad == "g":
        return [s for alt in oge for s in cevir_oge(alt, n)]
    if ad == "text":
        if len(oge):
            raise ValueError("<text> içinde alt öğe desteklenmiyor")
        return [yazi(n, oge.text or "")]
    if ad == "rect":
        x, y, w, h = (float(n[a]) for a in ("x", "y", "width", "height"))
        kose = f"rounded corners={float(n['rx']) * PUNTO:.2f}pt," if "rx" in n else ""
        return [f"\\path[{kose}{bicim(n)}] ({x:g},{y:g}) rectangle ({x + w:g},{y + h:g});"]
    cizgi = " -- ".join(noktalar(n["points"])) + (" -- cycle" if ad == "polygon" else "")
    return [f"\\path[{bicim(n)}] {cizgi};"]


def cevir(svg_metni):
    """SVG metnini, kitaba \\input ile alınabilen bir tikzpicture ortamına çevirir."""
    kok = ET.fromstring(svg_metni)
    if kok.tag != SVG + "svg":
        raise ValueError("kök öğe <svg> değil")
    satirlar = [s for oge in kok for s in cevir_oge(oge, {})]
    return "\n".join([f"\\begin{{tikzpicture}}[x={PUNTO}pt,y=-{PUNTO}pt]", *satirlar,
                      "\\end{tikzpicture}"]) + "\n"
