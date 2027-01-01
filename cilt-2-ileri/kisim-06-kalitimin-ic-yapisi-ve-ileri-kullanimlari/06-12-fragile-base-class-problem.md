---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.12 Fragile Base Class Problem"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.12 Fragile Base Class Problem

**Fragile base class problem**, taban sınıfta yapılan bir değişikliğin, sözdizimsel olarak
hiçbir şeyi bozmadan türemiş sınıfların davranışını hatalı hâle getirmesidir. Kalıtımın en
sinsi başarısızlık biçimidir.

Sayaç tutan bir küme sınıfı düşünün. Taban sınıfın sanal olmayan `add` ve `add_range`
fonksiyonları var; ikisi de işi `..._impl` fonksiyonlarına devrediyor, bunlar ise
`protected` ve sanal. Türemiş sınıf bu `_impl` fonksiyonlarını geçersiz kılıp önce sayacı
artırıyor, sonra taban sınıftakini çağırıyor.

Taban sınıfın ilk sürümünde `add_range_impl` elemanları doğrudan alttaki kaba ekliyorsa
sayaç doğru çalışır. Bir gün taban sınıfın bakımcısı onu, kod tekrarını azaltmak için
döngü içinde `add` çağıracak şekilde yeniden yazarsa her eleman iki kez sayılır: önce
türemiş sınıfın `add_range_impl`'i bütün aralığı, sonra döngüdeki her `add` çağrısıyla
türemiş sınıfın `add_impl`'i o elemanı. **Sayaç iki katına çıkar.**

Türemiş sınıf değişmedi. Taban sınıfın arayüzü değişmedi. Yine de davranış bozuldu.

Buna karşı savunma, taban sınıfın `_impl` fonksiyonlarının, sanal bir fonksiyonu çağıran
arayüz fonksiyonlarını ya da başka sanal fonksiyonları içeriden çağırmamasıdır;
çağırıyorlarsa bu, sınıfın belgesinde yazmalıdır. Kısım 6.6'daki NVI deyimi tek başına
yetmez: yukarıdaki taban sınıf da NVI düzenindedir; tek farkı, türemiş sınıf taban
sınıftakini çağırabilsin diye `_impl` fonksiyonlarının `private` değil `protected`
olmasıdır.
