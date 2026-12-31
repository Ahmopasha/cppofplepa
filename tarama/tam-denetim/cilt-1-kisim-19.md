# Tam denetim — Cilt I Kısım 19

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-18-19)

`gecisler/cilt-1-temel/kisim-18-19.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a3e9f050 | cümle | Hata yönetiminin ardından kalıtıma geri dönülüyor. | Kısım 18 hata yönetimi, Kısım 17 kalıtım; geçiş doğru. | uygun |
| 2bbf9c98 | cümle | Kısım 17'deki çok biçimlilik, nesnenin gerçek türünü bilmeden doğru fonksiyonu çağırmayı sağlıyordu; bu bölüm, o türü çalışma zamanında sorgulamanın araçlarını ele alıyor. | [class.virtual]/10 notu: sanal çağrıyı nesnenin dinamik türü belirler; ikinci yarı 19.1–19.3'ün içeriği. | doğru |
| 29c24971 | atıf | Cilt I, Kısım 17 | Çok biçimlilik 17.6'da. | uygun |

## Kısım 19 — Çalışma Zamanı Tür Bilgisi

`cilt-1-temel/kisim-19-calisma-zamani-tur-bilgisi/19-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a5fa2f27 | atıf | Cilt I, Kısım 19 | Kısım numarası ve dosya uyuşuyor. | uygun |
| 22d26bd3 | başlık | Kısım 19 — Çalışma Zamanı Tür Bilgisi | Başlık içerikle uyumlu; RTTI açılımı 19.1'de veriliyor. | uygun |

## 19.1 Ne işe yarar

