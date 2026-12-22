---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.1 Sanal gönderim nasıl çalışır"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 6.1 Sanal gönderim nasıl çalışır

Standart yalnızca sonucu belirler: sanal bir fonksiyon bir gösterici ya da referans
üzerinden çağrıldığında, nesnenin dinamik türündeki **son geçersiz kılan** *(final
overrider)* fonksiyon çalışır. Bir türün son geçersiz kılanı, fonksiyonun o türden tabana
doğru çıkıldığında rastlanan ilk bildirimidir. Bunun nasıl sağlanacağını standart
belirtmez. Yaygın gerçekleme şudur: sanal fonksiyonu olan her sınıf için fonksiyon
adreslerinden oluşan bir tablo, *vtable* üretilir; böyle bir sınıf türünden her nesneye de
bu tabloyu gösteren gizli bir gösterici, *vptr* eklenir.

Bu gerçeklemenin tipik sonuçları (standart bunları istemez):

- Sanal fonksiyonu olan bir sınıfın nesneleri gizli göstericiyi taşıdığı için büyür.
- Sanal çağrı bir dolaylılık katmanı ekler; çağrılacak fonksiyon derleme zamanında
  bilinmediğinde satır içi yerleştirme (Cilt I Kısım 11.2) genellikle yapılamaz.
- Nesnenin dinamik türü, çalışma zamanında `vptr`'nin hangi tabloyu gösterdiğinden okunur.

Bu maliyet çoğu uygulamada önemsizdir. Önem kazandığı yerler için Kısım 6.13'teki
alternatiflere bakın.
