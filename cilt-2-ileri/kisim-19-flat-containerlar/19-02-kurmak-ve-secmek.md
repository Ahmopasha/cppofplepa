---
cilt: "II — İleri"
kisim: "19 — Flat Container'lar"
baslik: "19.2 Kurmak ve seçmek"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 19.2 Kurmak ve seçmek

*Flat container*'da bir anahtarı aramak `std::map`'teki gibi logaritmik zaman alır. Tek
bir eleman eklemek ya da silmek ise **lineer** zaman alır: eklenen ya da silinen elemanın
arkasındakiler kaydırılır. Bu yüzden *flat container*'ı eleman eleman doldurmak yerine
verileri toplu verin:

```cpp
std::vector<int> nolar{42, 7, 19};
std::vector<std::string> adlar{"ece", "can", "ali"};

/*
* 7 can, 19 ali, 42 ece
*/
std::flat_map<int, std::string> ogrenci{std::move(nolar), std::move(adlar)};

ogrenci.insert({{30, "naz"}, {3, "efe"}});      // toplu ekleme
```

`std::flat_map`'in iki kap alan kurucu işlevi kapları devralır, sıralamayı bir kez yapar
ve yinelenen anahtarları siler; aynı anahtarla verilen değerlerden hangisinin kalacağı
belirtilmemiştir (`std::flat_multimap`'te yinelenenler silinmez, hepsi kalır). Kapların
eleman sayısı aynı olmalıdır; değilse davranış tanımsızdır. N elemanlı bir *flat
container*'a M elemanı toplu eklemek N + M log M ile orantılı zaman alır; tek tek eklemek
ise her eleman için ayrı bir lineer kaydırma demektir. Veri zaten sıralı ve yinelenmesizse
`std::sorted_unique` etiketi sıralamayı atlatır:

```cpp
std::flat_set<int> asal{std::sorted_unique, {2, 3, 5, 7, 11}};
```

Etiket bir istek değil, bir sözdür. *Flat container* bunu denetlemek zorunda değildir;
veri sıralı değilse ya da yinelenen eleman içeriyorsa davranış tanımsızdır.

Birçok değişiklik yapılacaksa kaplar dışarı alınıp elle düzenlenebilir:

<!-- kod-baglam
#include <flat_map>
extern std::flat_map<int, std::string> ogrenci;
-->
```cpp
auto k = std::move(ogrenci).extract();          // k.keys ve k.values; ogrenci boş
for (int& no : k.keys) no += 1000;              // sıra bozulmaz
ogrenci.replace(std::move(k.keys), std::move(k.values));
```

Buradaki `extract`, `std::map`'in tek bir düğümü çıkaran `extract`'inden farklıdır;
*flat container*'larda düğüm olmadığı için düğüm taşıyan işlemler de yoktur.
`replace`'e verilen anahtarlar sıralı ve yinelenmesiz, iki kabın eleman sayısı da aynı
olmalıdır; bunu sağlamak programcının işidir, sağlanmazsa davranış tanımsızdır.
`std::flat_set`'te `extract` elemanların tutulduğu tek kabı döndürür, `replace` de tek
kap alır.

| | `std::map` | `std::flat_map` | `std::unordered_map` |
|---|---|---|---|
| Elemanların sırası | anahtara göre | anahtara göre | belirtilmemiş |
| Arama | logaritmik | logaritmik | ortalama sabit |
| Tek eleman ekleme | logaritmik | lineer | ortalama sabit |
| Ekleme sonrası iteratörler | geçerli | geçersiz olabilir | geçersiz olabilir |
| Ekleme sonrası referanslar | geçerli | geçersiz olabilir | geçerli |

*Flat container*, bir kez kurulup sonra çoğunlukla aranan ve dolaşılan veriler için
uygundur: elemanlar yan yana durduğu için düğüm başına ek bellek gerekmez, arama ve
dolaşma da önbelleği daha iyi kullanır. Bu, karmaşıklık sınıfını değiştirmez; kazanç
ölçülerek görülür. *Flat container* sürekli büyüyüp küçülüyorsa ya da elemanlarına
gösterici saklanıyorsa onun yerine, anahtar sırası gerekiyorsa `std::map`, gerekmiyorsa
`std::unordered_map` kullanın.

Bir üye fonksiyon, örneğin bir ekleme ya da silme, hata gönderirse elemanların sıralı
olduğu, `std::flat_map`'te iki kabın birbirine uyduğu da yine güvence altındadır, ama
*flat container* bunun için boşaltılabilir. `std::map`'te tek eleman eklerken geçerli olan
güçlü garantiye (Kısım 13.1) burada bu yüzden güvenilemez.
