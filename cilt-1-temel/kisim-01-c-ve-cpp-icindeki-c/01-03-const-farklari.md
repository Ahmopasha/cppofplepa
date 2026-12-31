---
cilt: "I — Temel"
kisim: "1 — C ve C++ İçindeki C"
baslik: "1.3 `const` farkları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 1.3 `const` farkları

Kısım 6'da ayrıntılandırılır. Başlıca üç fark şunlardır:

- C++'ta `const` bir değişken tanımlarken ilk değer vermek zorunludur (Kısım 6.1).
- Sabit ifadeyle *(constant expression)* ilk değer almış `const` bir tamsayı, C++'ta sabit
  ifade gerektiren yerlerde kullanılabilir (Kısım 6.5).
- Bütün blokların dışında yazılan `const int n = 10;` tanımı C'de **dış bağlantılı**
  *(external linkage)*, C++'ta **iç bağlantılı** *(internal linkage)* bir değişken
  oluşturur: C'de `n` öteki kaynak dosyalardan da kullanılabilir, C++'ta tanımlandığı
  çeviri birimine aittir (Kısım 6.5).
