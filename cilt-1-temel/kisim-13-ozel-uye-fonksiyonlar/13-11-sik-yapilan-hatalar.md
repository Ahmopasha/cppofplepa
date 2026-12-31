---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.11 Sık yapılan hatalar"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 13.11 Sık yapılan hatalar

**Kopyalama fonksiyonlarında bir elemanı atlamak.** Kopyalayan kurucu işlevin ilk değer
verme listesinde atladığınız eleman kopyalanmaz; Kısım 12.10'daki kurala göre ilk değer
alır (yerleşik türlerde belirsiz değerle kalabilir). Kopyalayan atama fonksiyonunda
atladığınız eleman ise **eski değerinde** kalır. İkisi de geçerli koddur (kopyalayan
kurucuda, eleman Kısım 12.10'daki kurala göre ilk değer alabiliyorsa) ve standart bir tanı
istemez; program sessizce yanlış çalışır. Belirsiz değerli bir `int` elemanı okumak ise
tanımsız davranıştır.

***Self-assignment*'ı düşünmemek.** Kaynak yöneten bir sınıfta kopyalayan atama
fonksiyonu, önce eski kaynağı serbest bırakıp sonra yenisini kopyalıyorsa, `a = a;`
durumunda kendi kaynağını serbest bırakıp ardından serbest bırakılmış bellekten
kopyalamaya çalışır; bu tanımsız davranıştır.

**Taşıyan fonksiyonda kaynağı devralınmış nesneyi kaynağın sahibi olarak bırakmak.**
Kısım 13.7'de anlatıldı; **çift serbest bırakmaya** *(double free)* yol açar.

**Big-Five'ı ezberleyip Rule of Zero'yu atlamak.** Beş fonksiyonu doğru yazabiliyor olmak,
onları yazmanız gerektiği anlamına gelmez.
