---
cilt: "I — Temel"
kisim: "4 — Tür Çıkarımı"
baslik: "4.6 Sondan yazılan geri dönüş türü"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 4.6 Sondan yazılan geri dönüş türü

Geri dönüş türü, parametre listesinden **sonra** yazılabilir. Buna **sondan yazılan geri
dönüş türü** *(trailing return type)* denir:

```cpp
auto func(int x, int y) -> int;
```

Buradaki `auto` bir tür çıkarımı yapmaz; yalnızca "geri dönüş türü ileride yazılacak"
işaretidir.

Faydası, geri dönüş türünün karmaşık olduğu (örneğin bir dizi referansı, Kısım 8.8) ya da
parametrelere bağlı olduğu durumlarda ortaya çıkar. Normal yazımda parametreler henüz
bildirilmemiş olduğu için isimlerine başvuramazsınız; sondan yazımda başvurabilirsiniz.
Buna esas olarak şablon yazarken (Kısım 22) gerek duyulur: geri dönüş türü parametrelerden
`decltype` ile hesaplanır (Cilt II, Kısım 1.1.4).

C++14'ten itibaren geri dönüş türü tamamen çıkarılabilir:

```cpp
auto kare(int x) { return x * x; }    // int çıkarılır
```

Bu kullanımda geri dönüş türü tanımdaki `return` deyiminden çıkarılır, hiç `return` deyimi
yoksa `void` olur; bu yüzden fonksiyonu kullanan bir ifadeden (örneğin çağrıdan) önce
türün çıkarılmış olması gerekir. Fonksiyonun dışında bu, tanımın önce gelmesi demektir.
Fonksiyon kendi gövdesinde ise türü bir `return` deyiminden çıkarıldıktan sonra kendini
çağırabilir. Başlık ve kaynak dosyasıyla çalışırken bu kural, tanımın aynı çeviri
biriminde (Kısım 0.3) bulunması demektir. Başlık dosyasında yalnızca bildirimini verip
kaynak dosyada tanımladığınız bir fonksiyonda bu yazım işe yaramaz: fonksiyon başka kaynak
dosyalardan çağrılamaz. Tanımı birden çok kaynak dosyanın dahil ettiği bir başlık
dosyasına yazacaksanız fonksiyonu `inline` tanımlayın (Kısım 11.1).

Birden çok `return` deyimi varsa geri dönüş türü her birinden ayrı ayrı çıkarılır ve hepsi
aynı olmalıdır; türler arasında dönüşüm aranmaz (atılan `if constexpr` dallarındaki
`return` deyimleri sayılmaz; Cilt II, Kısım 5.4):

```cpp
auto kirp(double x)
{
    if (x > 0.0)
        return x;          // double
    return 0;              // sentaks hatası: int çıkarılır, önceki double
}
```

İkinci deyimi `return 0.0;` yapmak ya da geri dönüş türünü yazmak
(`auto kirp(double x) -> double`) yeter. Kural, geri dönüş türü yazılmamış lambda
ifadelerinde de aynıdır (Kısım 24.2).
