---
cilt: "II — İleri"
kisim: "2 — Taşıma Semantiği ve Bildirim Kuralları"
baslik: "2.5 Kaynağı devralınmış nesnenin durumu"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 2.5 Kaynağı devralınmış nesnenin durumu

Standart kütüphane türleri için verilen garanti, aksi belirtilmedikçe, **geçerli ama
belirtilmemiş bir durumdur.** Bazı türlerde durum belirtilmiştir; örneğin başka bir
nesneye taşınmış `std::unique_ptr` boştur.

Geçerli ama belirtilmemiş durumun pratik karşılığı üç maddedir. Nesnenin sonlandırıcı
işlevi güvenle çalışır. Tür atamayı destekliyorsa nesneye yeni bir değer atayabilirsiniz.
Ön koşulu olmayan işlemler (bir `std::vector` için `size()`, `empty()`, `clear()`)
çağrılabilir ve türü için belirtildiği gibi davranır; ön koşulu nesnenin değerine bağlı
işlemlerden (`front()`, `pop_back()`) önce ise bu koşul denetlenmelidir.

```cpp
std::string s(10000, 'A');
auto t = std::move(s);

s.size();          // tanımlı ama değeri garanti edilmiyor
s = "yeni";        // geçerli
std::cout << s;    // artık okunabilir
```

Aynı durum, elemanları taşıyarak kaydıran algoritmaların geride bıraktığı elemanlar için
de geçerlidir; örneğin `std::remove` sonrasında aralığın sonundakiler (Cilt I Kısım 23.7).

Kendi sınıfınızı yazarken aynı garantiyi vermeniz beklenir. "Kaynağı bırak" adımını
atlamak yalnızca çift serbest bırakma sorunu değil, bu sözleşmenin de ihlalidir.

Üçüncü parti kütüphaneler bu garantiyi vermek zorunda değildir.

### *Self-move assignment*

Bir nesneyi taşıyarak kendisine atamaya ***self-move assignment*** denir. Açıkça
`v = std::move(v);` yazılması enderdir; çoğu zaman iki indis ya da iki referans aynı
nesneyi gösterdiğinde ortaya çıkar:

```cpp
void tasi(std::vector<std::string>& v, std::size_t hedef, std::size_t kaynak)
{
    v[hedef] = std::move(v[kaynak]);        // hedef == kaynak ise self-move assignment
}
```

Standart kütüphane türlerinde sonuç yine, aksi belirtilmedikçe, geçerli ama belirtilmemiş
bir durumdur: program bozulmaz, ama nesnenin eski değerini koruduğuna güvenilemez.
`std::unique_ptr` için aksi belirtilmiştir; eski değerini korur.

Kendi sınıfınızda bu durumu siz düşünmelisiniz. Taşıyan atama fonksiyonu önce kendi
kaynağını geri verip sonra ötekininkini alıyorsa, iki nesne aynı olduğunda az önce geri
verdiği kaynağı yeniden sahiplenir. Kısım 2.9'daki `if (this != &other)` denetimi bunu
önler.

> **Standart Notu — C++23**
> **C++23 öncesi:** Kütüphane, R-Value referansa bağlanan bir argümana başka yoldan
> erişilmediğini varsayabilirdi; taşıyan atama için bir istisna yazılmamıştı.
> **C++23 ile:** Taşıyan atamaya verilen argümanın nesnenin kendisi olabileceği ve
> nesnenin, aksi belirtilmedikçe, geçerli ama belirtilmemiş bir durumda kalacağı açıkça
> söylenir.
> **Neden değişti:** Daha önceki bir düzeltme bu durumu yalnızca taşınarak atanabilme
> koşulunu sağladığı belirtilen türler için çözmüştü; öteki kütüphane türleri açıkta
> kalmıştı (LWG 2839).
