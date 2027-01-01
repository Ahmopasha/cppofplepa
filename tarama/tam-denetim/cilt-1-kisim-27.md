# Tam denetim — Cilt I Kısım 27

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-26-27)

`gecisler/cilt-1-temel/kisim-26-27.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| cfd921b2 | cümle | Buraya kadarki bütün programlar tek bir yürütme akışıyla çalıştı: bir işlem bitmeden sonraki başlamadı. | [intro.multithread.general]/1; [intro.execution]/9 (ardışık tam ifadeler sıralı; tam ifade içindeki sırasızlığı saymayan sadeleştirme). Cilt I'de önceki hiçbir örnek iş parçacığı kurmuyor. | doğru |
| f278780c | cümle | Bu bölüm bu varsayımı kaldırıyor. |  | uygun |

## Kısım 27 — *Concurrency*'ye Giriş

`cilt-1-temel/kisim-27-concurrency-ye-giris/27-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6e6ccb40 | cümle | Bu bölüm bilinçli olarak dardır. |  | uygun |
| 525df70b | cümle | Yeni mezundan *concurrent* kod **yazması** beklenmez, ama **okuması** beklenir. | Yazarın hedefi; dil iddiası değil. | uygun |
| edbe5011 | cümle | Bölüm, okuyabilmek için gereken asgari kavramları verir; konunun devamı Cilt II Kısım 15'tedir. | Cilt II 15 kendini Cilt I 27'nin devamı diye tanıtıyor; 'kalan her şey' iddiası kaldırılmış. | uygun |
| db82b6df | atıf | Cilt I, Kısım 27 | Başlık atfı. | uygun |
| fd33e54c | atıf | Cilt II, Kısım 15 | Giderildi: cümle artık yalnızca konunun Cilt II Kısım 15'te sürdüğünü söylüyor; orası gerçekten devamıdır. | uygun |
| a7d1ec26 | başlık | Kısım 27 — *Concurrency*'ye Giriş | concurrency ve concurrent sözlükte (çevrilmedi, Cilt I 27). | uygun |

## 27.1 İş parçacığı

`cilt-1-temel/kisim-27-concurrency-ye-giris/27-01-is-parcacigi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 74edf736 | cümle | **İş parçacığı** *(thread)*, bir süreç içinde bağımsız çalışan yürütme akışıdır. | [intro.multithread.general]/1: tek bir denetim akışı | doğru |
| e7f14ee2 | cümle | Aynı süreçteki iş parçacıkları **aynı belleği paylaşır**; bölümün bütün zorluğu buradan doğar. | [intro.multithread.general]/1: her iş parçacığı programdaki her nesneye erişebilir | doğru |
| 05c25f98 | kod | 7 satır, ilki: `#include <thread>` | Derlendi, çalıştırıldı. | uygun |
| b88156b2 | cümle | `join()`, iş parçacığının bitmesini bekler. | [thread.thread.member]/3 | doğru |
| a2606bdd | cümle | `detach()` ise bağı koparır; iş parçacığı arka planda devam eder. | [thread.thread.member]/8 | doğru |
| e4e1de7b | cümle | **Bir iş parçacığını temsil eden (`joinable()`) bir `std::thread` nesnesinin hayatı `join` veya `detach` çağrılmadan biterse program sonlanır:** nesnenin sonlandırıcı işlevi `std::terminate` fonksiyonunu çağırır. | [thread.thread.destr]/1, [except.terminate]/1.12; [thread.thread.member]/2; test edildi | doğru |
| 82a7d3f8 | cümle | Böyle bir nesneye taşıyarak atama yapmak da aynı sonucu doğurur. | [thread.thread.assign]/1; test edildi | doğru |
| 598d6310 | cümle | Taşınmış ya da varsayılan kurulmuş nesne bir iş parçacığını temsil etmez. | [thread.thread.class.general]/1 notu; [thread.thread.constr]/2, /10 | doğru |
| 59f0536d | cümle | `std::thread` kopyalamaya kapalı, taşımaya açıktır; bir iş parçacığının iki sahibi olamaz. | [thread.thread.class.general]/1 (silinmiş kopyalama; iki thread nesnesi aynı iş parçacığını temsil edemez); test: tür özellikleri | doğru |
| 94f13ac4 | başlık | 27.1 İş parçacığı | iş parçacığı (thread) tanıtılmış, sözlükte. | uygun |

## 27.2 Data race

