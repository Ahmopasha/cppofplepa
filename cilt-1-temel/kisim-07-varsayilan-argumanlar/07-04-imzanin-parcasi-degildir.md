---
cilt: "I — Temel"
kisim: "7 — Varsayılan Argümanlar"
baslik: "7.4 İmzanın parçası değildir"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
kutular: ["Standart Notu — C++20"]
---

## 7.4 İmzanın parçası değildir

Hangi varsayılan argümanın kullanılacağı
**çalışma zamanında değil, derleme sırasında, çağrı yerinde görülen bildirime göre**
belirlenir; değeri ise varsayılan argümanın kullanıldığı her çağrıda yeniden hesaplanır.
Sanal fonksiyonlarda hangi varsayılan argümanın kullanılacağını nesnenin değil, çağrıda
kullanılan göstericinin ya da referansın türü belirler; bu bir tuzağa dönüşür; geçersiz
kılan fonksiyonda farklı varsayılan argüman vermeyin (Kısım 17.10).

Varsayılan argüman imzanın parçası olmadığı için (Kısım 9.2) onu eklemek ya da çıkarmak
fonksiyonun imzasını değiştirmez; çağrı yerinde uygulandığı için de yalnızca o bildirimi
gören çeviri birimlerindeki çağrıları etkiler. Kurucu işlevlerde bir sonucu daha vardır:
bütün parametreleri varsayılan argümanlı bir kurucu işlev varsayılan kurucu işlev
(Kısım 12.8), ilk parametresi kendi sınıfına L-Value referans olan ve sonraki
parametreleri varsayılan argümanlı olan (ör. `Myclass(const Myclass&, int = 0)`) ise
kopyalayan kurucu işlev (Kısım 13.3) sayılır.

Standart, varsayılan argümanı da ODR açısından bir tanım sayar (Kısım 2.7): `inline`
fonksiyon tanımları gibi birden çok çeviri biriminde bulunabilir, ama aynı kapsamda
bulunduğu her birimde aynı olmalıdır. Bu yüzden aynı fonksiyonun aynı parametresine farklı
çeviri birimlerinde, aynı kapsamda (ör. ikisi de bütün fonksiyonların dışında) farklı
varsayılan argüman vermek programı hatalı yapar ve standart, gerçeklemenin bunu her
durumda bildirmesini istemez. `inline` bir fonksiyonda (Kısım 11) ayrıca fonksiyonun
tanımlandığı her çeviri biriminde aynı parametrelere aynı varsayılan argümanlar verilmiş
olmalıdır; birinde verilip ötekinde verilmemesi de programı hatalı yapar ve standart,
gerçeklemenin bunu bildirmesini istemez.

> **Standart Notu — C++20**
> **C++20 öncesi:** Farklı çeviri birimlerindeki varsayılan argümanların aynı olma koşulu,
> bir isim alanında (global isim alanı dahil) bildirilen, `inline` olmayan ve şablon da
> olmayan fonksiyonlar için yoktu.
> **C++20 ile:** Aynı fonksiyonun aynı parametresine farklı çeviri birimlerinde, aynı
> kapsamda farklı varsayılan argüman vermek bu fonksiyonlarda da programı hatalı yapar;
> standart, gerçeklemenin bunu her durumda bildirmesini istemez.
