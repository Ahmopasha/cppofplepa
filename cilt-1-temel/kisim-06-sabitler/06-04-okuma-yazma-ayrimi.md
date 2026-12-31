---
cilt: "I — Temel"
kisim: "6 — Sabitler"
baslik: "6.4 Okuma / yazma ayrımı"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 6.4 Okuma / yazma ayrımı

> **Yalnızca okumak için kullandığınız referans `const T&`, gösterici `const T*`
> olmalıdır; yazmak için kullandıklarınız `T&` ve `T*`.**

Göstericinin kendisinin `const` olması (`T* const`, Kısım 6.3) yazmayı engellemez; burada
söz konusu olan, gösterilen türün `const`luğudur. Kuralın en sık uygulandığı yer fonksiyon
parametreleridir (Kısım 8.5), ama kapsamı daha geniştir: bir nesneyi değiştirmeyecek her
referans ve gösterici ona uymalıdır.

Kazancı iki yönlüdür. Derleyici, yanlışlıkla yazma girişimlerini yakalar. Ve kodu okuyan
kişi, bildirime bakarak niyeti anlar.

`const`'u baştan yazın; sonradan eklemek zordur. Nesneyi değiştirmediği hâlde `T&` alan
bir fonksiyona `const` nesne, `T*` alan bir fonksiyona da `const` nesnenin adresi
geçirilemez; onu çağıran kod da `const` olmayan nesnelerle çalışmak zorunda kalır ve
zincir büyür. Üye fonksiyonlardaki karşılığı Kısım 12.7'de.
