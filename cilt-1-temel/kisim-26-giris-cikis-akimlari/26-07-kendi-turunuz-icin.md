---
cilt: "I — Temel"
kisim: "26 — Giriş–Çıkış Akımları"
baslik: "26.7 Kendi türünüz için `<<`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 26.7 Kendi türünüz için `<<`

Kısım 14.5'te anlatıldı; burada tekrarlanmıyor. Özet: sınıfın üyesi olamaz, sınıfın
bulunduğu isim alanında yazılır, akımı referansla alır ve referansla döndürür. Okuma için
`>>` de aynı biçimde yazılır, ancak okunan nesneyi `const` olmayan referansla alır; onun
örneği de Kısım 14.5'tedir.

```cpp
std::ostream& operator<<(std::ostream& os, const Kesir& k)
{
    return os << k.pay << '/' << k.payda;
}
```

Akım nesnesini `std::ostream&` olarak alın, `std::cout` olarak değil; fonksiyonunuz
böylece dosya ve yazı akımlarıyla da çalışır.
