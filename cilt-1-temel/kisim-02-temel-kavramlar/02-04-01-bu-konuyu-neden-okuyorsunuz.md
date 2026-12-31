---
cilt: "I — Temel"
kisim: "2 — Temel Kavramlar"
baslik: "2.4.1 Bu konuyu neden okuyorsunuz"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

### 2.4.1 Bu konuyu neden okuyorsunuz

Aşağıda dört **referans** *(reference)* bildirimi var. Referans, bir nesneye
bağlanan bir isimdir, çoğu zaman var olan bir nesnenin ikinci adıdır; türün ardından `&`
ya da `&&` yazılarak bildirilir (Kısım 8). Dört satırın ikisi derlenir, ikisi derlenmez:

```cpp
int x = 10;

int& a = x;           // geçerli
int& b = 10;          // sentaks hatası
const int& c = 10;    // geçerli
int&& d = x;          // sentaks hatası
```

Aradaki farkı açıklayan şeye ifadenin **değer kategorisi** *(value category)* denir. Bu
konuyu bilmeden yazılan kodda, derleyicinin neden şikâyet ettiği anlaşılmaz. Fonksiyon
parametrelerini doğru seçmek de buna bağlıdır.
