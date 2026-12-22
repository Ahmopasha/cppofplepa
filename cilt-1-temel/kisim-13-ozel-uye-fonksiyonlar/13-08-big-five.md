---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.8 Big-Five"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++20)"
---

## 13.8 Big-Five

Taşıma fonksiyonlarıyla birlikte kural beşe çıkar:

> **Big-Five:** Sonlandırıcı işlev, kopyalayan kurucu, kopyalayan atama, taşıyan kurucu
> ve taşıyan atama fonksiyonlarından **birini** yazmanız gerekiyorsa, **beşini birden**
> yazmanız gerekiyordur.

Bunun teknik bir sebebi de vardır: bu fonksiyonlardan birini bildirmek, diğerlerinin bir
kısmının derleyici tarafından yazılmasını engeller. Hangi bildirimin neyi engellediği
Cilt II, Kısım 2.2'deki tabloda.
