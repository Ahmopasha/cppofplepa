---
cilt: "II — İleri"
kisim: "1 — Değer Kategorileri ve Referans Semantiği"
baslik: "1.1.1 Modeli üreten iki eksen"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

### 1.1.1 Modeli üreten iki eksen

Cilt I'de üç kategori operasyonel olarak sıralanmıştı. Bu üçlü keyfi değildir; iki
ikili sorunun kesişiminden doğar:

- İfadenin bir **kimliği** var mı? Yani belirli bir nesneye ya da fonksiyona karşılık
  geliyor mu? Bir isimle temsil edilmesi şart değildir. L-Value'ların adresi, bit alanları
  (Cilt I, Kısım 12.11) dışında, yerleşik `&` operatörüyle alınabilir; X-Value'ların
  kimliği olduğu hâlde adresi alınamaz.
- İfadenin **kaynakları devralınabilir** mi?

|  | Kimliği var | Kimliği yok |
|---|---|---|
| **Kaynağı devralınabilir** | X-Value | PR-Value |
| **Kaynağı devralınamaz** | L-Value | *(ayrı kategori yok)* |

Dördüncü göz için ayrı bir kategori yoktur. Kimliği de, devralınacak bir kaynağı da
olmayan ifadeler vardır (ör. türü `void` olan bir çağrı); standart onları da PR-Value
sayar (Kısım 1.1.5).

Cilt I'de "R-Value" diye tek kalemde geçen şey aslında bu tablonun **üst satırıdır**:

- **R-Value** = PR-Value ∪ X-Value — kaynağı devralınabilenler
- **GL-Value** = L-Value ∪ X-Value — kimliği olanlar

Bunlara **bileşik kategoriler** *(mixed categories)* denir; ilk üçü ise **birincil
kategorilerdir** *(primary categories)*. Bir ifade her an birincil kategorilerden tam
olarak birine aittir. Aşağıdaki şekil iki bileşik kategorinin nasıl kesiştiğini gösterir;
örneklerdeki `x` bir `int` değişkenidir:

![GL-Value kümesi (kimliği var) L-Value ile X-Value'yu, R-Value kümesi (kaynağı devralınabilir) X-Value ile PR-Value'yu içerir; X-Value iki kümenin kesişimindedir. Örnekler: L-Value için x, X-Value için std::move(x), PR-Value için 10.](../../diyagramlar/deger-kategorileri.svg)

X-Value her iki bileşiğe de dahildir. Modelin gerilim noktası orasıdır ve taşıma
semantiğinin tamamı o gözün üzerine kurulur.

Cilt I'deki "geçici olan" tarifi, PR-Value'nun kaba karşılığıydı. Kesin tarif, dördüncü
göz için verilen kayıtla birlikte, tablodaki gibidir.
