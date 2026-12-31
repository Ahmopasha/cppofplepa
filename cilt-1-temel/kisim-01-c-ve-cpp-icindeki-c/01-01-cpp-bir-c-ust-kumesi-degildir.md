---
cilt: "I — Temel"
kisim: "1 — C ve C++ İçindeki C"
baslik: "1.1 C++ bir C üst kümesi değildir"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 1.1 C++ bir C üst kümesi değildir

Yaygın bir yanlış, C++'ın C'yi tamamen kapsadığıdır. Geçerli birçok C programı C++
derleyicisinden geçmez.

Bu bölüm, C bilen okuyucu için farkları toplar; "C" derken C17 kastedilir, C23 bazı
farkları kapatmıştır. C bilmiyorsanız bölümü atlayabilir, sonraki bölümler buraya atıf
verdikçe ilgili alt başlığı okuyabilirsiniz. En sık gerekecek olanlar: `void*` dönüşümü
(Kısım 1.4), `nullptr` (Kısım 1.5), numaralandırıcı ve temel tür terimleri (Kısım 1.8), C
başlıklarının C++ karşılıkları ve dil bağlantısı (Kısım 1.10).