`cilt-1-temel/kisim-19-calisma-zamani-tur-bilgisi/19-01-ne-ise-yarar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 70d1d687 | cümle | Çok biçimli bir hiyerarşide elinizde taban sınıf göstericisi vardır ve ardındaki gerçek türü bilmezsiniz. | Durum betimlemesi; yanıltmıyor. | uygun |
| 5b018c7d | cümle | Çoğu zaman bilmenize gerek de yoktur; sanal fonksiyonlar işi halleder. | 17.6'daki anlatımla uyumlu. | uygun |
| 4120813e | cümle | Bazen gerekir. | Geçiş cümlesi. | uygun |
| 39060104 | cümle | Bir göstericinin ya da referansın gösterdiği asıl nesnenin türüne **dinamik tür** *(dynamic type)*, programın çalışması göz önüne alınmadan belirlenen türe **statik tür** *(static type)* (Kısım 17.10'da geçmişti) denir: `Sekil* s = new Daire;` için `*s`'nin statik türü `Sekil`, dinamik türü `Daire`'dir. | [defns.dynamic.type]: glvalue'nun gösterdiği en türemiş nesnenin türü (örneği de `*p`); [defns.static.type]: çalışma dikkate alınmadan bulunan ifade türü. N4861 ve N4950 aynı. 17.10 "statik tür"ü kullanıyor. | doğru |
| 351926dc | cümle | **RTTI** *(run-time type information)*, nesnenin dinamik türünü çalışma zamanında sorgulamanın yoludur ve iki aracı vardır: `dynamic_cast` ve `typeid`. | [expr.dynamic.cast]/7-8 (çalışma zamanı denetimi), [expr.typeid]/2 (N4950 /3), [support.rtti]. | doğru |
| b726aa06 | cümle | Dinamik türü sorgulamak için taban sınıfın **çok biçimli** (Kısım 17.6) olması, yani en az bir sanal fonksiyon bildirmesi ya da devralması gerekir. | [expr.dynamic.cast]/5, [expr.typeid]/2 (N4950 /3); çok biçimli sınıf tanımı [class.virtual]/1. | doğru |
| f44d5148 | cümle | Taban sınıf çok biçimli değilse `typeid` statik türü verir; `dynamic_cast` ile aşağı dönüşüm ise sentaks hatasıdır (Kısım 10.5). | [expr.typeid]/3 (N4950 /4): statik tür; [expr.dynamic.cast]/5: çok biçimli tür gerekir. test/t1.cpp ve t2.cpp iki derleyicide doğruladı; taban sınıfa dönüşüm (/4) ayrıldığı için "aşağı dönüşüm" sınırı yerinde. | doğru |
| c69ef199 | cümle | Dinamik türün çalışma zamanında nasıl bulunduğunu standart belirtmez; yaygın gerçekleme yolu Cilt II, Kısım 6.1'de anlatılıyor. | [expr.typeid]/2 ve [expr.dynamic.cast]/8 yalnızca sonucu tanımlar ("logically executes"), yöntemi vermez; Cilt II 6.1 vptr/vtable'ı yaygın gerçekleme diye anlatıyor. | doğru |
| d343627f | atıf | Cilt I, Kısım 17.10 | 17.10 varsayılan argümanın göstericinin statik türüne göre seçildiğini söylüyor. | uygun |
| 42a6c5c7 | atıf | Cilt I, Kısım 17.6 | 17.6 çok biçimli sınıfı aynı tanımla veriyor. | uygun |
| 7fefca9c | atıf | Cilt I, Kısım 10.5 | 10.5 çok biçimli olmayan tabandan aşağı dönüşümün sentaks hatası olduğunu söylüyor. | uygun |
| d29e1e94 | atıf | Cilt II, Kısım 6.1 | 6.1 nesnenin dinamik türünün vptr'den okunduğunu yaygın gerçekleme diye anlatıyor. | uygun |
| 67d7cb29 | başlık | 19.1 Ne işe yarar | "dinamik tür", "statik tür" İngilizceleriyle tanıtılmış, sözlükte Cilt I 19.1; RTTI açılımı var. | uygun |

## 19.2 `dynamic_cast`

`cilt-1-temel/kisim-19-calisma-zamani-tur-bilgisi/19-02-dynamic-cast.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65383eca | cümle | Kısım 10.5'te tanıtılmıştı. | 10.5 aynı işlevi tanıtıyor. | uygun |
| 8e92434f | cümle | Taban sınıftan türemiş sınıfa denetimli dönüşüm yapar. | [expr.dynamic.cast]/7-8. Kardeş alt nesneye ve `void*`'a dönüşüm de yapabilir (/7, /8.2); cümle bunları dışlamıyor. | doğru |
| 1c395d71 | kod | 4 satır, ilki: `Sekil* s = listeden_al();` | [expr.dynamic.cast]/8.1, /9; test/t1.cpp'de iki derleyicide çalıştı. `if` içindeki tanım başarısızlıkta dalı atlıyor. | uygun |
| 4aa591fe | cümle | Göstericilerde başarısızlık `nullptr` ile bildirilir. | [expr.dynamic.cast]/9 (null işlenende de sonuç null, /6). | doğru |
| 150a880c | cümle | Referanslarda `nullptr` diye bir şey olmadığı için `std::bad_cast` gönderilir: | [expr.dynamic.cast]/9: `std::bad_cast` işleyicisine uyan hata; null referans olmadığı için gerekçe de geçerli ([dcl.ref]/5). | doğru |
| 714fefbf | kod | 6 satır, ilki: `try {` | Kare nesnesiyle denendi, `std::bad_cast` yakalandı; yorum doğru. | uygun |
| 2650a5a1 | cümle | `static_cast` ile de aynı dönüşümü yazabilirsiniz, ama o denetim yapmaz; tür yanlışsa tanımsız davranış oluşur. | [expr.static.cast]/2, /11 (N4950 /12): denetim yok, gösterilen nesne o türemiş türden değilse tanımsız davranış. Sanal tabandan `static_cast` sentaks hatasıdır, ama sanal kalıtım Cilt II'de. | doğru |
| 02437cb5 | cümle | Emin değilseniz `dynamic_cast` kullanın. | Öneri; 10.2 ile uyumlu. | uygun |
| 82fa446d | atıf | Cilt I, Kısım 10.5 | 10.5 `dynamic_cast` başlığı. | uygun |
| 9e39eb6b | başlık | 19.2 `dynamic_cast` | Başlık içerikle uyumlu. | uygun |

## 19.3 `typeid` ve `std::type_info`

