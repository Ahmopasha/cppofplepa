---
cilt: "I — Temel"
kisim: "22 — Şablonlara Giriş"
baslik: "22.5 Örnekleme"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++20)"
---

## 22.5 Örnekleme

Şablon bir kod değil, **kod üreten bir şablondur.** Derleyici, tanımını gerektirecek
biçimde kullanıldığını gördüğü her farklı şablon argümanı bileşimi için ayrı bir sürüm
üretir. Buna **örnekleme** *(instantiation)* denir. (Örneğin yalnızca `Kutu<int>*`
türünden bir gösterici tanımlamak `Kutu<int>` sınıfının üretilmesini gerektirmez.)
Derleyicinin kullanıma bakarak yaptığı örnekleme **örtülü örneklemedir**
*(implicit instantiation)*; programcı da bir bildirimle örnekleme isteyebilir, bu **açık
örneklemedir** *(explicit instantiation)*.

Örneklemenin iki sonucu vardır.

**Bir sınıf şablonu örtülü olarak örneklendiğinde, sanal olmayan üye fonksiyonlarının
tanımları yalnızca gerektiğinde üretilir.** Bu örneklemede üye fonksiyonların yalnızca
bildirimleri üretilir; bir üye fonksiyonun tanımı, fonksiyon çağrıldığında ya da başka bir
yolla tanımına gerek duyulduğunda üretilir (sanal üye fonksiyonlar kullanılmasalar da
üretilebilir). Bu yüzden bir sınıf şablonu, sanal olmayan bazı üye fonksiyonlarının tanımı
(gövdesi) belirli şablon argümanları için geçersiz olsa bile, o fonksiyonlar
kullanılmadıkça kullanılabilir; bir üye fonksiyonun parametre ya da dönüş türü o
argümanlar için geçersizse sınıf şablonunun o argümanlarla örneklenmesi sentaks hatasıdır.

**Şablon tanımları genellikle başlık dosyasına konur.** Derleyici, örnekleme yapabilmek
için şablonun tanımını görmek zorundadır; yalnızca bildirimi görmesi yetmez. Fonksiyon
şablonunun ya da sınıf şablonu üye fonksiyonunun tanımını yalnızca bir kaynak dosyaya
koyar, onu başka bir çeviri biriminde tanımını gerektirecek biçimde kullanırsanız (örneğin
çağırırsanız) ve kullanılan şablon argümanları için açık örnekleme yapılmamışsa program
hatalıdır (C++20'nin adlandırılmış modüllerinde kurallar farklıdır; Kısım 2.7). Standart
bu hatanın bildirilmesini istemez, bağlayıcı bildirebilir (Kısım 0.3). Sınıf şablonunun
kendi tanımı görünmüyorsa tamamlanmış tür gerektiren kullanım (Kısım 2.6) sentaks
hatasıdır. Fonksiyon şablonunun ya da sınıf şablonu üye fonksiyonlarının tanımlarını
kaynak dosyada tutmanın yolu, kullanılacak şablon argümanları için tanımın bulunduğu
kaynak dosyada açık örnekleme yapmaktır; sınıf şablonunun açık örneklenmesi, kendisinden
önce tanımlanmış üye fonksiyonların tanımlarını kullanılmasalar da üretir: Cilt II,
Kısım 4.2.

Şablonlar, Kısım 2.7'deki ODR istisnasının kapsamındadır: sınıflar ve `inline`
fonksiyonlar (Kısım 11) gibi, bütün tanımlar aynı olmak koşuluyla birden fazla çeviri
biriminde tanımlanabilirler.
