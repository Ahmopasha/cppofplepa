---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.6 Big-Three"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 13.6 Big-Three

Yukarıdaki sınıf sonlandırıcı işleve ihtiyaç duyuyordu; çünkü kaynak yönetiyordu. Kaynak
yönetiyorsa kopyalaması da özel olmalıydı. Bu gözlem bir kurala dönüşür:

> **Big-Three:** Sonlandırıcı işlev, kopyalayan kurucu işlev ve kopyalayan atama
> fonksiyonundan **birini** yazmanız gerekiyorsa, muhtemelen **üçünü birden** yazmanız
> gerekiyordur.

Üçünden birini yazmanız çoğunlukla sınıfın bir kaynak yönettiği anlamına gelir; o durumda
diğer ikisinin varsayılan hâli de büyük ihtimalle yanlıştır. En sık karşılaşılan istisna,
taban sınıfa yalnızca `virtual` olsun diye yazılan sonlandırıcı işlevdir (Kısım 17.7).