`cilt-1-temel/kisim-19-calisma-zamani-tur-bilgisi/19-03-typeid-ve-std-type-info.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f90c547b | cümle | `typeid` operatörü, bir ifadenin veya türün tür bilgisini `std::type_info` nesnesi olarak verir. | [expr.typeid]/1 (const std::type_info lvalue'su), /2-4 (ifade ve type-id). | doğru |
| d7583f6c | kod | 6 satır, ilki: `#include <typeinfo>` | İki derleyicide derlendi; `typeid(*s) == typeid(Daire)` doğru. `<typeinfo>` içerilmesi zorunlu ([expr.typeid]/6, N4950 /7) ve örnekte var. | uygun |
| 6cd3ba55 | cümle | İki nokta önemlidir. | Ardından iki madde geliyor. | uygun |
| 785bbd45 | cümle | **`typeid(*s)` ile `typeid(s)` farklıdır.** | [expr.typeid]/2-3 (N4950 /3-4); test: `typeid(s) == typeid(Sekil*)`. | doğru |
| 79ff6780 | cümle | `Sekil` çok biçimli bir sınıf olduğu için (Kısım 17.6) ilki nesnenin dinamik türünü verir; `s` boş gösterici ise tür vermez, `std::bad_typeid` ile yakalanabilen bir hata gönderir (Kısım 18.4). | [expr.typeid]/2 (N4950 /3): çok biçimli glvalue'da dinamik tür, boş göstericide std::bad_typeid. Test edildi. | doğru |
| 5209cfc1 | cümle | İkincisi göstericinin statik türünü (`Sekil*`) verir. | [expr.typeid] n4861 /3, n4950 /4: çok biçimli sınıf türünden olmayan ifadede statik tür verilir. typeid(s) == typeid(Sekil*) iki derleyicide doğru çıktı. | doğru |
| 75bfc4d0 | cümle | **`name()` fonksiyonunun döndürdüğü yazı gerçeklemeye bağlıdır.** Biçimi gerçeklemeden gerçeklemeye değişebilir; bu yazıyı programın mantığında kullanmayın, yalnızca hata ayıklama çıktısında kullanın. | [type.info]/8: gerçeklemeye bağlı bir ntbs; /1: adlar belirtilmemiş ve programdan programa değişebilir. N4861 ve N4950 aynı. | doğru |
| 2336e8ab | cümle | `typeid` ile `dynamic_cast` arasındaki fark, `typeid`'in **tam eşleşme** aramasıdır. | [expr.typeid]/2 (en türemiş nesnenin türü) ve [type.info]/3 (aynı tür); [expr.dynamic.cast]/8.1 türemiş türleri de kabul eder. | doğru |
| ed3796a3 | cümle | `Daire`'den türemiş bir `RenkliDaire` nesnesi için `typeid(*s) == typeid(Daire)` yanlış olur, ama `dynamic_cast<Daire*>(s)` başarılı olur. | [expr.typeid] en türemiş nesnenin türünü verir, [expr.dynamic.cast]/8.1 ise Daire alt nesnesini bulur. RenkliDaire ile deneme iki derleyicide yanlış ve başarılı sonuçlarını verdi. | doğru |
| 5a19a096 | atıf | Cilt I, Kısım 17.6 | Kısım 17.6 çok biçimli sınıfı tanımlıyor ve sanal fonksiyonlu Sekil sınıfını veriyor. | uygun |
| 959683c1 | atıf | Cilt I, Kısım 18.4 | Kısım 18.4 std::bad_typeid hatasının ne zaman gönderildiğini anlatıyor. | uygun |
| 3513f6d6 | başlık | 19.3 `typeid` ve `std::type_info` | Başlık içerikle uyumlu. | uygun |

## 19.4 Ne zaman kullanmamalı

