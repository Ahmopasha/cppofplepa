---
cilt: "I — Temel"
kisim: "2 — Temel Kavramlar"
baslik: "2.7 One Definition Rule"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 2.7 One Definition Rule

Kısaca **ODR** denir ve iki kuraldan oluşur.

**Birincisi:** Bir çeviri biriminde, herhangi bir değişken, fonksiyon, sınıf,
numaralandırma veya şablonun **en fazla bir** tanımı bulunabilir.

**İkincisi:** Bütün programda, `inline` olmayan bir fonksiyonun ya da değişkenin **birden
fazla** tanımı bulunamaz; kullanılıyorsa **tam olarak bir** tanımı bulunmalıdır (yalnızca
`sizeof` içinde geçmek gibi bazı durumlar kullanım sayılmaz). Tanım eksikse ya da farklı
çeviri birimlerinde birden fazla tanım varsa program hatalıdır; standart, Kısım 0.3'te
anılan modül istisnası dışında, gerçeklemenin bunu bildirmesini istemez; bağlama adımı bir
kısmını bildirebilir.

Sınıflar, numaralandırmalar, `inline` fonksiyonlar (`constexpr` fonksiyonlar da örtülü
olarak `inline`'dır), C++17'den itibaren `inline` değişkenler ve şablonlar ise bu kurala
bağlı değildir: birden fazla çeviri biriminde tanımlanabilirler (C++20'nin adlandırılmış
modüllerine bağlı tanımlar bunun dışındadır; kitap modülleri anlatmıyor). Karşılığında bir
koşul gelir: **bütün tanımlar birbirinin aynısı olmak zorundadır.** `inline` fonksiyon ve
değişkenlerde ikinci bir koşul daha vardır: tanım, onu kullanan her çeviri biriminde
bulunmalıdır (Kısım 11.1). Tanımlar aynı olmazsa program hatalıdır, ama standart bunun
bildirilmesini istemez; program sessizce yanlış çalışabilir.

Bu yüzden sınıf tanımları başlık dosyasına konur ve o başlık her yerde aynı şekilde
dahil edilir. `inline` anahtar sözcüğünün ODR ile ilişkisi Kısım 11'de.
