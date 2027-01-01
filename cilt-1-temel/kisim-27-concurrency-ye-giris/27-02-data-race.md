---
cilt: "I — Temel"
kisim: "27 — Concurrency'ye Giriş"
baslik: "27.2 Data race"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++20)"
---

## 27.2 Data race

*Concurrent* programlamanın temel tehlikesi budur. Tanımı üç koşulun aynı anda
sağlanmasıdır:

1. Farklı iş parçacıklarından iki erişim **aynı bellek konumuna** yapılıyor,
2. Bu iki erişimden **en az biri yazma**,
3. Bu iki erişimden **en az biri atomik** *(atomic)* **değil** (atomik bir işlemi başka iş
   parçacıkları yarıda göremez: ya hiç yapılmamış ya da bütünüyle yapılmış görürler;
   sıradan okuma ve yazmalar atomik değildir; atomik işlemler için bkz. Cilt II,
   Kısım 15.8) ve aralarında **senkronizasyonla kurulan bir sıra yok** (bkz. Kısım 27.3;
   bu sıranın adı *happens-before*'dur, ayrıntısı Cilt II, Kısım 15.1).

Üçü birden sağlanıyorsa ortada bir **data race** vardır ve bu, **tanımsız davranıştır**
(bkz. Kısım 2.5).

```cpp
int sayac = 0;                        // paylaşılan

void artir() { for (int i = 0; i < 100000; ++i) ++sayac; }

int main()
{
    std::thread t1{artir};
    std::thread t2{artir};
    t1.join(); t2.join();
    std::cout << sayac;               // 200000 olacağı garanti değil: tanımsız davranış
}
```

`++sayac` tek bir işlem gibi görünür ama üç adımdır: oku, artır, yaz. İki iş parçacığı
araya girdiğinde artışlar kaybolur.

### Neden "yanlış sonuç" demek yetmiyor

Yukarıdaki programın 200000'den küçük bir sayı yazdıracağını düşünmek doğal ama eksiktir.
*Data race* **tanımsız davranıştır**; Kısım 2.5'te anlatıldığı gibi, standart hiçbir şey
garanti etmez.

Derleyici, *data race* olmadığını **varsayarak** optimizasyon yapma hakkına sahiptir.
Değişkeni bir yazmaca alıp döngü boyunca belleğe hiç yazmayabilir; bu durumda bir iş
parçacığının yaptığı artışların hiçbiri diğerine görünmez. Programın davranışı
derleyiciye, optimizasyon seviyesine ve işlemci mimarisine göre değişir.

> **Data race içeren bir program "çoğu zaman çalışıyor" olamaz.** Test ortamında doğru
> sonuç vermesi, kodun doğru olduğunu göstermez.

### Yarış koşulundan farkı

İki terim karıştırılır ama aynı şey değildirler.

**Yarış koşulu** *(race condition)*, programın doğruluğunun işlemlerin zamanlamasına bağlı
olmasıdır. Bir mantık hatasıdır.

**Data race**, yukarıdaki üç koşulun sağlanmasıdır. Bellek modeline ilişkin bir kural
ihlalidir.

İkisi bağımsızdır. Bütün erişimleri doğru kilitlediğiniz hâlde işlemlerin sırası yanlışsa
**data race olmadan yarış koşulu** yaşarsınız:

<!-- kod-baglam
struct Hesap {
    int bakiye() const;
    void cek(int);
} hesap;
-->
```cpp
if (hesap.bakiye() >= 100)        // kilitli
    hesap.cek(100);               // kilitli — ama arada başkası çekmiş olabilir
```

Burada hiçbir *data race* yoktur; her erişim senkronize. Yine de program yanlıştır, çünkü
denetim ile işlem arasındaki boşlukta durum değişebilir.

Tersi de mümkündür: senkronize olmayan bir erişimin mantıksal sonucu doğru çıkabilir ama
yine de *data race* vardır ve program tanımsız davranıştadır.

**Kural: data race her zaman tanımsız davranıştır; yarış koşulu ise tek başına tanımsız
davranış değildir, ama programın yanlış sonuç vermesine, kimi zaman da tanımsız davranışa
yol açabilir.** İlki aşağıdaki stratejilerden biriyle, örneğin erişimleri senkronize
ederek; ikincisi zamanlamaya bağlılığı kaldırarak, örneğin denetim ile işlemi tek kilit
altında birleştirip araya başka bir iş parçacığının girmesini önleyerek giderilir.

### Neden test ederek bulunamaz

*Data race*'in belirtisi, başka etkenlerin yanında iş parçacıklarının hangi sırayla
ilerlediğine göre de değişebilir. Standart bu sırayı belirlemez; aynı program her
çalıştırmada farklı davranabilir.

Bir program yıllarca sorunsuz çalışıp, farklı bir makinede veya farklı bir derleyici
sürümüyle bozulabilir. Hatanın yeniden üretilmesi çoğu zaman mümkün olmaz.

Bu yüzden *data race*, **test edilerek değil, tasarımla** önlenir. Çalışma anında erişimleri
izleyen denetim araçları yardımcı olur ama garanti vermez; yalnızca o çalıştırmada
gerçekleşen erişimleri görürler.

### Üç kaçınma stratejisi

Tanımdaki üç koşuldan **herhangi birini** kırmak yeterlidir.

**Paylaşmayın.** Her iş parçacığı kendi verisiyle çalışsın; sonuçlar sonda birleştirilsin.
Çalışırken paylaşılan veri olmadığı için bu aşamada ne kilit gerekir ne de iş parçacıkları
birbirini bekler; sonuçlar birleştirilmeden önce ise iş parçacıklarının bitmesi
beklenmelidir.

**Değiştirmeyin.** Paylaşılan veri `const` ise ve `mutable` eleman (bkz. Kısım 12.15) gibi
yollarla gizlice yazılmıyorsa, bütün erişimler okuma olur ve ikinci koşul sağlanmaz. Sabit
veriyi kaç iş parçacığının okuduğunun önemi yoktur. Aksi belirtilmedikçe standart
kütüphane fonksiyonları, başka iş parçacıklarının erişebildiği nesnelerden yalnızca
`const` olmayan argümanları (üye fonksiyonlarda `this` dahil) üzerinden eriştiklerini
değiştirebilir.

**Senkronize edin.** Paylaşım da değişiklik de kaçınılmazsa, erişimleri `std::mutex` (bkz.
Kısım 27.3) ile sıralayın ya da atomik işlemler kullanın.

Sıralama bilinçli olarak bu şekildedir: kilit, ilk iki strateji uygulanamadığında
başvurulan son çözümdür. Kilit eklemek hem maliyet getirir hem yeni hata sınıfları açar:
örneğin **deadlock**, yani iş parçacıklarının birbirini sonsuza kadar beklemesi.

Atomik işlemler ve bellek modelinin tamamı: **Cilt II, Kısım 15.**
