---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.1 Bellek modeli"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.1 Bellek modeli

Standart, gerçeklemeden yalnızca **soyut makinenin** *(abstract machine)*
**gözlemlenebilir davranışını** *(observable behavior)* taklit etmesini ister: `volatile`
erişimler, dosyalara yazılan veri ve etkileşimli giriş-çıkış, soyut makinenin olası
yürütmelerinden biriyle aynı olmalıdır. Soyut makine, standardın programın anlamını tarif
ederken kullandığı kuramsal makinedir; aynı program ve girdi için birden çok olası
yürütmesi olabilir. Olası yürütmelerden biri tanımsız davranış içeriyorsa standart, o
programı o girdiyle çalıştıran gerçeklemeden hiçbir şey istemez. Gözlemlenebilir davranışı
koruduğu sürece gerçekleme komutları yeniden sıralayabilir, değişkenleri yazmaca alabilir,
işlemleri eleyebilir. Kural, programın kaç iş parçacığı kullandığından bağımsızdır.

Çok iş parçacıklı programlarda bu özgürlük sorun çıkarabilir: bir iş parçacığının yaptığı
yeniden sıralama, başka bir iş parçacığının okuduğu değerlerde görülebilir. Bunun başlıca
iki yolu *data race* (tanımsız davranış; bkz. Cilt I, Kısım 27.2) ve
`std::memory_order::seq_cst` dışındaki atomik sıralamalardır (Kısım 15.8).

C++11, bu belirsizliği kurallaştıran bir **bellek modeli** *(memory model)* tanımladı.
Model iki soruya cevap verir: bir iş parçacığının yazdığı değeri diğeri ne zaman görür ve
işlemlerin hangi sırayla gerçekleştiği konusunda ne varsayılabilir. Aşağıdaki koşulu
sağlayan programlarda standart, yeniden sıralamanın görülmeyeceğini garanti eder.

Atomik işlemlerin varsayılan sıralaması `std::memory_order::seq_cst`'dir: bütün
`std::memory_order::seq_cst` işlemleri için tek bir **toplam sıra** *(total order)*
vardır: bir çalıştırmada bu işlemlerden herhangi ikisinden biri ötekinden önce gelir; sıra
çalıştırmadan çalıştırmaya değişebilir. *Data race* içermeyen, senkronizasyon için
yalnızca `std::mutex`'leri ve atomik işlemleri kullanan ve bütün atomik işlemlerinde bu
varsayılan sıralamayı kullanan bir program **sıralı tutarlılık**
*(sequential consistency)* gösterir: iş parçacıklarının işlemleri basitçe iç içe
geçirilmiş gibi davranır; her iş parçacığının işlemleri bu iç içe geçişte kendi sırasıyla
yer alır.

Bu en güçlü ve en anlaşılır garantidir. Standart maliyet hakkında bir şey söylemez; ama
gerçeklemelerde `std::memory_order::seq_cst` dışındaki sıralamalardan genellikle daha
pahalıdır. Bu seçenekler Kısım 15.8'in konusu.

### *Happens-before*

Modelin ilk sorusuna, yani bir iş parçacığının yazdığı değeri diğerinin ne zaman
göreceğine, standart hesaplamalar arasındaki sıra ilişkileriyle cevap verir. Başlıcaları
üçtür:

- ***Sequenced-before*.** Tek bir iş parçacığının içindeki sıradır. Bir tam ifadenin
  *(full-expression)* bütün **değer hesapları** *(value computations)*, yani içindeki
  ifadelerin değerlerinin ya da gösterdikleri nesnelerin belirlenmesi ve yan etkileri,
  ondan sonraki tam ifadeninkilerden önce sıralanır; arka arkaya yazılmış iki ifade deyimi
  böyledir. C++11 öncesinde bu sıra *sequence point* kavramıyla anlatılıyordu.
- ***Synchronizes-with*.** İki iş parçacığını birbirine bağlayan ilişkidir ve yalnızca
  belirli işlemler arasında kurulur. Başlıcaları şunlardır: bir `std::mutex`'in
  bırakılması ile aynı `std::mutex`'in daha sonra alınması; `std::thread`'in kurulması ile
  başlattığı fonksiyonun başlangıcı; iş parçacığının bitmesi ile onu bekleyen `join()`'in
  dönüşü; `std::memory_order::release` ile yazan atomik işlem ile yazdığı değeri
  `std::memory_order::acquire` ile okuyan işlem (Kısım 15.8). Varsayılan
  `std::memory_order::seq_cst` ile yapılan yazma ve okuma da sonuncusuna girer.
- ***Happens-before*.** İlk iki ilişkinin zincirleme birleşimidir: `A`'dan `B`'ye bu
  ilişkilerin birinden ya da art arda birkaçından geçerek varılabiliyorsa `A`, `B`'ye göre
  *happens-before*'dur (`std::memory_order::consume` kullanılmadığında).

`A` bir değişkene yazıyor, `B` aynı değişkeni okuyorsa ve `A`, `B`'ye göre
*happens-before* ise, programda data race yoksa `B`, `A`'nın yazdığı değeri ya da onun
üzerine yazılmış bir değeri okur; daha eskisini okuyamaz. ***Data race*'in tanımındaki
sıra da budur** (Cilt I, Kısım 27.2): farklı iş parçacıklarının aynı bellek konumuna
yaptığı, en az biri yazma ve en az biri atomik olmayan iki erişimden hiçbiri ötekine göre
*happens-before* değilse data race vardır.

```cpp
int veri = 0;
bool hazir = false;
std::mutex m;

void uret()
{
    veri = 42;                          // A
    std::lock_guard kilit{m};
    hazir = true;
}                                       // kilit bırakılır

void tuket()
{
    bool h;
    {
        std::lock_guard kilit{m};       // kilit alınır
        h = hazir;
    }
    if (h)
        std::cout << veri;              // B: 42
}
```

`uret` ve `tuket` ayrı iş parçacıklarında birer kez çalışsın. `h`'nin `true` olması,
`tuket`'in kilidi `uret` bıraktıktan sonra aldığını gösterir. Bu durumda `A`, kilidin
bırakılmasına göre *sequenced-before*'dur; bırakma ile alma arasında *synchronizes-with*
ilişkisi vardır; alma da `B`'ye göre *sequenced-before*'dur. Zincir tamamdır: `A`,
`B`'ye göre *happens-before*'dur. Bu yüzden `veri` kilit altında yazılıp okunmadığı
hâlde data race yoktur. `h` `false` ise `veri` hiç okunmaz. `veri` yeniden yazılacaksa
bu zincir yetmez; yeni yazma ile `B` arasında *happens-before* kurulmayabilir.

**Zaman bakımından önce olmak yetmez.** Bir iş parçacığı `veri`'yi yazdıktan bir saniye
sonra öteki onu okusa da arada böyle bir zincir yoksa *happens-before* yoktur; program
*data race* içerir. Araya `std::this_thread::sleep_for` koymak bu yüzden senkronizasyon
değildir.
