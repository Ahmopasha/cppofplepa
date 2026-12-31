---
cilt: "I — Temel"
kisim: "18 — Exception Handling"
baslik: "18.1 İki yaklaşım"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 18.1 İki yaklaşım

Bir fonksiyon, isteneni yapamadığında bunu çağırana nasıl bildirir? İki yaklaşım vardır.

**Hata kodu döndürmek.** Fonksiyon geri dönüş değeriyle veya bir çıkış parametresiyle
durumu bildirir. Çağıran kod her çağrıdan sonra denetim yapar.

**Hata göndermek.** Fonksiyon, sorunu tarif eden bir nesne gönderir ve programın akışı o
nesneyi karşılamaya hazır olan yere sıçrar. Bu kitap bu nesneye **hata** *(exception)*,
nesneyi göndermeye **hata göndermek** *(throw)*, karşılamaya da **yakalamak** *(catch)*
der; hatanın gönderilip ele alınmasının bütünü **hata yönetimidir**
*(exception handling)*. «Hata kodu», «sentaks hatası» gibi ifadelerde ise sözcük genel
anlamıyla kalır.

İkincisinin üstünlüğü, hatanın **oluştuğu yer** ile **ele alınacağı yerin** birbirinden
uzak olabilmesidir. Hata kodu yaklaşımında aradaki her katman kodu taşımak zorundadır;
hata gönderme yaklaşımında aradaki katmanlar hiçbir şey yapmaz.

Ayrıca bazı yerlerde hata kodunu geri dönüş değeriyle bildirmek mümkün ya da uygun
değildir: kurucu işlevlerin geri dönüş değeri yoktur, çoğu operatör fonksiyonunun geri
dönüş değeri ise işlemin sonucu için ayrılmıştır.