`cilt-1-temel/kisim-19-calisma-zamani-tur-bilgisi/19-04-ne-zaman-kullanmamali.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3bf8ee7c | cümle | RTTI kullanma ihtiyacı, çoğu zaman tasarımın sanal fonksiyonlarla çözülmesi gereken bir yerde çözülmediğinin işaretidir. | Tasarım görüşü; dil iddiası yok. | uygun |
| f952da9c | kod | 3 satır, ilki: `// Kaçınılması gereken` | Derlendi ve doğru dalı seçti; "kaçınılması gereken" örneği anlatılanla uyuşuyor. | uygun |
| 142a0957 | cümle | Bu koda her yeni şekil türü eklendiğinde dokunmanız gerekir. | Koda bakınca doğru: her tür için yeni dal gerekir. | uygun |
| b9b6ad41 | cümle | Sanal bir `ciz()` fonksiyonu aynı işi yapar ve yeni türler eklendiğinde değişmez (bkz. Kısım 17.6). | 17.6'daki `goster` örneği aynı kazancı anlatıyor. | uygun |
| 57eff8fe | cümle | RTTI'nin meşru kullanımı, hiyerarşinin dışından gelen ve genişletilemeyen durumlardır: serileştirme, hata ayıklama araçları, eski kodla köprü kurma. | Tasarım önerisi; standart iddiası yok. | uygun |
| 5349be6d | cümle | Maliyeti de vardır: taban sınıftan türemiş sınıfa dönüşümde `dynamic_cast`, dönüşümün geçerli olup olmadığını çalışma zamanında denetler. | [expr.dynamic.cast]/7-8: çalışma zamanı denetimi; taban sınıfa dönüşümde denetim olmadığı için sınır yerinde (/4). | doğru |
| 1e7a99fb | cümle | Bu denetimin ne kadar iş gerektirdiği hakkında standart bir şey söylemez; bunu gerçekleme belirler. | [expr.dynamic.cast]/8 yalnızca mantıksal sonucu verir, karmaşıklık ya da maliyet belirtmez. | doğru |
| bd6adf35 | atıf | Cilt I, Kısım 17.6 | 17.6 sanal fonksiyonla aynı işi gösteriyor. | uygun |
| 7c34b4f7 | başlık | 19.4 Ne zaman kullanmamalı | Başlık içerikle uyumlu. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

0aec085d çalışma anında ortaya çıkar, bu yüzden blok olarak yazılmadı. Elle denendi: çok
biçimli türü gösteren null göstericide `typeid(*s)` iki derleyicide de `std::bad_typeid`
gönderdi.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 2650a5a1 | `static_cast` ile de aynı dönüşümü yazabilirsiniz, ama o denetim yapmaz; tür yanlışsa tanımsız davranış oluşur. |  doğru |
| 351926dc | **RTTI** *(run-time type information)*, nesnenin dinamik türünü çalışma zamanında sorgulamanın yoludur ve iki aracı vardır: `dynamic_cast` ve `typeid`. |  doğru |
| 8e92434f | Taban sınıftan türemiş sınıfa denetimli dönüşüm yapar. |  doğru |
| f44d5148 | Taban sınıf çok biçimli değilse `typeid` statik türü verir; `dynamic_cast` ile aşağı dönüşüm ise sentaks hatasıdır (Kısım 10.5). |  doğru |
| 785bbd45 | **`typeid(*s)` ile `typeid(s)` farklıdır.** |  doğru |
| 1e7a99fb | Bu denetimin ne kadar iş gerektirdiği hakkında standart bir şey söylemez; bunu gerçekleme belirler. |  doğru |
| 39060104 | Bir göstericinin ya da referansın gösterdiği asıl nesnenin türüne **dinamik tür** *(dynamic type)*, programın çalışması göz önüne alınmadan belirlenen türe **statik tür** *(static type)* (Kısım 17.10'da geçmişti) denir: `Sekil* s = new Daire;` için `*s`'nin statik türü `Sekil`, dinamik türü `Daire`'dir. |  doğru |
| f90c547b | `typeid` operatörü, bir ifadenin veya türün tür bilgisini `std::type_info` nesnesi olarak verir. |  doğru |
| b726aa06 | Dinamik türü sorgulamak için taban sınıfın **çok biçimli** (Kısım 17.6) olması, yani en az bir sanal fonksiyon bildirmesi ya da devralması gerekir. |  doğru |
| 2336e8ab | `typeid` ile `dynamic_cast` arasındaki fark, `typeid`'in **tam eşleşme** aramasıdır. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-19.md`'deki 10 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