`cilt-1-temel/kisim-27-concurrency-ye-giris/27-02-data-race.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e1aba6bc | cümle | *Concurrent* programlamanın temel tehlikesi budur. | Değerlendirme. | uygun |
| f04148a7 | cümle | Tanımı üç koşulun aynı anda sağlanmasıdır: | [intro.races]/2, /21 (sinyal işleyicileri dışarıda bırakan sadeleştirme) | doğru |
| c127203d | cümle | Farklı iş parçacıklarından iki erişim **aynı bellek konumuna** yapılıyor, | [intro.races]/2, /21.1; [intro.memory]/3 | doğru |
| 84ec644a | cümle | Bu iki erişimden **en az biri yazma**, | Hafif: C++20 ve C++23 metnine uyuyor ([intro.races]/2: biri değiştirir, öteki okur ya da değiştirir). Ama kusur raporu CWG 1953 (Kasım 2024, DR) 'çakışma'yı genişletti: bir nesnenin ömrünü başlatmak ya da bitirmek de yazma gibi sayılır. Bir iş parçacığı nesneyi yok ederken ötekinin onu okuması, yok etme hiçbir şey yazmasa da data race'tir; okur bunu tanımın dışında sanar. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 1953), işlenmeyecek. | kapatıldı |
| 706c9574 | cümle | Bu iki erişimden **en az biri atomik** *(atomic)* **değil** (atomik bir işlemi başka iş parçacıkları yarıda göremez: ya hiç yapılmamış ya da bütünüyle yapılmış görürler; sıradan okuma ve yazmalar atomik değildir; atomik işlemler için bkz. Cilt II, Kısım 15.8) ve aralarında **senkronizasyonla kurulan bir sıra yok** (bkz. Kısım 27.3; bu sıranın adı *happens-before*'dur, ayrıntısı Cilt II, Kısım 15.1). | [intro.races]/21: en az biri atomik olmayan ve hiçbiri ötekine göre happens-before olmayan çakışan erişimler. Cilt II 15.8 ve 15.1 atıfları doğru. | doğru |
| f59b3d99 | cümle | Üçü birden sağlanıyorsa ortada bir **data race** vardır ve bu, **tanımsız davranıştır** (bkz. Kısım 2.5). | [intro.races]/21: data race tanımsız davranıştır; n4861 ile aynı | doğru |
| 97db927e | kod | 9 satır, ilki: `int sayac = 0;                        // paylaşılan` | Yorum doğru. Testte 200000, 102992 ve 100000 çıktı; ThreadSanitizer data race bildirdi. | uygun |
| 0db35d58 | cümle | `++sayac` tek bir işlem gibi görünür ama üç adımdır: oku, artır, yaz. | [expr.pre.incr]/1 (x += 1), [expr.ass]/6: okuma, toplama, yazma; atomik değil | doğru |
| b9fba37c | cümle | İki iş parçacığı araya girdiğinde artışlar kaybolur. | Olası sonuçlardan biri; hemen altındaki başlık bunun eksik olduğunu söylüyor. | uygun |
| df0f31a6 | cümle | Yukarıdaki programın 200000'den küçük bir sayı yazdıracağını düşünmek doğal ama eksiktir. |  | uygun |
| bf9ef2ad | cümle | *Data race* **tanımsız davranıştır**; Kısım 2.5'te anlatıldığı gibi, standart hiçbir şey garanti etmez. | [intro.races]/21, [defns.undefined] | doğru |
| c7ea5a8a | cümle | Derleyici, *data race* olmadığını **varsayarak** optimizasyon yapma hakkına sahiptir. | [intro.abstract]/5; [intro.races]/21 notu: farklı davranan program zaten tanımsız davranış içerir | doğru |
| 616dfd24 | cümle | Değişkeni bir yazmaca alıp döngü boyunca belleğe hiç yazmayabilir; bu durumda bir iş parçacığının yaptığı artışların hiçbiri diğerine görünmez. | [intro.abstract]/1, [intro.races]/21 notu: tek iş parçacıklı dönüşümlere izin verilir | doğru |
| 68b5ca4a | cümle | Programın davranışı derleyiciye, optimizasyon seviyesine ve işlemci mimarisine göre değişir. | Tanımsız davranışın sonucu; gerçekleme adı verilmiyor. | uygun |
| 2772e6a2 | cümle | **Data race içeren bir program "çoğu zaman çalışıyor" olamaz.** Test ortamında doğru sonuç vermesi, kodun doğru olduğunu göstermez. | 2.5'teki uyarıyla aynı. | uygun |
| e80f6cce | cümle | İki terim karıştırılır ama aynı şey değildirler. |  | uygun |
| b0036878 | cümle | **Yarış koşulu** *(race condition)*, programın doğruluğunun işlemlerin zamanlamasına bağlı olmasıdır. | Standart 'race condition' terimini tanımlamaz; yaygın tanımla uyuşuyor ve metin standarda dayandırmıyor. | uygun |
| 9f37703a | cümle | Bir mantık hatasıdır. | 1641db73 ile çelişiyor; orada yazıldı. | uygun |
| 0c761dce | cümle | **Data race**, yukarıdaki üç koşulun sağlanmasıdır. | [intro.races]/21; CWG 1953 eksiği 84ec644a'da | doğru |
| 0c6092b6 | cümle | Bellek modeline ilişkin bir kural ihlalidir. |  | uygun |
| 5541e3ff | cümle | İkisi bağımsızdır. |  | uygun |
| e2582dad | cümle | Bütün erişimleri doğru kilitlediğiniz hâlde işlemlerin sırası yanlışsa **data race olmadan yarış koşulu** yaşarsınız: | [thread.mutex.requirements.mutex.general]/8, /24: kilitleme data race'i önler, işlemlerin hangi sırayla yapılacağını belirlemez | doğru |
| 94f6c3a7 | kod | 2 satır, ilki: `if (hesap.bakiye() >= 100)        // kilitli` | Yorumlar doğru; üyeleri kilitleyen bir Hesap ile derlendi. | uygun |
| dddfe14f | cümle | Burada hiçbir *data race* yoktur; her erişim senkronize. | [thread.mutex.requirements.mutex.general]/8, /24 (iki çağrı da kilitli varsayımıyla) | doğru |
| 6642f8fa | cümle | Yine de program yanlıştır, çünkü denetim ile işlem arasındaki boşlukta durum değişebilir. | [thread.mutex.class]/1: iki çağrı arasında kilit bırakılır, başka iş parçacığı alabilir | doğru |
| 949d606c | cümle | Tersi de mümkündür: senkronize olmayan bir erişimin mantıksal sonucu doğru çıkabilir ama yine de *data race* vardır ve program tanımsız davranıştadır. | [intro.races]/21 | doğru |
| d4b24b2a | cümle | **Kural: data race her zaman tanımsız davranıştır; yarış koşulu ise tek başına tanımsız davranış değildir, ama programın yanlış sonuç vermesine, kimi zaman da tanımsız davranışa yol açabilir.** İlki aşağıdaki stratejilerden biriyle, örneğin erişimleri senkronize ederek; ikincisi zamanlamaya bağlılığı kaldırarak, örneğin denetim ile işlemi tek kilit altında birleştirip araya başka bir iş parçacığının girmesini önleyerek giderilir. | [intro.races]/21: data race tanımsız davranıştır; yarış koşulu için çekirdek dilde böyle bir kural yoktur. Verilen giderme yolları doğru. | doğru |
| d998b4aa | cümle | *Data race*'in belirtisi, başka etkenlerin yanında iş parçacıklarının hangi sırayla ilerlediğine göre de değişebilir. |  | uygun |
| 23363a21 | cümle | Standart bu sırayı belirlemez; aynı program her çalıştırmada farklı davranabilir. | [intro.multithread.general]/1 notu (iç içe geçme), [intro.progress]/7-8: ilerleme sırası belirlenmez | doğru |
| 2e09df35 | cümle | Bir program yıllarca sorunsuz çalışıp, farklı bir makinede veya farklı bir derleyici sürümüyle bozulabilir. |  | uygun |
| af02bb38 | cümle | Hatanın yeniden üretilmesi çoğu zaman mümkün olmaz. |  | uygun |
| 95c6be5d | cümle | Bu yüzden *data race*, **test edilerek değil, tasarımla** önlenir. |  | uygun |
| 76180f7b | cümle | Çalışma anında erişimleri izleyen denetim araçları yardımcı olur ama garanti vermez; yalnızca o çalıştırmada gerçekleşen erişimleri görürler. | Araç adı verilmiyor; çalışan yolu gözlemekle sınırlı oldukları doğru. | uygun |
| 79b6267c | cümle | Tanımdaki üç koşuldan **herhangi birini** kırmak yeterlidir. | [intro.races]/21: koşullar birlikte aranır | doğru |
| 0654c6c0 | cümle | **Paylaşmayın.** Her iş parçacığı kendi verisiyle çalışsın; sonuçlar sonda birleştirilsin. | [intro.races]/2: çakışan erişim kalmaz. | uygun |
| 2ccc2fde | cümle | Çalışırken paylaşılan veri olmadığı için bu aşamada ne kilit gerekir ne de iş parçacıkları birbirini bekler; sonuçlar birleştirilmeden önce ise iş parçacıklarının bitmesi beklenmelidir. | [intro.races]/21: paylaşılan erişim yoksa data race olmaz; [thread.thread.member]/4: iş parçacığının bitişi join dönüşüyle senkronize olur. | doğru |
| f350e0d3 | cümle | **Değiştirmeyin.** Paylaşılan veri `const` ise ve `mutable` eleman (bkz. Kısım 12.15) gibi yollarla gizlice yazılmıyorsa, bütün erişimler okuma olur ve ikinci koşul sağlanmaz. | [dcl.type.cv]/4 (const nesneyi değiştirmek tanımsız, mutable dışında), [intro.races]/2 | doğru |
| 33a68f07 | cümle | Sabit veriyi kaç iş parçacığının okuduğunun önemi yoktur. | [intro.races]/2: iki okuma çakışmaz | doğru |
| e3554ffd | cümle | Aksi belirtilmedikçe standart kütüphane fonksiyonları, başka iş parçacıklarının erişebildiği nesnelerden yalnızca `const` olmayan argümanları (üye fonksiyonlarda `this` dahil) üzerinden eriştiklerini değiştirebilir. | [res.on.data.races]/1, /3; n4861 ile aynı | doğru |
| 3779135c | cümle | **Senkronize edin.** Paylaşım da değişiklik de kaçınılmazsa, erişimleri `std::mutex` (bkz. Kısım 27.3) ile sıralayın ya da atomik işlemler kullanın. | [intro.races]/3, /21; [thread.mutex.requirements.mutex.general]/8 | doğru |
| 4b7c92eb | cümle | Sıralama bilinçli olarak bu şekildedir: kilit, ilk iki strateji uygulanamadığında başvurulan son çözümdür. | Tasarım öğüdü. | uygun |
| d3cfce45 | cümle | Kilit eklemek hem maliyet getirir hem yeni hata sınıfları açar: örneğin **deadlock**, yani iş parçacıklarının birbirini sonsuza kadar beklemesi. | [defns.deadlock] | doğru |
| a9aafb77 | cümle | Atomik işlemler ve bellek modelinin tamamı: **Cilt II, Kısım 15.** | 15.1 bellek modelini, 15.8 atomik işlemleri anlatıyor; atomik çitlerin yokluğu fd33e54c'de. | uygun |
| e9ab317b | atıf | Cilt II, Kısım 15.8 | 15.8 atomik işlemler. | uygun |
| c03823f2 | atıf | Cilt I, Kısım 27.3 | 27.3 std::mutex ile senkronizasyon. | uygun |
| 6aa1ae96 | atıf | Cilt II, Kısım 15.1 | 15.1 happens-before başlığı. | uygun |
| 124ac1b1 | atıf | Cilt I, Kısım 2.5 | 2.5 tanımsız davranış. | uygun |
| 9b6910ab | atıf | Cilt I, Kısım 12.15 | 12.15 mutable. | uygun |
| 7ef44fdc | atıf | Cilt II, Kısım 15 | 15.1 ve 15.8. | uygun |
| 4f406043 | başlık | 27.2 Data race; Neden "yanlış sonuç" demek yetmiyor; Yarış koşulundan farkı; Neden test ederek bulunamaz; Üç kaçınma stratejisi | Giderildi: atomik İngilizcesiyle tanıtılıp kısaca açıklanıyor; sözlükte Cilt I 27.2 satırı var. | uygun |

