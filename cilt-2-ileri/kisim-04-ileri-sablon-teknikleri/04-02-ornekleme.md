---
cilt: "II — İleri"
kisim: "4 — İleri Şablon Teknikleri"
baslik: "4.2 Örnekleme"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 4.2 Örnekleme

Şablon bir kod değil, kod üreten bir kalıptır. Derleyicinin bir şablondan gerçek kod
üretmesine **örnekleme** *(instantiation)* denir; üretilen ürüne **özelleştirme**
*(specialization)* denir.

Terim karışıklığına dikkat: "specialization" hem örnekleme ürününü hem de 4.3–4.4'teki
özelleştirme mekanizmasını adlandırır. Bağlamdan ayırt edilir.

Örnekleme iki şekilde tetiklenir. **Örtülü örnekleme** *(implicit instantiation)*,
şablonun kullanıldığı yerde kendiliğinden olur. **Açık örnekleme** ise elle istenir:

<!-- kod-baglam
template<typename T>
class Kutu {
    T icerik;
};
-->
```cpp
template class Kutu<int>;      // açık örnekleme tanımı
```

Açık örnekleme tanımı, özelleştirmeyi yazıldığı çeviri biriminde örnekler. Fonksiyon
şablonlarının ve sınıf şablonu üye fonksiyonlarının tanımları (geri dönüş türü
çıkarılanlar ile `inline` ya da `constexpr` olanlar dışında) bu sayede başlık dosyasından
çıkarılıp o çeviri birimine, açık örnekleme satırından önce konabilir; öteki çeviri
birimleri yalnızca bildirimi görür ve açıkça örneklenmiş özelleştirmeleri kullanır. Sınıf
şablonunun tanımı ise başlıkta kalır. Bedeli esnekliktir: hiçbir yerde açıkça
örneklenmemiş bir özelleştirme, fonksiyonun tanımını görmeyen bir çeviri biriminde
örnekleme gerektirecek biçimde kullanılırsa derleyicinin bildirmek zorunda olmadığı bir
hata olur.

Üye fonksiyonların tanımı başlıkta duruyorsa öteki çeviri birimleri, kullandıkları üye
fonksiyonları kendileri de örtülü olarak örnekler. Bunu **açık örnekleme bildirimi**
*(explicit instantiation declaration)* önler; `extern` ile başlar ve başlığa yazılır:

<!-- kod-baglam
template<typename T>
class Kutu {
    T icerik;
};
-->
```cpp
extern template class Kutu<int>;    // başlıkta: açık örnekleme bildirimi
template class Kutu<int>;           // tek bir kaynak dosyada: açık örnekleme tanımı
```

Bildirimi gören çeviri birimi, `Kutu<int>`'in üye fonksiyonlarını (geri dönüş türü
çıkarılanlar ile `inline` ya da `constexpr` olanlar dışında) örneklemez; programın başka
bir yerinde örneklendiklerini varsayar. Sınıf tanımının içinde tanımlanan üye fonksiyonlar
`inline` sayıldığı için (Cilt I, Kısım 11.3) yine örneklenebilir; ama aşağıdaki tanım
koşulu onlar için de geçerlidir. Bildirilen özelleştirme, bildirim olmasa örtülü örnekleme
gerektirecek biçimde kullanılıyorsa açık örnekleme tanımı programın tam bir yerinde
bulunmalıdır; hiç yoksa bu da derleyicinin bildirmek zorunda olmadığı bir hatadır.
