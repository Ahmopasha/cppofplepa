---
tur: "kısım geçişi"
cilt: "I — Temel"
onceki: "Kısım 27 — Concurrency'ye Giriş"
sonraki: "Kısım 28 — Zaman Kütüphanesi"
yer: "Kısım 28 başlığının hemen altı, varsa kısım girişinden önce"
kaynak: "derleyen"
son_kontrol: "2026-12 (C++20)"
---

Kısım 27'nin örneklerinde bir işin ne kadar sürdüğü hiç sorulmadı. Bu bölüm süreleri,
zaman noktalarını ve saatleri ele alıyor: `std::chrono` kütüphanesi bunları ayrı
türlerle ifade eder ve birimlerini derleme zamanında denetler. Kütüphanenin birim bilgisi
derleme zamanında hesaplanan kesirlere dayanır; bölüm onlarla başlıyor.
