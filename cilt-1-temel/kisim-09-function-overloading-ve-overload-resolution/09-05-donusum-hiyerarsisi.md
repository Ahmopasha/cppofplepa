---
cilt: "I — Temel"
kisim: "9 — Function Overloading ve Overload Resolution"
baslik: "9.5 Dönüşüm hiyerarşisi"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 9.5 Dönüşüm hiyerarşisi

Birden fazla uygun aday varsa, argümanlardan parametrelere yapılacak dönüşümler
karşılaştırılır. Üç kategori vardır ve aralarındaki sıra kesindir:

```
standart dönüşüm  >  kullanıcı tanımlı dönüşüm  >  variadic dönüşüm
        (en iyi)                                      (en kötü)
```

**Standart dönüşüm** *(standard conversion)* — dilin kendi kurallarıyla yapılan
dönüşümler.

**Kullanıcı tanımlı dönüşüm** *(user-defined conversion)* — normalde geçersiz olan bir
dönüşümün, bir sınıfın (`std::string` gibi kütüphane sınıfları dahil) dönüştüren kurucu
işlevi (Kısım 12.13) veya tür dönüştürme operatör fonksiyonu (Cilt II, Kısım 16.1)
sayesinde geçerli hâle gelmesi.

**Variadic dönüşüm** *(ellipsis conversion)* — argümanın, C'den gelen ve parametre
listesinin sonuna yazılan `...` ile (ör. `int printf(const char*, ...);`) karşılanması.
Değişken sayıda parametre alan şablonlar (Cilt II, Kısım 4.5) bu kategoriye girmez.

Bir argüman için aynı kategoride dönüşüm gerektiren birden fazla uygun aday varsa,
kategorinin kendi içindeki sıraya bakılır (standart dönüşümler için Kısım 9.6; aynı
sıradaki dönüşümleri ayıran ek kurallar da vardır, ör. referans bağlamada değer
kategorisi: Cilt II, Kısım 1.1.6); bunlarla da ayrılamazlarsa o argüman bakımından
eşittirler ve çağrının sonucunu Kısım 9.7'deki kural belirler.
