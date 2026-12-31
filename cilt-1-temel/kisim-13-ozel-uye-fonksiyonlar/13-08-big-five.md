---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.8 Big-Five"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 13.8 Big-Five

Taşıma fonksiyonlarıyla birlikte kural beşe çıkar:

> **Big-Five:** Sonlandırıcı işlev, kopyalayan kurucu, kopyalayan atama, taşıyan kurucu ve
> taşıyan atama fonksiyonlarından **birini** yazmanız gerekiyorsa, muhtemelen **beşini
> birden** ele almanız gerekiyordur: her birini ya yazarsınız, ya derleyicinin yazacağı
> hâl doğruysa `= default` ile, ya da çağrılmasını yasaklamak istiyorsanız `= delete` ile
> bildirirsiniz (Kısım 13.10). Taşıyan fonksiyonları bilerek bildirmeden bırakmak da
> geçerlidir; o zaman, kopyalayan fonksiyonlar silinmemişse onlar çağrılır (Kısım 13.7).

Bunun teknik bir sebebi de vardır: bu fonksiyonlardan birini bildirmek, diğerlerinin bir
kısmının derleyici tarafından yazılmasını engeller. Hangi bildirimin neyi engellediği
Cilt II, Kısım 2.2'deki tabloda.