## 27.3 `mutex` ve `lock_guard`

`cilt-1-temel/kisim-27-concurrency-ye-giris/27-03-mutex-ve-lock-guard.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1ca5900a | cümle | Paylaşılan veriye erişimi senkronize etmenin en temel aracıdır. | [thread.mutex] | uygun |
| eaed9897 | kod | 8 satır, ilki: `#include <mutex>` | Derlendi, çalıştırıldı. | uygun |
| 72c81f71 | cümle | `std::lock_guard`, RAII uygular (bkz. Kısım 18.6): kurucu işlevinde kilidi alır, sonlandırıcı işlevinde bırakır. | [thread.lock.guard]/2, /6 | doğru |
| 77abc915 | cümle | Hata gönderilse bile kilit bırakılır. | [except.ctor]/1-2, [thread.lock.guard]/6; hata yakalanmazsa program zaten sonlanır ([except.terminate]/2; 18.10'da anlatılıyor); test edildi | doğru |
| 7a89558c | cümle | **`std::mutex` nesnesinin `lock()` ve `unlock()` fonksiyonlarını doğrudan çağırmayın.** Arada bir `return` olursa veya hata gönderilirse kilit bırakılmaz; kilidi bekleyen iş parçacıkları süresiz bekleyebilir. | [thread.mutex.requirements.mutex.general]/7, /22; [thread.mutex.class]/1 | doğru |
| 64658540 | cümle | Ayrıca kilidi tutan iş parçacığının onu bırakmadan yeniden almaya çalışması, bırakmadan bitmesi ya da kilitli `std::mutex`'in yok edilmesi tanımsız davranıştır. | [thread.mutex.requirements.mutex.general]/6 (önkoşul), [thread.mutex.class]/5 | doğru |
| f5451532 | cümle | Kilidin bırakılmasını güvenceye almak için her zaman `std::lock_guard`, `std::scoped_lock` (C++17'den itibaren) veya `std::unique_lock` kullanın (son ikisi için bkz. Cilt II, Kısım 15.3). | [thread.lock.guard]/6, [thread.lock.scoped]/6 (n4659'da var, n4140'ta yok), [thread.lock.unique.cons] | doğru |
| 767a5573 | cümle | Kilitlediğiniz bölge **mümkün olduğunca dar** olmalıdır; kilit altında yapılan her iş, diğer iş parçacıklarını bekletir. | Öğüt; bekletilenler aynı kilidi almak isteyenlerdir ([thread.mutex.class]/1), önceki paragraf bunu söylüyor. | uygun |
| 4e8407c4 | atıf | Cilt I, Kısım 18.6 | 18.6 RAII. | uygun |
| e1bd02ed | atıf | Cilt II, Kısım 15.3 | 15.3 scoped_lock ve unique_lock'u anlatıyor. | uygun |
| ac0ec56c | başlık | 27.3 `mutex` ve `lock_guard` |  | uygun |

## 27.4 Bundan sonrası

`cilt-1-temel/kisim-27-concurrency-ye-giris/27-04-bundan-sonrasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1f385626 | cümle | Bellek modeli, `std::unique_lock`, `std::condition_variable`, `std::future` ve `std::promise`, `std::async`, `std::packaged_task`, atomik işlemler, paralel STL, `std::call_once`, semaforlar, `thread_local` ve iş parçacığı havuzu: **Cilt II, Kısım 15.** | Sayılanların hepsi Cilt II 15'te var: 15.1, 15.3-15.9, 15.11-15.14. | uygun |
| 4854920e | atıf | Cilt II, Kısım 15 |  | uygun |
| 0950947b | başlık | 27.4 Bundan sonrası |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 56ff969c | Bu iki erişimden **en az biri atomik değil** (sıradan okuma ve yazmalar atomik değildir; atomik işlemler için bkz. Cilt II, Kısım 15.8) ve aralarında **senkronizasyonla kurulan bir sıra yok** (bkz. Kısım 27.3; bu sıranın adı *happens-before*'dur, ayrıntısı Cilt II, Kısım 15.1). |  doğru |
| c7ea5a8a | Derleyici, data race olmadığını **varsayarak** optimizasyon yapma hakkına sahiptir. |  doğru |
| e7f14ee2 | Aynı süreçteki iş parçacıkları **aynı belleği paylaşır**; bölümün bütün zorluğu buradan doğar. |  doğru |
| f04148a7 | Tanımı üç koşulun aynı anda sağlanmasıdır: |  doğru |
| f5451532 | Kilidin bırakılmasını güvenceye almak için her zaman `std::lock_guard`, `std::scoped_lock` (C++17'den itibaren) veya `std::unique_lock` kullanın (son ikisi için bkz. Cilt II, Kısım 15.3). |  doğru |
| 64658540 | Ayrıca kilidi tutan iş parçacığının onu bırakmadan yeniden almaya çalışması, bırakmadan bitmesi ya da kilitli `std::mutex`'in yok edilmesi tanımsız davranıştır. |  doğru |
| c127203d | Farklı iş parçacıklarından iki erişim **aynı bellek konumuna** yapılıyor, |  doğru |
| 598d6310 | Taşınmış ya da varsayılan kurulmuş nesne bir iş parçacığını temsil etmez. |  doğru |
| dddfe14f | Burada hiçbir data race yoktur; her erişim senkronize. |  doğru |
| e2582dad | Bütün erişimleri doğru kilitlediğiniz hâlde işlemlerin sırası yanlışsa **data race olmadan yarış koşulu** yaşarsınız: |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-1-kisim-27.md`'deki 18 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
