---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.10 Bellek ayırıcı darboğazı"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.10 Bellek ayırıcı darboğazı

Standart, kütüphanenin global bellek ayırma ve bırakma fonksiyonlarının (`operator new`,
`operator delete`, `std::malloc`, `std::free` gibi) ve bunların yerine kullanıcının
koyduğu `operator new`/`operator delete` sürümlerinin *data race* üretmemesini şart koşar;
bunu nasıl sağlayacaklarını belirlemez. Birçok gerçeklemede genel amaçlı bellek ayırıcı
bütün iş parçacıklarınca paylaşılır ve kendi içinde senkronizasyon yapar. Çok sayıda küçük
nesne ayıran *concurrent* programlarda bu, ölçeklemeyi sınırlayan bir darboğaza
dönüşebilir; iş parçacığı sayısını artırmak hızı artırmayabilir.

Çözümlerden biri, iş parçacığına özel havuzlar kullanan bir bellek ayırıcı yazmaktır.
Kapların ayırma biçimini değiştiren bir bellek ayırıcının sağlaması gereken arayüz
Kısım 17.7'de anlatılır.
