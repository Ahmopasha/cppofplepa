---
cilt: "II — İleri"
kisim: "2 — Taşıma Semantiği ve Bildirim Kuralları"
baslik: "2.1 Üç statü"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 2.1 Üç statü

Altı özel üye fonksiyonun her biri, her sınıf için üç statüden **tam olarak birindedir.**

**Not Declared.** Fonksiyon yoktur ve *overload resolution*'a hiç katılmaz. Çağrının
sonucunu kalan *overload*'lar belirler: uygun *overload* yoksa, çift anlamlılık varsa ya
da seçilen *overload* silinmiş veya erişilemezse çağrı sentaks hatasıdır. Örneğin taşıyan
kurucu bildirilmemişse X-Value (ör. `std::move(x)`) bir argüman, daha iyi eşleşen başka
bir *overload* yoksa, onu kabul eden, silinmemiş ve erişilebilir bir kopyalayan kurucuya
gider.

**Implicitly Declared.** Kullanıcı bildirmemiştir, derleyici durumdan vazife çıkarıp
bildirmiştir. İki alt hâli vardır: *implicitly defaulted* (derleyici gövdesini de yazar)
ve *implicitly deleted* (bildirir ama silinmiş olarak; örneğin bir veri elemanı
kopyalanamıyorsa).

**User Declared.** Kullanıcı bizzat bildirmiştir. Üç alt hâli vardır: **kullanıcının
sağladığı** *(user-provided)* (ilk bildiriminde `= default` ya da `= delete`
yazılmamıştır), ilk bildiriminde *defaulted* (`= default`), ilk bildiriminde *deleted*
(`= delete`). İlkinin gövdesini çoğu zaman kullanıcı yazar; istisnası Kısım 2.4'te.

Bu ayrım önemlidir çünkü **Not Declared ile Deleted aynı şey değildir.** Silinmiş
fonksiyon *overload resolution*'a katılır ve seçilirse hata verir; bildirilmemiş fonksiyon
ona hiç girmez, başka bir *overload* seçilebilir. Bir istisna vardır: örtülü bildirilen ya
da ilk bildiriminde `= default` yapılan bir taşıyan kurucu ya da taşıyan atama silinmiş
olarak tanımlanırsa *overload resolution*'da yok sayılır. Böylece X-Value (ör.
`std::move(x)`) argüman, bildirilmemiş durumdaki gibi, aynı koşulla kopyalayan fonksiyona
gider.
