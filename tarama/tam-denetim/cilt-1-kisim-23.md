# Tam denetim — Cilt I Kısım 23

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-22-23)

`gecisler/cilt-1-temel/kisim-22-23.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 12812d0a | cümle | Kısım 22'nin sonunda, standart kütüphaneyi kullanmak için gereken şablon bilgisinin artık elinizde olduğu söylendi. | Kısım 22.6 açıldı: standart kütüphaneyi kullanmanın o bölümdeki bilgiyle mümkün olduğu söyleniyor | uygun |
| 313b46d3 | cümle | Bu bölüm o bilgiyi standart kütüphanenin şablonlarla kurulmuş çekirdeği olan STL üzerinde uyguluyor. | Giderildi: STL'in açılımı (Standard Template Library) Cilt I 0.2'deki tabloda ve bu geçişin hemen ardındaki 23.1'in ilk cümlesinde veriliyor. Sözlükte ilk geçiş 0.2, ayrıntı 23.1 olarak kayıtlı. | uygun |
| 68c9dcd6 | atıf | Cilt I, Kısım 22 | Kısım 22 var; 22.6 söylenen konuyu anlatıyor | uygun |

## Kısım 23 — STL

`cilt-1-temel/kisim-23-stl/23-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 3ed0fea4 | atıf | Cilt I, Kısım 23 | Kısmın kendi başlığı | uygun |
| 258f06c4 | başlık | Kısım 23 — STL | Başlık; STL çevrilmeyen kısaltmalar arasında (açılım eksiği için 313b46d3) | uygun |

## 23.1 Üç bileşen

`cilt-1-temel/kisim-23-stl/23-01-uc-bilesen.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0ebf3bd2 | cümle | **STL** *(Standard Template Library)* üç parçadan oluşur ve tasarımının tamamı bu üçünün birbirinden **bağımsız** olmasına dayanır. | Açılım ilk cümlede veriliyor, üç bileşen sonraki paragrafta tanıtılıyor. Tasarım yorumu standarda atfedilmiyor ve yanıltmıyor. | uygun |
| 10f4921e | cümle | **Kaplar** *(containers)* veriyi tutar. | Tanıtım; [container.requirements.pre]/1 (n4861 [container.requirements.general]/1). Terim sözlükte | uygun |
| 1db0e319 | cümle | **Algoritmalar** *(algorithms)* veri üzerinde işlem yapar. | Tanıtım; terim sözlükte (Cilt I 23.1) | uygun |
| 95ee3b71 | cümle | **İteratörler** *(iterators)* ikisini birbirine bağlar. | Tanıtım; [iterator.requirements.general]/1 ile uyumlu. Terim sözlükte | uygun |
| 1ddf79e6 | cümle | Ayrımın kazancı şudur: `N` kap ve `M` algoritma için `N × M` kod yazmak yerine `N + M` kod yazılır. | Tasarım gerekçesi; [algorithms.requirements]/1 (algoritmalar veri yapısından ayrı, iteratör türüyle parametreli) | uygun |
| 457883a3 | cümle | `std::sort`, `std::vector` için ayrı, `std::deque` için ayrı yazılmamıştır; ikisiyle de çalışır çünkü ikisinin de iteratörleriyle konuşur. | [algorithms.requirements]/1; [alg.sort] tek RandomAccessIterator şablonu; vector ve deque iteratörleri rastgele erişimli ([vector.overview]/2, [deque.overview]/1) | doğru |
| cf88dd41 | başlık | 23.1 Üç bileşen | kap, algoritma, iteratör sözlükte; tanıtımları İngilizcesiyle | uygun |

## 23.2 İteratörler

`cilt-1-temel/kisim-23-stl/23-02-iteratorler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5c48c4e0 | cümle | İteratör, bir kaptaki konumu temsil eden nesnedir. | Giriş tanımı; akım iteratörleri ve C dizisi göstericileri aynı bölümde ayrıca geçtiği için yanıltmıyor ([iterator.requirements.general]/1) | uygun |
| 8ac420ce | cümle | Göstericiye benzer davranır: `*` ile eleman okunur, `++` ile ilerlenir. | [iterator.requirements.general]/1 "generalization of pointers"; [input.iterators] tablosu *a, ++r | doğru |
| 07198415 | cümle | Her kap iki temel iteratör verir: | n4950 [container.reqmts]/27-32, n4861 [container.requirements.general] kap gereksinimleri tablosu: a.begin(), a.end() her kapta | doğru |
| 97ae42b5 | kod | 3 satır, ilki: `std::vector<int> v{1, 2, 3};` | [container.reqmts]/28, /31; test: test/poz.cpp (clang++, g++-16; C++20 ve C++23) | uygun |
| 71d94e09 | cümle | `end()` geçerli bir elemanı göstermez; bitiş işaretidir. | [iterator.requirements.general]/7 (past-the-end); [container.reqmts]/31 | doğru |
| 7173f346 | cümle | `*v.end()` yazmak tanımsız davranıştır. | [input.iterators] tablosu: *a için ön koşul "a is dereferenceable"; [iterator.requirements.general]/7. Ön koşul ihlali tanımsız davranış; n4861 ve n4950 aynı | doğru |
| ff2bd30c | kod | 2 satır, ilki: `for (auto it = v.begin(); it != v.end(); ++it)` | Yarı açık aralıkla dolaşma, v tanımlı | uygun |
| 871ebd55 | cümle | İteratörler yeteneklerine göre kategorilere ayrılır ve algoritmalar hangi kategoriyi gerektirdiğini belirtir. | [iterator.requirements.general]/2 altı kategori; [algorithms.requirements]/4 | doğru |
| 8b8ac84b | tablo | Kategori: **Girdi** *(input)* / **Çıktı** *(output)*; Yapabildikleri: Tek yönde bir kez okuma (girdi) ya da yazma (çıktı); Örnek: akım iteratörleri (bkz. Cilt II, Kısım 4.12) | [input.iterators]/3 ve [output.iterators]/2 tek geçiş; n4950 bunu "Recommended practice" yapıyor, anlam aynı. Cilt II 4.12 istream_iterator, ostream_iterator | doğru |
| a4760515 | tablo | Kategori: **İleri** *(forward)*; Yapabildikleri: Tek yönde defalarca dolaşma; Örnek: `std::forward_list` | [forward.iterators]/1.5, /3 çok geçiş güvencesi; [forward.list.overview]/1; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| e9f7dae5 | tablo | Kategori: **Çift yönlü** *(bidirectional)*; Yapabildikleri: `--` ile geri gidebilme; Örnek: `std::list`, `std::map`, `std::set` | [bidirectional.iterators]/1; [list.overview]/1; [associative.reqmts.general]/6; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 749da7a0 | tablo | Kategori: **Rastgele erişimli** *(random access)*; Yapabildikleri: `it + 5`, `it[3]`, sıra karşılaştırması (`it1 < it2`); Örnek: `std::deque` | [random.access.iterators] tablosu (a + n, a[n], a < b); [deque.overview]/1; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| fe0f32f0 | tablo | Kategori: **Bitişik** *(contiguous)*; Yapabildikleri: Rastgele erişim; elemanlar bellekte art arda durur; Örnek: `std::vector` (`bool` dışında; bkz. Kısım 23.3), `std::array`, `std::string` | [iterator.concept.contiguous]; [vector.overview]/2 (bool dışında), [vector.bool]/3; [array.overview]/1; [basic.string]/2; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| b465726d | cümle | Bitişik iteratör aynı zamanda rastgele erişimli bir iteratördür. | [iterator.requirements.general]/4; contiguous_iterator, random_access_iterator ister | doğru |
| d65f8ad4 | cümle | Bitişik iteratör tanımı C++17'de geldi; C++20'den itibaren ayrı bir kategori olarak sayılır. | n4140 [iterator.requirements.general] tanım yok; n4659 /2 beş kategori, /6 bitişik iteratör tanımı; n4861 /2 altı kategori | doğru |
| 2c3e393f | cümle | `std::sort` rastgele erişimli iteratör ister; bu yüzden `std::list` ile kullanılamaz, `std::list` kendi `sort` üye fonksiyonunu sunar. | [alg.sort] RandomAccessIterator + [algorithms.requirements]/4.7; [list.ops] sort üyesi; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| 17aed46c | cümle | İteratör kategorilerinin şablon kodunda nasıl sorgulandığı (`std::iterator_traits`): **Cilt II, Kısım 4.11.** | Cilt II 4.11 std::iterator_traits ile iterator_category sorgusunu anlatıyor. | uygun |
| 1ebf8db3 | cümle | **Kapların `begin` ve `end` üye fonksiyonlarının global karşılıkları `std::begin` ve `std::end` fonksiyon şablonlarıdır.** Bir kap için `std::begin(v)`, `v.begin()`'in değerini; `std::end(v)`, `v.end()`'in değerini döndürür. | [iterator.range]/2-3; n4861 ile n4950 aynı | doğru |
| f1886df3 | cümle | Bu fonksiyonlara bir C dizisi de geçilebilir: `std::begin` dizinin ilk elemanının adresini, `std::end` son elemandan sonraki konumun adresini döndürür. | [iterator.range]/4-5 (array, array + N); test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| d31e4d1b | cümle | Bunun için dizinin türü boyutuyla birlikte bilinmelidir: fonksiyon parametresinde göstericiye dönüşmüş bir diziyle `std::begin` çağrısı sentaks hatasıdır. | [iterator.range]/2-5: dizi alan overload T (&)[N] ister, göstericide c.begin() geçersiz; [dcl.fct]/5 parametre ayarlaması; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| e88c1fad | cümle | Örnekte `yazdir`'ın parametresi referans olduğu için dizinin türü korunur. | const T& ile dizi türü çürümez (parametre referans); test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 5b148242 | cümle | Böylece aynı şablon kodu hem kaplarla hem C dizileriyle çalışır. | [iterator.range]/2-5; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| e1f44131 | cümle | Fonksiyonlar `<iterator>` başlık dosyasında bildirilir; `<vector>`, `<list>`, `<string>` gibi kap başlık dosyalarından biri eklendiğinde de kullanılabilir. | [iterator.range]/1: array, deque, forward_list, list, map, regex, set, span, string, string_view, unordered_*, vector başlıkları | doğru |
| ca3cba5f | kod | 13 satır, ilki: `template<typename T>` | Çıktı 1 2 3 4 5 6; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | uygun |
| f31b51d1 | cümle | `const` olmayan bir kapta `begin` ve `end` üye fonksiyonları kabın `iterator` tür eş isminden, `const` bir kapta `const_iterator` tür eş isminden iteratör döndürür; kapların `cbegin` ve `cend` üye fonksiyonları ise her durumda `const_iterator` döndürür. | [container.reqmts]/27, /30, /33-34, /36-37; n4861 tablo aynı; static_assert ile sınandı | doğru |
| b028af32 | cümle | Böyle bir iteratörle eleman okunabilir ama değiştirilemez. | const_iterator sabit iteratördür: [container.reqmts]/14, [iterator.requirements.general]/5; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| 1fa51e8c | cümle | Global karşılıkları `std::cbegin` ve `std::cend`'dir (başlık dosyaları `std::begin` ile aynı): | [iterator.range]/1, /6-7; C++23'te std::cbegin değişmedi (n4950 aynı); test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 2be6a51e | kod | 4 satır, ilki: `std::vector<int> v{1, 2, 3};` | *it = 10 iki derleyicide iki kipte de hata; test/neg.sh (clang++, g++-16; C++20 ve C++23) | uygun |
| ba26e8f3 | cümle | **İteratörler üzerinde çalışan yardımcı fonksiyon şablonları vardır.** Bunlar, `+` ve `-` işlemlerini desteklemeyen iteratörlerle de aynı biçimde çağrılır; her birinin girdi iteratöründen daha güçlü bir kategori istediği durum maddesinde belirtilir. | [iterator.operations]/1-7 (advance, distance, next InputIterator; prev BidirectionalIterator), [alg.swap] iter_swap ForwardIterator; maddelerde belirtilmiş | doğru |
| 2e48d6b6 | cümle | `std::iter_swap` dışındakiler `<iterator>` başlık dosyasında bildirilir: | [iterator.synopsis] advance, distance, next, prev; iter_swap [algorithm.syn] | doğru |
| bb5b1acc | cümle | `std::advance(it, n)`, `it`'i `n` konum ilerletir. | [iterator.operations]/3 | doğru |
| f9b469b1 | cümle | `it` referansla alındığı için değişen, argüman olan iteratörün kendisidir. | [iterator.operations] advance(InputIterator& i, Distance n) | doğru |
| 9b247cbc | cümle | `n` negatifse iteratör geri gider; bunun için iteratör en az çift yönlü olmalıdır. | [iterator.operations]/2-3; n4861 ile n4950 aynı | doğru |
| 87cafac7 | cümle | `std::next(it, n)` ve `std::prev(it, n)`, `it`'i değiştirmez; `n` konum sonraki ya da önceki konumu gösteren yeni bir iteratör döndürür. | [iterator.operations]/6-7: parametre değerle alınır, x döndürülür; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 3433249c | cümle | `n` verilmezse 1'dir. | [iterator.operations] next ve prev bildirimlerinde n = 1 | doğru |
| f65de4ac | cümle | `std::prev` en az çift yönlü iteratör ister; `std::next`'e negatif `n` geçilecekse iteratör en az çift yönlü olmalıdır. | [iterator.operations]/2, /7 ve BidirectionalIterator parametresi; LWG 3197 (açık, "New") yalnızca negatif n ile prev çağrısını tartışıyor, cümleyi yanlış kılmıyor | doğru |
| 2f20e606 | cümle | `std::distance(ilk, son)`, `ilk`'ten `son`'a varmak için gereken adım sayısını döndürür. | [iterator.operations]/5 | doğru |
| f6b33984 | cümle | `son`, `ilk`'ten ilerleyerek varılabilen bir konum olmalıdır. | [iterator.operations]/4; LWG 4055 (WP) yalnızca sonucun gösterilebilir olması koşulunu ekliyor | doğru |
| aa63f7f3 | cümle | Rastgele erişimli iteratörlerde sıra ters de olabilir; sonuç o zaman negatiftir. | [iterator.operations]/4-5 (last - first); test: distance(end, begin) == -3 | doğru |
| 1627bd32 | cümle | `std::find`'ın (Kısım 23.7) bulduğu iteratörün indisi `std::distance(kap.begin(), it)` ile alınır (iki argüman aynı türden olmalıdır; `cbegin` ile aranmışsa `kap.cbegin()` yazılır); rastgele erişimli iteratörde `it - kap.begin()` de yazılabilir, `std::list` iteratöründe yazılamaz. | distance iki argümanda aynı InputIterator türünü ister; [random.access.iterators] b - a; [list.overview]/1; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| 92db3f37 | cümle | `std::iter_swap(a, b)`, iki iteratörün gösterdiği elemanları takas eder. | [alg.swap]/7 (iter_swap): swap(*a, *b) | doğru |
| 74e0ce44 | cümle | `<algorithm>` başlık dosyasında bildirilir. | [algorithm.syn] iter_swap | doğru |
| 1784559b | cümle | İki iteratörün türü farklı olabilir; gösterdikleri elemanlar birbiriyle takas edilebilmelidir. | [alg.swap]/6: *a swappable with *b; ForwardIterator1, ForwardIterator2 ayrı; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| b797da8b | cümle | İki iteratör de en az ileri iteratör olmalıdır. | [alg.swap] ForwardIterator1/2 + [algorithms.requirements]/4.4 | doğru |
| 5012d18d | cümle | `std::list`'in iteratörü çift yönlüdür; `it += 3` ya da `it2 - it1` yazılamaz, ama bu fonksiyonlar çalışır: | [list.overview]/1; [random.access.iterators]; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| 58cf4d9b | kod | 11 satır, ilki: `std::list<int> li{10, 20, 30, 40, 50};` | Yorumlardaki bütün değerler doğrulandı; it += 3 hata; test/poz.cpp (clang++, g++-16; C++20 ve C++23); test/neg.sh (clang++, g++-16; C++20 ve C++23) | uygun |
| dfdd74af | cümle | Rastgele erişimli iteratörlerde `std::advance` ve `std::distance` `+` ve `-` işlemlerini kullanır ve sabit zamanda çalışır; öteki kategorilerde `++` ile (`std::advance` geri giderken `--` ile) adım adım ilerler, süre adım sayısıyla doğrusal artar. | [iterator.operations]/1, /3, /5 | doğru |
| 01335c51 | cümle | Kategoriye göre seçimin nasıl yapılabildiği: Cilt II, Kısım 4.11 ve 5.2. | Cilt II 4.11 kategorinin sorgulanmasını, 5.2 türle seçim yapmayı (tag dispatching) anlatıyor | uygun |
| 70a1738a | cümle | Standart `std::advance`, `std::next` ve `std::prev` için bir sınır denetimi öngörmez; iteratörü aralığın içinde tutmak programcının sorumluluğudur: iteratör `end()` konumuna kadar götürülebilir, `end()`'in ötesine ya da `begin()`'in gerisine götürmek tanımsız davranıştır; maddelerdeki ön koşullara uyulmaması da (ör. ileri iteratörle negatif `n`, `ilk`'ten varılamayan `son`) tanımsız davranıştır. | [iterator.operations]/2-7 denetim yok; ++r ön koşulu r dereferenceable ([input.iterators]), --r için r == ++s olan s ([bidirectional.iterators]); [iterator.operations]/2, /4 ön koşulları | doğru |
| fb91b0ec | cümle | **İteratörü çift yönlü ya da rastgele erişimli olan kaplar, elemanları sondan başa dolaşan ters iteratörler *(reverse iterator)* de verir.** | n4861 [container.requirements.general]/10, n4950 [container.rev.reqmts]/1; terim sözlükte | doğru |
| 56481299 | cümle | `rbegin` son elemanı gösteren, `rend` ilk elemandan önceki konumu temsil eden ters iteratörü döndürür. | [container.rev.reqmts]/5, /8 + [reverse.iter.elem]/1 | doğru |
| bf58c64e | cümle | Ters iteratörde `++` bir önceki elemana geçer. | [reverse.iter.nav]/3 (--current) | doğru |
| 10e45e10 | cümle | `const` olmayan bir kapta `rbegin` ve `rend` kabın `reverse_iterator` tür eş isminden, `const` bir kapta `const_reverse_iterator` tür eş isminden iteratör döndürür; `crbegin` ve `crend` ise her durumda `const_reverse_iterator` döndürür. | [container.rev.reqmts]/2-14; static_assert ile sınandı | doğru |
| 6372cffc | cümle | Global karşılıkları `rbegin` ve `rend` için `std::rbegin` ve `std::rend`, `crbegin` ve `crend` için `std::crbegin` ve `std::crend`'dir; bunlar da `std::begin` ile aynı başlık dosyalarından kullanılabilir ve bunlara da C dizisi geçilebilir. | [iterator.range]/1, /8-15; dizide crbegin de çalışıyor: test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| ca0c6297 | cümle | `std::forward_list`'in iteratörü ileri iteratör olduğu için ters iteratörü yoktur. | [forward.list.overview]/1 + [container.rev.reqmts]/1; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| b6bf1c95 | kod | 3 satır, ilki: `std::vector<int> v{1, 2, 3, 4};` | Çıktı 4 3 2 1; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | uygun |
| c636442c | cümle | Ters iteratörler algoritmalarla da kullanılır: `std::sort(v.rbegin(), v.rend())` elemanları büyükten küçüğe sıralar; `std::find(v.rbegin(), v.rend(), x)` değeri `x` olan son elemanı bulur, bulamazsa aralığın sonunu (burada `v.rend()`) döndürür. | [alg.sort], [alg.find]/2 (bulunmazsa last); [reverse.iter.nav]; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 9353f214 | cümle | Kabın `reverse_iterator` tür eş ismi, `<iterator>`'da bildirilen `std::reverse_iterator` sınıf şablonunun (sınıf şablonları: Kısım 22) kabın iteratör türüyle elde edilen türüdür. | [container.rev.reqmts]/2: reverse_iterator<X::iterator>; [iterator.synopsis]; Kısım 22.4 sınıf şablonları | doğru |
| 1686d7cc | cümle | Böyle bir ters iteratör nesnesi, kabın sıradan bir iteratörünü saklar; `base()` üye fonksiyonu bu iteratörü döndürür. | [reverse.iterator] current üyesi; [reverse.iter.conv]/1 | doğru |
| eaa9e467 | cümle | `v.rbegin()` `v.end()`'i, `v.rend()` `v.begin()`'i saklar. | [container.rev.reqmts]/5, /8; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| e44797fd | cümle | Ters iteratörün `++` işlemi sakladığı iteratöre `--` uygular. | [reverse.iter.nav]/3 | doğru |
| f80cf18e | cümle | Ters iteratörün `*` işlemi, sakladığı konumdan bir önceki elemanı verir. | [reverse.iter.elem]/1: Iterator tmp = current; return *--tmp | doğru |
| 2b9fb986 | cümle | Bu yüzden `r.base()`, `r`'nin gösterdiği elemandan bir sonraki konumu gösterir. | [reverse.iter.elem]/1 + [reverse.iter.conv]/1; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 7bf90353 | cümle | `erase` (Kısım 23.5) ters iteratör kabul etmez; ters iteratörle bulunan elemanı silmek için `std::prev(r.base())` geçilir: | [sequence.reqmts] erase const_iterator alır, reverse_iterator dönüşmez; std::prev(r.base()) aynı elemanı gösterir; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| fa44d9d5 | kod | 5 satır, ilki: `std::vector<int> v{2, 5, 2, 8, 2, 1};` | v: 2 5 2 8 1 doğrulandı; v.erase(r) hata; test/poz.cpp (clang++, g++-16; C++20 ve C++23); test/neg.sh (clang++, g++-16; C++20 ve C++23) | uygun |
| d6aca3eb | atıf | Cilt II, Kısım 4.12 | 4.12 akım iteratörlerini anlatıyor | uygun |
| 366d2832 | atıf | Cilt I, Kısım 23.3 | 23.3 std::vector<bool> iteratörünün vekil nesneye eriştiğini söylüyor | uygun |
| 704fe344 | atıf | Cilt II, Kısım 4.11 | 4.11 std::iterator_traits ile kategori sorgulamayı anlatıyor | uygun |
| b4cf4305 | atıf | Cilt I, Kısım 23.7 | 23.7 std::find örneği var | uygun |
| 6e38c307 | atıf | Cilt II, Kısım 5.2 | 5.2 tag dispatching ile türe göre seçimi anlatıyor | uygun |
| 93353ff9 | atıf | Cilt I, Kısım 22 | Kısım 22.4 sınıf şablonları | uygun |
| 3419da59 | atıf | Cilt I, Kısım 23.5 | 23.5 erase(konum) gösteriyor | uygun |
| ea3d2575 | başlık | 23.2 İteratörler; tablo: Kategori / Yapabildikleri / Örnek | İteratör kategorileri ve ters iteratör sözlükte (Cilt I 23.2); tablo basvuru_tablolari.md içinde | uygun |

## 23.3 Aralık tabanlı `for`

`cilt-1-temel/kisim-23-stl/23-03-aralik-tabanli-for.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6f43625d | cümle | Dolaşmanın kısa yazımıdır; arka planda kabın `begin()` ve `end()` fonksiyonlarını kullanır. | [stmt.ranged]/1.3.2 (n4861, n4950): sınıf türünde begin ve end üyeleri bulunursa range.begin() ve range.end() kullanılır. | doğru |
| cb740b1e | cümle | C dizileriyle de çalışır; orada dizinin başını ve sonunu kullanır. | [stmt.ranged]/1.3.1 (n4861, n4950): dizi türünde başlangıç range, son range + N'dir. Sınandı. | doğru |
| 9e1d2f2d | kod | 2 satır, ilki: `for (const auto& eleman : v)` | [stmt.ranged]/1; v 23.2 örneklerindeki gibi vector<int> | uygun |
| 236fec93 | cümle | Üç yazım arasındaki seçim şöyledir: | Kod bloğunu tanıtan cümle | uygun |
| 46252599 | kod | 3 satır, ilki: `for (auto  x : v)      // kopya alır — küçük türler için uygun` | Giderildi: kodun hemen altındaki kutu, const olmayan std::vector<bool>'da auto x'in kopya değil vekil nesne verdiğini ve atamanın kaptaki biti değiştirdiğini söylüyor. | uygun |
| eb3b6a05 | cümle | **Değiştirmek istiyorsanız `auto&&` kullanın.** Bazı kapların iteratörleri gerçek bir elemana değil, geçici bir **vekil nesneye** *(proxy)* erişir; `std::vector<bool>` bunun en bilinen örneğidir. | [vector.bool]/1, /4: reference bir sınıf, bitin referansını taklit eder; [stmt.ranged]/1 for-range-declaration = *begin | doğru |
| 23d6e376 | cümle | Vekil nesne geçici olduğu için `auto&` ona bağlanamaz ve kod derlenmez. | [dcl.init.ref]/5.2 (n4861 /5.2 aynı): const olmayan L-Value referans rvalue'ya bağlanamaz; test/neg.sh (clang++, g++-16; C++20 ve C++23) | doğru |
| 42ec40a5 | cümle | `auto&&` her iki durumda da çalışır. | [dcl.init.ref]/5.3, [temp.deduct.call]/3 (dcl.spec.auto yoluyla); iki durum test/poz.cpp ile sınandı | doğru |
| c3163f46 | cümle | Aynı nedenle `const` olmayan bir `std::vector<bool>`'da `auto x` elemanın kopyasını değil vekil nesneyi verir: `x`'e değer atamak kaptaki biti değiştirir. | [vector.bool]/4 (n4950'de [vector.bool.pspc]/4): reference tek bir bite erişen sınıftır, kopyası aynı bite bağlıdır ve atama biti değiştirir. Sınandı: clang++ ve g++-16, C++20 ve C++23. | doğru |
| 5f97cf9c | kod | 2 satır, ilki: `for (auto&& x : v)     // v'nin türü std::vector<bool> olsa da çalışır` | std::vector<int> ve std::vector<bool> ile derlenip çalıştırıldı; ikisinde de elemanlar 0 oldu (iki derleyici, C++20 ve C++23). | uygun |
| 6174489a | cümle | `auto&&`, değiştirilemeyen bir elemanı değiştirilebilir yapmaz: `const` bir kabın ve `std::set`'in (Kısım 23.13) elemanları `auto&&` ile de değiştirilemez. | const kapta begin const_iterator döndürür ([container.requirements.general]); anahtarı değerin kendisi olan birleşik kapta iterator da sabit iteratördür ([associative.reqmts]/6). Sınandı: iki durumda da atama derlenmiyor. | doğru |
| 4d7f99e5 | cümle | `auto&&`'ın neden böyle davrandığı: **Cilt II, Kısım 1.2.** | Cilt II 1.2.7 nedeni anlatıyor | uygun |
| a6eef71d | atıf | Cilt I, Kısım 23.13 | 23.13 std::set elemanlarına iteratör üzerinden yalnızca const erişildiğini söylüyor. | uygun |
| 3501fbfb | atıf | Cilt II, Kısım 1.2 | 1.2 (özellikle 1.2.7) auto&& ve vekil nesneyi anlatıyor | uygun |
| 592f41cf | başlık | 23.3 Aralık tabanlı `for` | Vekil nesne (proxy) ilk geçişte tanıtılmış, sözlükte Cilt I 23.3 | uygun |

## 23.4 Kaplar

`cilt-1-temel/kisim-23-stl/23-04-kaplar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6713cbab | cümle | Üç ana grup vardır: **sıralı kaplar** *(sequence containers)*, **birleşik kaplar** *(associative containers)* ve **sırasız birleşik kaplar** *(unordered associative containers)*. | [containers.general] tablosu; uyumlandırıcılar aynı dosyada ayrıca anlatılıyor; terimler sözlükte | doğru |
| 7b110ab4 | cümle | Sıralı kaplarda elemanlar konuldukları düzende durur; birleşik kaplar elemanları anahtarlarına göre dizer, sırasız birleşik kaplar dizmez. | [sequence.reqmts]/1; [associative.reqmts.general]/2; [unord.req.general]/6, /9 | doğru |
| ae7fd410 | tablo | Kap: `std::vector`; Yapısı: Dinamik dizi; Güçlü olduğu yer: Sona ekleme, indisle erişim | [vector.overview]/1-2: sona amortize sabit ekleme, rastgele erişimli/bitişik | doğru |
| b45fe8c1 | tablo | Kap: `std::deque`; Yapısı: Parçalı dinamik dizi; Güçlü olduğu yer: Başa ve sona ekleme | [deque.modifiers]/1-2 (uçlara sabit zamanda ekleme, referanslar geçerli kalır), [deque.overview]/1. "Parçalı" sözcüğü standartta geçmez ama elemanlar taşınmadan büyüme tek parça alanı dışlar | doğru |
| d800aa38 | tablo | Kap: `std::list`; Yapısı: Çift yönlü bağlı liste; Güçlü olduğu yer: Ortadan ekleme/silme | [list.overview]/1: çift yönlü iteratör, her yerde sabit zamanlı ekleme/silme; [forward.list.overview]/3 notu "any list" | doğru |
| d5822945 | tablo | Kap: `std::forward_list`; Yapısı: Tek yönlü bağlı liste; Güçlü olduğu yer: Bellek kısıtlı durumlar | [forward.list.overview]/2 notu: elle yazılmış tek yönlü C bağlı listesine göre ek yük yok; /3 | doğru |
| dfb60e16 | tablo | Kap: `std::array`; Yapısı: Sabit boyutlu dizi; Güçlü olduğu yer: Boyutu derleme zamanında bilinen veriler | [array.overview]/1; [sequence.reqmts]/2 "fixed size known during translation" | doğru |
| 058b22e1 | cümle | **Varsayılan tercihiniz `std::vector` olsun.** Elemanları bellekte bitişik durur; bu yerleşimde dolaşırken işlemci önbelleğinden iyi yararlanılır. | [sequence.reqmts]/2 varsayılan tercih olarak vector'ü gösterir; [vector.overview]/2 bitişik kap der (bool istisnası 23.2 ve 23.8'de yazılı). Önbellek sözü donanıma ilişkin genel bir gözlemdir, standarda atfedilmiyor. | doğru |
| ca6f3929 | cümle | (`std::array` de bitişiktir, ama eleman sayısı değişmez.) | [array.overview]/1 (n4861, n4950): array bitişik bir kaptır ve size() == N değişmezdir. | doğru |
| 62a58a5d | cümle | `std::list`'in "ortadan ekleme hızlıdır" avantajı, pratikte o konuma ulaşmak için gereken dolaşma yüzünden çoğu zaman kaybolur. | [list.overview]/1 ve [iterator.operations]/1: konuma ulaşmak adım adım, doğrusal; "çoğu zaman" pratik gözlem olarak yazılmış | doğru |
| 36a4876c | cümle | Elemanları anahtarlarına göre, varsayılan olarak küçükten büyüğe dizili tutar; arama logaritmik zamandadır. | [associative.reqmts.general]/2 ve find Complexity: Logarithmic; [map.overview], [set.overview] Compare = less<Key> | doğru |
| 3ef4af9f | tablo | Kap: `std::set`; Tutar: Benzersiz anahtarlar | [set.overview]/1 | doğru |
| 00d3aa43 | tablo | Kap: `std::multiset`; Tutar: Tekrarlı anahtarlar | [multiset.overview]/1 | doğru |
| 2e969b82 | tablo | Kap: `std::map`; Tutar: Benzersiz anahtar–değer çiftleri | [map.overview]/1; [associative.reqmts.general]/5 | doğru |
| 5b879700 | tablo | Kap: `std::multimap`; Tutar: Tekrarlı anahtar–değer çiftleri | [multimap.overview]/1; [associative.reqmts.general]/5 | doğru |
| ff7e354b | kod | 5 satır, ilki: `std::map<std::string, int> yas;` | Çıktı 30; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | uygun |
| 3d5cc341 | cümle | `std::map` üzerinde `[]` operatörü, anahtar yoksa **onu oluşturur.** | [map.access]/1-2 (try_emplace); n4861 ile n4950 aynı; test/poz.cpp (clang++, g++-16; C++20 ve C++23) | doğru |
| 4af3e5f0 | cümle | Yalnızca okumak istiyorsanız `find` veya `at` kullanın. | [associative.reqmts.general] find eleman eklemez; [map.access]/3-4 at: out_of_range | doğru |
| a7c7be49 | cümle | Aynı dört kabın **karma tablosuna** *(hash table)* dayanan sürümleridir: `std::unordered_set`, `std::unordered_map`, `std::unordered_multiset`, `std::unordered_multimap`. | [unord.req.general]/1, /9 (kovalar); terim sözlükte | doğru |
| ea0e0bf0 | cümle | Bir elemanın yeri, anahtara uygulanan **karma fonksiyonunun** *(hash function)* sonucuna göre belirlenir. | [unord.req.general]/4, /9: aynı karma değerli anahtarlar aynı kovada; terim sözlükte | doğru |
| 2add560c | cümle | Arama ortalama sabit zamandadır ama elemanlar sıralı değildir. | [unord.req.general] b.find(k): ortalama O(1), en kötü doğrusal; sıra belirtilmemiş (/6) | doğru |
| b86a33ce | cümle | Sıraya ihtiyacınız yoksa ve anahtarlarınız karma fonksiyonu olan türlerdense bunları tercih edin. | Öğüt; önkoşul [unord.req.general]/3 ile uyumlu, std::hash özelleştirmesi olan türler 23.15'te | uygun |
| 722c7746 | cümle | **Kap uyumlandırıcıları** *(container adaptors)*, mevcut kapların üzerine kurulur ve farklı bir arayüz sunar. | [container.adaptors.general]/1-2: uyumlandırıcılar bir Container şablon parametresi alır ve onu uyarlar. | doğru |
| 002ac975 | cümle | C++20'de üç tanedir: `std::stack`, `std::queue`, `std::priority_queue`. | n4861 [container.adaptors.general]/1: queue, priority_queue ve stack. | doğru |
| 8b49786f | cümle | Bu üçü kendi başlarına kap değildir; içeride bir kap kullanır ve onun arayüzünü kısıtlarlar. | [container.adaptors.general]/2 ve [stack.defn], [queue.defn], [priqueue.overview]: veri elemanı olarak bir kap tutarlar; iteratörleri olmadığı için kap gereksinimlerini karşılamazlar. | doğru |
| 04c05251 | cümle | C++23'ün ekledikleri Cilt II, Kısım 19'dadır. | n4950 [container.adaptors.general]/1 flat_map, flat_multimap, flat_set ve flat_multiset'i ekler; Cilt II 19.1 dördünü de anlatıyor. | doğru |
| 414001db | cümle | Yukarıdaki tablolar kaptan yola çıkar; bu tablo ihtiyaçtan: | Tabloyu tanıtan cümle | uygun |
| 7ff46e3a | tablo | İhtiyacınız: Aşağıdakilerin hiçbiri; sona ekleme ve indisle erişim de buraya girer; Seçin: `std::vector`; Ayrıntısı: Kısım 23.8 | [sequence.reqmts]/2 (varsayılan vector); Kısım 23.8 | doğru |
| 2dfca162 | tablo | İhtiyacınız: Eleman sayısı derleme zamanında belli ve değişmiyor; Seçin: `std::array`; Ayrıntısı: Kısım 23.10 | [sequence.reqmts]/1-2; [array.overview]/1; Kısım 23.10 | doğru |
| da884de9 | tablo | İhtiyacınız: Yalnızca sonda değil başta da sık ekleme ya da silme; `std::stack` ve `std::queue` yetmiyor; Seçin: `std::deque`; Ayrıntısı: Kısım 23.9 | [sequence.reqmts]/2; [deque.modifiers]/2; Kısım 23.9 | doğru |
| ca42797a | tablo | İhtiyacınız: Ortada, iteratörü elde olan konumlarda sık ekleme ve silme; indisle erişim gerekmiyor; Seçin: `std::list`; bellek kısıtlıysa, tek yönlü dolaşma yetiyorsa ve ekleme ile silme hep eldeki konumun hemen sonrasında yapılıyorsa `std::forward_list`; Ayrıntısı: Kısım 23.11, 23.12 | [sequence.reqmts]/2; [list.overview]/1; [forward.list.overview]/2-3; Kısım 23.11, 23.12 | doğru |
| f42b6fc3 | tablo | İhtiyacınız: Anahtarla arama, her anahtar bir kez; anahtar sırası gerekli (örneğin sıralı dolaşma) ya da anahtarın karma fonksiyonu yok; Seçin: `std::map`, yalnızca anahtar varsa `std::set`; Ayrıntısı: Kısım 23.13, 23.14 | [associative.reqmts.general]/2, /4, /6; Kısım 23.13, 23.14 | doğru |
| 3c1643fd | tablo | İhtiyacınız: Anahtarla arama, her anahtar bir kez; sıra önemsiz ve anahtarın karma fonksiyonu var; Seçin: `std::unordered_map`, yalnızca anahtar varsa `std::unordered_set`; Ayrıntısı: Kısım 23.15 | [unord.req.general]/3, /6; Kısım 23.15 | doğru |
| 20d95dd2 | tablo | İhtiyacınız: Anahtarla arama, aynı anahtardan birden çok eleman; Seçin: `std::multimap`, yalnızca anahtar varsa `std::multiset`; sıra önemsizse ve anahtarın karma fonksiyonu varsa `std::unordered_multimap`, yalnızca anahtar varsa `std::unordered_multiset`; Ayrıntısı: Kısım 23.13, 23.14, 23.15 | [associative.reqmts.general]/4, [unord.req.general]/6; Kısım 23.13-23.15 | doğru |
| d2339c60 | tablo | İhtiyacınız: Son eklenen eleman ilk çıkacak; elemanlar ayrıca dolaşılmayacak; Seçin: `std::stack`; Ayrıntısı: Kısım 23.16 | [stack]: push push_back, pop pop_back; iteratör yok (test/neg.sh); Kısım 23.16 | doğru |
| b69bba29 | tablo | İhtiyacınız: İlk eklenen eleman ilk çıkacak; elemanlar ayrıca dolaşılmayacak; Seçin: `std::queue`; Ayrıntısı: Kısım 23.16 | [queue]: push push_back, pop pop_front; Kısım 23.16 | doğru |
| 0c31a86a | tablo | İhtiyacınız: Her seferinde ölçüte göre en büyük eleman çıkacak; elemanlar ayrıca dolaşılmayacak; Seçin: `std::priority_queue`; Ayrıntısı: Kısım 23.16 | [priority.queue], [priqueue.members]; Kısım 23.16 | doğru |
| 3116de4f | cümle | Ekleme ya da silmeden sonra eldeki iteratörlerin ya da referans ve göstericilerin geçerli kalması gerekiyorsa, seçtiğiniz sıralı, birleşik ya da sırasız birleşik kabı Kısım 23.6'daki tablodan ayrıca denetleyin. | 23.6'daki tablo array dışındaki bu kapların hepsini, iteratör ile referans/göstericileri ayrı ayrı veriyor | uygun |
| 62a9829e | atıf | Cilt I, Kısım 23.8 | 23.8 std::vector | uygun |
| a68ccb40 | atıf | Cilt I, Kısım 23.10 | 23.10 std::array | uygun |
| f4e5e1ad | atıf | Cilt I, Kısım 23.9 | 23.9 std::deque | uygun |
| d4c9eee8 | atıf | Cilt I, Kısım 23.11 | 23.11 std::list | uygun |
| 799e889a | atıf | Cilt I, Kısım 23.12 | 23.12 std::forward_list | uygun |
| f15e186d | atıf | Cilt I, Kısım 23.13 | 23.13 std::set ve std::multiset | uygun |
| 2ed492ab | atıf | Cilt I, Kısım 23.14 | 23.14 std::map ve std::multimap | uygun |
| bdb6e4ef | atıf | Cilt I, Kısım 23.15 | 23.15 sırasız birleşik kaplar | uygun |
| 2e96ad93 | atıf | Cilt I, Kısım 23.16 | 23.16 kap uyumlandırıcıları | uygun |
| 0ffe1ddc | atıf | Cilt II, Kısım 19 | Cilt II Kısım 19 C++23'ün flat container uyumlandırıcılarını anlatıyor. | uygun |
| 4845319c | atıf | Cilt I, Kısım 23.6 | 23.6 geçersizleşme tablosu | uygun |
| f4655b1f | başlık | 23.4 Kaplar; Sıralı kaplar; tablo: Kap / Yapısı / Güçlü olduğu yer; Birleşik kaplar; tablo: Kap / Tutar; Sırasız birleşik kaplar; Kap uyumlandırıcıları; Hangi kabı seçmeli; tablo: İhtiyacınız / Seçin / Ayrıntısı | Kap grupları, karma tablosu, karma fonksiyonu, kap uyumlandırıcısı sözlükte Cilt I 23.4; seçim tablosu basvuru_tablolari.md içinde | uygun |

## 23.5 Ortak işlemler

`cilt-1-temel/kisim-23-stl/23-05-ortak-islemler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 19f55054 | cümle | Aşağıdaki işlemlerin hepsi `std::vector`'de vardır: | [vector.overview]/2-3 özeti: size, empty, clear, push_back, pop_back, insert, erase, front ve back'in hepsi vector'de bildirilir. | doğru |
| a4ba1b4b | kod | 4 satır, ilki: `v.size();      v.empty();     v.clear();` | Giderildi: işlemlerin std::vector'e ait olduğu kodun önünde, hangi kapta hangisinin bulunmadığı hemen ardındaki paragrafta söyleniyor. Paragraf [sequence.reqmts] ve [container.requirements.general] ile uyuşuyor. | uygun |
| 8bd215a3 | cümle | Hepsi `std::deque` ve `std::list`'te de vardır; öteki kapların bazılarında ise bir kısmı bulunmaz. | [sequence.reqmts] isteğe bağlı işlemler listesinde front, back, push_back ve pop_back deque ve list için de istenir; insert, erase ve clear bütün sıralı kap gereksinimlerindendir. array, forward_list ve birleşik kaplarda bir kısmı yoktur. | doğru |
| dcfa2ce8 | cümle | `empty` bütün kaplarda, `size` `std::forward_list` dışındaki bütün kaplarda vardır. | [container.requirements.general] (n4950 [container.reqmts]) empty ve size'ı ister; [forward.list.overview]/2 (n4861 [forwardlist.overview]/2) size'ı forward_list'ten çıkarır. | doğru |
| 78b0ab2a | cümle | Birleşik ve sırasız birleşik kaplarda `push_back`, `pop_back`, `front` ve `back`; `std::forward_list`'te bunlardan `front` dışındakiler ile `insert` ve `erase` yoktur (yerlerini `push_front`, `insert_after` gibi fonksiyonlar tutar; Kısım 23.12). | [sequence.reqmts] listesi ve [forward.list.overview] özeti: forward_list'te front, push_front, insert_after ve erase_after var; push_back, pop_back, back, insert ve erase yok. Birleşik kap gereksinimlerinde dört uç işlemi de yoktur; sınandı. | doğru |
| 1104581c | cümle | `std::array`'in eleman sayısı değişmediği için ekleyen, silen ve boşaltan fonksiyonları yoktur. | [array.overview]/1 ve /3 ile sınıf özeti: size() == N değişmezdir, insert, erase, push_back, pop_back ve clear bildirilmez. Sınandı: clear çağrısı derlenmiyor. | doğru |
| e19fafe2 | cümle | `emplace` ailesi, nesnenin kendisini değil, onu kuracak argümanları alır. | [sequence.reqmts] emplace, emplace_front ve emplace_back satırları: T, std::forward<Args>(args)... ile kurulur. | doğru |
| fde0ca00 | cümle | `emplace_back` ve `emplace_front`, nesneyi bu argümanlarla kabın içinde **doğrudan oluşturur**; dışarıda oluşturup kopyalamaz. | [sequence.reqmts] emplace_back ve emplace_front: T'nin args'tan kap içinde kurulabilmesi (Cpp17EmplaceConstructible) istenir ve nesne doğrudan bu argümanlarla kurulup eklenir. | doğru |
| 1383521a | cümle | `std::vector` ve `std::deque`'te araya eleman ekleyen `emplace` ise nesneyi önce dışarıda oluşturup sonra yerine taşıyabilir. | [sequence.reqmts] a.emplace(p, args): vector ve deque için T ayrıca Cpp17MoveInsertable ve Cpp17MoveAssignable olmalıdır, args kaptaki bir değeri gösterebilir. n4861 ve n4950 aynı. | doğru |
| 66c2eb74 | kod | 2 satır, ilki: `v.push_back(Myclass{1, 2});    // oluştur, sonra taşı` | [sequence.reqmts]/83, /102-104; kod C++20 ve C++23'te iki derleyiciyle derlendi. push_back geçiciyi kurup taşır, emplace_back yerinde kurar (test). | uygun |
| 29b3aac0 | cümle | `emplace_back`, argümanlarını kurucu işleve, L-Value mu R-Value mu oldukları korunarak iletir; bu mekanizma Cilt II, Kısım 1.2'de anlatılan **mükemmel gönderimdir** *(perfect forwarding)*. | [sequence.reqmts] emplace_back: std::forward<Args>(args)... Cilt II 1.2.5 mükemmel gönderimi anlatıyor; terim İngilizcesiyle tanıtılmış, sözlükteki ilk yer de 23.5. | doğru |
| a0c09e79 | atıf | Cilt I, Kısım 23.12 | 23.12 push_front, insert_after ve erase_after'ı anlatıyor, insert ve erase'in neden bulunmadığını açıklıyor. | uygun |
| 0a076a66 | atıf | Cilt II, Kısım 1.2 | Cilt II 1.2 (1.2.5) mükemmel gönderimi ve emplace örneğini anlatıyor. | uygun |
| 3dd70b81 | başlık | 23.5 Ortak işlemler | Giderildi: mükemmel gönderim İngilizcesiyle (perfect forwarding) tanıtılıyor, sözlükteki ilk geçiş Cilt I 23.5 olarak düzeltilmiş. | uygun |

## 23.6 İteratör geçersizleşmesi

`cilt-1-temel/kisim-23-stl/23-06-iterator-gecersizlesmesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0b9a6160 | cümle | Kaba ekleme veya silme yapmak, elinizdeki iteratörleri kullanılamaz hâle getirebilir. | [vector.modifiers]/1-3 ve [deque.modifiers]/1-4 ekleme ve silmenin iteratörleri geçersiz kıldığı durumları sayar. | doğru |
| 96f30fe6 | cümle | Buna **iteratör geçersizleşmesi** *(iterator invalidation)* denir. | Terim tanıtımı biçime uygun; sözlükte iterator invalidation, Cilt I 23.6 olarak kayıtlı. | uygun |
| 58782609 | cümle | Geçersiz bir iteratörü kullanmak tanımsız davranıştır. | [iterator.requirements.general]/7, /15 ve dipnot 213 (geçersizleşmiş iteratöre * uygulamak tanımsız). Yok etmek ve yeni değer atamak serbesttir; "kullanmak" bu anlamda okunur, bölümün it = v.erase(it) örneğiyle çelişmez. | doğru |
| 1230324c | kod | 4 satır, ilki: `std::vector<int> v{1, 2, 3};` | [vector.modifiers]/2: yer ayrılmazsa ekleme noktasından önceki it geçerli kalır; yorum doğru. | uygun |
| 4de8a141 | cümle | Kurallar kaba göre değişir. | Tabloya giriş cümlesi; kurallar kapların kendi bölümlerinde ayrıdır. | uygun |
| dd3769da | cümle | `std::vector`'de ekleme sırasında kabın önceden ayırdığı yer (`capacity()`) yetmezse yeniden yer ayrılır ve bu, bütün iteratörleri geçersiz kılar. | [vector.modifiers]/2 (yeni boyut eski kapasiteyi aşarsa yeniden yer ayrılır; end() dahil hepsi geçersizleşir), [vector.capacity]/1. | doğru |
| e6d9886f | cümle | Aşağıdaki tablo, ekleme ve silmenin hangi iteratörleri, hangi referans ve göstericileri geçersiz kıldığını gösterir. | Tabloyu tanıtan cümle. | uygun |
| b39723ab | cümle | "Hepsi" ve "sonrakiler" `end()`'i de kapsar: | [vector.modifiers]/2 ("including the past-the-end iterator") ve /3, [deque.modifiers]/1 (all the iterators to the deque) ve /4, [unord.req.general]/9, /239. | doğru |
| 3a41739e | tablo | Kap: `std::vector`; Eklemede geçersizleşen iteratörler: Yeniden yer ayrılırsa hepsi, ayrılmazsa eklenen konumdakiler ve sonrakiler; Eklemede geçersizleşen referans ve göstericiler: İteratörlerle aynı; Silmede geçersizleşen iteratör, referans ve göstericiler: Silinen konumdakiler ve sonrakiler | [vector.modifiers]/2-3; N4861 ile N4950 aynı. | doğru |
| 473f860e | tablo | Kap: `std::deque`, başta ya da sonda; Eklemede geçersizleşen iteratörler: Hepsi; Eklemede geçersizleşen referans ve göstericiler: Hiçbiri; Silmede geçersizleşen iteratör, referans ve göstericiler: Silinenler; son eleman silinirse `end()` de | [deque.modifiers]/1 (uçta ekleme: bütün iteratörler, referanslar geçerli kalır), /4 (son eleman silinirse end() de; ilk eleman silinirse yalnızca silinenler). | doğru |
| 226ac01d | tablo | Kap: `std::deque`, ortada; Eklemede geçersizleşen iteratörler: Hepsi; Eklemede geçersizleşen referans ve göstericiler: Hepsi; Silmede geçersizleşen iteratör, referans ve göstericiler: Hepsi | [deque.modifiers]/1, /4 (ortada: end() dahil bütün iteratörler ve bütün referanslar). | doğru |
| 9acea3c1 | tablo | Kap: `std::list`, `std::forward_list`; Eklemede geçersizleşen iteratörler: Hiçbiri; Eklemede geçersizleşen referans ve göstericiler: Hiçbiri; Silmede geçersizleşen iteratör, referans ve göstericiler: Silinenler | [list.modifiers]/2-3, [forward.list.modifiers]/1; LWG 4164 aynı güvenceyi forward_list'in bütün ekleme fonksiyonları için açıkça yazdı. | doğru |
| 488b59b0 | tablo | Kap: `std::set`, `std::map` ve `multi` sürümleri; Eklemede geçersizleşen iteratörler: Hiçbiri; Eklemede geçersizleşen referans ve göstericiler: Hiçbiri; Silmede geçersizleşen iteratör, referans ve göstericiler: Silinenler | [associative.reqmts.general]/175; N4861 [associative.reqmts]/9. | doğru |
| 65d9f5a8 | tablo | Kap: Sırasız birleşik kaplar; Eklemede geçersizleşen iteratörler: Kovalar yeniden düzenlenirse hepsi; Eklemede geçersizleşen referans ve göstericiler: Hiçbiri; Silmede geçersizleşen iteratör, referans ve göstericiler: Silinenler | [unord.req.general]/9, /239-240; N4861 [unord.req]/9, /14-15. | doğru |
| 7db5b059 | cümle | `std::array`'in eleman sayısı değişmez. | [array.overview]/1: size() == N değişmezdir. | doğru |
| c880f806 | cümle | `std::string`'in kuralı `std::vector`'ünkünden daha geniştir: ekleme ve silme bütün iteratörleri, referansları ve göstericileri geçersiz kılabilir (Kısım 23.24). | [string.require]/4: const olmayan üye fonksiyon çağrıları (sayılan erişim fonksiyonları dışında) hepsini geçersiz kılabilir; N4861'de aynı. | doğru |
| 99d21410 | cümle | Kovaların ne zaman yeniden düzenlendiği Kısım 23.15'tedir. | 23.15 yeniden düzenlemenin koşulunu (max_load_factor * bucket_count) anlatıyor. | uygun |
| 4304a854 | cümle | `std::vector`'de `reserve`, `shrink_to_fit` ve `swap`'in, `std::array` dışındaki sıralı kaplarda `=` ile atamanın ve `assign`'ın iteratörlere etkisi Kısım 23.8'de, `std::deque` ve `std::string`'de `shrink_to_fit`'inki Kısım 23.9 ve 23.24'te, sırasız birleşik kaplarda `rehash`, `extract` ve `merge`'ünki Kısım 23.15'te anlatılır. | 23.8 (reserve, shrink_to_fit, swap, =, assign), 23.9 ve 23.24 (shrink_to_fit), 23.15 (rehash, extract, merge) söylenenleri anlatıyor. | uygun |
| c14d06b1 | cümle | Döngü içinde silme yaparken `erase`'in döndürdüğü iteratörü kullanın: | [sequence.reqmts]/48: erase silinenden sonraki elemanı gösteren iteratörü döndürür. | uygun |
| 3356ce9e | kod | 6 satır, ilki: `for (auto it = v.begin(); it != v.end(); ) {` | [sequence.reqmts]/48; testte ardışık çift elemanlar dahil doğru çalıştı (C++20 ve C++23). | uygun |
| 2e2f28bc | atıf | Cilt I, Kısım 23.24 | 23.24 string'in geçersizleşme kuralını ve shrink_to_fit'i anlatıyor. | uygun |
| 3662a5ff | atıf | Cilt I, Kısım 23.15 | 23.15 yeniden düzenlemeyi, rehash, extract ve merge'ü anlatıyor. | uygun |
| cfe28f5d | atıf | Cilt I, Kısım 23.8 | 23.8 bu fonksiyonların iteratörlere etkisini anlatıyor. | uygun |
| 1a22e419 | atıf | Cilt I, Kısım 23.9 | 23.9 deque'in shrink_to_fit'ini anlatıyor. | uygun |
| 37d80bd4 | başlık | 23.6 İteratör geçersizleşmesi; tablo: Kap / Eklemede geçersizleşen iteratörler / Eklemede geçersizleşen referans ve göstericiler / Silmede geçersizleşen iteratör, referans ve göstericiler | Giderildi: terim girişte İngilizcesiyle tanıtılıyor ve sözlüğe eklenmiş. Tablo sütunları anlatılanla uyuşuyor. | uygun |

## 23.7 Algoritmalar

`cilt-1-temel/kisim-23-stl/23-07-algoritmalar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dcb5fd29 | cümle | `<algorithm>` başlığındaki fonksiyonların çoğu, iteratör çiftiyle belirtilen bir **aralık** *(range)* üzerinde çalışır: ilk iteratör aralığın ilk elemanını, ikincisi son elemandan sonraki konumu gösterir; iki iteratör eşitse aralık boştur. | [iterator.requirements.general]: [i, s) aralığı i'nin gösterdiği elemandan başlar, s'nin gösterdiğini içermez; i == s ise boştur. n4861 ve n4950 aynı. | doğru |
| 8a763612 | kod | 5 satır, ilki: `std::sort(v.begin(), v.end());` | [alg.sort], [algorithm.syn]; derlendi, çalıştırıldı. | uygun |
| 1ce7683a | cümle | Çoğu algoritma, karşılaştırma veya koşul için bir **çağrılabilir** *(callable)* nesne alabilir; bu, lambda ifadelerinin en sık kullanıldığı yerdir (bkz. Kısım 24). | [algorithms.requirements] Predicate, BinaryPredicate ve Compare parametrelerini tanımlar; <algorithm>'daki algoritmaların çoğunun böyle bir biçimi vardır. Terim İngilizcesiyle tanıtılmış, sözlükte kayıtlı. | doğru |
| a1336f7e | kod | 1 satır, ilki: `std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });` | [alg.sort]; büyükten küçüğe sıralar, çalıştırıldı. | uygun |
| 366772d7 | cümle | Sık kullanılan gruplar: arama (`std::find`, `std::find_if`, `std::search`), sayma (`std::count`, `std::count_if`), dönüştürme (`std::transform`, `std::copy`, `std::replace`), sıralama (`std::sort`, `std::stable_sort`, `std::partial_sort`), sıralı aralıkta arama (`std::binary_search`, `std::lower_bound`, `std::upper_bound`), sayısal işlemler (`std::accumulate`, `std::iota` — `<numeric>` başlığında). | [algorithm.syn], [numeric.ops.overview]: adların hepsi var; accumulate ve iota <numeric>'te. | doğru |
| 98514680 | cümle | Arayan, sayan, sınayan ve karşılaştıran algoritmalar Kısım 23.18'de, elemanlara yeni değer yazan algoritmalar Kısım 23.19'da, elemanları yeniden dizen (ters çeviren, sıralayan, bölümleyen) algoritmalar Kısım 23.20'de, sıralı aralık algoritmaları Kısım 23.21'de, *heap* algoritmaları Kısım 23.22'de, sayısal algoritmalar Kısım 23.23'te ayrıntılı anlatılıyor. | 23.18-23.23 başlıkları açıldı, dağılım doğru. (Aynı paragrafta anılan std::search 23.18'de anlatılmıyor.) | uygun |
| 32141ab5 | cümle | **Algoritmalar eleman silmez.** `std::remove`, silinmeyecek elemanları aralığın başına doğru kaydırır ve yeni mantıksal sonu, yani korunan son elemandan sonraki konumu gösteren iteratörü döndürür. | [alg.remove]/3-4, /6: elenmeyenler sıraları korunarak öne gelir, dönen değer sonuç aralığının sonudur. | doğru |
| 7a3afbe2 | cümle | Kabın boyutu değişmez; mantıksal sondan itibaren elemanların değerine güvenilmez (gerekçesi: Cilt II, Kısım 2.5). | [alg.remove]/7 (Not 1): [ret, last) elemanları geçerli ama belirtilmemiş durumdadır. Cilt II 2.5 std::remove'u adıyla anıyor. | doğru |
| 8d7a7133 | cümle | Gerçek silmeyi kabın `erase` fonksiyonu yapar: | [sequence.reqmts]/45-52; algoritma yalnızca iteratörleri görür. | doğru |
| 793352b3 | kod | 1 satır, ilki: `v.erase(std::remove(v.begin(), v.end(), 42), v.end());` | [vector.erasure]/1 std::erase'i aynı kalıpla tanımlar; çalıştırıldı. | uygun |
| 77dda93f | cümle | Buna **remove-erase** deyimi denir. | Deyimin adı; 23.19 ve 23.24 aynı adı kullanıyor. | uygun |
| af3c1c7d | cümle | C++20 bunu tek çağrıya indirdi: | [vector.erasure]/1; N4861 <vector> özetinde var, N4659'da yok. | doğru |
| f23d4a1b | kod | 1 satır, ilki: `std::erase(v, 42);     // C++20` | [vector.erasure]/1; çalıştırıldı. | uygun |
| 5b9cfade | cümle | Algoritmaların çoğunda `begin()` ve `end()` yazma zorunluluğunu ortadan kaldıran ranges kütüphanesi: **Cilt II, Kısım 8.** | Cilt II Kısım 8 ranges algoritmalarını ve aralığın doğrudan verilmesini anlatıyor. | uygun |
| 00e53003 | atıf | Cilt I, Kısım 24 | Kısım 24 lambda ifadelerini, 24.1 algoritmayla kullanımını anlatıyor. | uygun |
| ee5acf2b | atıf | Cilt I, Kısım 23.18 | 23.18 arayan, sayan, sınayan ve karşılaştıran algoritmaları anlatıyor. | uygun |
| 23985457 | atıf | Cilt I, Kısım 23.19 | 23.19 yeni değer yazan algoritmaları anlatıyor. | uygun |
| 6318fc8b | atıf | Cilt I, Kısım 23.20 | 23.20 ters çeviren, sıralayan ve bölümleyen algoritmaları anlatıyor. | uygun |
| e90e058b | atıf | Cilt I, Kısım 23.21 | 23.21 sıralı aralık algoritmalarını anlatıyor. | uygun |
| 54e35ad1 | atıf | Cilt I, Kısım 23.22 | 23.22 heap algoritmalarını anlatıyor. | uygun |
| fd1abf24 | atıf | Cilt I, Kısım 23.23 | 23.23 accumulate ve iota'yı anlatıyor. | uygun |
| 1652abc3 | atıf | Cilt II, Kısım 2.5 | Cilt II 2.5 taşınmış elemanların durumunu ve std::remove sonrasını anlatıyor. | uygun |
| 6d3214e2 | atıf | Cilt II, Kısım 8 | Cilt II Kısım 8 ranges'i anlatıyor. | uygun |
| 5cf2f6f1 | başlık | 23.7 Algoritmalar | Giderildi: çağrılabilir, İngilizcesiyle (callable) tanıtılıyor ve sözlükte Cilt I 23.7 olarak kayıtlı. | uygun |

## 23.8 `std::vector`

`cilt-1-temel/kisim-23-stl/23-08-std-vector.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e4f610e6 | cümle | **`std::vector`, elemanlarını dinamik bellekte bitişik bir dizide (`bool` eleman türü bir istisnadır ve bu alt bölüm onu kapsamaz; Kısım 23.3) tutan bir sınıf şablonudur.** `<vector>` başlık dosyasında bildirilir. | [vector.overview]/2 (bool dışında bitişik kap), [container.reqmts]/64, /68, [vector.bool.pspc]/3 (bool'da bitişiklik şartı yok), [vector.syn]. | doğru |
| 23362b2c | cümle | İlk şablon parametresi eleman türüdür (`T`). | [vector.syn], [vector.overview]: template<class T, class Allocator = allocator<T>>. | doğru |
| 7c3d802c | cümle | İkinci şablon parametresi **bellek ayırıcı** *(allocator)* türüdür: kap belleği bellek ayırıcıyla ayırır, elemanları da bu bellekte onun aracılığıyla oluşturup yok eder. | [container.reqmts]/64, [container.alloc.reqmts]/2 (allocator_traits construct ve destroy). | doğru |
| d3d8ebe4 | cümle | Bu parametrenin varsayılan argümanı `std::allocator<T>` olduğu için genellikle yazılmaz; Cilt I'de de değiştirilmez (Cilt II, Kısım 17.7). | [vector.syn]: varsayılan argüman allocator<T>. Cilt I'de başka ayırıcı kullanılmıyor; Cilt II 17.7 anlatıyor. | doğru |
| 4a6be582 | cümle | Sondan tek eleman silmek sabit zamanda yapılır; sona tek eleman eklemek de, aşağıda anlatılan yeniden yer ayırma gerekmedikçe sabit zamandadır. | [vector.overview]/1, [vector.modifiers]/1, /5 (yer ayrılmazsa eklenen sayı + sona uzaklık; pop_back tek yok etme). | doğru |
| 7f4aa54a | cümle | Yeniden yer ayırmalar seyrek olduğundan boş bir vektöre art arda yapılan bu eklemelerin toplam süresi ekleme sayısıyla orantılıdır. | [vector.overview]/1 ve [sequence.reqmts]: sona ekleme amortize sabit zamandadır, dolayısıyla art arda n ekleme toplamda n ile orantılıdır. n4861 ve n4950 aynı. | doğru |
| f9552acc | cümle | Sonun dışındaki bir konuma tek eleman ekleme ve oradan tek eleman silme, sonraki elemanların kaydırılmasını gerektirir ve kaydırılan eleman sayısıyla orantılı zaman alır; eklemede yeniden yer ayırma gerekirse bütün elemanlar yeni alana geçer. | [vector.modifiers]/1, /5; [vector.overview]/1. | doğru |
| 0103a9d5 | cümle | `std::vector`'de `push_front` ve `pop_front` yoktur. | [vector.overview]/2. | doğru |
| fb95ff60 | cümle | **Kurucu işlevler.** Bir vektör boş olarak, belirli sayıda elemanla, bir küme parantezi listesinden, bir aralıktaki elemanlardan ya da başka bir vektörden oluşturulabilir: | [vector.overview] özeti, [vector.cons], [sequence.reqmts]/6-15; C++23'ün from_range biçimi de "bir aralıktaki elemanlar"a girer. | doğru |
| f25069f7 | kod | 8 satır, ilki: `std::list<int> li{1, 2, 3};` | [vector.cons], [over.match.list]; yorumlardaki değerler assert ile doğrulandı. | uygun |
| 0903a71b | cümle | `v2`'deki gibi yalnızca eleman sayısı verildiğinde elemanlar `T()` ifadesiyle, yani *value-initialization* ile (Kısım 3.3) oluşturulur: `int` için 0; sınıf türlerinde bunun için varsayılan kurucu işlev kullanılır, bu yüzden sınıf türündeki elemanın varsayılan kurucu işlevi olmalıdır. | [vector.cons]/3-4, [container.alloc.reqmts]/2.2, [allocator.traits.members]/6, [specialized.construct] (T()), [dcl.init.general]/9, /16.4. Varsayılan ayırıcı için; testte varsayılan kurucusuz sınıfla vector<S> v(5) hata verdi. | doğru |
| a3013915 | cümle | Normal parantez ile küme parantezi arasındaki fark Kısım 3.9'da anlatıldı; `std::vector<int> v();` ise bir nesne değil, bir fonksiyon bildirimidir (Kısım 3.8). | 3.9 parantez farkını, 3.8 boş parantezin fonksiyon bildirimi olduğunu anlatıyor; [dcl.init.general]/16.4 notu. | doğru |
| f4520ddd | cümle | Kopyalayan kurucu işlev aynı türden bir vektör ister. | [vector.overview]: vector(const vector&); farklı türden vektör kabul eden kurucu yok (test: sentaks hatası). | doğru |
| b5fe655e | cümle | Başka bir kabın, bir C dizisinin ya da eleman türü farklı bir vektörün elemanlarıyla oluşturmak için iteratör alan kurucu işlev kullanılır; elemanlar gerekirse dönüştürülür; bunun için hedef eleman türü kaynak elemandan oluşturulabilmelidir: | [sequence.reqmts]/8-10: T, *i'den Cpp17EmplaceConstructible olmalı. /3.5'teki "örtülü dönüşebilir" koşulunu LWG 3297 (New) gereksiz sayıyor; cümle yanıltmıyor. | doğru |
| af94f337 | kod | 7 satır, ilki: `std::vector<int> vi{1, 2, 3};` | İki sentaks hatası da iki derleyicide, C++20 ve C++23'te doğrulandı; geçerli satırların değerleri doğru. | uygun |
| a88ade3f | cümle | Bir vektörün değerle döndürülmesinde kopyalamanın ne zaman elendiği ve vektörün ne zaman taşındığı Kısım 13.12'deki kurallara bağlıdır; taşıyan kurucu işlev elemanları kopyalamaz, sabit zamanda çalışır. | [container.reqmts]/15-16, [container.alloc.reqmts]/16-17 (taşıma sabit zaman); 13.12 eleme ve taşımayı anlatıyor. | doğru |
| 51f5f998 | cümle | **`size()` eleman sayısını, `capacity()` yeniden yer ayırmadan tutulabilecek eleman sayısını verir.** Vektörün elemanları için başka bir (daha büyük ya da daha küçük) bellek alanı ayırıp elemanlarını oraya geçirmesine **yeniden yer ayırma** *(reallocation)* denir; eleman sayısı kapasiteyi aşacaksa yeniden yer ayrılır. | [vector.capacity]/1 capacity'yi yeniden yer ayırmadan tutulabilecek eleman sayısı diye tanımlar; [vector.modifiers] yeni boyut eski kapasiteyi aşarsa yeniden yer ayrıldığını söyler. shrink_to_fit küçülterek de ayırabilir ([vector.capacity]/9). | doğru |
| d5277ff4 | cümle | Yeniden yer ayırma, bütün iteratörleri, göstericileri ve referansları geçersiz kılar (Kısım 23.6): | [vector.capacity]/7, /11, [vector.modifiers]/2 (end() dahil). | doğru |
| f81ee2d8 | kod | 3 satır, ilki: `std::vector<int> v{10, 20, 30, 40};` | [vector.modifiers]/2; yorum koşullu ve doğru. | uygun |
| b08bf672 | cümle | Aşağıdaki şekilde kapasitenin 4'ten 8'e çıktığı varsayılmıştır; yeni alandaki son üç yer ayrılmıştır, ama henüz eleman içermez. | Şeklin varsayımı açıkça söylenmiş; 8 - 5 = 3 boş yer. | uygun |
| d69ff345 | cümle | Elemanlar yeni alana geçirildikten sonra eski alan geri verilir; `it` bu yüzden geçersizleşir. | [vector.capacity]/7, [container.reqmts]/25; eski alanın geri verilmesi geçersizleşmenin pratik nedeni. | doğru |
| 45b9ad98 | cümle | Standart bu kapasite değerlerini belirlemez; ancak kapasite hiçbir zaman eleman sayısından küçük değildir: | [vector.capacity]/1-4 yalnızca alt sınırlar koyar; capacity(), yer ayırmadan tutulabilen toplam eleman sayısı olduğundan size()'dan küçük olamaz. | doğru |
| 00783442 | şekil | vector-buyumesi.svg: push_back'ten önce v, 10 20 30 40 elemanlarının bulunduğu alanı, it ise ilk elemanı gösterir; size 4, capacity 4'tür. Yeniden yer ayrıldıktan sonra v, aynı elemanların ve 50'nin bulunduğu yeni alanı gösterir; alan sekiz elemana yeter, son üç yeri boştur; size 5, capacity 8'dir. Eski alan geri verildiği için it geçersizdir. | SVG okundu: değerler, size/capacity yazıları, boş üç yer ve geçersiz it metinle ve alternatif metinle uyuşuyor. | uygun |
| 11abe133 | cümle | Kapasiteyle ilgili üye fonksiyonlar şunlardır: | Listeye giriş cümlesi. | uygun |
| 474a32d7 | cümle | `reserve(n)`, kapasiteyi en az `n` yapar; eleman sayısını değiştirmez. | [vector.capacity]/4, /6. | doğru |
| d666d40c | cümle | `n` mevcut kapasiteden büyükse yeniden yer ayrılır; küçük ya da ona eşitse bir şey yapmaz. | [vector.capacity]/4: yeniden yer ayırma ancak ve ancak kapasite argümandan küçükse olur. | doğru |
| 865a81ab | cümle | `n`, `max_size()`'dan büyükse `std::length_error` gönderilir. | [vector.capacity]/5; N4861'de aynı. | doğru |
| 428be4d7 | cümle | `reserve`'den sonra, eleman sayısı kapasiteyi aşana kadar yapılan eklemeler yeniden yer ayırmaz. | [vector.capacity]/7 son cümle. | doğru |
| 44234217 | cümle | `shrink_to_fit()`, kapasitenin `size()`'a indirilmesi için bağlayıcı olmayan bir istektir: gerçekleme isteği yerine getirmek zorunda değildir. | [vector.capacity]/9 ve Not 2. | doğru |
| 7ddb6b72 | cümle | Kapasite düşürülürse yeniden yer ayrılır. | [vector.capacity]/9 ("may reduce capacity() by causing reallocation"), /11. | doğru |
| de9346b8 | cümle | `max_size()`, vektörün olabileceği en büyük eleman sayısını verir. | [container.reqmts]/57. | doğru |
| 0b7edb5a | cümle | `resize(n)` ve `resize(n, x)`, eleman sayısını `n` yapar: `n` küçükse sondaki elemanlar silinir, büyükse sona yeni elemanlar eklenir (ilkinde `v2`'deki gibi, ikincisinde `x` değerinde). | [vector.capacity]/14-18. | doğru |
| f7b57543 | kod | 7 satır, ilki: `std::vector<int> v;` | [vector.capacity]; değerler ve yeniden yer ayrılmaması testle doğrulandı. | uygun |
| f2c8ee6c | cümle | **Elemanlara `[]`, `at`, `front`, `back` ve `data` ile erişilir.** `[]` ve `at` arasındaki sınır denetimi farkı `std::string`'deki gibidir (Kısım 20.2): `at`, `size()` ve üzerindeki indiste `std::out_of_range` gönderir; `[]` denetim yapmak zorunda değildir ve böyle bir indisle erişmek tanımsız davranıştır. | [sequence.reqmts]/118-123 (at: n >= size() ise out_of_range; [n]: *(a.begin() + n)), LWG 3927; 20.2 aynı farkı anlatıyor. | doğru |
| 99c8ae3b | cümle | `std::string`'den farklı olarak `v[v.size()]` de tanımsız davranıştır. | [sequence.reqmts]/119, [iterator.requirements.general]/7; string için [string.access]/1-2. | doğru |
| bac5e834 | cümle | `front` ve `back`'i boş vektörde çağırmak, `pop_back` gibi, tanımsız davranıştır. | [sequence.reqmts]/71, /74 (boşta *begin(), --end()), /115 (pop_back ön koşulu). | doğru |
| 0c13fa67 | cümle | `const` bir vektörde `[]`, `at`, `front` ve `back` `const` referans, `data()` `const` elemana gösterici döndürür. | [sequence.reqmts]/70, /73, /118, /121; [vector.data]. | doğru |
| 91ed99e0 | cümle | `data()` elemanların tutulduğu dizinin adresini döndürür; boş vektörde boş gösterici olabilir; geçerli olan yalnızca `data()`'dan başlayan `size()` elemandır. | [vector.data]/1: [data(), data() + size()) geçerli aralık; boş değilse data() == addressof(front()). | doğru |
| 4c924964 | cümle | Gösterici ve eleman sayısı bekleyen C tarzı fonksiyonlara vektör böyle verilir; yeniden yer ayrılınca bu adres de geçersizleşir: | [vector.data]/1, [vector.capacity]/7 (göstericiler de geçersizleşir). | doğru |
| b51cf07f | kod | 12 satır, ilki: `int topla(const int* p, std::size_t n)      // C tarzı arayüz` | Çalıştırıldı, sonuç 9. | uygun |
| a224ffe9 | cümle | **Ekleme ve silme.** Kısım 23.5'teki fonksiyonların vektördeki ayrıntıları şunlardır. | Paragraf girişi. | uygun |
| 951af97a | cümle | `push_back`, L-Value argümanı kopyalar, R-Value argümanı taşır (Kısım 13.7). | [sequence.reqmts]/97-104. const R-Value kopyalanır (/3.13); atıf verilen 13.7 bunu söylüyor. | doğru |
| 9f5cc418 | cümle | `insert` verilen konumun önüne tek bir eleman, aynı değerden `n` eleman, bir aralıktaki elemanları (aralığın iteratörleri, aralık boş olsa bile, aynı vektöre ait olamaz: `v.insert(v.end(), v.begin(), v.end())` tanımsız davranıştır) ya da bir küme parantezi listesini ekler ve eklenen ilk elemanı gösteren iteratörü döndürür; hiç eleman eklenmezse verilen konum döner. | [sequence.reqmts]/24-44; /37 "Neither i nor j are iterators into a" (boş aralık için istisna yok), /35, /39; ön koşul ihlali tanımsız: [structure.specifications]/3.3. | doğru |
| 60fc693d | cümle | `erase` bir konumdaki elemanı ya da bir aralıktaki elemanları siler ve silinenlerden sonra gelen elemanı gösteren iteratörü döndürür; silinenler sona kadar uzanıyorsa `end()` döner ve bu iteratörün gösterdiği yere erişmek tanımsız davranıştır: | [sequence.reqmts]/45-52; [iterator.requirements.general]/7. | doğru |
| f5000d66 | kod | 8 satır, ilki: `std::vector<int> v{10, 20, 30};` | Bütün ara durumlar ve dönen iteratörler assert ile doğrulandı. | uygun |
| b7b70b15 | cümle | **Atama `=` ve `assign` ile yapılır.** `=` başka bir vektörü kopyalayarak ya da taşıyarak ya da bir küme parantezi listesinden atar. | [vector.overview]: operator= (const vector&, vector&&, initializer_list<T>) ve assign. | doğru |
| 23a5ae5a | cümle | `assign`, eski elemanların yerine aynı değerden `n` eleman (`b.assign(3, b[0])` gibi aynı vektörün bir elemanını vermek tanımsız davranıştır), bir aralıktaki elemanları (burada da aralığın iteratörleri aynı vektöre ait olamaz) ya da bir küme parantezi listesini koyar. | [sequence.reqmts]/56-67; /66 "t is not a reference into a", /58 "Neither i nor j are iterators into a"; N4861 Tablo 77'de de var. | doğru |
| 01289c25 | cümle | `assign`, yeniden yer ayrılmasa bile elemanları gösteren bütün iteratörleri, göstericileri ve referansları geçersiz kılar; bu, `std::deque`, `std::list` ve `std::forward_list`'in `assign`'ı için de geçerlidir. | [sequence.reqmts]/59, /64, /67; forward_list için [forward.list.overview]/2. | doğru |
| 1460f2d2 | cümle | `std::vector`'de ve `std::deque`'te `end()` iteratörü de geçersizleşir. | [sequence.reqmts]/59, /67. | doğru |
| 24bfbbef | cümle | `=` ile atamadan sonra da sol taraftaki vektörün eski iteratörlerine, göstericilerine ve referanslarına güvenmeyin; eski elemanlar yok edilmiş olabilir. | [container.reqmts]/21, [sequence.reqmts]/18 (eski elemanlar atanır ya da yok edilir). | doğru |
| 2c5fe54d | cümle | Bu öğüt `std::deque`, `std::list` ve `std::forward_list` için de geçerlidir. | [container.reqmts]/21, [sequence.reqmts]/18 bütün bu kaplar için geçerli; forward_list: [forward.list.overview]/2. | doğru |
| 6cc1b770 | cümle | `swap` iki vektörün içeriğini ve kapasitesini sabit zamanda değiştirir; elemanlar tek tek kopyalanmaz, taşınmaz ya da takas edilmez; elemanları gösteren iteratörler, göstericiler ve referanslar geçerli kalır, ama artık öteki vektördeki aynı elemanları gösterir: | [vector.capacity]/12-13, [container.reqmts]/65, /66.6. Elemanları gösteren iteratörlerden söz ediyor; end() için güvence yok (Not 4), cümle de vermiyor. | doğru |
| 7b1f5e0e | kod | 8 satır, ilki: `std::vector<int> a{1, 2, 3};` | Yorumlardaki bütün değerler assert ile doğrulandı. | uygun |
| 305e84a7 | cümle | **Eleman türü bu karşılaştırmaları destekliyorsa, aynı türden iki vektör `==`, `!=` ve sıralama operatörleriyle karşılaştırılabilir.** Eleman sayıları eşit ve karşılıklı bütün elemanları eşitse iki vektör eşittir. | [container.reqmts]/42-47, [container.opt.reqmts]/2-4. | doğru |
| 6e1957a7 | cümle | Sıralama sözlük sırasıyla yapılır: farklı olan ilk karşılıklı elemanlar sonucu belirler; biri ötekinin baş kısmıysa kısa olan küçüktür. | [container.opt.reqmts]/4 (lexicographical_compare_three_way). | doğru |
| b6f6ce04 | cümle | `std::string`'deki gibi C++20'den itibaren standart yalnızca `operator==` ve `operator<=>` bildirir; öteki karşılaştırma ifadeleri (`a != b`, `a < b` …) bunlar kullanılarak yeniden yazılır (Kısım 14.5): | [vector.syn] yalnızca == ve <=> bildirir (N4861 ve N4950); yeniden yazma [over.match.oper]/3.4. | doğru |
| 0c2958ec | kod | 6 satır, ilki: `std::vector<int> a{1, 2, 3};` | Üç sonuç da çalıştırılarak doğrulandı. | uygun |
| 300fbbac | atıf | Cilt I, Kısım 23.3 | 23.3 vector<bool>'un vekil nesnesini anlatıyor. | uygun |
| 0def5126 | atıf | Cilt II, Kısım 17.7 | Cilt II 17.7 std::allocator'ı ve özel ayırıcıyı anlatıyor. | uygun |
| e7d976f2 | atıf | Cilt I, Kısım 3.3 | 3.3 value-initialization'ı ve int() biçimini anlatıyor. | uygun |
| b875ae27 | atıf | Cilt I, Kısım 3.9 | 3.9 normal parantez ile küme parantezi farkını vector örneğiyle anlatıyor. | uygun |
| 787db016 | atıf | Cilt I, Kısım 3.8 | 3.8 boş parantezin fonksiyon bildirimi sayılmasını anlatıyor. | uygun |
| 95aa837b | atıf | Cilt I, Kısım 13.12 | 13.12 değerle döndürmede eleme ve taşımayı anlatıyor. | uygun |
| dc894abb | atıf | Cilt I, Kısım 23.6 | 23.6 vector'ün geçersizleşme kuralını anlatıyor. | uygun |
| 1ad82586 | atıf | Cilt I, Kısım 20.2 | 20.2 [] ile at farkını anlatıyor. | uygun |
| 7c9d260a | atıf | Cilt I, Kısım 23.5 | 23.5 push_back, insert, erase ve emplace_back'i gösteriyor. | uygun |
| 4b0eaeec | atıf | Cilt I, Kısım 13.7 | 13.7 taşımayı ve kopya/taşıma seçimini anlatıyor. | uygun |
| f3f6285d | atıf | Cilt I, Kısım 14.5 | 14.5 C++20'deki yeniden yazmayı anlatıyor. | uygun |
| 34fade31 | başlık | 23.8 `std::vector` | Giderildi: yeniden yer ayırma İngilizcesiyle (reallocation) tanıtılıyor ve sözlükte Cilt I 23.8 olarak kayıtlı. | uygun |

## 23.9 `std::deque`

`cilt-1-temel/kisim-23-stl/23-09-std-deque.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f790b165 | cümle | **`std::deque`, hem başa hem sona sabit zamanda ekleme ve silme yapılabilen, elemanlarına indisle sabit zamanda erişilebilen bir sıralı kaptır.** `<deque>` başlık dosyasında bildirilir; şablon parametreleri `std::vector`'ünkilerle aynıdır (Kısım 23.8). | [deque.overview]/1 (uçlarda sabit zaman, rastgele erişimli iteratör), [deque.modifiers]/2, [sequence.reqmts] (a[n]: sabit zaman); şablon parametreleri [deque.overview] özeti | doğru |
| 1a3fc158 | cümle | Ortadaki bir konuma tek eleman eklemek ya da oradan tek eleman silmek, o konumun başa ve sona uzaklığından küçük olanıyla orantılı zaman alır. | [deque.modifiers]/2 (eklenen sayı + iki uca uzaklığın küçüğü) ve /6 (silmede atama sayısı küçük olanı aşmaz); n4861'de aynı | doğru |
| 823d4bd7 | cümle | Kurucu işlevler, `=` ve `assign`, `[]` ve `at`, `front` ve `back`, `insert` ve `erase` *overload*'ları, `push_back`, `emplace_back`, `emplace`, `pop_back`, `resize`, `swap` ve karşılaştırma `std::vector`'deki gibi kullanılır (Kısım 23.8; `emplace` ailesi için Kısım 23.5). | [deque.overview] özeti ile [vector.overview] özeti; [sequence.reqmts] | doğru |
| f8d11fc8 | cümle | Başa ekleme ve baştan silme için `std::vector`'de olmayan `push_front`, `emplace_front` ve `pop_front` üye fonksiyonları vardır: | [deque.overview] ve [vector.overview] özetleri | doğru |
| 8c37da8a | kod | 10 satır, ilki: `std::deque<int> d;` | Yorumlardaki sıralar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23) | uygun |
| 87685866 | cümle | Boş bir kapta `pop_front` çağrısı tanımsız davranıştır. | [sequence.reqmts]/111: a.empty() false olmalı; ön koşul ihlali [structure.specifications]/3.3 | doğru |
| 75d4af40 | cümle | **`std::deque`'in elemanlarının bitişik olma garantisi yoktur.** Bu yüzden `data()` üye fonksiyonu yoktur; iteratörleri rastgele erişimlidir ama bitişik iteratör olmaları garanti edilmez (Kısım 23.2). | [deque.overview]/1: rastgele erişimli; [container.reqmts]/68 anlamında bitişik kap olduğu söylenmez; özette data() yok | doğru |
| ef2509b1 | cümle | Kapasite sorgulanamaz ve önceden ayrılamaz: `capacity()` ve `reserve()` üye fonksiyonları bulunmaz. | [deque.overview] özetinde capacity/reserve yok (LWG 855 NAD); test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 118eed32 | cümle | `shrink_to_fit()` vardır; bellek kullanımını azaltmak için bağlayıcı olmayan bir istektir ve eleman sayısını değiştirmez. | [deque.capacity]/6 | doğru |
| 88b01685 | cümle | Bu çağrı bütün iteratörleri (`end()` dahil), referansları ve göstericileri geçersiz kılabilir. | [deque.capacity]/8 (LWG 2834): boyut eski kapasiteye eşit değilse hepsi, end() dahil; 'kılabilir' doğru | doğru |
| 1d5a3236 | cümle | **Uçlara ekleme bütün iteratörleri (`end()` dahil) geçersiz kılar, ama mevcut elemanların bellekteki yerini değiştirmez.** Bu yüzden elemanları gösteren referanslar ve göstericiler geçerli kalır. | [deque.modifiers]/1; n4861'de aynı | doğru |
| a676defc | cümle | Ortaya ekleme ise bütün iteratörleri (`end()` dahil), referansları ve göstericileri geçersiz kılar. | [deque.modifiers]/1 | doğru |
| bc5e1f91 | cümle | Silmede kural şudur: | Giriş cümlesi | uygun |
| a2de188f | cümle | Son elemanı silen bir işlem yalnızca `end()` iteratörünü ve silinen elemanları gösteren iteratörleri, referansları ve göstericileri geçersiz kılar. | [deque.modifiers]/4 | doğru |
| 79e70edd | cümle | İlk elemanı silen ama son elemanı silmeyen bir işlem yalnızca silinen elemanları gösteren iteratörleri, referansları ve göstericileri geçersiz kılar. | [deque.modifiers]/4 | doğru |
| 679693c9 | cümle | İlk ve son elemandan hiçbirini silmeyen bir işlem bütün iteratörleri (`end()` dahil), referansları ve göstericileri geçersiz kılar. | [deque.modifiers]/4 (hiç eleman silmeyen erase için LWG 3308 açık; maddeyi etkilemez) | doğru |
| 8be14e77 | cümle | `pop_front` ve `pop_back` de birer silme işlemidir. | [deque.modifiers]/4 Note 1 | doğru |
| ec44d2ee | cümle | Bu kurallar `std::vector`'ünkilerden (Kısım 23.6) farklıdır: | [deque.modifiers]/1, /4 ile [vector.modifiers] karşılaştırıldı | doğru |
| 9c9d4d0d | kod | 7 satır, ilki: `std::deque<int> d{1, 2, 3};` | [deque.modifiers]/1; geçersiz iteratörün kullanımı [iterator.requirements.general]; referans kısmı sınandı (test: clang++ ve g++-16, C++20 ve C++23) | uygun |
| ce879b05 | cümle | **`std::deque<bool>` gerçekten `bool` nesneleri tutar.** Standart, `std::vector` şablonunun `bool` için ayrı yazılmış bir tanımını, yani bir özelleştirmesini (Cilt II, Kısım 4.4) verir; amacı yer kazandırmaktır ve `const` olmayan bir `std::vector<bool>`'un elemanlarına vekil nesneyle erişilir (Kısım 23.3). | [vector.bool]/1 (n4950 [vector.bool.pspc]/1): yer ayırmayı iyileştirmek için bool'a bir özelleştirme sağlanır; const olmayan erişim reference sınıfını verir. std::deque<bool>'un [] işlemi bool& döndürüyor, sınandı. | doğru |
| 71b1efc7 | cümle | `std::deque` için böyle bir özelleştirme yoktur. | [deque.syn] (n4861, n4950) yalnızca birincil şablonu bildirir; bool için özelleştirme yoktur. | doğru |
| 2155b640 | cümle | `const` olmayan bir `std::deque<bool>`'un `[]` operatörü `bool&` döndürür ve elemanlarının adresi `bool*` türünden bir göstericiye atanabilir. | [deque.overview]: reference operator[](size_type), reference = value_type&; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 7263bba1 | atıf | Cilt I, Kısım 23.8 | 23.8 şablon parametrelerini ve üye fonksiyonları anlatıyor | uygun |
| ca91c38e | atıf | Cilt I, Kısım 23.5 | 23.5 emplace ailesini anlatıyor | uygun |
| d4de85a0 | atıf | Cilt I, Kısım 23.2 | 23.2 rastgele erişimli ve bitişik iteratörü tanımlıyor | uygun |
| 6642c442 | atıf | Cilt I, Kısım 23.6 | 23.6 vector ve deque kurallarını tabloda veriyor | uygun |
| 24813c23 | atıf | Cilt II, Kısım 4.4 | Cilt II 4.4 kısmi özelleştirmeyi anlatıyor; vector<bool> bir kısmi özelleştirmedir ([vector.bool]/1). | uygun |
| 8bb96576 | atıf | Cilt I, Kısım 23.3 | Giderildi: özelleştirme için atıf artık Cilt II 4.4'e veriliyor, kavram yerinde de açıklanıyor. 23.3 atfı yalnızca vekil nesne için duruyor ve orada anlatılıyor. | uygun |
| 58782ab6 | başlık | 23.9 `std::deque` | Terimler sözlüğe uyuyor (rastgele erişimli/bitişik iteratör 23.2, sıralı kap 23.4) | uygun |

## 23.10 `std::array`

`cilt-1-temel/kisim-23-stl/23-10-std-array.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1311ca0f | cümle | **`std::array`, sabit sayıda elemanı bir C dizisi gibi bitişik olarak tutan bir sınıf şablonudur; eleman sayısı türün parçasıdır.** `<array>` başlık dosyasında bildirilir. | [array.overview]/1 | doğru |
| 9423a9f3 | cümle | İlk şablon parametresi eleman türü, ikincisi eleman sayısıdır (`std::size_t` türünden bir sabit; Kısım 22.3). | [array.syn]: template<class T, size_t N> struct array | doğru |
| 3a30f9ce | cümle | `std::array<int, 3>` ile `std::array<int, 4>` ayrı türlerdir ve `size()` her zaman ikinci şablon argümanına eşittir. | [array.overview]/1 (size() == N değişmezi), [array.members]/1, [temp.type] | doğru |
| 474fca42 | cümle | Eleman sayısı değişmediği için `push_back`, `insert`, `erase`, `resize` gibi eleman sayısını değiştiren üye fonksiyonlar yoktur. | [array.overview] özeti; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 2fe2f1c3 | cümle | **`std::array` bir bileşik türdür** (Kısım 3.10): kullanıcının bildirdiği kurucu işlevi yoktur, küme parantezi içinde, her biri eleman türüne daraltıcı dönüşüm (Kısım 3.7) olmadan dönüşebilen en fazla eleman sayısı kadar değerle ilk değer alır. | [array.overview]/2 ve özetteki 'no explicit construct/copy/destroy' notu; daraltma [dcl.init.aggr]/4.2 | doğru |
| 94a2ddc2 | cümle | Küme parantezli bir liste kendi başına bir değer değildir; bu yüzden elemanlara türleri yazılmadan ayrı ayrı küme parantezli liste verilirse standart bu yazımın geçerli olmasını güvence etmez. | [array.overview]/2 yalnızca türü T'ye dönüşebilen elemanları güvenceler; LWG 2823 (Open) türsüz {0} için aynı sonucu söylüyor. test: clang++ ve g++-16, C++20 ve C++23: array<array<int,3>,2> m{{1,2,3},{4,5,6}} reddedildi | doğru |
| cfdad60c | cümle | Hiç ilk değer verilmezse elemanlar Kısım 3.2'deki kurala göre ilk değer alır. | [dcl.init.general]/7: dizide her eleman default-initialization; [array.cons]/1 | doğru |
| 23dd7f66 | cümle | Listede yazılmayan elemanlar Kısım 3.10'daki gibi boş küme parantezinden ilk değer alır; yerleşik türlerde bu 0'dır (Kısım 3.3). | [dcl.init.aggr]/5.2, [dcl.init.list] (boş liste → value-initialization) | doğru |
| 4d80d5d9 | cümle | Bu biçimde yazılan değerlerin sayısı eleman sayısını aşarsa sentaks hatasıdır: | [array.overview]/2, [dcl.init.aggr] (initializer-clause sayısı eleman sayısını aşarsa ill-formed); test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| eb817c86 | kod | 4 satır, ilki: `std::array<int, 5> a;              // otomatik ömürlüyse elemanlar çöp değer (Kısım 3.2)` | test: clang++ ve g++-16, C++20 ve C++23: b, c değerleri ve d'nin hatası doğrulandı | uygun |
| a79f91ff | cümle | **C dizisinden farkı, sıradan bir nesne gibi davranmasıdır.** C dizisi bir ifadede çoğunlukla ilk elemanının adresine dönüşür, yani çürür (Kısım 4.3), atanamaz ve fonksiyondan döndürülemez. | [conv.array]/1, [expr.ass]/1-3 (dizi atanamaz; derlemeyle de), [dcl.fct] (dönüş türü dizi olamaz) | doğru |
| a2df6d5d | cümle | `std::array` ise çürümez; aynı türden bir `std::array`'e atanabilir, fonksiyona değerle geçirildiğinde bütün elemanlarıyla kopyalanır ve fonksiyondan değerle döndürülebilir. | [array.cons]/1: örtülü kopyalama/atama; [class.copy.ctor]/14.1; sınıf türü olduğu için [conv.array] uygulanmaz | doğru |
| 744dd9df | cümle | Aynı türden bir `std::array`'den taşınarak ilk değer de alabilir, atanabilir de (Kısım 13.7); taşıma elemanları tek tek taşır, bu yüzden eleman sayısıyla orantılı zaman alır. | [array.cons]/1, [class.copy.ctor]/14.1, [container.reqmts]/16 (taşıma array'de doğrusal); test: clang++ ve g++-16, C++20 ve C++23: 3 elemanda 3 taşıma | doğru |
| f77dd306 | cümle | Atamadaki fark: | Giriş cümlesi | uygun |
| 54ec204e | kod | 8 satır, ilki: `int ca[3]{1, 2, 3};` | test: clang++ ve g++-16, C++20 ve C++23: iki hata satırı da doğrulandı | uygun |
| 9aa8fc32 | cümle | **Erişim, iteratörler ve karşılaştırma `std::vector`'deki gibidir** (Kısım 23.8): `[]` ve `at`, `front` ve `back`, `data`, `size` ve `empty`, `begin`/`end` ailesi ve `==` ile sıralama operatörleri (yalnızca aynı türden, yani eleman türü ve sayısı aynı iki `std::array` arasında). | [array.overview] özeti, [array.syn] (operator== ve <=> aynı T ve N ister) | doğru |
| ae64afbf | cümle | Öteki kaplar gibi algoritmalarla kullanılabilir; iteratörleri bitişik iteratör (Kısım 23.2) olduğundan `std::sort` gibi rastgele erişim isteyen algoritmalarla da çalışır. | [array.overview]/1 (contiguous container), [container.reqmts]/68, [sort] | doğru |
| a7c7d601 | cümle | Çıkış akımına yazmak için `<<` operatörü tanımlı değildir. | [array.syn]'de operator<< yok; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 14bf7908 | cümle | `fill` `std::array`'e özgüdür; `swap` ise öteki kaplardan farklı davranır: | fill yalnızca [array.overview] özetinde (öteki kap özetleri tarandı); swap için [array.members]/5 | doğru |
| e2c6fd41 | cümle | `fill(x)`, bütün elemanlara `x` değerini atar. | [array.members]/3: fill_n(begin(), N, u) | doğru |
| 86d43bd4 | cümle | `swap`, öteki kapların aksine elemanları tek tek takas eder; bu yüzden eleman sayısıyla orantılı zaman alır. | [array.members]/4-5, [container.reqmts] (swap array'de doğrusal, ötekilerde sabit) | doğru |
| 63bafaaf | cümle | İteratörler takastan sonra da aynı `std::array`'in aynı elemanlarını gösterir; yalnızca gösterdikleri değerler değişir. | [array.members]/4 (swap_ranges) ve /5 | doğru |
| 26784fbb | kod | 6 satır, ilki: `std::array<int, 3> a{3, 1, 2};` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23) | uygun |
| b74caa52 | cümle | **Eleman sayısı 0 olabilir.** `std::array<int, 0>` geçerli bir türdür; böyle bir nesnede `begin() == end()` doğrudur ve `front()` ile `back()` çağrıları tanımsız davranıştır. | [array.zero]/1-3 (LWG 4276 C++26'da /3'ü siler; front/back ön koşulu [sequence.reqmts]'te sürer) | doğru |
| 794a2325 | cümle | **`std::array` yapısal bağlamayla açılabilir ve elemanlarına `std::get` ile erişilebilir.** Yapısal bağlamada (Kısım 4.7) isim sayısı eleman sayısına eşit olmalıdır. | [array.tuple], [dcl.struct.bind] (tuple_size<E>::value kadar isim); test: clang++ ve g++-16, C++20 ve C++23: eksik isim hata | doğru |
| f898bfe6 | cümle | `std::get<i>(a)`, `a`'nın `i` indisli elemanına referans döndürür; indis bir şablon argümanı olduğu için derleme zamanında denetlenir ve eleman sayısından küçük değilse sentaks hatasıdır: | [array.tuple]/2 (Mandates: I < N) ve /3; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 929ef3a8 | kod | 6 satır, ilki: `std::array<int, 3> func() { return {7, 8, 9}; }` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23) | uygun |
| 3bc87535 | cümle | **İki boyutlu dizi için `std::array`'ler iç içe yazılır.** `std::array<std::array<int, 3>, 2>`, her biri üç elemanlı iki `std::array` tutar. | [array.overview]/1 | doğru |
| 4a58a869 | cümle | Her iç `std::array`'e türü yazılmadan ayrı bir küme parantezli liste vermek de bölümün başında anlatılan, geçerliliği güvence altında olmayan yazımdır. | [array.overview]/2, LWG 2823 (Open); test: clang++ ve g++-16, C++20 ve C++23: yazım reddedildi | doğru |
| c6026478 | cümle | Elemanlara C dizilerindeki gibi iki indisle erişilir: | Giriş cümlesi; [array.overview] operator[] | uygun |
| aafbf650 | kod | 2 satır, ilki: `std::array<std::array<int, 3>, 2> m{};   // bütün elemanlar 0` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23); [dcl.init.aggr]/5.2 | uygun |
| 8aaa8364 | atıf | Cilt I, Kısım 22.3 | 22.3 tür olmayan parametreyi std::size_t N ve std::array ile anlatıyor | uygun |
| 1b142a12 | atıf | Cilt I, Kısım 3.10 | 3.10 bileşik türü ve yazılmayan elemanları anlatıyor | uygun |
| bb3404c8 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşüm | uygun |
| 7f974a5b | atıf | Cilt I, Kısım 3.2 | 3.2 default-initialization, çöp değer | uygun |
| 3b149779 | atıf | Cilt I, Kısım 3.3 | 3.3 value-initialization, dizide sıfırlama | uygun |
| 57d71470 | atıf | Cilt I, Kısım 4.3 | 4.3 çürümeyi tanımlıyor | uygun |
| ec732fea | atıf | Cilt I, Kısım 13.7 | 13.7 taşıma | uygun |
| 05b3fbd4 | atıf | Cilt I, Kısım 23.8 | 23.8 erişim ve karşılaştırmayı anlatıyor | uygun |
| ffb87a32 | atıf | Cilt I, Kısım 23.2 | 23.2 bitişik iteratör; örneklerde std::array var | uygun |
| 174eff1f | atıf | Cilt I, Kısım 4.7 | 4.7 yapısal bağlama, isim sayısı kuralı | uygun |
| 1ce204c6 | başlık | 23.10 `std::array` | Bileşik tür, daraltıcı dönüşüm, çürüme, yapısal bağlama sözlüğe uyuyor | uygun |

## 23.11 `std::list`

`cilt-1-temel/kisim-23-stl/23-11-std-list.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| eaea1e75 | cümle | **`std::list`, konumu bilinen her yere sabit zamanda eleman eklenebilen ve oradan sabit zamanda eleman silinebilen bir sıralı kaptır.** `<list>` başlık dosyasında bildirilir; şablon parametreleri `std::vector`'ünkilerle aynıdır (Kısım 23.8). | [list.overview]/1, [list.modifiers]/1, /5; şablon parametreleri özet | doğru |
| 4dae390e | cümle | İteratörleri çift yönlüdür (Kısım 23.2): bir elemana indisle ulaşılamaz; eldeki bir iteratörden (ör. `begin()`) adım adım ilerlemek gerekir. | [list.overview]/1 (çift yönlü; hızlı rastgele erişim yok), [bidirectional.iterators] | doğru |
| c2bb3f5e | cümle | Bu yüzden `[]` operatörü ve `at` üye fonksiyonu yoktur; elemanlar bitişik tutulmadığı için `data` da yoktur. | [list.overview]/2 ve dipnotu ([] ve at yalnızca rastgele erişimli iteratörü olan kaplarda); data özette yok; ortaya eklemede referansların geçerli kalması ([list.modifiers]/2) bitişikliği dışlar | doğru |
| 5fe8c916 | cümle | `capacity`, `reserve` ve `shrink_to_fit` de sunulmaz. | [list.overview] özeti; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 95598eca | cümle | Kurucu işlevler, `=` ve `assign`, `front` ve `back`, `insert` ve `erase` *overload*'ları, `push_back`, `emplace_back`, `emplace`, `pop_back`, `resize`, `swap` ve karşılaştırma `std::vector`'deki gibi; `push_front`, `emplace_front` ve `pop_front` ise `std::deque`'teki gibi kullanılır (Kısım 23.8, 23.9). | [list.overview] özeti, [sequence.reqmts] | doğru |
| 15e59d8e | cümle | Tek bir elemanı eklemek ya da silmek, konumu ne olursa olsun sabit zaman alır; öteki elemanlar kopyalanmaz ve taşınmaz. | [list.modifiers]/1 (tek kurucu işlev çağrısı, sabit zaman) ve /5 (tek sonlandırıcı işlev çağrısı); n4861'de aynı | doğru |
| 35befd29 | cümle | **Ekleme hiçbir iteratörü, referansı ve göstericiyi geçersiz kılmaz; silme yalnızca silinen elemanlarınkileri geçersiz kılar** (Kısım 23.6): | [list.modifiers]/2, /3 | doğru |
| 276e08df | kod | 6 satır, ilki: `std::list<int> li{1, 2, 3};` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23, sanitizer) | uygun |
| 8711609d | cümle | **`std::list`, bazı algoritmaların işini kendi üye fonksiyonlarıyla yapar; böyle durumlarda algoritma yerine üye fonksiyonu seçin.** Bu üye fonksiyonlar `std::vector`'de ve `std::deque`'te yoktur. | [list.ops]/1; vector ve deque özetlerinde bu üyeler yok; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 0fa192f2 | cümle | Algoritma kaba iteratörler üzerinden erişir (Kısım 23.7); üye fonksiyon ise kabın yapısından yararlanır: | [algorithms.requirements]/1 (algoritmalar iteratör türleriyle parametrelenir), [list.ops]/1; yapıdan yararlanma /1'in gerekçesi | doğru |
| 7a492d7b | cümle | `sort()` elemanları `<` operatörüyle sıralar; sıralama ölçütü `sort(ölçüt)` biçiminde bir çağrılabilir olarak da verilebilir. | [list.ops]/33 | doğru |
| 8d9ef163 | cümle | Sıralama ölçütüne göre hiçbiri ötekinden önce gelmeyen elemanların kendi aralarındaki sırası korunur. | [list.ops]/35 (Stable), [algorithm.stable]/1.1 | doğru |
| 9dbd8289 | cümle | `std::sort` rastgele erişimli iteratör istediği için `std::list` ile kullanılamaz (Kısım 23.2). | [sort]: RandomAccessIterator; test: clang++ ve g++-16, C++20 ve C++23: std::sort(list) derlenmiyor | doğru |
| 248c8821 | cümle | `reverse()` elemanların sırasını ters çevirir; `std::reverse` algoritması da `std::list` ile kullanılabilir, ama eleman değerlerini takas ettiği için eleman türünün **takas edilebilir** *(swappable)* olmasını ister; `reverse()` üye fonksiyonu istemez. | [alg.reverse]/1-2 (Cpp17ValueSwappable, iter_swap), [list.ops]/31; test: clang++ ve g++-16, C++20 ve C++23: takas edilemeyen türde üye reverse çalışıyor, std::reverse derlenmiyor | doğru |
| 800ea298 | cümle | `remove(x)` `x`'e eşit elemanları, `remove_if(koşul)` çağrılabilir olarak verilen bir koşulu sağlayan elemanları gerçekten siler ve C++20'den itibaren silinen eleman sayısını döndürür; `std::remove` ise eleman silmez (Kısım 23.7). | [list.ops]/15-16; n4659'da dönüş türü void, n4861'de size_type; [alg.remove] | doğru |
| 36a46bee | cümle | C++20'nin `std::erase` ve `std::erase_if` fonksiyonları `std::list` için aynı işi yapar. | [list.erasure]/1-2 (remove_if ile tanımlı); test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 84716a1b | cümle | `unique()` art arda gelen eşit elemanlardan yalnızca ilkini bırakır, ötekileri siler ve C++20'den itibaren silinen eleman sayısını döndürür; `std::unique` ise eleman silmez. | [list.ops]/20-23; n4659 void, n4861 size_type; [alg.unique] | doğru |
| 3f7a48e3 | cümle | Art arda gelmeyen eşit elemanlar silinmez; bu yüzden çoğunlukla `sort`'tan sonra çağrılır. | [list.ops]/22 (yalnızca art arda gelen gruplar) | doğru |
| 16cf4839 | cümle | `a.merge(b)` sıralanmış iki listeyi sıralanmış tek bir liste hâlinde `a`'da birleştirir ve `b`'yi boşaltır. | [list.ops]/28, /30 (iki ayrı liste için; a.merge(a) etkisizdir) | doğru |
| 67c69689 | cümle | `std::merge` ise sonucu üçüncü bir aralığa yazar; kaynak listelerden eleman çıkarmaz. | [alg.merge]: öğeleri [result, result_last) aralığına kopyalar | doğru |
| bbb68121 | cümle | `a.merge(b)` iki listenin de `<` ile sıralanmış olmasını ister. | [list.ops]/26-27 | doğru |
| 877b18eb | cümle | Başka bir ölçütle sıralanmış listeler, aynı ölçüt verilerek `a.merge(b, ölçüt)` biçiminde birleştirilir. | [list.ops]/27 | doğru |
| 3abe7be5 | cümle | Listeler `merge`'ün kullandığı ölçüte göre sıralanmış değilse davranış tanımsızdır. | [list.ops]/27 Preconditions, [structure.specifications]/3.3; n4861 /24'te aynı | doğru |
| b5b32f43 | kod | 7 satır, ilki: `std::list<int> a{5, 1, 4, 1, 3};` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23) | uygun |
| 9e9934b3 | cümle | `sort` ve `reverse` iteratörleri, referansları ve göstericileri geçersiz kılmaz; `remove`, `remove_if` ve `unique` yalnızca silinen elemanlarınkileri geçersiz kılar. | [list.ops]/31, /33 (geçerlilik etkilenmez), /15, /22 (yalnızca silinenler) | doğru |
| 948d2403 | cümle | **`merge` ve `splice` elemanları bir listeden ötekine kopyalamadan ve taşımadan aktarır.** Aktarılan elemanları gösteren iteratörler, referanslar ve göstericiler geçerli kalır ve aynı elemanları gösterir; ama artık hedef listenin elemanlarını gösterirler. | [list.ops]/4, /8, /12, /28, /30; test: clang++ ve g++-16, C++20 ve C++23: 0 kopya, 0 taşıma | doğru |
| 59015843 | cümle | `splice`'ın üç biçimi vardır: `a.splice(konum, b)` `b`'nin bütün elemanlarını, `a.splice(konum, b, i)` `i`'nin gösterdiği elemanı, `a.splice(konum, b, ilk, son)` `[ilk, son)` aralığını (`son` dahil değil) `a`'da `konum`'un önüne aktarır ve `b`'den çıkarır. | [list.ops]/4, /8, /12 | doğru |
| fe08d59a | cümle | `konum` `a`'nın geçerli bir iteratörü olmalıdır (`a.end()` de olabilir). | [list.ops]/4 (position'ın önüne), [sequence.reqmts]/3 (p geçerli const iteratör); test: clang++ ve g++-16, C++20 ve C++23: y.end() ile | doğru |
| 75ea3f9d | cümle | `i` `b`'nin bir elemanını göstermeli, `[ilk, son)` `b` içinde geçerli bir aralık olmalıdır. | [list.ops]/7, /11 | doğru |
| d8861990 | cümle | Tek eleman ve aralık biçimlerinde `b`, `a`'nın kendisi olabilir; bütün elemanları aktaran biçimde olamaz. | [list.ops]/3 (addressof(x) != this), /8, /14 (addressof(x) == this durumu) | doğru |
| 6e9b114d | cümle | Aralık biçiminde `konum` `[ilk, son)`'un içinde olamaz. | [list.ops]/11 | doğru |
| 138372f7 | cümle | Bu koşullardan biri sağlanmazsa davranış tanımsızdır. | [list.ops]/3, /7, /11 ön koşulları, [structure.specifications]/3.3 (ayırıcı eşitliği koşulu, /2, Cilt I'de varsayılan ayırıcı kullanıldığı için doğmaz: 23.8) | doğru |
| e3720d6b | cümle | `merge`'ün tersine `splice` elemanların sıralanmış olmasını istemez. | [list.ops]/2-14'te sıralı olma koşulu yok; /27 ile karşılaştırıldı | doğru |
| 0caa1c09 | cümle | Örnekte `it`, aktarılan elemanı `y`'de de göstermeye devam eder: | Giriş cümlesi; [list.ops]/8 | uygun |
| a1f77dd8 | kod | 6 satır, ilki: `std::list<int> x{1, 2, 3};` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23, sanitizer) | uygun |
| 5a1a1d91 | atıf | Cilt I, Kısım 23.8 | 23.8 şablon parametreleri ve ortak kullanım | uygun |
| 23c00426 | atıf | Cilt I, Kısım 23.2 | 23.2 çift yönlü iteratör, std::sort kısıtı | uygun |
| 74276eb9 | atıf | Cilt I, Kısım 23.9 | 23.9 push_front ailesi | uygun |
| 9d68bbb9 | atıf | Cilt I, Kısım 23.6 | 23.6 tabloda std::list satırı | uygun |
| 394d7ca7 | atıf | Cilt I, Kısım 23.7 | 23.7 algoritmaların aralık üzerinde çalışması ve eleman silmemesi | uygun |
| 61cf9942 | başlık | 23.11 `std::list` | 'takas edilebilir (swappable)' burada tanıtılıyor; sözlükteki ilk yer 23.11 ile uyuşuyor | uygun |

## 23.12 `std::forward_list`

`cilt-1-temel/kisim-23-stl/23-12-std-forward-list.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d3c57e4c | cümle | **`std::forward_list` tek yönlü bir bağlı listedir: bilinen bir konumdan sonraya sabit zamanda eleman eklenebilir ve o konumdan sonraki eleman sabit zamanda silinebilir, ama liste yalnızca baştan sona doğru dolaşılabilir.** `<forward_list>` başlık dosyasında bildirilir ve C++11'de eklenmiştir; şablon parametreleri `std::vector`'ünkilerle aynıdır (Kısım 23.8). | [forward.list.overview]/1, [forward.list.modifiers]/1; <forward_list> [diff.cpp03.library]'deki yeni başlıklar arasında | doğru |
| da2e530f | cümle | İteratörleri ileri iteratördür (Kısım 23.2); bu yüzden ters iteratörü yoktur. | [forward.list.overview]/1; [container.rev.reqmts]/1 (çift yönlü ya da rastgele erişimli ister) | doğru |
| 2acca03b | cümle | Standart, `std::forward_list`'in elle yazılmış tek yönlü bir C bağlı listesine göre bellekte ve zamanda ek yük getirmemesini amaçlar; bu amaçla çatışan özellikler kaba konmamıştır. | [forward.list.overview]/1 Note 1 (intended) | doğru |
| 0529b6db | cümle | `size` üye fonksiyonu yoktur; standart kaplar arasında `size` üye fonksiyonu olmayan tek kap budur. | [forward.list.overview]/2; [container.reqmts] size() gereği; öteki kap özetleri | doğru |
| 9821b4f1 | cümle | Eleman sayısı gerekiyorsa `std::distance(fl.begin(), fl.end())` ile bulunur. | [iterator.operations]/4-5; [forward.list.modifiers]/34 aynı ifadeyi kullanır | doğru |
| 20a86014 | cümle | `back`, `push_back`, `emplace_back` ve `pop_back` de yoktur. | [forward.list.overview] özeti; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| b12de99c | cümle | Kurucu işlevler, `=` ve `assign`, `front`, `empty`, `clear`, `resize`, `swap` ve karşılaştırma `std::vector`'deki gibi; `push_front`, `emplace_front` ve `pop_front` ise `std::deque`'teki gibi kullanılır (Kısım 23.5, 23.8, 23.9). | [forward.list.overview]/2 ve özeti, [forward.list.syn] | doğru |
| 09919990 | cümle | **Tek yönlü bir listede bir konuma eleman eklemek ya da oradaki elemanı silmek için o konumdan önceki elemana ulaşmak gerekir; önceki elemana ise sabit zamanda ulaşılamaz.** Bu yüzden konum alarak ekleme ve silme yapan üye fonksiyonlar, işlem yapılacak yerden bir önceki konumu alır ve adları `_after` ile biter. | [forward.list.overview]/3 Note 2 (n4861'de Note); C++23'teki insert_range_after da kurala uyar | doğru |
| a51bec09 | cümle | `insert_after(konum, x)` `x`'i `konum`'dan sonraya ekler ve eklenen elemanı gösteren iteratörü döndürür; `emplace_after(konum, ...)` elemanı `konum`'dan sonra doğrudan oluşturur ve onu gösteren iteratörü döndürür. | [forward.list.modifiers]/7-8, /10-11, /23-24; n4861 /6-7, /17-18 | doğru |
| 5149042c | cümle | `insert_after`'ın birden çok eleman ekleyen biçimleri eklenen son elemanı gösteren iteratörü, hiç eleman eklenmezse `konum`'u döndürür. | [forward.list.modifiers]/14, /17, /21; n4861 /10, /13, /15 | doğru |
| bc5d6981 | cümle | `erase_after(konum)` `konum`'dan sonraki elemanı siler ve silinenden sonraki elemanı gösteren iteratörü, böyle bir eleman yoksa `end()`'i döndürür. | [forward.list.modifiers]/26-27 | doğru |
| ad4edf82 | cümle | `insert`, `emplace` ve `erase` üye fonksiyonları yoktur. | [forward.list.overview] özeti; test: clang++ ve g++-16, C++20 ve C++23 | doğru |
| 4ea60e21 | cümle | `_after` fonksiyonlarıyla listenin başına eklemek ya da baştaki elemanı silmek için **`before_begin()`** kullanılır: ilk elemandan önceki konumu temsil eden, artırıldığında `begin()`'e eşit olan bir iteratör döndürür. | [forward.list.iter]/2 | doğru |
| 56eaa99e | cümle | Bu iteratöre `*` uygulamak tanımsız davranıştır; elemana erişmek için değil, konum olarak kullanılır. | [forward.list.iter]/2 (non-dereferenceable), [iterator.iterators] (*r ön koşulu) | doğru |
| 58e8c1cc | cümle | Liste boşken de `before_begin()` `end()`'e eşit değildir. | [forward.list.iter]/3; test: clang++ ve g++-16, C++20 ve C++23: boş listede | doğru |
| c2695cf9 | cümle | `insert_after` ve `emplace_after`'a verilen konum `before_begin()` ya da listenin bir elemanını gösteren bir iteratör olmalıdır; `end()` verilemez. | [forward.list.modifiers]/6, /9, /12, /15, /22 | doğru |
| f3b0d4d5 | cümle | `erase_after(konum)` için `konum`'dan sonra bir eleman bulunmalıdır. | [forward.list.modifiers]/25 | doğru |
| 13b373f1 | cümle | Bu koşullardan biri sağlanmazsa davranış tanımsızdır. | [forward.list.modifiers] ön koşulları, [structure.specifications]/3.3 | doğru |
| b86f4ea9 | cümle | **Ekleme hiçbir iteratörü ve referansı geçersiz kılmaz; silme yalnızca silinen elemanlarınkileri geçersiz kılar** (Kısım 23.6): | [forward.list.modifiers]/1; push_front/emplace_after için [container.reqmts]/67, LWG 4164 bunu açıkça da yazdı | doğru |
| 64a68b2f | kod | 7 satır, ilki: `std::forward_list<int> fl{1, 2, 3};` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23, sanitizer) | uygun |
| 7f0fbc53 | cümle | **`erase_after` ve `splice_after`'ın aralık alan biçimlerinde aralık iki uçtan da açıktır.** `erase_after(konum, son)` `konum` ile `son` arasındaki elemanları siler; `konum` ve `son` aralığa dahil değildir. | [forward.list.overview]/3 Note 2 (fully-open), [forward.list.modifiers]/29-30, [forward.list.ops]/10 | doğru |
| 09bb76b6 | cümle | Fonksiyon `son`'u döndürür. | [forward.list.modifiers]/31 | doğru |
| 1b3965ff | cümle | `konum` ile `son` arası bu listede geçerli bir aralık olmalı (`son`, `konum`'dan sonra gelir) ve aradaki her konumda bir eleman bulunmalıdır (`son` `end()` olabilir); değilse davranış tanımsızdır. | [forward.list.modifiers]/29; geçersiz aralık için [iterator.requirements.general]/12 | doğru |
| 1deb40fa | cümle | Örneğin `bulunan` `std::find`'ın döndürdüğü iteratörse ondan önceki bütün elemanlar `fl.erase_after(fl.before_begin(), bulunan)` ile silinir. | [forward.list.modifiers]/30; test: clang++ ve g++-16, C++20 ve C++23: bulunan == begin() ve == end() durumları da | doğru |
| f7cb8033 | cümle | Değeri bilinen bir elemanı silmek için o elemandan önceki konumu veren iteratör (ilk eleman için `before_begin()`) gerekir. | [forward.list.modifiers]/25-26 | doğru |
| 4ded244e | cümle | `std::find` bunu vermediği için liste iki iteratörle dolaşılır; biri ötekinin bir adım gerisinden gelir. | Yöntem anlatımı; [alg.find] bulunan elemanı döndürür | uygun |
| 10579a39 | cümle | Değere eşit bütün elemanları silmek için `remove` üye fonksiyonu (aşağıda) yeter; aşağıdaki örnek yalnızca ilk eşleşeni siler: | [forward.list.ops]/13 | doğru |
| c08e1499 | kod | 8 satır, ilki: `std::forward_list<int> fl{3, 1, 4, 1, 5};` | Sonuç doğrulandı (test: clang++ ve g++-16, C++20 ve C++23, sanitizer); silinen elemanın iteratörü artık kullanılmıyor | uygun |
| 6ee6f916 | cümle | `std::list`'in `sort`, `reverse`, `remove`, `remove_if`, `unique` ve `merge` üye fonksiyonları `std::forward_list`'te de vardır ve aynı biçimde çalışır (Kısım 23.11); `std::erase` ve `std::erase_if` de kullanılabilir. | [forward.list.ops]/13-33, [forward.list.erasure]; n4861'deki merge'ün kendisiyle çağrılması LWG 3088 ile list'le eşitlendi | doğru |
| 356abed3 | cümle | `splice`'ın karşılığı `splice_after`'dır: `a.splice_after(konum, b)` `b`'nin bütün elemanlarını, `a.splice_after(konum, b, i)` `i`'den sonraki elemanı, `a.splice_after(konum, b, ilk, son)` `ilk` ile `son` arasındaki elemanları `a`'da `konum`'dan sonraya aktarır ve `b`'den çıkarır. | [forward.list.ops]/3, /7, /11 | doğru |
| 8180b499 | cümle | Elemanlar kopyalanmaz ve taşınmaz; aktarılan elemanları gösteren iteratörler, referanslar ve göstericiler geçerli kalır, ama artık `a`'nın elemanlarını gösterir. | [forward.list.ops]/3, /7, /11 (gösterici, referans ve iteratörler aynı elemanı gösterir) | doğru |
| 089ef634 | cümle | `konum` için `insert_after`'daki koşul geçerlidir. | [forward.list.ops]/2, /6, /10 | doğru |
| 5e98533c | cümle | `i`'den sonra `b`'de bir eleman bulunmalı, `ilk` ile `son` arası `b` içinde geçerli bir aralık olmalıdır. | [forward.list.ops]/6, /10 | doğru |
| 73b27016 | cümle | Bütün elemanları aktaran biçimde `b`, `a`'nın kendisi olamaz; aralık biçiminde `konum` aktarılan elemanlardan birini gösteremez. | [forward.list.ops]/2, /10 | doğru |
| 5aa39580 | cümle | Bu koşullardan biri sağlanmazsa davranış tanımsızdır. | [forward.list.ops] ön koşulları, [structure.specifications]/3.3 (ayırıcı eşitliği Cilt I'de doğmaz: 23.8) | doğru |
| efa10b61 | kod | 6 satır, ilki: `std::forward_list<int> x{1, 2, 3};` | Yorumlar doğrulandı (test: clang++ ve g++-16, C++20 ve C++23, sanitizer) | uygun |
| 81ed8f74 | atıf | Cilt I, Kısım 23.8 | 23.8 şablon parametreleri ve ortak kullanım | uygun |
| 270f3aa8 | atıf | Cilt I, Kısım 23.2 | 23.2 ileri iteratör; forward_list'in ters iteratörü olmadığı orada da yazıyor | uygun |
| ee04265c | atıf | Cilt I, Kısım 23.5 | 23.5 ortak işlemler (clear, empty, emplace ailesi) | uygun |
| c667206e | atıf | Cilt I, Kısım 23.9 | 23.9 push_front ailesi | uygun |
| 739648c4 | atıf | Cilt I, Kısım 23.6 | 23.6 tabloda std::forward_list satırı | uygun |
| 08d060fc | atıf | Cilt I, Kısım 23.11 | 23.11 sort, reverse, remove, unique, merge | uygun |
| 3b46caa4 | başlık | 23.12 `std::forward_list` | Terimler sözlüğe uyuyor; 'tek yönlü bağlı liste' 23.4'te geçiyor | uygun |

## 23.13 `std::set` ve `std::multiset`

`cilt-1-temel/kisim-23-stl/23-13-std-set-ve-std-multiset.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 11c4ed66 | cümle | **`std::set`, elemanlarını bir sıralama ölçütüne göre sıralı tutan ve her anahtardan en fazla bir tane barındıran birleşik kaptır; `std::multiset`'te anahtarlar tekrarlanabilir.** İkisi de `<set>` başlık dosyasındadır; elemanın kendisi anahtardır. | [associative.reqmts.general]/1, /2, /4, /5 (küme türlerinde değer türü anahtar türüdür), /177; [associative.set.syn]; N4861 [associative.reqmts]/2–5 aynı | doğru |
| 57c5a4e1 | cümle | Eleman ölçüte göre yerine konur; `push_back`, `push_front` gibi üye fonksiyonlar yoktur. | [associative.reqmts.general]/63, /68, /177; [set.overview] ve [multiset.overview] özetlerinde push_back/push_front yok | doğru |
| c6eb314d | cümle | **Elemanlara iteratör üzerinden yalnızca `const` erişilir:** `*s.begin() = 5;` sentaks hatasıdır. | [associative.reqmts.general]/6 (iterator ve const_iterator sabit iteratördür); test: iki derleyici, C++20 ve C++23: *s.begin() = 5 reddedildi | doğru |
| fe96a318 | cümle | Anahtarı değiştirmek için eleman silinip yenisi eklenir ya da aşağıdaki `extract` kullanılır. | [associative.reqmts.general]/101, /109, /119; [container.node.observers]/1–2 | doğru |
| 8a70a5cc | cümle | `std::set<int>`, `std::set<int, std::less<int>>` demektir. | [set.overview] özeti: class Compare = less<Key>; test: iki derleyici, C++20 ve C++23 | doğru |
| 905f418e | cümle | İkinci şablon argümanı ölçütün türüdür; kap bu türden bir ölçüt nesnesi tutar ve elemanları bu nesneyi çağırarak karşılaştırır. | [associative.reqmts.general]/2 (comparison object), /3, /179 | doğru |
| 62516cd0 | cümle | `std::less<int>` `<` ile, `<functional>` başlık dosyasındaki `std::greater<int>` `>` ile karşılaştırır: | [comparisons.less]/1, [comparisons.greater]/1, [functional.syn] | doğru |
| 1a695abd | kod | 3 satır, ilki: `std::set<int> a{5, 1, 4, 1, 3};                       // a: 1 3 4 5` | test: iki derleyici, C++20 ve C++23: a 1 3 4 5; b 5 4 3 1; c 1 1 3 4 5 | uygun |
| f361e9f2 | cümle | Elemanlar sınıf türündense ölçüt o türle çalışmalıdır (`std::less<T>` `<`, `std::greater<T>` `>` ister; Kısım 14.5); yoksa eleman eklemek sentaks hatasıdır. | [comparisons.less]/1 (x < y), [comparisons.greater]/1 (x > y); [associative.reqmts.general]/63; test: iki derleyici, C++20 ve C++23: < olmayan türü eklemek reddedildi | doğru |
| 699e6d65 | cümle | Ölçüte `comp` dersek, `comp(x, y)` ve `comp(y, x)` ikisi de `false` ise `x` ile `y` eşdeğerdir; bu ilişkiye **eşdeğerlik** *(equivalence)* denir. | [associative.reqmts.general]/3 | doğru |
| d80d6534 | cümle | `std::set`'e eşdeğeri bulunan anahtar eklenmez; `find`, `count` ve anahtar alan `erase` eşdeğer anahtarları arar. | [associative.reqmts.general]/63, /119, /142, /148 | doğru |
| 8205e1fd | cümle | Eşdeğerlik `==` ile belirlenen **eşitlik** *(equality)* ile aynı olmak zorunda değildir: örneğin mutlak değerleri karşılaştıran bir ölçüte göre `3` ile `-3` eşdeğerdir. | [associative.reqmts.general]/3, Not 1; test: iki derleyici, C++20 ve C++23: \|x\| < \|y\| ölçütüyle 3 ve -3 eşdeğer | doğru |
| bba7fc92 | cümle | **Ölçüt bir katı zayıf sıralama *(strict weak ordering)* oluşturmalıdır.** | [associative.reqmts.general]/2, [alg.sorting.general]/3–4 | doğru |
| b7f93bec | cümle | Hiçbir `x` için `comp(x, x)` `true` olmamalı; `comp(x, y)` ve `comp(y, z)` `true` ise `comp(x, z)` de `true` olmalı; eşdeğerlik de geçişli olmalıdır (`x` `y`'ye, `y` `z`'ye eşdeğerse `x` `z`'ye eşdeğer). | [alg.sorting.general]/4: !comp(x, x), comp geçişli, equiv geçişli | doğru |
| 90b990ab | cümle | Ölçüt bu koşulları sağlamazsa davranış tanımsızdır. | [res.on.functions]/2.3, [associative.reqmts.general]/2 (N4861'de de aynı) | doğru |
| 247e1a00 | cümle | Tamsayılarda `<` ve `>` bu koşulları sağlar; `<=` sağlamaz, çünkü `x <= x` `true`'dur. | [alg.sorting.general]/4 (yansımasızlık); tamsayılarda < ve > katı tam sıralama | doğru |
| 3d6825ad | cümle | Varsayılan ölçütle kullanılan bir sınıf türünün `<`'ü de bu koşulları sağlamalıdır. | [comparisons.less]/1 ile [associative.reqmts.general]/2 | doğru |
| 709fea0d | cümle | Kap boş olarak, bir `std::initializer_list` ile ya da bir iteratör aralığıyla kurulabilir; her birine ayrıca bir ölçüt nesnesi verilebilir. | [associative.reqmts.general]/18, /21, /24, /27, /35, /36; [set.overview] özeti. C++23 ayrıca from_range alan kurucu işlevler ekler (/29–33); cümle bunu dışlamıyor | doğru |
| 3aa2becd | cümle | `std::vector`'den farklı olarak, yalnızca eleman sayısı ya da eleman sayısı ve değer alan kurucu işlevler yoktur. | [set.overview], [multiset.overview] kurucu işlev listesi; test: iki derleyici, C++20 ve C++23: is_constructible<set<int>, size_t, int> ve <set<int>, int> false | doğru |
| 72258f59 | cümle | `=` ile atama, `swap`, `size`, `empty`, `clear` ve karşılaştırma öteki kaplardaki gibidir (Kısım 23.5, 23.8), ama bu kaplarda `assign` üye fonksiyonu yoktur; kap karşılaştırması ölçütü değil, elemanların kendi karşılaştırma operatörlerini kullanır (Kısım 14.5). | [set.overview] (assign yok), [associative.reqmts.general]/8, /37–39; [container.reqmts] ve [container.opt.reqmts]/2–4: == ve <=> eleman operatörleriyle; test: iki derleyici, C++20 ve C++23: greater ölçütlü iki küme < ile eleman < kullanılarak karşılaştırıldı | doğru |
| 2b0e1da1 | cümle | **`std::set`'te tek bir değer alan `insert`, eklemenin yapılıp yapılmadığını da bildirir.** Dönüş türü `std::pair<iterator, bool>`'dur. | [associative.reqmts.general]/61 | doğru |
| e19fe087 | cümle | `std::pair`, `first` ve `second` adlı iki veri elemanı olan bir sınıf şablonudur (Kısım 23.25); bu türden bir nesneye **çift** *(pair)* denir. | [pairs.pair]: struct pair'in T1 first ve T2 second veri elemanları vardır. Çift (pair) terimi sözlükte Cilt I 23.13 olarak kayıtlı. | doğru |
| ec4858e2 | cümle | `first` eklenen ya da eklemeyi engelleyen eşdeğer elemanı gösterir; `second` ekleme yapıldıysa `true`'dur. | [associative.reqmts.general]/64; test: iki derleyici, C++20 ve C++23 | doğru |
| 90fd89f6 | cümle | `std::multiset`'te tek değer alan `insert` her zaman ekler ve eklenen elemanı gösteren iteratörü döndürür. | [associative.reqmts.general]/66, /68 | doğru |
| 5da13a7c | cümle | `emplace` iki kapta da tek değer alan `insert` gibi davranır, ama elemanı kabın içinde oluşturur (Kısım 23.5). | [associative.reqmts.general]/48–50, /53–55 (EmplaceConstructible); eşdeğer eleman varken geçici olarak kurulabileceği 23.14'te söyleniyor | doğru |
| e27ac654 | cümle | `insert` bir `std::initializer_list` (`s.insert({6, 7})`) ya da bir iteratör aralığı (`s.insert(ilk, son)`; iteratörler `s`'nin kendisine ait olmamalıdır, yoksa davranış tanımsızdır) da alabilir; elemanlar ölçüte göre yerine konur, `std::set`'te eşdeğeri olanlar eklenmez ve bu biçimler bir değer döndürmez. | [associative.reqmts] (n4950 [associative.reqmts.general]/75-77): a.insert(i, j) ve a.insert(il) void döndürür, i ve j a'nın iteratörü olamaz; eşdeğeri bulunan eleman tek anahtarlı kaba eklenmez. Sınandı. | doğru |
| 57a4b8f9 | cümle | `insert(konum, x)` ve `emplace_hint(konum, ...)` biçimlerindeki konum bir **ipucu** *(hint)* olarak kullanılır: eleman yine ölçüte göre yerine konur. | [associative.reqmts.general]/58, /72, /177 | doğru |
| 2fa0a825 | cümle | Bu iki biçim iki kapta da yalnızca bir iteratör döndürür; bu iteratör eklenen elemanı ya da eklemeyi engelleyen eşdeğer elemanı gösterir. | [associative.reqmts.general]/57, /59, /70, /73; test: iki derleyici, C++20 ve C++23 (dönüş türleri) | doğru |
| 061f2541 | kod | 3 satır, ilki: `std::set<int> s{1, 3, 4};` | test: iki derleyici, C++20 ve C++23: *it == 2, eklendi true; sonuc.first 3'ü gösterir, second false | uygun |
| 5fb91ec9 | cümle | `find(k)` `k`'ye eşdeğer bir elemanı gösteren iteratörü, yoksa `end()`'i döndürür; `std::multiset`'te hangi eşdeğer elemanı gösterdiği belirtilmemiştir. | [associative.reqmts.general]/142 ("an element"; hangisi olduğu söylenmiyor) | doğru |
| 122f7731 | cümle | `count(k)` eşdeğer elemanları sayar, `contains(k)` (C++20) eşdeğer eleman olup olmadığını döndürür. | [associative.reqmts.general]/148, /154; contains C++20: P0458R2, N4659'da yok, N4861 Tablo 80'de var | doğru |
| 61e6f84f | cümle | Üye `find` ölçüte göre arar; `std::find` algoritması ise baştan tek tek dolaşıp `==` kullanır. | [associative.reqmts.general]/142; [alg.find] (*i == value, doğrusal) | doğru |
| 559303dc | cümle | Eşdeğer anahtarı aramak için üye `find`'ı seçin (Kısım 23.11). | Öğüt; önceki cümleyle ve 23.11 ile tutarlı | uygun |
| d858a45a | cümle | `lower_bound(k)` ölçüte göre `k`'den önce gelmeyen ilk elemanı, `upper_bound(k)` `k`'den sonra gelen ilk elemanı gösterir; kendi koşulunu sağlayan eleman yoksa her biri `end()`'i döndürür. | [associative.reqmts.general]/158, /164 | doğru |
| bd63592f | cümle | Varsayılan ölçütte bu, `k`'den küçük olmayan ilk eleman ile `k`'den büyük ilk elemandır. | [associative.reqmts.general]/158, /164; [comparisons.less]/1 | doğru |
| 14c6e903 | cümle | `std::multiset`'te bu iki konum, `k`'nin sıralamayı bozmadan eklenebileceği ilk ve son konumdur. | [associative.reqmts.general]/158, /164, /177; tanım gereği [lower_bound, upper_bound] sıralamayı bozmayan ekleme konumlarıdır | doğru |
| 4eceac34 | cümle | `equal_range(k)` bu iki iteratörü bir `std::pair` olarak döndürür: `first` `lower_bound(k)`'nin, `second` `upper_bound(k)`'nin sonucudur; aradaki elemanlar `k`'ye eşdeğer olanlardır. | [associative.reqmts.general]/169–170 | doğru |
| 005eb562 | cümle | Eşdeğer eleman yoksa iki iteratör eşittir: | [associative.reqmts.general]/158, /164, /170; test: iki derleyici, C++20 ve C++23 | doğru |
| 0920db10 | kod | 5 satır, ilki: `std::multiset<int> m{2, 3, 3, 5, 7, 7, 7, 8};` | test: iki derleyici, C++20 ve C++23: *alt 7 (ilk 7), *ust 8, n 3, ilk == son ve *ilk 5 | uygun |
| 991ee007 | cümle | `erase(k)` `k`'ye eşdeğer bütün elemanları siler ve sayılarını döndürür. | [associative.reqmts.general]/119–120 | doğru |
| d0351112 | cümle | `erase(it)` silinen elemandan sonrakini, `erase(ilk, son)` `son`'un gösterdiği elemanı gösteren iteratörü döndürür; sonraki eleman yoksa bu `end()`'dir. | [associative.reqmts.general]/128, /136 | doğru |
| 8cb69410 | cümle | `erase(it)`'e `end()` vermek tanımsız davranıştır: | [associative.reqmts.general]/7.13 (q "dereferenceable" olmalı); [res.on.arguments]/1.1 | doğru |
| 2370b2e9 | kod | 2 satır, ilki: `if (auto it = m.find(7); it != m.end())` | test: iki derleyici, C++20 ve C++23: m.erase(it) sonrasında iki 7 kalır; m.erase(7) hepsini siler | uygun |
| 4deb9be1 | cümle | İteratör ve referansların geçersiz kılınması `std::map`'teki gibidir (Kısım 23.6). | [associative.reqmts.general]/175 dört kap için ortaktır; 23.6'daki tablo aynı satırda veriyor | doğru |
| 55fef5c7 | cümle | **C++17'den beri bir eleman kaptan yok edilmeden çıkarılabilir.** `extract(k)` `k`'ye eşdeğer ilk elemanı, `extract(it)` `it`'in gösterdiği elemanı kaptan çıkarır ve onu sahiplenen bir **düğüm tutamacı** *(node handle)* döndürür (türü kabın `node_type` üye türüdür); `extract(k)`'de eşdeğer eleman yoksa tutamaç boştur (`empty()`). | [associative.reqmts.general]/17, /101–102, /109–110; [container.node.overview]/1; [container.node.observers]/15; C++17: N4659'da var, N4140'ta yok, P0083R3 | doğru |
| b6cfeee6 | cümle | `extract(it)`'e `end()` vermek, `erase(it)`'te olduğu gibi, tanımsız davranıştır. | [associative.reqmts.general]/7.13; [res.on.arguments]/1.1 | doğru |
| 4b9e290f | cümle | Tutamacın `value()` üye fonksiyonu elemana değiştirilebilir bir referans verir. | [container.node.observers]/2 (value_type&) | doğru |
| 3af58a37 | cümle | Tutamaç boşken `value()` çağırmak tanımsız davranıştır; anahtarın kapta olduğu bilinmiyorsa önce `empty()` denetlenir. | [container.node.observers]/1; [structure.specifications]/3 (önkoşul ihlali tanımsız davranıştır) | doğru |
| bb52e8fe | cümle | Tutamaç `insert(std::move(t))` ile aynı kaba ya da uyumlu başka bir kaba (örneğin bir `std::set<std::string>`'ten bir `std::multiset<std::string>`'e) eklenir; tutamaç *move-only*'dir, yani kopyalanamaz ama taşınabilir (Kısım 13.7); eleman bu sırada kopyalanmaz ve taşınmaz. | [container.node.overview]/1 ve Tablo 83, özet (yalnızca taşıyan kurucu işlev ve atama); [associative.reqmts.general]/84–92; P0083R3 ("without copying or moving it"); test: iki derleyici, C++20 ve C++23 | doğru |
| 736f503d | cümle | `std::set`'te bu `insert`'ün dönüş değeri `std::pair` değildir: `position` veri elemanı eklenen ya da eklemeyi engelleyen eşdeğer elemanı (tutamaç boşsa `end()`'i) gösterir, `inserted` veri elemanı eklemenin yapılıp yapılmadığını bildirir; eşdeğer bir eleman varsa ekleme yapılmaz ve eleman `node` veri elemanındaki tutamaçta kalır. | [associative.reqmts.general]/84–87; [container.insert.return]/1; test: iki derleyici, C++20 ve C++23: başarılı, engellenen ve boş tutamaç | doğru |
| 1ac6a784 | cümle | `std::multiset`'te ise eklenen elemanı gösteren iteratörü (tutamaç boşsa `end()`'i) döndürür. | [associative.reqmts.general]/89–91; test: iki derleyici, C++20 ve C++23 | doğru |
| 5d3d5416 | cümle | `x.merge(y)` de `y`'nin elemanlarını kopyalamadan ve taşımadan `x`'e aktarır; `std::set`'te `x`'te eşdeğeri bulunan elemanlar `y`'de kalır: | [associative.reqmts.general]/114–115; P0083R3 | doğru |
| 9d7b68fd | kod | 7 satır, ilki: `std::set<std::string> sehir{"ankara", "bursa", "izmir"};` | test: iki derleyici, C++20 ve C++23: sehir adana ankara bursa; x 1 2 3 4 5, y 3 | uygun |
| 7ef771f8 | cümle | `key_comp()` kabın kullandığı ölçüt nesnesini döndürür: `b.key_comp()(5, 3)`, ilk örnekteki `b` için `true`'dur. | [associative.reqmts.general]/41–42; test: iki derleyici, C++20 ve C++23: b.key_comp()(5, 3) true | doğru |
| cbf9f33a | atıf | Cilt I, Kısım 14.5 | 14.5 <, > ve == dahil karşılaştırma operatörlerini anlatıyor | uygun |
| c73646ba | atıf | Cilt I, Kısım 23.5 | 23.5 ortak işlemleri ve emplace ailesini anlatıyor | uygun |
| 0ab00f56 | atıf | Cilt I, Kısım 23.8 | 23.8 atama, swap, assign, eleman sayısı alan kurucu işlevler ve kap karşılaştırmasını anlatıyor | uygun |
| cb2f6968 | atıf | Cilt I, Kısım 23.25 | 23.25 std::pair | uygun |
| 16a9902f | atıf | Cilt I, Kısım 23.11 | 23.11: algoritma yerine kabın üye fonksiyonunu seçme öğüdü (std::list için) orada | uygun |
| 6a2af2ba | atıf | Cilt I, Kısım 23.6 | 23.6 tablosunda std::set, std::map ve multi sürümleri aynı satırda | uygun |
| 383aa4a6 | atıf | Cilt I, Kısım 13.7 | 13.7 Taşıma | uygun |
| 21a3b286 | başlık | 23.13 `std::set` ve `std::multiset` | Terimler (eşdeğerlik, eşitlik, katı zayıf sıralama, ipucu, düğüm tutamacı, move-only) sözlükte ve ilk geçişte tanıtılmış | uygun |

## 23.14 `std::map` ve `std::multimap`

`cilt-1-temel/kisim-23-stl/23-14-std-map-ve-std-multimap.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c675ea01 | cümle | **`std::map`, anahtar–değer çiftlerini anahtara göre sıralı tutan ve her anahtardan en fazla bir tane barındıran birleşik kaptır; `std::multimap`'te anahtarlar tekrarlanabilir.** İkisi de `<map>` başlık dosyasındadır. | [associative.reqmts.general]/2, /4, /5, /177; [associative.map.syn] | doğru |
| e52ce486 | cümle | `std::map<K, T>`'nin anahtar türü (`key_type`) `K`, değer türü (`mapped_type`) `T`'dir; elemanların türü (`value_type`) ise `std::pair<const K, T>`'dir. | [associative.reqmts.general]/9, /10, /12; test: iki derleyici, C++20 ve C++23 | doğru |
| 2966917b | cümle | Çiftin `first` veri elemanı anahtar, `second` veri elemanı değerdir. | [pairs.pair]; [associative.reqmts.general]/12 | doğru |
| 09628d52 | cümle | Anahtar `const` olduğu için iteratör üzerinden yalnızca değer değiştirilebilir: `it->second = "hilal";` geçerlidir, `it->first = 2;` sentaks hatasıdır. | [associative.reqmts.general]/12; test: iki derleyici, C++20 ve C++23: it->first = 2 reddedildi | doğru |
| 1a4d6b6c | cümle | Üçüncü şablon argümanı anahtarları karşılaştıran ölçütün türüdür: `std::map<int, std::string>`, `std::map<int, std::string, std::less<int>>` demektir. | [map.overview] özeti: class Compare = less<Key> | doğru |
| dc830686 | cümle | Kısım 23.13'te `std::set` ve `std::multiset` için anlatılanlar bu kaplarda da geçerlidir (ölçüt ve eşdeğerlik anahtara uygulanır; kurucu işlevlere ve `insert`'e verilen elemanlar çifttir): ölçüt ve katı zayıf sıralama koşulu, eşdeğerlik, kurucu işlevler, atama ve kap karşılaştırması (`assign` yoktur), `insert`'ün liste, aralık ve ipucu alan biçimleri, `emplace`, `emplace_hint`, `find`, `count`, `contains`, `lower_bound`, `upper_bound`, `equal_range`, `erase`, `extract` (tutamacın üye fonksiyonları farklıdır; aşağıya bakınız), `merge` ve `key_comp`. | [associative.reqmts.general] dört kap için ortak; [map.overview], [multimap.overview] özetlerinde sayılan üyelerin hepsi var, assign yok; [container.opt.reqmts]/2–4; [container.node.observers] | doğru |
| 40fa6ee8 | cümle | Bu fonksiyonların `k` parametresi bir anahtardır. | [associative.reqmts.general]/7.18 (k: key_type) | doğru |
| 7f014f96 | cümle | İteratörlerin ve referansların geçersiz kılınması da aynıdır (Kısım 23.6). | [associative.reqmts.general]/175 | doğru |
| 1ed33c61 | cümle | Kap, çiftlerden oluşan bir `std::initializer_list` ile kurulabilir. | [map.overview] özeti; [associative.reqmts.general]/35–36 | doğru |
| 0def5a2c | cümle | Elemanlar dolaşılırken yapısal bağlama (Kısım 4.7) anahtarı ve değeri ayrı adlara bağlar: | [dcl.struct.bind], [pair.astuple]; test: iki derleyici, C++20 ve C++23 | doğru |
| 7c3c0783 | kod | 4 satır, ilki: `std::map<int, std::string> isim{{12, "ayse"}, {9, "hakan"},` | test: iki derleyici, C++20 ve C++23: 6 sinem, 9 hakan, 12 ayse, 15 korhan | uygun |
| 08b8bcb4 | cümle | **`std::map`'te `insert`'ün tek çift alan biçimi, anahtar zaten varsa var olan değeri değiştirmez.** Çift küme parantezleriyle (`isim.insert({3, "nergis"})`) ya da `<utility>` başlık dosyasındaki `std::make_pair` ile oluşturulabilir; `std::make_pair(21, "zeki")` türleri argümanlardan çıkarır ve bir `std::pair<int, const char*>` döndürür; eleman eklenirse kabın eleman türü (`std::pair<const int, std::string>`) bu çiftten oluşturulur; `std::string` değer bu sırada `const char*`'tan kurulur. | [associative.reqmts.general]/63; [map.modifiers]/1–2; [pairs.spec] (make_pair, <utility>); test: iki derleyici, C++20 ve C++23: make_pair(21, "zeki") türü pair<int, const char*>, {3, "nergis"} çağrısı geçerli | doğru |
| 3811f77f | cümle | Bu `insert`'ün dönüş değerleri Kısım 23.13'teki gibidir: `std::map`'te `std::pair<iterator, bool>`, `std::multimap`'te eklenen elemanı gösteren bir iteratör. | [associative.reqmts.general]/61, /66, /68; [map.modifiers]/2, [multimap.modifiers]/2 | doğru |
| 8879b58e | cümle | `std::map`'te anahtar zaten varsa kap hiç değişmez. | [associative.reqmts.general]/63; [map.modifiers]/2 | doğru |
| c1a801a1 | cümle | **`std::map`'in `[]` operatörü, anahtar yoksa önce o anahtarla bir eleman ekler.** `m[k]`, `k`'ye eşdeğer anahtarlı elemanın değerine bir referans döndürür. | [map.access]/1–2 (try_emplace(x).first->second) | doğru |
| 4956340d | cümle | Böyle bir eleman yoksa anahtarı `k` olan ve değeri *value-initialization* ile (Kısım 3.3) oluşturulan bir eleman eklenir; referans bu elemanın değerine bağlanır. | [map.access]/1 try_emplace(x).first->second'a eşdeğerdir; [map.modifiers]/4 değeri boş argüman listesiyle kurar, bu da value-initialization'dır ([dcl.init]). Sınandı: yeni int değer 0. | doğru |
| 631711c3 | cümle | Bu yüzden `[]` hem değer atamak hem de değeri artırmak için kullanılabilir: | [map.access]/1–2; int için value-initialization 0 verir ([dcl.init.general]) | doğru |
| 5d26db2d | kod | 5 satır, ilki: `std::vector<std::string> adlar{"ali", "can", "ali", "ece", "ali"};` | test: iki derleyici, C++20 ve C++23: ali 3, can 1, ece 1 | uygun |
| 4f7b5b5c | cümle | Aynı kural `[]`'yi salt okuma için uygun olmaktan çıkarır: `sayi["veli"]` ifadesi `veli` yoksa onu ekler ve kabın boyutu bir artar. | [map.access]/1–2; test: iki derleyici, C++20 ve C++23: boyut 3'ten 4'e çıktı | doğru |
| 4835167c | cümle | `const` bir kap için `[]` çağırmak sentaks hatasıdır; `[]` ayrıca, anahtar kapta olsa bile, değer türünde *value-initialization* yapılabilmesini ister; varsayılan kurucu işlevi olmayan bir sınıf türünde `[]` kullanılmaz. | [map.access]: operator[]'nin const biçimi yoktur; try_emplace değerin boş argümanla kurulabilmesini koşulsuz ister ([map.modifiers]/3). Sınandı: ikisi de derlenmiyor. | doğru |
| b17541cf | cümle | **Okumak için `find` ya da `at` kullanın.** `at(k)` de değere bir referans döndürür, ama `k`'ye eşdeğer anahtar yoksa eleman eklemez, `std::out_of_range` gönderir (Kısım 18.4); `const` kap için de çağrılabilir. | [map.access]/3–4; test: iki derleyici, C++20 ve C++23 | doğru |
| bd367933 | cümle | `const` olmayan kapta `sayi.at("can") = 7;` var olan değeri değiştirir ve eleman eklemez; `const` kapta `at` `const` bir referans döndürür. | [map.access] (at'in iki biçimi); test: iki derleyici, C++20 ve C++23 | doğru |
| 0f7c4b59 | cümle | **`try_emplace(k, args...)` (C++17) anahtar zaten varsa hiçbir şey yapmaz.** Anahtar yoksa değeri `args...` argümanlarından kabın içinde oluşturur. | [map.modifiers]/3–4; C++17: N4279, N4659'da var, N4140'ta yok | doğru |
| 5bcefd67 | cümle | Her iki durumda da `insert` gibi bir `std::pair<iterator, bool>` döndürür; anahtar varsa iteratör var olan elemanı gösterir, `bool` `false`'tur. | [map.modifiers]/5; test: iki derleyici, C++20 ve C++23 | doğru |
| fe1fb092 | cümle | Anahtar varken argümanlara dokunulmaz: `try_emplace(1, std::move(s))` çağrısında `1` anahtarı zaten varsa `s` taşınmamış olur. | [map.modifiers]/4, /8 ("there is no effect"); N4279 ("does not modify the arguments"); test: iki derleyici, C++20 ve C++23 | doğru |
| c8fdb6f7 | cümle | `emplace`'in argümanları çifti oluşturur (`isim.emplace(7, "elif")`); `emplace`'te standart böyle bir güvence vermez; eleman anahtar varken de oluşturulup atılabilir. | [associative.reqmts.general]/49 (t önce args ile kurulur); N4279 gerekçesi | doğru |
| c1ed4b2d | cümle | Değer türü varsayılan kurucu işlevi olmayan bir sınıf türüyse eleman `try_emplace`, `emplace` ya da `insert` ile eklenebilir. | [map.modifiers]/3, [associative.reqmts.general]/48, /62; test: iki derleyici, C++20 ve C++23 | doğru |
| d669a0fb | cümle | `std::multimap`'te `[]`, `at` ve `try_emplace` yoktur. | [multimap.overview] özeti; test: iki derleyici, C++20 ve C++23: üçü de reddedildi | doğru |
| a87953fd | cümle | `std::multimap`'te tek çift alan `insert` her zaman ekler; eşdeğer anahtarlı elemanlar varsa yeni eleman onların sonuna konur. | [associative.reqmts.general]/68 | doğru |
| 21f3eb45 | cümle | Bir anahtarın bütün değerleri `equal_range` ile dolaşılır: | [associative.reqmts.general]/170, /177 | doğru |
| 61c49942 | kod | 5 satır, ilki: `std::multimap<std::string, int> tel{{"ali", 111}, {"can", 222}};` | test: iki derleyici, C++20 ve C++23: 111, 333 | uygun |
| cf3b8e8c | cümle | Kap her zaman anahtara göre sıralıdır. | [associative.reqmts.general]/177 | doğru |
| 1b5e07e6 | cümle | Benzer bir arayüz sunan, ama anahtarları ve değerleri iki ayrı kapta (varsayılan olarak `std::vector`'de) tutan uyumlandırıcılar (C++23) Cilt II, Kısım 19'dadır. | n4950 [flat.map.syn]: KeyContainer = vector<Key>, MappedContainer = vector<T>. Cilt II 19.1 flat_map'i anlatıyor. | doğru |
| 3c2632ad | cümle | Elemanlar değere göre sıralı istenirse örneğin `sayi`'nin elemanları, `sayi.begin()`–`sayi.end()` aralığından kurulan bir `std::vector<std::pair<std::string, int>>`'e kopyalanır ve `std::sort` çiftlerin `second` veri elemanlarını karşılaştıran bir ölçütle (örneğin büyükten küçüğe) çağrılır (Kısım 23.7; lambda ifadeleri Kısım 24). | [sort]/2–3; [sequence.reqmts] (aralıktan kurma), [pairs.pair]; test: iki derleyici, C++20 ve C++23 | doğru |
| 8a208c39 | cümle | Vektörün eleman türü `std::pair<const std::string, int>` olursa `std::sort` kullanılamaz: `std::sort` elemanların taşınarak atanabilmesini ister, bu çift ise taşınarak atanamaz. | [sort]/2 (Cpp17MoveAssignable); [pairs.pair] atama koşulları; test: iki derleyici, C++20 ve C++23: is_move_assignable false, std::sort reddedildi | doğru |
| ed16418a | cümle | Düğüm tutamacının (Kısım 23.13) bu kaplarda `value()` üye fonksiyonu yoktur; yerine `key()` anahtara, `mapped()` değere değiştirilebilir bir referans verir; tutamaç boşken bunları çağırmak da, `value()`'da olduğu gibi, tanımsız davranıştır; anahtarın kapta olduğu bilinmiyorsa önce `empty()` denetlenir (Kısım 23.13). | [container.node.overview] özeti; [container.node.observers]/4–9, /15; [structure.specifications]/3 | doğru |
| 03152c41 | cümle | Bir elemanın anahtarı bu yolla değiştirilir: | [container.node.observers]/5, /7 | doğru |
| 6fefa91c | kod | 3 satır, ilki: `auto t = isim.extract(15);    // korhan kaptan çıkar` | test: iki derleyici, C++20 ve C++23: ilk eleman {1, "korhan"} (önceki örneklerin eklemeleri yapılmış olsa da) | uygun |
| 2a0133ff | atıf | Cilt I, Kısım 23.13 | 23.13 anılan işlemleri ve düğüm tutamacını anlatıyor | uygun |
| 04f18f72 | atıf | Cilt I, Kısım 23.6 | 23.6 tablosunda satır var | uygun |
| f314f646 | atıf | Cilt I, Kısım 4.7 | 4.7 Yapısal bağlama; std::pair'i de anıyor | uygun |
| 1815f8ac | atıf | Cilt I, Kısım 3.3 | 3.3 Value-initialization; yerleşik türlerde sıfırlama orada (terim farkı 7f218f51'de) | uygun |
| 2a295fb8 | atıf | Cilt I, Kısım 18.4 | 18.4 ağacında std::out_of_range var | uygun |
| c5dfd110 | atıf | Cilt II, Kısım 19 | Cilt II Kısım 19 flat container'lar | uygun |
| 3c6fdfb2 | atıf | Cilt I, Kısım 23.7 | 23.7 std::sort ve ölçütle çağrılması | uygun |
| ddbece07 | atıf | Cilt I, Kısım 24 | Kısım 24 Lambda İfadeleri | uygun |
| e400c2b0 | başlık | 23.14 `std::map` ve `std::multimap` | Terimler sözlüğe uygun | uygun |

## 23.15 Sırasız birleşik kaplar

`cilt-1-temel/kisim-23-stl/23-15-sirasiz-birlesik-kaplar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c58353b9 | cümle | **`std::unordered_set`, `std::unordered_multiset`, `std::unordered_map` ve `std::unordered_multimap`, elemanlarını anahtarın karma değerine göre gruplayan ve sıralı tutmayan birleşik kaplardır.** İlk ikisi `<unordered_set>`, son ikisi `<unordered_map>` başlık dosyasındadır. | [unord.req.general]/1, /9; [unord.set.syn], [unord.map.syn] | doğru |
| 249d59dc | cümle | Başka dillerdeki hash-set ve hash-map yapılarının C++'taki karşılığı olan ve karma tablosuna dayanan (Kısım 23.4) bu kaplar, sırasıyla `std::set`, `std::multiset`, `std::map` ve `std::multimap`'e denk gelir (Kısım 23.13, 23.14): `std::unordered_set` ve `std::unordered_map`'te bir anahtardan en fazla bir tane bulunur, adında `multi` geçenlerde anahtarlar tekrarlanabilir; `std::unordered_map` ve `std::unordered_multimap`'in elemanları `std::pair<const K, T>`'dir. | [unord.req.general]/6, /7, /9; karma tablosu benzetmesi kova modeliyle uyumlu | doğru |
| 23bc7520 | cümle | Elemanların dolaşılma sırası belirtilmemiştir ve eleman eklendikçe değişebilir. | [unord.req.general]/6 ("absolute order … is not specified"), /9 | doğru |
| 2a6fa848 | kod | 6 satır, ilki: `std::unordered_map<std::string, int> yas{{"ali", 30}, {"ece", 25}};` | test: iki derleyici, C++20 ve C++23: 25; dolaşma sırası yorumu [unord.req.general]/6 ile uyumlu | uygun |
| a6520e22 | cümle | `std::unordered_set<K>`, `std::unordered_set<K, std::hash<K>, std::equal_to<K>>` demektir; `std::unordered_map<K, T>`'de bu iki şablon argümanı `T`'den sonra gelir. | [unord.set.overview], [unord.map.overview] özetleri; test: iki derleyici, C++20 ve C++23 | doğru |
| e7d1c173 | cümle | Bu iki argümandan ilki **karma fonksiyonunun** türüdür: karma fonksiyonu bir anahtardan `std::size_t` türünden bir değer üretir. | [unord.req.general]/3, /4, /18; [hash.requirements] Tablo 37 (h(k): size_t) | doğru |
| 262ac90f | cümle | İkincisi **eşitlik karşılaştırıcısının** *(key equality predicate)* türüdür; varsayılan `std::equal_to<K>` anahtarları `==` ile karşılaştırır. | [unord.req.general]/4, /20; [comparisons.equal.to]/1 | doğru |
| 4814aef1 | cümle | Bu kaplarda sıralama ölçütü yoktur: iki anahtar, eşitlik karşılaştırıcısı `true` döndürüyorsa eşdeğerdir (Kısım 23.13'teki eşdeğerlik ise ölçüte dayanır). | [unord.req.general]/5; [associative.reqmts.general]/3 | doğru |
| f686e704 | cümle | **Eşdeğer anahtarlar için karma fonksiyonu aynı değeri döndürmelidir.** Eşitlik karşılaştırıcısı (varsayılanla kullanılan `==` de) bir eşdeğerlik ilişkisi kurmalıdır: her anahtar kendisine eşdeğerdir, `x` `y`'ye eşdeğerse `y` de `x`'e eşdeğerdir, `x` `y`'ye ve `y` `z`'ye eşdeğerse `x` de `z`'ye eşdeğerdir. | [unord.req.general]/3, /5, /20; N4861 [unord.req]/5 aynı | doğru |
| e2a9b61c | cümle | Ayrıca kaptaki bir anahtar için karma fonksiyonu, kaptaki iki anahtar için de eşitlik karşılaştırıcısı her çağrıda aynı sonucu vermelidir. | [unord.req.general]/5 | doğru |
| b32b469d | cümle | `std::hash`'in tamsayı, gerçek sayı, numaralandırma ve gösterici türleri ile `std::string` gibi bazı standart kütüphane türleri için özelleştirmeleri standart kütüphanede hazırdır, ama her kütüphane türü için değil; örneğin `std::pair` için yoktur. | [unord.hash]/2 aritmetik, numaralandırma ve gösterici türleri için etkin özelleştirme ister; [utility.syn] (n4861, n4950) pair için hash bildirmez. Sınandı. | doğru |
| 0818894e | cümle | `std::hash<std::string>{}("ali")` geçici bir karma nesnesi oluşturup çağırır ve bir `std::size_t` döndürür; hangi değeri döndürdüğü standartta belirtilmemiştir. | [basic.string.hash]/1, [hash.requirements] Tablo 37 (belirli bir değer verilmiyor); test: iki derleyici, C++20 ve C++23 | doğru |
| a7db719c | cümle | Kendi sınıf türleriniz için hazır bir özelleştirme yoktur; böyle bir türü anahtar yapmanın yolları (`std::hash`'i özelleştirmek ya da kaba kendi karma türünüzü vermek) Cilt II Kısım 14.7'de anlatılıyor. | [unord.hash]/2, /4; test: iki derleyici, C++20 ve C++23: hash<P> kurulamıyor; Cilt II 14.7 iki yolu da veriyor | doğru |
| fab1dd94 | cümle | Varsayılan eşitlik karşılaştırıcısıyla kullanılacak bir sınıf türü için `==` de tanımlı olmalıdır (Kısım 14.5). | [comparisons.equal.to]/1 | doğru |
| e33ab5be | cümle | Bir tür için `<` anlamlı bir sıralama vermiyor ama `==` anlamlıysa sırasız birleşik kaplar uygun seçimdir. | Seçim öğüdü; karma fonksiyonu gereği bir önceki cümlelerde söylendi | uygun |
| 65ee42ee | cümle | **Elemanlar kovalara *(bucket)* dağıtılır; aynı karma değerini veren anahtarlar aynı kovaya düşer.** | [unord.req.general]/9 | doğru |
| 805a1253 | cümle | Eşdeğer olmayan anahtarlar da aynı kovaya düşebilir; buna **çakışma** *(collision)* denir. | [unord.req.general]/9; [hash.requirements] Tablo 37 (farklı değerlerin karması eşit olabilir) | doğru |
| d273c488 | cümle | Çakışma tamamen önlenemez. | [hash.requirements] Tablo 37 (yalnızca olasılığın çok küçük olması istenir); [unord.req.general]/1 (en kötü durum doğrusal) | doğru |
| 2b22418f | cümle | `bucket_count()` kova sayısını, `bucket(k)` `k` anahtarının bulunacağı kovanın indisini, `bucket_size(n)` `n`. kovadaki eleman sayısını verir. | [unord.req.general]/195, /202, /206 | doğru |
| 360f3b13 | cümle | `begin(n)` ve `end(n)` yalnızca `n`. kovanın elemanlarını dolaşan iteratörler döndürür. | [unord.req.general]/21 Not 4, /210, /214 | doğru |
| e4d4ab68 | cümle | `bucket_size(n)`, `begin(n)` ve `end(n)` için `n`, `bucket_count()`'tan küçük olmalıdır; kova sayısı sıfırken bu üç fonksiyon da `bucket(k)` de çağrılmamalıdır; bu koşullara uyulmazsa davranış tanımsızdır. | [unord.req.general]/201, /205, /209, /213; [structure.specifications]/3; LWG 1197 (kova sayısı sıfır olabilir) | doğru |
| 1eef950e | cümle | `load_factor()` **yük faktörünü** *(load factor)*, yani kova başına ortalama eleman sayısını verir (`float` türünden; kova sayısı sıfır değilken `static_cast<float>(size()) / bucket_count()` ile hesaplanabilir). | [unord.req.general]/224–225; test: iki derleyici, C++20 ve C++23: float ve formülle aynı değer | doğru |
| 35d2e2e5 | cümle | Kap, bu oranın `max_load_factor()`'ın değerini aşmaması için kova sayısını kendiliğinden artırır; bu değer, kopyalanarak ya da taşınarak kurulmayan bir kapta başta `1.0`'dır ve `max_load_factor(z)`'ye pozitif bir `z` verilerek değiştirilebilir (`z` kap için bir ipucudur). | [unord.req.general]/9, /63, /66, /228, /231; [unord.map.cnstr]/1, /3 (max_load_factor() 1.0); test: kopyada 2.0 korunuyor | doğru |
| 11a63ea1 | cümle | Kova sayısı, dolayısıyla yük faktörü, aramanın hızını etkileyen başlıca etkenlerden biridir. | [unord.req.general]/1, /9 (kova başına ortalama eleman sayısı sınırlı tutulur; aramanın ortalama ve en kötü karmaşıklığı /176) | doğru |
| f2748da2 | kod | 6 satır, ilki: `std::unordered_set<std::string> s(100);  // en az 100 kova` | test: iki derleyici, C++20 ve C++23: kova sayısı en az 100, "ece" kendi kovasında bulundu | uygun |
| 50b98205 | cümle | Kurucu işlevlere bir kova sayısı da verilebilir; kap en az o kadar kovayla kurulur. | [unord.req.general]/24, /30, /42; [unord.map.cnstr]/1, /3 | doğru |
| b57f61f6 | cümle | Kova sayısı verilmezse başlangıçtaki kova sayısı gerçeklemeye bağlıdır. | [unord.map.cnstr]/1, /3 ("implementation-defined"); öteki üç kapta aynı | doğru |
| 4ef33f23 | cümle | `rehash(n)` kova sayısını en az `n` ve en az `size() / max_load_factor()` yapar; `reserve(n)` kova sayısını, `n` eleman yük faktörünü `max_load_factor()`'ın üstüne çıkarmadan sığacak biçimde ayarlar. | [unord.req.general]/234, /236; LWG 2156 | doğru |
| d37c6d18 | cümle | Çok sayıda eleman ekleneceği önceden biliniyorsa `reserve`, eklemeler sırasında **kovaların yeniden düzenlenmesinin** *(rehashing)* tekrar tekrar yapılmasını önler. | [unord.req.general]/236, /240 | doğru |
| 4bce2a65 | cümle | **Kovaların yeniden düzenlenmesi bütün iteratörleri geçersiz kılar, elemanların sırasını ve bulundukları kovaları değiştirir, ama elemanlara referans ve göstericileri geçersiz kılmaz.** Kova sayısı ekleme sırasında kendiliğinden artabildiği için eleman ekleyen üye fonksiyonlar (`insert`, `emplace`, `[]`, `try_emplace`) bütün iteratörleri geçersiz kılabilir; referanslar ve göstericiler geçerli kalır. | [unord.req.general]/9, /239; [unord.map.elem]/1–2; N4861 [unord.req]/9, /14 aynı | doğru |
| 491792cc | cümle | Ekleme sonrasındaki eleman sayısı `max_load_factor()` ile ekleme öncesindeki `bucket_count()`'un çarpımını geçmiyorsa iteratörler de geçerli kalır. | [unord.req.general]/240 ((N+n) <= z * B) | doğru |
| 90dbdbef | cümle | `erase` yalnızca silinen elemanların iteratörlerini, referanslarını ve göstericilerini geçersiz kılar. | [unord.req.general]/239 | doğru |
| 73c5c2c2 | cümle | `rehash` ve `reserve` çağrısı kovaları yeniden düzenleyerek o ana kadar alınmış iteratörleri geçersiz kılabilir; `reserve(n)`'den sonra alınan iteratörler ise araya bir `rehash`, `reserve`, `max_load_factor(z)` ya da bu kaba yapılan bir `merge` çağrısı, kaba yapılan bir atama, `swap` ya da kabın başka bir kaba taşınması girmedikçe ve eleman sayısı `n`'yi aşmadıkça eklemelerde geçerli kalır: | [unord.req]/11, 14-15 (n4950 [unord.req.general]/145-149, 234-240): reserve(n), rehash(ceil(n / max_load_factor())) demektir ve N + n <= z * B iken ekleme iteratörleri geçersiz kılmaz; merge hedefin bütün iteratörlerini geçersiz kılar. Sayılan ara işlemler doğru. | doğru |
| 4951a20a | kod | 5 satır, ilki: `std::unordered_set<int> u;` | test: iki derleyici, C++20 ve C++23: kova sayısı değişmedi, it geçerli | uygun |
| 0003ce64 | cümle | `insert`, `emplace`, `find`, `count`, `contains`, `erase`, `extract`, `merge` ve `equal_range` Kısım 23.13'teki gibi, `std::unordered_map`'in `[]`, `at` ve `try_emplace` üye fonksiyonları Kısım 23.14'teki gibi çalışır; eşdeğerlik ve geçersizleşme kuralları yukarıdaki gibidir, ama Kısım 23.14'teki `std::multimap`'ten farklı olarak adında `multi` geçenlerde eklenen elemanın eşdeğer elemanlar arasındaki yeri ve `extract(k)`'nin eşdeğer elemanlardan hangisini çıkardığı belirtilmemiştir. | n4861 [unord.req]/11 ve n4950 [unord.req.general]: extract(k) eşdeğer bir elemanı çıkarır, ekleme yeri için kural yoktur. Sıralı kaplarda ise extract(k) ilkini çıkarır, insert eşdeğerlerin sonuna koyar ([associative.reqmts]). | doğru |
| d03669c7 | cümle | `merge`, hedef kaba ait bütün iteratörleri ve aktarılan elemanların iteratörlerini geçersiz kılar. | [unord.req.general]/148; N4861 Tablo 81 aynı | doğru |
| c3e0186b | cümle | `extract` yalnızca çıkarılan elemanın iteratörlerini geçersiz kılar; o elemana referans ve göstericiler geçerli kalır, ama eleman düğüm tutamacındayken bunlar üzerinden erişmek tanımsız davranıştır. | Giderildi: eksik kural hemen ardındaki cümlede söyleniyor. Cümlenin kendisi [unord.req]/16 (n4950 [unord.req.general]/241) ile uyuşuyor. | doğru |
| cc183cd8 | cümle | Eleman düğüm tutamacındayken alınan referans ve göstericiler ise eleman bir kaba eklenince geçersizleşir. | [unord.req]/16 (n4950 [unord.req.general]/241): düğüm tutamacındayken elde edilen referans ve göstericiler eleman başarıyla eklenince geçersizleşir. | doğru |
| 0accfc87 | cümle | Eşdeğer eleman yoksa `equal_range`'in döndürdüğü iki iteratör de `end()`'dir. | [unord.req.general]/189; test: iki derleyici, C++20 ve C++23 | doğru |
| 3c3cf03d | cümle | `lower_bound` ve `upper_bound` yoktur; `key_comp` yerine `hash_function()` karma fonksiyonunu, `key_eq()` eşitlik karşılaştırıcısını döndürür. | [unord.set.overview] özeti; [unord.req.general]/73, /76; test: iki derleyici, C++20 ve C++23: lower_bound ve key_comp reddedildi | doğru |
| c9868b5f | cümle | İteratörler en az ileri iteratör kategorisindedir; `rbegin` ve `rend` yoktur. | [unord.req.general]/238; özetlerde rbegin/rend yok; test: iki derleyici, C++20 ve C++23 | doğru |
| 2edf0368 | cümle | Adında `multi` geçenlerde eşdeğer anahtarlı elemanlar dolaşmada yan yana gelir. | [unord.req.general]/6 | doğru |
| 40796a32 | cümle | İki kap yalnızca `==` ve `!=` ile karşılaştırılır; `==` elemanların sırasına bakmaz, aynı elemanları aynı sayıda içeren iki kap eşittir. | [unord.req.general]/2, /237; [unord.set.syn], [unord.map.syn] (yalnızca operator==); test: iki derleyici, C++20 ve C++23: farklı sırada kurulan iki kap eşit, a < b reddedildi. /237'deki önkoşul (iki kapta aynı davranan ve == ile tutarlı eşitlik karşılaştırıcısı) varsayılan karşılaştırıcıda sağlanır | doğru |
| 36936f73 | atıf | Cilt I, Kısım 23.4 | 23.4 karma tablosunu ve karma fonksiyonunu tanıtıyor | uygun |
| 08d81ff6 | atıf | Cilt I, Kısım 23.13 | 23.13 eşdeğerlik ve anılan işlemler | uygun |
| d65f65c3 | atıf | Cilt I, Kısım 23.14 | 23.14 [], at, try_emplace ve multimap'e ekleme | uygun |
| 2a820fc1 | atıf | Cilt II, Kısım 14.7 | Cilt II 14.7 std::hash özelleştirmeyi ve kaba karma türü vermeyi anlatıyor | uygun |
| 1598a2ea | atıf | Cilt I, Kısım 14.5 | 14.5 karşılaştırma operatörleri | uygun |
| 9fcf1d7a | başlık | 23.15 Sırasız birleşik kaplar | Terimler (kova, çakışma, yük faktörü, eşitlik karşılaştırıcısı, kovaların yeniden düzenlenmesi) sözlükte ve İngilizcesiyle tanıtılmış | uygun |

## 23.16 Kap uyumlandırıcıları

`cilt-1-temel/kisim-23-stl/23-16-kap-uyumlandiricilari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| f5e90410 | cümle | **`std::stack`, `std::queue` ve `std::priority_queue`, bir kabı veri elemanı olarak tutan ve onun arayüzünü bir soyut veri yapısının arayüzüne indirgeyen sınıf şablonlarıdır (Kısım 23.4).** `std::stack` `<stack>`, diğer ikisi `<queue>` başlık dosyasındadır. | [container.adaptors.general]/1–2, [stack.defn], [queue.defn], [priqueue.overview]; başlıklar [stack.syn], [queue.syn]. N4950 aynı (flat_* eklenmiş, cümleyi etkilemiyor) | doğru |
| b0460f99 | cümle | Birinci şablon argümanı eleman türü, ikincisi altta kullanılan kabın türüdür. | [stack.defn], [queue.defn], [priqueue.overview]; T, Container::value_type ile aynı olmalı ([container.adaptors.general]/2, LWG 2566) | doğru |
| 007ef4fa | cümle | İkinci argüman verilmezse `std::stack<T>` ve `std::queue<T>` bir `std::deque<T>`, `std::priority_queue<T>` bir `std::vector<T>` kullanır. | [stack.defn], [queue.defn], [priqueue.overview] varsayılan argümanları; N4861 ve N4950 aynı | doğru |
| df870ae9 | cümle | Bu uyumlandırıcıların iteratörleri, `begin` ve `end` üye fonksiyonları yoktur; aralık tabanlı `for` ile dolaşılamazlar, elemanları algoritmalara bir aralık olarak verilemez. | [stack.defn], [queue.defn], [priqueue.overview] özetlerinde iteratör, begin, end yok (N4950 dahil); test: aralık tabanlı for iki derleyicide hata | doğru |
| ff81e4ed | cümle | Yalnızca arayüzün izin verdiği elemanlara erişilir. | Aynı özetler; kap yalnızca protected c ile tutuluyor (istisna bölüm sonunda anlatılıyor) | doğru |
| 80a3d857 | cümle | Bu üç uyumlandırıcıda da `pop` sildiği elemanı döndürmez. | [stack.defn], [queue.defn], [priqueue.members]: void pop() | doğru |
| b02d077a | cümle | Boş bir uyumlandırıcıda `top`, `front`, `back` ya da `pop` çağırmak tanımsız davranıştır. | top/front/back c.back()/c.front() çağırır (end() konumuna erişim), pop c.pop_back()/c.pop_front(): [sequence.reqmts] "a.empty() is false" ön koşulu; priority_queue::pop → pop_heap boş olmayan heap ister ([pop.heap]/2) | doğru |
| 6602a0bf | cümle | **`std::stack`'te son eklenen eleman ilk çıkarılır: son giren ilk çıkar *(last in, first out, LIFO)*.** | [stack.defn]: push → c.push_back, top → c.back, pop → c.pop_back | doğru |
| b018343c | cümle | Bu yüzden `std::stack` bir **yığın** *(stack)* olarak da adlandırılır. | Terim tanıtımı; sözlükte (Cilt I 23.16) | uygun |
| 0ef17b0d | cümle | `push` yığının tepesine eleman ekler, `emplace` elemanı tepede doğrudan oluşturur (Kısım 23.5), `top` ile tepedeki elemana erişilir (`const` olmayan bir `std::stack<int>`'te `int&` döndürür), `pop` tepedeki elemanı siler. | [stack.defn]: push, emplace → c.emplace_back, reference top(), pop; deque<int>::reference = int& ([deque.overview]); test: decltype(s.top()) int& | doğru |
| 82cef4e9 | cümle | Değere ihtiyaç varsa önce `top` ile okunur. | Öneri; pop void döndürür | uygun |
| e1582704 | cümle | `empty` ve `size` de vardır. | [stack.defn]: empty(), size() | doğru |
| f6b33368 | kod | 7 satır, ilki: `std::stack<int> s;` | Derlendi, iki derleyici ve iki standartta çıktı 2 1 0 | uygun |
| 3ed33aa4 | cümle | `top`, `push` ve `pop`, altta kullanılan kabın `back`, `push_back` ve `pop_back` üye fonksiyonlarını çağırır; bu üç fonksiyona sahip her sıralı kap kullanılabilir. | [stack]/1 ve [stack.defn] tanımları; N4950 [stack.general]/1 aynı | doğru |
| e42dcb25 | cümle | `std::vector`, `std::list` ve `std::deque` bunlardandır. | [stack]/1: "vector, list and deque can be used" | doğru |
| 27f8c478 | cümle | `std::stack` ve `std::queue`'nun kurucu işlevine altta kullanılan türden bir kap verilebilir; kap, uyumlandırıcının içine kopyalanır ya da taşınır (Kısım 13.7). | [stack.cons]/1–2, [queue.cons]/1–2 | doğru |
| e678b6d6 | cümle | Bu kurucu işlevler `explicit`'tir (Kısım 12.13); parametreleri ikinci şablon argümanı türünden bir referanstır. | [stack.defn], [queue.defn]: explicit stack(const Container&), explicit stack(Container&&); queue aynı. Bellek ayırıcı alan iki argümanlı biçimler bu cümlenin konusu değil | doğru |
| ad636325 | cümle | Şablon argümanları yazılmazsa ikisi de verilen kabın türünden çıkarılır (CTAD, Kısım 22.4): | [stack.defn], [queue.defn] deduction guide: stack(Container) -> stack<typename Container::value_type, Container>; test | doğru |
| bb7d3ce8 | kod | 7 satır, ilki: `std::deque<int> d{1, 2, 3};` | s1, s3, s4 geçerli; s2 ve s5 iki derleyicide C++20/23 ile hata; s4 türü doğrulandı | uygun |
| 5cc6fac5 | cümle | **`std::queue`'da ilk eklenen eleman ilk çıkarılır: ilk giren ilk çıkar *(first in, first out, FIFO)*.** | [queue.defn]: push → c.push_back, pop → c.pop_front, front → c.front | doğru |
| 18ba917e | cümle | `push` ve `emplace` sona ekler, `pop` baştaki elemanı siler; `front` ile baştaki, `back` ile sondaki elemana erişilir. | [queue.defn] | doğru |
| d235526d | cümle | `empty` ve `size` de vardır. | [queue.defn]: empty(), size() | doğru |
| 033ffbbf | cümle | `front`, `back`, `push_back` ve `pop_front` üye fonksiyonlarına sahip her sıralı kap kullanılabilir; `std::deque` ve `std::list` bunlardandır. | [queue.defn]/1: front, back, push_back, pop_front; "list and deque can be used" | doğru |
| 7dc5555f | cümle | `std::vector`'ün `pop_front` üye fonksiyonu olmadığı için `std::queue<int, std::vector<int>>`'te `pop` çağrısı sentaks hatasıdır. | [queue.defn]: pop() { c.pop_front(); }; [sequence.reqmts] pop_front yalnız deque, forward_list, list; test: çağrı iki derleyicide hata | doğru |
| a0024e4e | kod | 7 satır, ilki: `std::queue<std::string> q;` | Derlendi; çıktı "ali can" ve "ece" | uygun |
| 5f4c8c42 | cümle | **`std::priority_queue`'da `top` ölçüte göre en büyük elemanı verir, `pop` da o elemanı siler.** `push` ve `emplace` eleman ekler; `empty` ve `size` de vardır. | [priqueue.overview]: top → c.front(); [priqueue.members]; [alg.heap.operations]/1; empty, size özetinde | doğru |
| 01d61bd4 | cümle | Elemanlar eklenme sırasına göre değil önceliğe göre çıkar; eşdeğer elemanların çıkış sırası belirtilmemiştir. | [priqueue.members] push_heap/pop_heap ile tanımlı; [alg.heap.operations]/1 ve [pop.heap]/3 eşdeğer elemanların düzenini belirlemiyor, kararlılık güvencesi yok | doğru |
| 5f350fca | cümle | Üçüncü şablon argümanı ölçütün türüdür; varsayılanı `std::less<T>`'dir. | [priqueue.overview]: Compare = less<typename Container::value_type>; value_type T ile aynı ([container.adaptors.general]/2) | doğru |
| e29883a4 | cümle | Ölçüt, `std::set`'te olduğu gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13). | [priqueue.overview]/1, [priqueue.cons]/1 | doğru |
| 3f75f9db | cümle | Örneğin `std::greater<int>` verilirse `top` en küçük sayıyı verir. | top c.front(); greater ile heap en küçüğü başa koyar ([alg.heap.operations]/1); test: 1 | doğru |
| 42ed14a6 | cümle | Ölçüt türünü şablon argümanı olarak yazmak için ikinci şablon argümanı olan kap türü de yazılmalıdır (aşağıdaki `enk`). | Şablon parametre sırası T, Container, Compare ([priqueue.overview]) | doğru |
| 2082f364 | cümle | Rastgele erişimli iteratörleri ve `front`, `push_back`, `pop_back` üye fonksiyonları olan her sıralı kap kullanılabilir; `std::vector` ve `std::deque` bunlardandır. | [priqueue.overview]/1 | doğru |
| cfdee8a1 | cümle | `std::priority_queue<int>`'te `top` `const int&` döndürdüğü için tepedeki eleman onun üzerinden değiştirilemez. | [priqueue.overview]: const_reference top() const; yalnız const biçimi var; test: p.top() = 3 hata | doğru |
| ed6eafc0 | cümle | Mevcut bir kaptan kurarken `std::priority_queue`'nun kurucu işlevine önce ölçüt nesnesi, sonra kap verilir. | [priqueue.cons]/1: priority_queue(const Compare&, const Container&) ve Container&& biçimi; N4950 aynı (from_range eklemesi kabı kap olarak değil aralık olarak alır) | doğru |
| 7086cbad | cümle | Kap burada da kopyalanır ya da taşınır; elemanlarının önceden sıralı olması gerekmez. | [priqueue.cons]/2: kopyalanır/taşınır, sonra make_heap çağrılır | doğru |
| ab44cfaa | cümle | Kurucu işleve bir iteratör aralığı da verilebilir: | [priqueue.cons]/3–4; N4950 /3–6 (LWG 3529 yalnız kuruluş biçimini değiştirir) | doğru |
| 0ce5825f | kod | 10 satır, ilki: `std::vector<int> v{3, 1, 4, 1, 5};` | Derlendi; çıktı 5 1 ve 5 4 3 2 1 1 | uygun |
| 8347b84e | cümle | Aynı türden iki `std::stack` ya da iki `std::queue` nesnesi, altta kullanılan kap ilgili operatörü destekliyorsa `==`, `!=`, `<`, `<=`, `>`, `>=` ve `<=>` (Kısım 14.5) ile karşılaştırılabilir; karşılaştırmanın sonucu, altta kullanılan kapların aynı operatörle karşılaştırılmasının sonucudur. | [stack.ops]/1–7, [queue.ops]/1–7: x.c @ y.c; <=> three_way_comparable Container ister; N4950 aynı | doğru |
| d784f530 | cümle | `std::priority_queue` için karşılaştırma operatörleri yoktur. | [priqueue.overview]: "no equality is provided"; özetinde öteki operatörler de yok; test: a == b hata | doğru |
| 92b8c5c8 | cümle | **Bu üç uyumlandırıcıda altta kullanılan kap, `c` adlı `protected` veri elemanıdır** (`std::priority_queue`'da ölçüt de `comp` adlı `protected` veri elemanıdır). | [stack.defn], [queue.defn], [priqueue.overview]: protected Container c; Compare comp | doğru |
| e6525bf3 | cümle | Bunlardan `public` kalıtımla türetilen bir sınıf `c`'ye erişebilir ve arayüze yeni fonksiyonlar ekleyebilir (Kısım 12.3, 17.2): | [class.access]/1, [class.access.base]/1; test | doğru |
| 8d79148e | kod | 4 satır, ilki: `class Yigin : public std::stack<int> {` | Derlendi ve çalıştı; stack<int> bağımlı olmayan taban, c nitelenmeden bulunur | uygun |
| 0e9613b4 | cümle | `std::priority_queue`'dan türemiş bir sınıf `c`'ye doğrudan eleman ekler, siler, elemanları değiştirir ya da `comp`'u değiştirirse `push`, `emplace` ve `pop`'un koruduğu düzen bozulabilir. | [priqueue.members]: üyeler heap düzenini comp ile korur; c ve comp doğrudan değiştirilebilir | doğru |
| ac22d852 | cümle | Düzen bozulursa `top` en büyük elemanı vermeyebilir ve sonraki `push`, `emplace` ya da `pop` çağrısı tanımsız davranıştır. | [push.heap]/2 ([first, last-1) geçerli heap), [pop.heap]/2 (geçerli heap) ön koşulları; push, emplace, pop "as if by" bunları çağırır ([priqueue.members]) | doğru |
| b41f8655 | atıf | Cilt I, Kısım 23.4 | 23.4 "Kap uyumlandırıcıları" alt başlığı konuyu tanıtıyor | uygun |
| eaa9044b | atıf | Cilt I, Kısım 23.5 | 23.5 emplace ailesini anlatıyor | uygun |
| 89f18e88 | atıf | Cilt I, Kısım 13.7 | 13.7 taşımayı anlatıyor | uygun |
| cb121e50 | atıf | Cilt I, Kısım 12.13 | 12.13 explicit kurucu işlevi anlatıyor | uygun |
| 40b3de5d | atıf | Cilt I, Kısım 22.4 | 22.4 CTAD'ı tanıtıyor | uygun |
| fad8315e | atıf | Cilt I, Kısım 23.13 | 23.13 katı zayıf sıralamayı anlatıyor | uygun |
| 26804b7c | atıf | Cilt I, Kısım 14.5 | 14.5 <=> operatörünü tanıtıyor | uygun |
| 40eed5d1 | atıf | Cilt I, Kısım 12.3 | 12.3 protected öğelere türemiş sınıfın eriştiğini söylüyor | uygun |
| c3bd229a | atıf | Cilt I, Kısım 17.2 | 17.2 public kalıtımın yazımını anlatıyor | uygun |
| 324c7f4e | başlık | 23.16 Kap uyumlandırıcıları | yığın, LIFO, FIFO ilk geçişte İngilizcesiyle; sözlükte 23.16 | uygun |

## 23.17 Kapların tür üyeleri

`cilt-1-temel/kisim-23-stl/23-17-kaplarin-tur-uyeleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 91f60bdc | cümle | **Her standart kap, arayüzünde kullandığı türlere standart isimler veren tür üyeleri tanımlar (Kısım 12.18).** Bir tür üyesi, kabın türüyle nitelenerek kullanılır: `std::vector<int>::size_type`. | [container.req] tablosu (N4950 [container.reqmts]/2–9) ve kapların özetleri | doğru |
| cd6e6910 | cümle | Kaplar sınıf şablonu olduğu için bu türler şablon argümanlarına ve gerçeklemeye göre değişebilir; bir tür üyesi ise bulunduğu her kapta aynı isimle anılır. | [container.requirements]; özetlerde size_type, iterator vb. implementation-defined | doğru |
| f105562a | cümle | Kısım 23.4'teki sıralı kapların, birleşik kapların ve sırasız birleşik kapların hepsinde bulunan tür üyeleri şunlardır: | 13 kabın N4861 ve N4950 özetleri betikle tarandı: dokuz tür üyesi hepsinde var (pointer, const_pointer dahil) | doğru |
| 3ad98a6e | tablo | Tür üyesi: `value_type`; Anlamı: Elemanların türü | [container.req] tablosu; N4950 [container.reqmts]/2 | doğru |
| 2355d65f | tablo | Tür üyesi: `reference`; Anlamı: Elemana referans türü; `std::vector<int>`'te `int&`; `std::vector<bool>`'da bir vekil nesne türü (Kısım 23.3) | [vector.overview]: reference = value_type&; [vector.bool]: reference bir sınıftır. | doğru |
| 25932afa | tablo | Tür üyesi: `const_reference`; Anlamı: Elemana `const` referans türü; `std::vector<int>`'te `const int&`; `std::vector<bool>`'da `bool` | [vector.overview]: const_reference = const value_type&; [vector.bool]: const_reference = bool (n4861, n4950). | doğru |
| 0fd7c5ab | tablo | Tür üyesi: `pointer`, `const_pointer`; Anlamı: Elemana gösterici türleri | Kapların özetleri: allocator_traits<Allocator>::pointer / const_pointer; array'de T*, const T* ([array.overview]) | doğru |
| 9d0ac144 | tablo | Tür üyesi: `iterator`, `const_iterator`; Anlamı: Kabın iteratör türleri (Kısım 23.2) | [container.req]; N4950 [container.reqmts]/6–7 | doğru |
| 3570c4ee | tablo | Tür üyesi: `difference_type`; Anlamı: İki iteratörün farkının türü; işaretli bir tamsayı türü | [container.req]: signed integer type; N4950 [container.reqmts]/8 | doğru |
| 1334e76c | tablo | Tür üyesi: `size_type`; Anlamı: Eleman sayısının türü; işaretsiz bir tamsayı türü | [container.req]: unsigned integer type; N4950 [container.reqmts]/9 | doğru |
| dca60218 | cümle | `size_type`, `size` üye fonksiyonu olan kaplarda `size`'ın geri dönüş türüdür; `std::vector`, `std::deque` ve `std::array`'de `operator[]` ile `at` üye fonksiyonlarının indis parametresi de bu türdendir. | [container.requirements.general] (n4950 [container.reqmts]/52): size() size_type döndürür. vector, deque ve array özetlerinde operator[] ve at size_type alır. | doğru |
| eedfea6f | cümle | Hangi tamsayı türü olduğu kaba ve gerçeklemeye bağlıdır; standart, işaretsiz bir tamsayı türü olmasını ve `difference_type`'ın negatif olmayan her değerini gösterebilmesini ister. | [container.req] size_type satırı; özetlerde implementation-defined, array'de size_t ([array.overview]); N4950 [container.reqmts]/9 aynı | doğru |
| a4b2e3f7 | cümle | `difference_type`, kabın iteratörlerinin fark türüyle aynıdır. | [container.req]: "identical to the difference type of X::iterator and X::const_iterator" | doğru |
| 6ec2c57b | kod | 5 satır, ilki: `std::vector<int> v{10, 20, 30};` | Derlendi; 10 20 30, n 3 | uygun |
| 7d685d60 | cümle | `const` olmayan bir kapta `begin`'in döndürdüğü `iterator`, `const_iterator`'a dönüşür; `cbegin` ve `cend` doğrudan `const_iterator` döndürür (Kısım 23.2). | [container.req]: iterator, const_iterator'a dönüşür; a.begin(), a.cbegin(), a.cend() satırları | doğru |
| ecc641a0 | cümle | Bir kabın eleman sayısını ya da indisini tutan değişkenin türü açıkça yazılacaksa, `int` ya da `unsigned` gibi tahmin edilen bir tür yerine kabın tür üyesi (ör. `std::vector<int>::size_type`) kullanılır. | Yazım önerisi; size'ın dönüş türünün size_type olmasıyla tutarlı. | uygun |
| b425cbcd | cümle | `auto` ile bildirilen değişkenin türü ilk değer veren ifadeden çıkarılır: `auto m = v.size();` bildiriminde `m`'nin türü, `size`'ın geri dönüş türü olan `std::vector<int>::size_type`'tır. | [dcl.type.auto.deduct]; size() dönüş türü size_type ([vector.overview]) | doğru |
| b4461df3 | cümle | Kabın türü bir tür eş ismiyle verilirse, kap, eleman türü `double` kalan ve örnekteki bütün işlemleri (ilk değer listesi, `size`, `operator[]`) destekleyen başka bir kapla (ör. `std::vector<double>`) değiştirildiğinde yalnızca eş ismin bildirimi değişir: | Koşullu anlatım; örnekteki işlemler vector'de de var ([sequence.reqmts]) | uygun |
| 8556722b | kod | 6 satır, ilki: `using Kap = std::deque<double>;` | Derlendi; çıktı 4 | uygun |
| 12bdaeac | cümle | Aşağıdaki tür üyeleri, Kısım 23.4'teki sıralı kapların, birleşik kapların ve sırasız birleşik kapların yalnızca bazılarında vardır: | Özetlerin taranması: listelenen üyeler kapların yalnızca bir bölümünde var | doğru |
| d2404b6e | cümle | `reverse_iterator` ve `const_reverse_iterator` (ters iteratörler, Kısım 23.2), iteratörleri çift yönlü ya da rastgele erişimli olan kaplarda vardır; `std::forward_list` ve sırasız birleşik kaplarda yoktur. | [container.requirements.general]/10 ve [tab:container.rev.req]; N4950 [container.rev.reqmts]; forward_list ve sırasız kapların özetlerinde yok | doğru |
| d2ee1699 | cümle | `allocator_type`, kabın kullandığı bellek ayırıcının türüdür (Kısım 23.8); `std::array`'de yoktur. | Özetler: array dışındaki 12 kapta allocator_type var, array'de yok (N4861, N4950) | doğru |
| 0bb516c3 | cümle | Birleşik kaplarda ve sırasız birleşik kaplarda `key_type` (anahtar türü) ve `node_type` (düğüm tutamacının türü, Kısım 23.13) vardır. | [associative.reqmts], [unord.req] ve sekiz kabın özetleri: key_type, node_type | doğru |
| b6a0eaa5 | cümle | `std::set`, `std::multiset`, `std::unordered_set` ve `std::unordered_multiset`'te `value_type` anahtar türüdür; `std::map`, `std::multimap`, `std::unordered_map` ve `std::unordered_multimap`'te ise ayrıca `mapped_type` (değer türü, Kısım 23.14) vardır ve `value_type` `std::pair<const key_type, mapped_type>`'dir. | set, multiset, unordered_(multi)set özetlerinde value_type = Key; map ailesinde mapped_type = T, value_type = pair<const Key, T> | doğru |
| 7b628b6d | cümle | Birleşik kaplarda `key_compare` (ölçütün türü) ve `value_compare` (elemanları karşılaştıran tür; `std::set` ve `std::multiset`'te `key_compare` ile aynıdır, `std::map` ve `std::multimap`'te elemanları anahtarlarına göre karşılaştırır) vardır. | [associative.reqmts] key_compare, value_compare satırları (N4950 [associative.reqmts.general]); set/multiset'te value_compare = Compare, map/multimap'te içsel sınıf | doğru |
| fb9a0267 | cümle | Sırasız birleşik kaplarda `hasher` (karma fonksiyonunun türü), `key_equal` (eşitlik karşılaştırıcısının türü), `local_iterator` ve `const_local_iterator` (`begin(n)` ile `end(n)`'in döndürdüğü, tek bir kovayı dolaşan iteratör türleri) vardır (Kısım 23.15). | [unord.req]: hasher, key_equal, local_iterator, const_local_iterator; b.begin(n), b.end(n) dönüş türleri | doğru |
| d7c21e82 | cümle | Kap uyumlandırıcılarından `std::stack`, `std::queue` ve `std::priority_queue`'da (Kısım 23.16) `value_type`, `reference`, `const_reference`, `size_type` ve altta kullanılan kabın türü olan `container_type` vardır; iteratör türleri yoktur. | [stack.defn], [queue.defn], [priqueue.overview]; iteratör türü bildirilmemiş; test | doğru |
| 39a1bce5 | cümle | `std::priority_queue`'da ölçütün türü `value_compare`'dir. | [priqueue.overview]: using value_compare = Compare (LWG 2684) | doğru |
| 6c28033b | cümle | `std::string` de bir kaptır ve tablodaki tür üyelerine sahiptir; `std::string::size_type`, yazının uzunluğunun ve karakter indislerinin türüdür. | [basic.string]/2-3: basic_string bitişik bir kaptır ve tablodaki dokuz tür üyesinin hepsini tanımlar; size, operator[] ve at size_type kullanır. Sınandı. | doğru |
| ceb74173 | cümle | **Aşağıdaki örnekteki gibi, fonksiyon bloğunda türü bir şablon parametresinin tür üyesi olan bir değişken bildirilirken tür üyesinin isminin (ör. `C::value_type`) başına `typename` yazılır.** Aşağıdaki fonksiyon şablonu, dolaşılabilen ve elemanları `+=` ile toplanabilen bir kabın (ör. `std::vector<int>`, `std::list<double>`) elemanlarını toplar; toplamın türü kabın `value_type`'ıdır; fonksiyonun geri dönüş türü de `return` deyiminden bu tür olarak çıkarılır (Kısım 4.6): | N4861 [temp.res]/2, /5 (blok kapsamındaki bildirim, typename'siz yazılabilen bağlamlar listesinde yok); N4950 [temp.res.general]/4 aynı. Dönüş türü [dcl.spec.auto] | doğru |
| ebc16958 | kod | 8 satır, ilki: `template<typename C>` | Derlendi; 6 (int) ve 2 (double) | uygun |
| d527409b | cümle | Şablon parametresine bağımlı olan `C::value_type` gibi isimlere **bağımlı isim** *(dependent name)* denir; derleyici, şablonun tanımında bu ismin bir tür olduğunu bilemez. | [temp.dep], N4950 [temp.dep.type]/5.2 (bağımlı nitelenmiş isim); [temp.res]/2: tür olmadığı varsayılır | doğru |
| 4d9cb933 | cümle | Fonksiyon bloğundaki bu bildirimde başına `typename` yazılmazsa sentaks hatası olur. | N4861 [temp.res]/2, /5; N4950 [temp.res.general]/4–5; test: iki derleyici, iki standartta hata | doğru |
| 13679b88 | cümle | Hangi bağlamlarda `typename` gerektiği Cilt II Kısım 4.9'da anlatılır. | Atıf doğru; Cilt II 4.9 gerekli ve gerekmeyen bağlamları anlatıyor | uygun |
| cd61dafa | cümle | `topla(std::vector<int>{1, 2, 3})` çağrısı `int` türünden 6, `topla(std::list<double>{0.5, 1.5})` çağrısı `double` türünden 2 değerini döndürür. | Test: is_same ile int ve double, değerler 6 ve 2 | doğru |
| 3b85c4ec | cümle | **Aritmetik işlemlerde ve `<`, `==` gibi karşılaştırmalarda `int` ile `unsigned` ya da ondan küçük olmayan bir işaretsiz tür bir araya gelirse `int` operand önce o işaretsiz türe dönüştürülür;** negatif bir değer bu dönüşümde büyük bir pozitif değer olur. | N4861 [expr.arith.conv]/1.5.3, N4950 /1.3.3.1; [expr.rel], [expr.eq]; [conv.integral]/3 (modulo 2^N) | doğru |
| 0675e61b | cümle | `size_type` işaretsiz olduğu için kapların boyutuyla yapılan hesaplarda bu tuzağa sık düşülür. | Değerlendirme; öncülü doğru | uygun |
| 548f8777 | cümle | İşaretsiz bir türde yapılan işlemin sonucu da negatif olamaz: boş bir vektörde `v.size() - 1` negatif değil, çok büyük bir sayıdır; `size_type` türünden bir `i` için de `i >= 0` her zaman doğrudur. | [basic.fundamental]/2 (modulo 2^N aritmetik); int'e yükseltilen küçük türler önceki cümlede kapsam dışı; test: size()-1 = 18446744073709551615 | doğru |
| dd06a421 | cümle | C++20'de eklenen **`std::ssize(c)`, `c.size()` değerini işaretli bir tamsayı olarak döndürür.** | N4861 [iterator.range]/18; N4659 [iterator.range]'de yok | doğru |
| f5252e81 | cümle | `<iterator>` başlık dosyasındadır; `<vector>`, `<string>` gibi kap başlıkları da onu sağlar. | [iterator.range]/1: <iterator> ve <vector>, <string> … listesi; N4950 aynı | doğru |
| a20dea6f | cümle | C dizilerine de uygulanabilir. | [iterator.range]/19: ssize(const T (&)[N]) | doğru |
| 72cf0c27 | cümle | Döndürdüğü tür `std::ptrdiff_t`'nin bütün değerlerini tutabilir. | [iterator.range]/18: common_type_t<ptrdiff_t, make_signed_t<...>>; dizide ptrdiff_t | doğru |
| 09cc9d01 | cümle | Geriye doğru sayan bir döngü böylece boş kapta da doğru çalışır: | ssize 0 iken başlangıç -1, koşul yanlış; test: boş kapta döngü çalışmadı | doğru |
| e61da7cb | kod | 3 satır, ilki: `std::vector<int> v{10, 20, 30};` | Derlendi; 30 20 10 | uygun |
| 45b58060 | cümle | İşaretli ve işaretsiz iki tamsayıyı matematiksel değerlerine göre karşılaştırmak için `<utility>`'deki fonksiyon şablonları kullanılır (C++20): `std::cmp_equal`, `std::cmp_not_equal`, `std::cmp_less`, `std::cmp_greater`, `std::cmp_less_equal` ve `std::cmp_greater_equal`. | N4861 [utility.intcmp]/1–8; N4659 [utility]'de yok | doğru |
| d25f6368 | cümle | `std::in_range<T>(x)` ise `x`'in değerinin `T` türüne sığıp sığmadığını söyler: | [utility.intcmp]/9–10 | doğru |
| 81af311c | kod | 4 satır, ilki: `std::cout << (-1 < 2u) << '\n';                    // 0: -1, unsigned'a dönüştürülür` | Derlendi; 0, 1, 0 | uygun |
| f35a1eb6 | cümle | Bu fonksiyonlar yalnızca işaretli ve işaretsiz tamsayı türleriyle çağrılabilir; `bool`, `char` ya da `char8_t` gibi türlerden bir argüman sentaks hatasıdır; `std::in_range<T>`'deki `T` için de aynı koşul geçerlidir. | [utility.intcmp]/1, /4, /9 (Mandates) ve /11 notu; N4950 aynı; test: char, bool, char8_t ve in_range<char>, in_range<bool> hata | doğru |
| 02c24aa1 | atıf | Cilt I, Kısım 23.3 | 23.3 std::vector<bool>'un vekil nesnesini tanıtıyor. | uygun |
| fb65868b | atıf | Cilt I, Kısım 23.2 | 23.2 const_iterator, cbegin ve ters iteratörleri anlatıyor | uygun |
| 87605b1f | atıf | Cilt I, Kısım 12.18 | 12.18 içsel tür / tür üyesi | uygun |
| 2877c70e | atıf | Cilt I, Kısım 23.4 | 23.4 üç kap grubunu sayıyor | uygun |
| cd70e375 | atıf | Cilt I, Kısım 23.8 | 23.8 bellek ayırıcıyı tanıtıyor | uygun |
| 70f06597 | atıf | Cilt I, Kısım 23.13 | 23.13 düğüm tutamacını ve node_type'ı anlatıyor | uygun |
| e0354880 | atıf | Cilt I, Kısım 23.14 | 23.14 mapped_type'ı anlatıyor | uygun |
| a740f416 | atıf | Cilt I, Kısım 23.15 | 23.15 karma fonksiyonu, eşitlik karşılaştırıcısı ve begin(n)/end(n)'i anlatıyor | uygun |
| 8ebb5457 | atıf | Cilt I, Kısım 23.16 | 23.16 kap uyumlandırıcıları | uygun |
| 377f89ef | atıf | Cilt I, Kısım 4.6 | 4.6 geri dönüş türünün return deyiminden çıkarılmasını anlatıyor | uygun |
| c2da89ca | atıf | Cilt II, Kısım 4.9 | Cilt II 4.9 typename gereken bağlamları anlatıyor | uygun |
| 61e0ae33 | başlık | 23.17 Kapların tür üyeleri; tablo: Tür üyesi / Anlamı; `std::ssize`, `std::cmp_less` ve `std::in_range` | bağımlı isim ilk geçişte İngilizcesiyle; sözlükte 23.17 | uygun |

## 23.18 Salt okuyan algoritmalar

`cilt-1-temel/kisim-23-stl/23-18-salt-okuyan-algoritmalar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ca751f02 | cümle | **Salt okuyan algoritmalar bir aralıktaki elemanları arar, sayar, sınar ya da karşılaştırır; aralığa kendileri değer yazmaz.** Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır. | [alg.nonmodifying], [alg.lex.comparison], [alg.min.max], [alg.clamp]: Effects/Returns yazma içermiyor; hepsi [algorithm.syn]'de | doğru |
| c091def2 | cümle | Aralık, Kısım 23.7'deki gibi bir iteratör çiftiyle verilir. | Hatırlatma; std::min, std::max, std::clamp aralık almaz, sonraki cümle "aralık alan" diye ayırıyor | uygun |
| ac2a9265 | cümle | Bu alt bölümdeki aralık alan algoritmalar, iteratör veren her kapla ve diziyle (`std::begin(a)`, `std::end(a)`) çalışır; başka algoritmalar daha güçlü bir iteratör kategorisi isteyebilir (Kısım 23.2). | Şablon parametreleri InputIterator ya da (min_element ailesi) ForwardIterator; kap iteratörleri en az ileri ([container.req]); diziye gösterici rastgele erişimli | doğru |
| 14befb66 | cümle | İsmi `_if` ile biten algoritmalar bir **yüklem** *(predicate)* alır: bir eleman verildiğinde sonucu `bool`'a dönüşen bir çağrılabilir. | [algorithms.requirements]/6–7; N4950 /5–6 (sonuç boolean-testable olmalı, sadeleştirme yanıltmıyor) | doğru |
| 6c781ade | cümle | `std::find_if` ve `std::count_if`, `std::find` ile `std::count`'un aradığı değer yerine bir yüklem alır. | [alg.find]/1, [alg.count]/1 | doğru |
| 2007347b | cümle | Yüklem bir fonksiyon ya da bir lambda ifadesi (Kısım 24) olabilir. | "Olabilir" diyor; fonksiyon nesnesi türleri dışlanmıyor ([function.objects]) | uygun |
| 99edbdcd | cümle | Yüklem elemanı değiştirmemeli ve aldığı eleman üzerinden `const` olmayan bir fonksiyon çağırmamalıdır. | [algorithms.requirements]/7: "shall not apply any non-constant function through the dereferenced iterator"; N4950 /6 "through its argument" (LWG 3031) | doğru |
| 1dfe51b0 | cümle | **`std::find` aranan değere eşit ilk elemanı, `std::find_if` yüklemi sağlayan ilk elemanı gösteren iteratörü döndürür; böyle bir eleman yoksa aralığın sonunu (`last`) döndürür.** `std::count` aranan değere eşit, `std::count_if` yüklemi sağlayan elemanların sayısını döndürür; sayının türü iteratörün `difference_type`'ıdır (Kısım 23.17). | [alg.find]/1–2, [alg.count] bildirimi (iterator_traits<InputIterator>::difference_type) ve /1–2; N4950 aynı | doğru |
| 4202ff3b | kod | 7 satır, ilki: `std::vector<int> v{3, 8, 5, 8, 2};` | Derlendi, yorumlar assert ile doğrulandı | uygun |
| 4356f165 | cümle | `std::find` elemanları baştan başlayarak tek tek aranan değerle `==` ile karşılaştırır. | [alg.find]/1.1 (*i == value), /2 ilk eşleşme, /3 en fazla last - first karşılaştırma | doğru |
| fb8efc08 | cümle | Aranan değere eşit son eleman, ters iteratörlerle bulunabilir (Kısım 23.2). | [reverse.iterators]; 23.2'deki örnek; test: v[3] bulundu | doğru |
| d8b4bb40 | cümle | Birleşik kaplarda kabın `find` üye fonksiyonu ölçüte göre arar ve elemanları tek tek dolaşmaz (Kısım 23.13). | [associative.reqmts] b.find(k): eşdeğer anahtar, logaritmik | doğru |
| 7b63ffbe | cümle | **`std::all_of` bütün elemanlar yüklemi sağlıyorsa, `std::any_of` en az bir eleman sağlıyorsa, `std::none_of` hiçbir eleman sağlamıyorsa `true` döndürür.** Boş aralıkta `std::all_of` ve `std::none_of` `true`, `std::any_of` `false` döndürür: sağlamayan eleman da sağlayan eleman da yoktur. | [alg.all.of]/2, [alg.any.of]/2, [alg.none.of]/2; boş aralık test edildi | doğru |
| fa926b13 | kod | 9 satır, ilki: `int a[]{2, 4, 7};` | Derlendi, altı sonuç assert ile doğrulandı | uygun |
| cf8ec1a2 | cümle | **`std::for_each`, aldığı çağrılabiliri aralıktaki her elemana baştan sona sırayla uygular ve çağrılabiliri döndürür.** Çağrılabilirin geri dönüş değeri kullanılmaz. | [alg.foreach]/2 (first'ten last - 1'e), /3 (Returns: f), /5; çalıştırma ilkesi alan biçim Cilt I'in konusu değil | doğru |
| 96995f27 | cümle | Standart, `std::for_each`'i değiştirmeyen işlemler *(non-modifying sequence operations)* arasında sayar; ama iteratör elemanı değiştirmeye izin veriyorsa, çağrılabilir elemanı referansla alıp değiştirebilir: | [alg.foreach] [alg.nonmodifying] altında; /2 notu: değiştirilebilir iteratörde const olmayan işlem uygulanabilir | doğru |
| 815518ab | kod | 2 satır, ilki: `std::vector<int> w{1, 2, 3};` | Derlendi; 10 20 30 | uygun |
| 88c7bcda | cümle | **`std::lexicographical_compare`, birinci aralık sözlük sırasına göre ikinciden küçükse `true` döndürür.** Eleman sayıları aynı ve karşılıklı elemanlar eşdeğerse iki aralık da ötekinden küçük değildir. | [alg.lex.comparison]/1, /3 | doğru |
| 5824900a | cümle | Biri ötekinin baş kısmıysa kısa olan küçüktür; öyle değilse sonucu, eşdeğer olmayan ilk karşılıklı eleman çifti belirler. | [alg.lex.comparison]/3 | doğru |
| 246aaab1 | cümle | Boş aralık, boş olmayan her aralıktan küçüktür. | [alg.lex.comparison]/5 notu | doğru |
| 4ecbde97 | cümle | `std::lexicographical_compare` da son argüman olarak bir ölçüt alabilir. | [alg.lex.comparison] Compare alan bildirim | doğru |
| 4c3f8e29 | cümle | Kısım 23.8'deki vektör karşılaştırması da sözlük sırasıyla yapılır; ama vektörlerin karşılaştırma operatörleri aynı türden iki vektör ister, algoritma ise farklı kapların aralıklarını karşılaştırabilir: | [container.opt] / N4950 [container.opt.reqmts]; [vector.syn] operatörleri aynı vector<T, Allocator> alır; algoritmada InputIterator1 ve InputIterator2 ayrı | doğru |
| a1dac22a | kod | 5 satır, ilki: `std::vector<int> x{1, 2, 3, 4};` | Derlendi, iki sonuç da true | uygun |
| 829c751c | cümle | **`std::min_element` en küçük, `std::max_element` en büyük elemanı gösteren iteratörü döndürür; `std::minmax_element` ikisini bir `std::pair` içinde döndürür.** Aralık boşsa `std::min_element` ve `std::max_element` `last`'i döndürür. | [alg.min.max]/26, /29 (Returns last if first == last), /31 (pair) | doğru |
| 2906d736 | cümle | `std::minmax_element` ise ikisi de `last` olan bir çift döndürür. | [alg.min.max]/31: {first, first}; boş aralıkta first == last; test | doğru |
| 6f36daf8 | cümle | En küçük ya da en büyük değere eşdeğer birden çok eleman varsa `std::min_element` ve `std::max_element` bunların ilkini gösterir; `std::minmax_element` ise en küçüklerin ilkini, en büyüklerin sonuncusunu gösterir. | [alg.min.max]/26, /29 (ilk iteratör), /31 ve dipnotu (en büyüklerin sonuncusu) | doğru |
| c19012d6 | cümle | Karşılaştırma varsayılan olarak `<` ile yapılır; son argüman olarak bir ölçüt verilebilir. | [alg.sorting]/1, /3; [alg.min.max]/25, /28 (less{}) | doğru |
| ce2aad17 | cümle | Bu alt bölümde ölçüt alan her fonksiyonda ölçüt, `std::set`'teki gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13). | [alg.sorting]/3: ikili arama dışındaki algoritmalarda comp katı zayıf sıralama; ölçüt alanların hepsi [alg.sorting] altında; N4950 [alg.sorting.general] aynı | doğru |
| 7bd2848c | cümle | Ölçüt algoritmaya bir nesne olarak geçilir; örneğin `std::greater<int>{}` ile `std::max_element` en küçük elemanı gösterir. | [alg.min.max]/29; test: greater ile s[2] | doğru |
| 68ed0f57 | kod | 5 satır, ilki: `std::vector<int> s{4, 9, 1, 9, 1};` | Derlendi, konumlar assert ile doğrulandı (2, 1, 2 ve 3, 2) | uygun |
| 508038e5 | cümle | `std::minmax_element`'in sonucu burada yapısal bağlamayla (Kısım 4.7) iki iteratöre ayrılıyor: çiftin `first` üyesi en küçük, `second` üyesi en büyük elemanı gösterir; `k` ve `b` bu sırayla bağlanır. | [pair.astuple]: get<0> first, get<1> second; [dcl.struct.bind]; [alg.min.max]/31 {m, M} | doğru |
| 64583f9e | cümle | **`std::min` ve `std::max` iki değerden küçüğüne ve büyüğüne `const` referans döndürür; değerler eşdeğerse birinci argümanı döndürür.** | [alg.min.max]/2–3, /10–11: const T& döner, eşdeğerlikte birinci argüman; N4950 /3, /11 | doğru |
| 657a01bb | kod | 3 satır, ilki: `int i = 10, j = 10;` | Derlendi; r i'ye bağlandı, 11 | uygun |
| 07356f30 | cümle | Değerler bir ilk değer listesiyle verilirse en küçük ya da en büyük değerin bir kopyası döndürülür: `std::min({3, 7, 5})` 3, `std::max({3, 7, 5})` 7. | [alg.min.max] T min(initializer_list<T>), T max(initializer_list<T>); test: dönüş türü int, 3 ve 7 | doğru |
| 22982ba9 | cümle | En küçük ya da en büyük değere eşdeğer birden çok değer varsa en soldakinin kopyası döndürülür. | [alg.min.max]/7, /15 (leftmost) | doğru |
| 8f4922e7 | cümle | Liste boş olmamalıdır; boşsa davranış tanımsızdır. | [alg.min.max]/5, /13 ön koşulu; [res.on.expects]/1 (N4861), [structure.specifications]/3.3 (N4950) | doğru |
| 7532ad61 | cümle | İki biçimde de son argüman olarak bir ölçüt verilebilir. | [alg.min.max] Compare alan bildirimler | doğru |
| 69beae1e | cümle | **`std::clamp(v, lo, hi)`, `v` `lo`'dan küçükse `lo`'yu, `hi` `v`'den küçükse `hi`'yi, öyle değilse `v`'yi döndürür (C++17).** `hi`'nin `lo`'dan küçük olmaması gerekir; bu koşul sağlanmazsa davranış tanımsızdır. | [alg.clamp]/2–3; [res.on.expects]/1 (N4861), [structure.specifications]/3.3 (N4950); N4659'da var, N4140'ta yok | doğru |
| e6819b69 | cümle | `std::clamp(0, 5, 45)` 5, `std::clamp(31, 5, 45)` 31, `std::clamp(100, 5, 45)` 45 döndürür. | [alg.clamp]/3; test | doğru |
| c26c8c45 | cümle | İki değer alan `std::min` ve `std::max` gibi `std::clamp` da `const` referans döndürür ve bir ölçüt alabilir; ölçüt verilirse karşılaştırmalar da bu koşul da (`hi`'nin `lo`'dan küçük olmaması) o ölçüte göre anlaşılır. | [alg.clamp] bildirimleri ve /2–3 (koşul comp ile yazılı) | doğru |
| 60706de7 | cümle | Argümanlardan biri geçici bir nesneyse (`std::max(i, 20)`, `std::clamp(0, 5, 45)`) sonucu referansa bağlamayın: geçici nesne tam ifadenin sonunda yok olur; referans döndüren bir çağrı aracılığıyla yapılan bağlanma ömrü uzatmaz (Kısım 8.3). | [class.temporary]/6.9 (N4861, N4950); [alg.min.max], [alg.clamp] const T& döndürür | doğru |
| e95c52cc | cümle | Ona bağlanan referans *dangling reference* olur ve kullanımı tanımsız davranıştır. | [class.temporary]/6.9, [basic.life]/7; "ona" geçici nesneyi gösteriyor | doğru |
| df34fbb6 | cümle | Sonucu bir değişkene kopyalayın: `int c = std::clamp(0, 5, 45);` | Öneri; test: c == 5 | uygun |
| d616b4c1 | atıf | Cilt I, Kısım 23.7 | 23.7 iteratör çiftiyle verilen aralığı anlatıyor | uygun |
| a338aa02 | atıf | Cilt I, Kısım 23.2 | 23.2 kategorileri ve ters iteratörle son elemanı bulmayı anlatıyor | uygun |
| 53e49030 | atıf | Cilt I, Kısım 24 | Kısım 24 lambda ifadeleri | uygun |
| 5a03edfe | atıf | Cilt I, Kısım 23.17 | 23.17 difference_type'ı anlatıyor | uygun |
| da9edad8 | atıf | Cilt I, Kısım 23.13 | 23.13 üye find'ı ve katı zayıf sıralamayı anlatıyor | uygun |
| 10715917 | atıf | Cilt I, Kısım 23.8 | 23.8 vektör karşılaştırmasını ve sözlük sırasını anlatıyor | uygun |
| 8e2036b8 | atıf | Cilt I, Kısım 4.7 | 4.7 yapısal bağlama; std::pair'den söz ediyor | uygun |
| a776cd49 | atıf | Cilt I, Kısım 8.3 | 8.3 ömür uzatmanın çağrı aracılığıyla olmadığını söylüyor | uygun |
| db809963 | başlık | 23.18 Salt okuyan algoritmalar | yüklem ilk geçişte İngilizcesiyle; sözlükte 23.18 | uygun |

## 23.19 Değiştiren algoritmalar

`cilt-1-temel/kisim-23-stl/23-19-degistiren-algoritmalar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4b14b679 | cümle | **Değiştiren algoritmalar bir aralıktaki elemanlara yeni değer yazar: aralığın kendisine, ayrı bir hedef aralığa ya da (`std::swap_ranges` gibi) ikisine birden.** Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır. | [alg.modifying.operations] alt bölümlerinin Effects öğeleri; hepsi [algorithm.syn]'de | doğru |
| e4dfd671 | cümle | Kısım 23.7'de dönüştürme grubunda sayılan `std::copy`, `std::transform` ve `std::replace` de bu gruptadır. | [alg.copy], [alg.transform], [alg.replace], [alg.modifying.operations] altında; 23.7'deki liste uyuşuyor | doğru |
| 8e974b7b | cümle | Algoritmalar kabın kendisini görmez, yalnızca iteratörleri görür; bu yüzden kendileri kaba eleman ekleyemez, kaptan eleman silemez, kabın boyutunu değiştiremez (Kısım 23.7). | [algorithms.requirements]/1; ekleme iteratörü istisnası aşağıda anlatılıyor ("kendileri") | doğru |
| c6f6b5e9 | cümle | Aynı nedenle kaynak ve hedef farklı türden kaplar da olabilir, örneğin bir `std::vector`'den bir `std::list`'e kopyalanabilir. | [alg.copy]: InputIterator ve OutputIterator ayrı şablon parametreleri | doğru |
| 2ef7f720 | cümle | **Ayrı bir hedefe yazan algoritmaların çoğunda kaynak aralık önce, hedef aralığın yalnızca başlangıcı sonra verilir.** Bu algoritmalar hedefe yazdıkları son elemandan sonraki konumu gösteren iteratörü döndürür; hedef bir kabın iteratörüyse bu iteratör, hedefin başlangıcıyla birlikte yazılan aralığı belirtir. | [alg.copy]/4, /18, [alg.move]/4, [alg.transform]/4, [alg.replace]/10, [alg.remove]/13: result + N; sondan yazanlar "çoğunda" ile ayrılmış | doğru |
| 22dd7379 | cümle | Hedefte yazılacak bütün elemanlara yer olması çağıranın sorumluluğudur. | [iterator.requirements.general]: geçersiz aralık; [alg.copy]/3 [result, result + N) | doğru |
| 1f8aaaf5 | cümle | Algoritma hedefin sonunu bilmez; yer yetmezse geçersiz bir aralığa yazılır ve davranış tanımsızdır: | [iterator.requirements.general]: "application of library functions to invalid ranges is undefined"; N4950 aynı | doğru |
| 64b3b0f3 | kod | 5 satır, ilki: `std::vector<int> v{1, 2, 3, 4, 5};` | İlk copy derlendi, son == h.end(); ikincisi yorumdaki gibi tanımsız | uygun |
| a111f3ab | cümle | Boş bir kapta `begin()` ile `end()` aynı konumu gösterir ve bu konumda eleman yoktur. | [container.requirements.general]/6: boş kapta begin() == end() | doğru |
| 18df697b | cümle | Hedef kabın büyümesi isteniyorsa hedef olarak bir **ekleme iteratörü** *(insert iterator)* verilir: `std::back_inserter(e)` (`<iterator>` başlık dosyası), kendisine yapılan her yazmayı `e.push_back` çağrısına çevirir (ayrıntısı Cilt II Kısım 4.12): | [insert.iterators]/2, [back.insert.iter.ops]/2, /4: container->push_back; N4950 aynı | doğru |
| 96a9f973 | kod | 2 satır, ilki: `std::vector<int> e;` | Derlendi; 1 2 3 4 5 | uygun |
| e690da10 | cümle | `std::copy` gibi algoritmalar kaynaktan yalnızca bir girdi iteratörü, hedeften yalnızca bir çıktı iteratörü ister (Kısım 23.2); ekleme iteratörünün hedef olarak verilebilmesi bundandır. | [alg.copy] bildirimi, [algorithms.requirements]/4.1–4.2; [insert.iterators]/2: çıktı iteratörü gereklerini karşılar | doğru |
| 7cdf7e83 | cümle | **`std::copy` kaynak aralığı hedefe kopyalar; `std::copy_if` yalnızca yüklemi (Kısım 23.18) sağlayan elemanları kopyalar.** `std::copy_if`'in kaç eleman yazacağı önceden bilinmez; hedef bir kabın iteratörüyse dönen iteratör, yazılan aralığın sonunu gösterir: | [alg.copy]/3, /15, /17–18 | doğru |
| 8ed7c6a8 | kod | 5 satır, ilki: `std::vector<int> t(5);` | Derlendi; t: 2 4 0 0 0, dönen konum 2 | uygun |
| b669ca9e | cümle | **`std::transform` her elemana bir çağrılabiliri uygular ve sonucunu hedefe yazar.** Birinci biçim tek aralık ve tek parametreli bir çağrılabilir alır. | [alg.transform]/1.3, /3 ve bildirimleri | doğru |
| 6cfee043 | cümle | İkinci biçim iki aralığın karşılıklı elemanlarını iki parametreli bir çağrılabilire verir; ikinci aralığın yalnızca başlangıcı verilir ve en az birinci aralık kadar eleman içermesi gerekir. | [alg.transform]/1.1, /1.3.2; last2 = first2 + (last1 - first1) | doğru |
| 2f5731e9 | cümle | Hedef, kaynak aralıklardan birinin başlangıcı olabilir; o zaman sonuçlar kaynağın üzerine yazılır: | [alg.transform]/6: "result may be equal to first1 or first2" | doğru |
| e203f25c | kod | 7 satır, ilki: `std::vector<int> a{1, 2, 3};` | Derlendi; 1 4 9, 11 22 33, -1 -2 -3 | uygun |
| f7c7b657 | cümle | **`std::replace`, aralıkta belirli bir değere eşit elemanların yerine yeni bir değer yazar.** Bir şey döndürmez. | [alg.replace]/1.1, /3; dönüş türü void (test) | doğru |
| f889cb9c | kod | 2 satır, ilki: `std::vector<int> r{1, 0, 2, 0, 3};` | Derlendi; 1 9 2 9 3 | uygun |
| 4934492f | cümle | **`std::remove_if`, yüklemi sağlayan elemanları `std::remove` gibi mantıksal olarak siler; `std::unique`, ardışık eşit elemanlardan yalnızca ilkini bırakır.** İkisi de kalan elemanları aralığın başına toplar ve yeni mantıksal sonu döndürür; kabın boyutu değişmez. | [alg.remove]/3–4, [alg.unique]/3–4; boyut: [algorithms.requirements]/1 | doğru |
| b70e6f6c | cümle | İkisinde de mantıksal sondan itibaren elemanların değerine güvenilmez (Kısım 23.7); `std::unique`'in tekrarları oraya topladığı varsayılamaz. | [alg.remove]/7 notu (geçerli ama belirtilmemiş); [alg.unique]/3–4 artakalan elemanlar için bir şey güvence etmiyor | doğru |
| 9be8ac85 | cümle | `std::remove_if` kalan elemanların sırasını korur. | [alg.remove]/5: Stable; N4950 /6 | doğru |
| 4999bcc3 | cümle | Gerçek silme Kısım 23.7'deki *remove-erase* deyimiyle yapılır. | 23.7 remove-erase deyimini anlatıyor | uygun |
| 4bcb35be | cümle | `std::unique` elemanları `==` ile karşılaştırır; son argüman olarak `==`'nin yerini tutan iki parametreli bir yüklem de alabilir; bu, Kısım 23.18'deki yüklemin iki elemanı birlikte alan biçimidir. | [alg.unique]/1 (equal_to{} ya da pred), BinaryPredicate: [algorithms.requirements]/8 | doğru |
| 73fb1335 | cümle | Karşılaştırma (`==` ya da verilen yüklem) eşitlik gibi davranmalıdır; örneğin `<` ile karşılaştıran bir yüklem verilirse kod derlenir ama davranış tanımsızdır. | [alg.unique]/2: pred eşdeğerlik ilişkisi olmalı; < yansımalı değil; [res.on.expects]/1 (N4861), [structure.specifications]/3.3 (N4950); test: derleniyor | doğru |
| 3ef91994 | cümle | Yalnızca yan yana duran eşit elemanları teke indirdiği için aralıkta başka yerde aynı değer kalabilir: | [alg.unique]/3: "every consecutive group" | doğru |
| f7422b5c | kod | 5 satır, ilki: `std::vector<int> d{1, 2, 3, 4, 5, 6};` | Derlendi; 1 3 5 ve 1 2 1 3 | uygun |
| 3e6bd4b7 | cümle | **Yerinde çalışan bazı algoritmaların, kaynağı değiştirmeden sonucu hedefe yazan bir sürümü de vardır; bu sürümün adı `_copy` ile biter.** `std::remove_copy` belirli bir değere eşit olmayan elemanları kopyalar; `std::replace_copy` bütün elemanları kopyalar, eski değere eşit olanların yerine yeni değeri yazar. | [algorithms.requirements]/6; [alg.remove]/12, [alg.replace]/9 | doğru |
| b6717365 | cümle | Değer yerine tek parametreli bir yüklem alan biçimlerde `_if` son eki `_copy`'nin arkasına gelir: `std::remove_copy_if` yüklemi sağlamayan elemanları kopyalar. | [alg.remove]: remove_copy_if, E (yüklemin sonucu) false olan elemanları kopyalar. Sınandı: örnekteki çıktı 1 0 0. | doğru |
| b23399d4 | kod | 8 satır, ilki: `std::vector<int> k{1, 0, 2, 0, 3};` | Derlendi; k2: 1 2 3, k3: 1 9 2 9 3, k4: 1 0 0 | uygun |
| 4bf032b2 | cümle | **`std::swap_ranges`, iki aralığın karşılıklı elemanlarını takas eder.** İkinci aralığın yalnızca başlangıcı verilir; takas edilen eleman sayısını birinci aralık belirler; ikinci aralıkta en az bu kadar eleman olmalıdır. | [alg.swap]/1–3 | doğru |
| efaa3021 | cümle | İkinci aralıkta takas edilen son elemandan sonraki konumu döndürür. | [alg.swap]/4.1: last2 | doğru |
| 1eaadd64 | cümle | Elemanları tek tek takas eder; aynı türden iki vektörün bütün içeriği ise `swap` üye fonksiyonuyla elemanlara dokunmadan sabit zamanda değiştirilir (Kısım 23.8). | [alg.swap]/3, /5; [container.requirements.general]/9: a.swap(b) sabit zamanlı, elemanlar taşınmaz, kopyalanmaz, takas edilmez | doğru |
| 64c6af23 | kod | 7 satır, ilki: `std::vector<int> s1{1, 2, 3};` | Derlendi; s1: 7 8 9, s2: 1 2 3 10, *it == 10 | uygun |
| 29606c0b | cümle | **`std::generate`, parametresiz bir çağrılabiliri art arda çağırır ve sonuçları aralığın elemanlarına yazar; `std::generate_n` aynı işi bir başlangıçtan itibaren verilen sayıda eleman için yapar.** `std::generate` bir şey döndürmez; `std::generate_n` yazılan son elemandan sonraki konumu döndürür. | [alg.generate]/1, /3–4; generate dönüş türü void; LWG 4492 (C++26) yalnız paralel biçimlerin metnini açıklıyor | doğru |
| 90470fe0 | cümle | Aşağıdaki lambda ifadesi dışarıdaki `n`'yi referansla yakalıyor (Kısım 24.3), bu yüzden her çağrı bir sonraki değeri üretir: | [expr.prim.lambda.capture]; [alg.generate]/3 (successive evaluations); test | doğru |
| 763d695b | kod | 5 satır, ilki: `int n = 0;` | Derlendi; 10 20 30 40 50 ve 60 70 80 | uygun |
| 124c2fab | cümle | **Üç iteratör alan `std::move` algoritması, kaynak elemanları hedefe kopyalamak yerine taşır (Kısım 13.7).** Tek argüman alan `std::move` ile aynı adı taşır ama ayrı bir fonksiyondur; argüman sayısından ayırt edilir. | [alg.move]/1–3: *(result + n) = std::move(*(first + n)); tek argümanlı move [forward]'da, ayrı şablon | doğru |
| 6d2e9e8c | cümle | Taşımadan sonra kaynak aralıktaki elemanlar kaynağı devralınmış durumdadır: standart kütüphane türleri için bu, aksi belirtilmedikçe, geçerli ama belirtilmemiş bir durumdur. | [lib.types.movedfrom]/1; N4950 aynı | doğru |
| 1c630d29 | cümle | Böyle bir elemana yeni değer atanabilir, ama değerine güvenilmez (ayrıntısı Cilt II Kısım 2.5). | [lib.types.movedfrom]/1 (geçerli durum); test: ks[0] = "yeni" | doğru |
| cd4a66cd | kod | 4 satır, ilki: `std::vector<std::string> ks{"ali", "veli", "ayse"};` | Derlendi; hs: ali veli ayse | uygun |
| 2d74292e | cümle | **`std::copy`, `std::move` ve bunların sondan başa yazan biçimlerinde kaynak ve hedef aynı kapta çakışabilir; o zaman yazma yönü önemlidir.** `std::copy` ve `std::move` baştan sona yazar: hedefin başlangıcı kaynak aralığın içinde olmamalıdır. | [alg.copy]/2–3, [alg.move]/2–3: result, [first, last) içinde olamaz | doğru |
| 1b06b69b | cümle | Elemanları sola, yani kaynağın başından önceye kaydırmak bu yüzden güvenlidir. | result < first iken [alg.copy]/2 ve [alg.move]/2 sağlanır; first'ten başlayarak yazılır (/3) | doğru |
| 87cfeaea | cümle | Kaynakla çakışacak biçimde sağa kaydırmak bu koşulu bozar: baştan yazma henüz okunmamış kaynak elemanlarını ezebilir. | Sağa çakışan kaydırmada result [first, last) içinde: [alg.copy]/2, [alg.move]/2 | doğru |
| 7e47ab17 | cümle | `std::copy_backward` ve `std::move_backward` sondan başa yazar (bu iki algoritma çift yönlü iteratör ister) ve hedefin başlangıcı yerine sonunu alır: hedefin sonu, kaynağın başlangıcından sonra ve kaynağın sonu dahil, ona kadarki bir konumda olmamalıdır. | [alg.copy]/22–23, [alg.move]/12–13: result (first, last] içinde olamaz; BidirectionalIterator | doğru |
| 402d1e59 | cümle | Kaynakla çakışan sağa kaydırma bu yüzden bu iki algoritmayla yapılır. | [alg.copy] 231. dipnot, [alg.move] 232. dipnot | doğru |
| cce6fd00 | cümle | Bu iki algoritma hedefe yazılan aralığın başlangıcını döndürür. | [alg.copy]/24.1, [alg.move]/14.1: result - N | doğru |
| cb3641d9 | cümle | Bu alt bölümdeki `_copy` ve `_copy_if` algoritmalarında (`std::remove_copy`, `std::replace_copy`, `std::remove_copy_if`) ve `std::copy_if`'te hedefin başlangıcından itibaren kaynak kadar uzun bölüm kaynakla çakışmamalıdır; `std::swap_ranges`'te takas edilen iki aralık birbiriyle çakışmamalıdır. | [alg.copy]/16, [alg.replace]/8, [alg.remove]/11, [alg.swap]/2; N4950 aynı | doğru |
| 3eb5cde1 | cümle | Bu koşullardan biri bozulursa davranış tanımsızdır. | Hepsi Preconditions öğesinde; [res.on.expects]/1 (N4861), [structure.specifications]/3.3 (N4950) | doğru |
| 9d117dfb | kod | 4 satır, ilki: `std::vector<int> w{0, 1, 2, 3, 4, 5, 6, 7, 8, 9};` | Derlendi; iki yorumdaki dizilim de doğru | uygun |
| f48cc23b | atıf | Cilt I, Kısım 23.7 | 23.7 kap boyutunun değişmediğini ve remove-erase deyimini anlatıyor | uygun |
| f135ba3f | atıf | Cilt II, Kısım 4.12 | Cilt II 4.12 ekleme iteratörlerini anlatıyor | uygun |
| f6b6476a | atıf | Cilt I, Kısım 23.2 | 23.2 girdi ve çıktı iteratörünü anlatıyor | uygun |
| 18613992 | atıf | Cilt I, Kısım 23.18 | 23.18 yüklemi tanıtıyor | uygun |
| efd4b0ab | atıf | Cilt I, Kısım 23.8 | 23.8 swap'ı anlatıyor | uygun |
| ce1d54d8 | atıf | Cilt I, Kısım 24.3 | 24.3 referansla yakalamayı anlatıyor | uygun |
| b5f6bc47 | atıf | Cilt I, Kısım 13.7 | 13.7 taşımayı anlatıyor | uygun |
| 1fe42da5 | atıf | Cilt II, Kısım 2.5 | Cilt II 2.5 kaynağı devralınmış nesnenin durumunu anlatıyor | uygun |
| 70228d0d | başlık | 23.19 Değiştiren algoritmalar | ekleme iteratörü ilk geçişte İngilizcesiyle; sözlükte 23.19 | uygun |

## 23.20 Konumlandıran ve sıralama algoritmaları

`cilt-1-temel/kisim-23-stl/23-20-konumlandiran-ve-siralama-algoritmalari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ce270742 | cümle | **Konumlandıran algoritmalar elemanlara yeni değer katmaz, onları aralığın içinde yeniden dizer: tersine çevirir, sıralar ya da bir koşula göre iki gruba ayırır.** Elemanlar takas edilerek ya da taşınarak yer değiştirir; aralıkta aynı elemanlar kalır, yalnızca sıraları değişir. | [alg.reverse]/2 (iter_swap), [sort]/2-3, [alg.partitions]/6, /10-11: ValueSwappable, taşıma; değer yazılmaz | doğru |
| cba6efe4 | cümle | Adı `_copy` ile biten sürümler kaynağı değiştirmez, sonucu bir hedefe yazar (Kısım 23.19). | [algorithms.requirements]/6 (N4950 /5) algorithm_copy; [alg.reverse]/7, [partial.sort.copy]/5 | doğru |
| ddb03888 | cümle | Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır. | [algorithm.syn] (N4861 ve N4950): adların hepsi bildirimde | doğru |
| 90a2034c | cümle | Algoritmaların istediği iteratör kategorisi farklıdır (Kısım 23.2): `std::reverse` ve `std::stable_partition` çift yönlü; `std::sort`, `std::stable_sort`, `std::partial_sort` ve `std::nth_element` rastgele erişimli iteratör ister; `std::partition` ileri iteratörle yetinir; `std::reverse_copy` kaynakta çift yönlü, hedefte çıktı; `std::partial_sort_copy` kaynakta girdi, hedefte rastgele erişimli iteratör ister; `std::is_sorted` ve `std::is_sorted_until` ileri, `std::is_partitioned` girdi iteratörüyle yetinir. | [alg.reverse], [sort], [stable.sort], [partial.sort], [partial.sort.copy], [is.sorted], [alg.nth.element], [alg.partitions] imzaları; [algorithms.requirements]/4; test/kat.cpp | doğru |
| e3011607 | cümle | Bu yüzden `std::reverse` `std::list` ile kullanılabilir, `std::sort` kullanılamaz; liste kendi `sort` üye fonksiyonunu sunar (Kısım 23.11). | [list.overview]/1 çift yönlü iteratör, [sort] RandomAccessIterator, [list.ops] sort; test/kat.cpp (E1 iki derleyicide hata) | doğru |
| a62264f8 | cümle | **`std::reverse` aralığın elemanlarını ters sıraya dizer ve bir şey döndürmez; `std::reverse_copy` kaynağı değiştirmeden elemanları ters sırayla hedefe yazar ve hedefe yazdığı son elemandan sonraki konumu döndürür.** Kaynak aralık ile hedefte yazılacak aralık çakışmamalıdır; çakışırsa davranış tanımsızdır. | [alg.reverse]/2, /6 (çakışmama ön koşulu), /7-8; [res.on.expects]/1; dönüş türü void | doğru |
| 1d4b2a0d | cümle | Bir `std::string`'in elemanları da `begin()` ve `end()` ile bir aralık olarak verilebilir: | [alg.reverse]/1-2, [string.iterators]; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | doğru |
| 610a0f18 | kod | 8 satır, ilki: `std::vector<int> v{1, 2, 3, 4, 5};` | Çıktılar yorumlarla aynı; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 5fed9b5f | cümle | **`std::sort` aralığı sıralar; ölçüt verilmezse elemanlar `<` ile karşılaştırılır ve küçükten büyüğe dizilir.** Bu biçimde sınıf türünden elemanları sıralamak için elemanlar `<` ile karşılaştırılabilmelidir. | [alg.sorting]/1, /3 (N4950 [alg.sorting.general]), [sort]/3; test/kat.cpp (E3: `<` yoksa hata) | doğru |
| b2d324d7 | cümle | Sıralama ölçütü son argüman olarak bir çağrılabilir olarak da verilebilir: bu çağrılabilir iki eleman alır ve birincisi ikincisinden önce gelmeliyse `true` döndürür. | [alg.sorting]/2 (N4950 [alg.sorting.general]/2) | doğru |
| 13c6f703 | cümle | Büyükten küçüğe sıralamak için eleman türüne uyan `std::greater` (buradaki `int` elemanlar için `std::greater<int>{}`, Kısım 23.13) verilir ya da aralık ters iteratörlerle (`s.rbegin()`, `s.rend()`) belirtilir (Kısım 23.2). | [comparisons.greater]/1, [reverse.iterators]; std::greater 23.13'te, ters iteratörle sıralama 23.2'de anlatılmış | doğru |
| ef0995d8 | cümle | Ölçüt kendi kuralımızı da anlatabilir; örnekteki lambda ifadesi sözcükleri önce `size()` değerine, bu eşitse `std::string`'in `<` operatörüne göre karşılaştırır: | Örnekteki lambda ifadesini doğru anlatıyor; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 7065e3c1 | kod | 7 satır, ilki: `std::vector<int> s{5, 1, 4, 2, 3};` | Çıktılar yorumlarla aynı; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 18b24e86 | cümle | Ölçüt, `std::set`'in ölçütü gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13); bu, bu alt bölümde sıralama ölçütü alan bütün algoritmalar için geçerlidir. | [alg.sorting]/3 (N4950 [alg.sorting.general]/3): ikili arama dışındaki algoritmalarda katı zayıf sıralama | doğru |
| fee85870 | cümle | Ölçüt verilmediğinde kullanılan `<` de bu koşulu sağlamalıdır. | [alg.sorting]/3: `<` kullanan biçim aynı koşula bağlı | doğru |
| 0b22a3dc | cümle | Ölçüt bu koşulu sağlamazsa davranış tanımsızdır. | [alg.sorting]/3 (shall), [res.on.functions]/1-2: gerek sağlanmazsa standart bir şey istemez | doğru |
| 0a920f6c | cümle | Ölçüte göre hiçbiri ötekinden önce gelmeyen iki eleman eşdeğerdir (Kısım 23.13). | [alg.sorting]/4, /7 (N4950 [alg.sorting.general]/4, /8) | doğru |
| fc3877c8 | cümle | **`std::stable_sort` da sıralar, ama eşdeğer elemanların kendi aralarındaki sırasını korur.** Böyle bir sıralamaya **kararlı** *(stable)* sıralama denir. | [stable.sort]/3, /6; [algorithm.stable]/1.1 | doğru |
| 01215639 | cümle | `std::sort` bu sırayı korumayı garanti etmez. | [sort]: Remarks'ta kararlılık yok | doğru |
| b4a77d29 | cümle | Önce ikincil anahtara (ad) göre sıralayıp sonra birincil anahtara (yaş) göre kararlı sıralamak, aynı yaştakileri ad sırasında bırakır. | [algorithm.stable]/1.1'den çıkar; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | doğru |
| 42581081 | cümle | Aşağıda yaşı aynı olan kişiler, `std::stable_sort` çağrısından önceki, yani ad sırasındaki yerleriyle kalır: | [stable.sort]/6; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | doğru |
| e63af632 | kod | 12 satır, ilki: `struct Kisi { std::string ad; int yas; };` | Çıktılar yorumlarla aynı; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 62e51a9b | cümle | **Bütün aralığın sıralanması gerekmiyorsa `std::partial_sort`, onun hedefe yazan sürümü `std::partial_sort_copy` ve `std::nth_element` kullanılabilir.** `std::partial_sort` üç iteratör alır: `first`, `middle`, `last`. | [partial.sort], [partial.sort.copy], [alg.nth.element] imzaları | doğru |
| 91d1ed42 | cümle | Aralık sıralansaydı başta olacak `middle - first` elemanı sıralı olarak `[first, middle)` aralığına (`middle` dahil değil) yerleştirir; geri kalan elemanlar belirtilmemiş bir sırada kalır. | [partial.sort]/3 | doğru |
| a3384ba6 | cümle | Örneğin binlerce öğrenciden en iyi onunu bulmak için hepsini sıralamak gerekmez. | [partial.sort]/3 ile uyumlu örnek | uygun |
| fd58bf81 | cümle | Bu üç algoritma da `std::sort` gibi son argüman olarak bir sıralama ölçütü alabilir; en iyi onu bulmak için ölçüt, notu yüksek olanı önce getirmelidir. | [partial.sort], [partial.sort.copy], [alg.nth.element]: Compare alan biçimler | doğru |
| 691c6912 | cümle | `std::partial_sort_copy` kaynağı değiştirmez: kaynak sıralansaydı başta olacak elemanlardan hedefe sığacak kadarını sıralı olarak yazar ve yazılan son elemandan sonraki konumu döndürür. | [partial.sort.copy]/1, /5, /6.1; test/kat.cpp (hedef büyükken result_first + N) | doğru |
| 32220147 | cümle | Hedef aralık burada iki iteratörle verilir. | [partial.sort.copy] imzası: result_first, result_last | doğru |
| 4561355d | cümle | `std::nth_element` de üç iteratör alır: `first`, `nth`, `last`. | [alg.nth.element] imzası | doğru |
| 537452f7 | cümle | Çağrıdan sonra, `nth` aralığın sonu değilse, gösterdiği konumda, aralık sıralansaydı orada olacak eleman bulunur; o konumun önündeki elemanların hiçbiri, o konumdaki ve arkasındaki elemanlardan sonra gelmez; iki tarafın kendi içinde sıralı olması ise garanti edilmez. | [alg.nth.element]/3 (N4861 ve N4950 aynı) | doğru |
| d1688f23 | cümle | `nth` aralığın ortasını gösterdiğinde bu, tek sayıda elemanı olan bir aralığın ortancasını (medyanını) bulmanın kısa yoludur: | [alg.nth.element]/3; tek sayıda elemanda ortanca (N-1)/2 konumundadır | doğru |
| 802636ba | kod | 7 satır, ilki: `std::vector<int> p{7, 2, 9, 4, 1, 8, 3};` | q[3] == 4 ve öteki yorumlar doğru; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 16b741d8 | cümle | **`std::partition` aralığı yükleme göre bölümler: yüklemi sağlayan elemanlar öne, sağlamayanlar arkaya geçer.** Böyle iki gruba ayırmaya **bölümleme** *(partitioning)* denir. | [alg.partitions]/6 | doğru |
| 0b3ed4c5 | cümle | Algoritma ikinci grubun ilk elemanını gösteren iteratörü döndürür; buna **bölme noktası** *(partition point)* denir. | [alg.partitions]/7; partition_point: /22 | doğru |
| 22a6c28c | cümle | Dönen iteratör birinci grubun sonu ve ikinci grubun başıdır. | [alg.partitions]/7: [first, i) sağlar, [i, last) sağlamaz | doğru |
| 3647f9e4 | cümle | Yüklemi sağlayan eleman yoksa bölme noktası aralığın başı, hepsi sağlıyorsa aralığın sonudur. | [alg.partitions]/7'nin sınır durumları | doğru |
| 3a6979ae | cümle | `std::partition` grupların içindeki sırayı korumayı garanti etmez; `std::stable_partition` iki grupta da elemanların kendi aralarındaki sırasını korur: | [alg.partitions]/6 (sıra garantisi yok), /11 (iki grupta sıra korunur) | doğru |
| 5aaa7fbc | kod | 9 satır, ilki: `std::vector<int> b{1, 2, 3, 4, 5, 6, 7, 8};` | Çıktılar yorumlarla aynı; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| bdada527 | cümle | **Üç algoritma aralığı değiştirmez, yalnızca sınar.** `std::is_sorted` aralık sıralıysa `true` döndürür. | [is.sorted]/1, [alg.partitions]/2: yalnızca değer döndürür | doğru |
| abada37e | cümle | `std::is_sorted_until` aralığın baştan itibaren sıralı olan en uzun alt aralığının sonunu, yani sırayı bozan ilk elemanı gösteren iteratörü döndürür; aralığın tamamı sıralıysa aralığın sonunu döndürür. | [is.sorted]/7 | doğru |
| 30c23781 | cümle | İkisi de bir sıralama ölçütü alabilir. | [is.sorted]: Compare alan biçimler | doğru |
| a89563a4 | cümle | `std::is_partitioned` aralık verilen yükleme göre bölümlenmişse `true` döndürür: | [alg.partitions]/2; [alg.sorting]/6 (N4950 /7) tanımı | doğru |
| d404cea0 | kod | 4 satır, ilki: `std::vector<int> w{1, 3, 5, 4, 6};` | false, 4 ve true sonuçları doğrulandı; test/kitap20.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 774a4077 | atıf | Cilt I, Kısım 23.19 | 23.19 hedef aralığı ve `_copy` sürümlerini anlatıyor | uygun |
| f2168563 | atıf | Cilt I, Kısım 23.2 | 23.2 iteratör kategorilerini ve ters iteratörleri anlatıyor | uygun |
| 7d6cb1e6 | atıf | Cilt I, Kısım 23.11 | 23.11 `sort` üye fonksiyonunu anlatıyor | uygun |
| 60c41bf0 | atıf | Cilt I, Kısım 23.13 | 23.13 std::greater, katı zayıf sıralama ve eşdeğerliği anlatıyor | uygun |
| 19c6059d | başlık | 23.20 Konumlandıran ve sıralama algoritmaları | Kararlı, bölümleme, bölme noktası İngilizcesiyle tanıtılmış ve sözlükte (Cilt I 23.20) | uygun |

## 23.21 Sıralı aralık algoritmaları

`cilt-1-temel/kisim-23-stl/23-21-sirali-aralik-algoritmalari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 68e9ab1e | cümle | **Sıralı aralık algoritmaları, üzerinde çalıştıkları aralığın bir ölçüte göre sıralı olduğunu varsayar; aralık algoritmanın istediği sırada değilse davranış tanımsızdır.** Ölçüt verilmezse aralığın `<` ile, yani küçükten büyüğe sıralı olması gerekir. | [alg.sorting]/3, /5; [set.union]/2, [lower.bound]/2 ve benzeri ön koşullar; [res.on.expects]/1 | doğru |
| b63dd388 | cümle | Aralık başka bir ölçütle sıralandıysa (Kısım 23.20) aynı ölçüt algoritmaya da son argüman olarak verilir. | [alg.sorting]/1, /5; Compare alan biçimlerin imzaları | doğru |
| 96d6a7a0 | cümle | Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır. | [algorithm.syn] (N4861 ve N4950) | doğru |
| daeb0348 | cümle | **`std::binary_search`, aralıkta aranan değere eşdeğer bir eleman olup olmadığını döndürür.** Arama `==` ile değil, ölçütle yapılır: ölçüte göre ne değerden önce ne de değerden sonra gelen bir eleman aranan elemandır (eşdeğerlik: Kısım 23.13). | [binary.search]/3 | doğru |
| 8e134cd0 | cümle | Bu alt bölümdeki arama algoritmaları **ikili arama** *(binary search)* türleridir: aralığın sırasından yararlanır; karşılaştırma sayısı aralığın uzunluğunun logaritmasıyla artar. | [alg.binary.search]/1, [lower.bound]/4, [binary.search]/4; test/kat.cpp (1000: 11, 1000000: 21 karşılaştırma) | doğru |
| 46acbb95 | cümle | Standardın asıl istediği, aralığın aranan değere göre bölümlenmiş olmasıdır (Kısım 23.20): `std::lower_bound` için değerden önce gelen elemanlar başta, `std::upper_bound` için değerden sonra gelenler sonda olmalıdır; `std::binary_search` ve `std::equal_range` ikisini birden ister; bu iki algoritma için ayrıca ölçüt bir elemanı hem değerden önce hem değerden sonra saymamalıdır. | [lower.bound]/2, [upper.bound]/2, [equal.range]/2, [binary.search]/2 | doğru |
| 960f58e1 | cümle | Katı zayıf sıralama koşulunu sağlayan bir ölçütle (Kısım 23.13) sıralı bir aralık bu koşulları her değer için sağlar: | [alg.sorting]/4-5'ten çıkar: katı zayıf sıralamayla sıralı aralık iki ifadeye göre de bölümlenmiştir, ölçüt asimetriktir | doğru |
| 7db1b8f9 | kod | 10 satır, ilki: `std::vector<int> v{1, 3, 5, 7, 9};` | Çıktılar yorumlarla aynı; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 2ada35a1 | cümle | **`std::lower_bound`, `std::upper_bound` ve `std::equal_range`, `std::set`'in aynı adlı üye fonksiyonları gibi çalışır (Kısım 23.13), ama ileri iteratör sunan her sıralı aralıkta kullanılabilir.** `std::lower_bound` ölçüte göre değerden önce gelmeyen ilk elemanı, `std::upper_bound` değerden sonra gelen ilk elemanı gösteren iteratörü döndürür; böyle bir eleman yoksa aralığın sonunu döndürür. | [lower.bound]/3, [upper.bound]/3, imzalarda ForwardIterator; [associative.reqmts] lower_bound, upper_bound | doğru |
| 715b77c5 | cümle | `std::equal_range` bu iki iteratörü bir `std::pair` olarak döndürür; aradaki elemanlar değere eşdeğer olanlardır, eşdeğer eleman yoksa iki iteratör eşittir. | [equal.range]/3.1, dönüş türü pair; test/kat.cpp | doğru |
| dd34ec32 | cümle | Bu yüzden `std::distance` (Kısım 23.2) ile eşdeğer elemanlar sayılabilir. | [equal.range]/3.1, [iterator.operations] distance; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | doğru |
| e3ff943e | cümle | `std::lower_bound`'un döndürdüğü konum, değerin sıralamayı bozmadan eklenebileceği ilk konumdur; vektörün `insert` fonksiyonuyla (Kısım 23.8) birlikte kullanılınca aralık sıralı kalır; bloğun son satırı, ilk örnekteki sıralı `sehir`'e `kisa_once` ile ekleme yapar: | [lower.bound]/3; [vector.modifiers] insert; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | doğru |
| a1c7ce76 | kod | 9 satır, ilki: `std::vector<int> s{2, 3, 3, 5, 7, 7, 7, 8};` | Çıktılar yorumlarla aynı; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 02bbf0e9 | cümle | Dört arama algoritması da en az ileri iteratör ister; iteratör rastgele erişimli değilse iteratörün ilerletildiği adım sayısı aralığın uzunluğuyla orantılı olur. | [alg.binary.search]/1 (rastgele erişimli olmayanda doğrusal adım); imzalarda ForwardIterator | doğru |
| afde93a6 | cümle | `std::set`, `std::multiset`, `std::map` ve `std::multimap` için kabın aynı adlı üye fonksiyonlarını, varlık sorgusu için de üye `contains`'i ya da `find`'ı seçin (Kısım 23.13). | [associative.reqmts]: üye arama fonksiyonları ve contains (C++20) logaritmik; [alg.binary.search]/1 | doğru |
| 3115d67e | cümle | **`std::set_union`, `std::set_intersection`, `std::set_difference` ve `std::set_symmetric_difference`, sıralı iki aralığın birleşimini, kesişimini, farkını ve simetrik farkını bir hedefe yazar.** İki aralık da aynı ölçüte göre sıralı olmalıdır; hedefe yazılan elemanlar da sıralıdır. | [set.union]/2-3, [set.intersection]/2-3, [set.difference]/2-3, [set.symmetric.difference]/2-3 | doğru |
| 76b38396 | cümle | Hedef, Kısım 23.19'daki gibi yalnızca başlangıcıyla verilir ve hedefte yazılacak elemanlara yer olması çağıranın sorumluluğudur; algoritma yazdığı son elemandan sonraki konumu döndürür. | [set.union]/4.1 ve ötekilerde /4.1; hedef tek OutputIterator | doğru |
| 3a34c600 | cümle | Hedefe yazılan aralık iki kaynak aralıkla da çakışmamalıdır; çakışırsa davranış tanımsızdır. | [set.union]/2, [set.intersection]/2, [set.difference]/2, [set.symmetric.difference]/2; [res.on.expects]/1 | doğru |
| 77ec73e8 | cümle | Fark birinci aralıkta olup ikincide olmayan elemanlardır; simetrik fark iki aralıktan yalnızca birinde olan elemanlardır. | [set.difference]/3, [set.symmetric.difference]/3 | doğru |
| 3a507f7b | cümle | Bir aralıkta birbirine eşdeğer birden çok eleman bulunabilir; o zaman bu tanımlar eleman sayısıyla uygulanır: eşdeğer elemanlar birinci aralıkta `m`, ikincide `n` tane ise sonuçta birleşimde `m` ile `n`'nin büyüğü kadar, kesişimde küçüğü kadar, farkta `m - n` kadar (negatifse hiç), simetrik farkta `\|m - n\|` kadar bulunur: | [set.union]/6, [set.intersection]/6, [set.difference]/6, [set.symmetric.difference]/6 | doğru |
| 55159388 | kod | 11 satır, ilki: `std::vector<int> a{1, 2, 2, 3, 5};` | Dört sonuç da yorumla aynı; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | uygun |
| bccaa159 | cümle | `std::set`'in elemanları ölçüte göre sıralı olduğu için aynı ölçütle sıralı iki `std::set`'in iteratörleri de bu algoritmalara kaynak aralık olarak verilebilir. | [associative.reqmts]/11 (N4950 [associative.reqmts.general]/177); set işlemlerinde InputIterator yeter; test/kat.cpp | doğru |
| 71857cad | cümle | Sıralı iki listenin bütün elemanlarını, eşdeğer olanları atmadan tek sıralı listede toplamak için listenin `merge` fonksiyonu Kısım 23.11'de anlatıldı. | [list.ops]/24-26 (N4950 /26-29) merge; 23.11'de anlatılmış | doğru |
| b9c5594e | cümle | **`std::next_permutation` aralığın elemanlarını bir sonraki permütasyona (sıralanışa) dizer.** Permütasyonlar sözlük sırasına göre sıralanmış kabul edilir (Kısım 23.18). | [alg.permutation.generators]/3 | doğru |
| d45e4142 | cümle | Bir sonraki permütasyon varsa algoritma `true` döndürür. | [alg.permutation.generators]/4 | doğru |
| b3cb84c6 | cümle | Aralık son permütasyondaysa, yani ölçüte göre tersten sıralıysa, onu ilk permütasyona, yani ölçüte göre sıralı hâle getirir ve `false` döndürür. | [alg.permutation.generators]/3-4; son permütasyonun azalan sırada olduğu /8'de | doğru |
| 6f9d6c92 | cümle | Ölçüt verilmezse bu, `<` ile küçükten büyüğe sıradır. | [alg.permutation.generators]/1, [alg.sorting]/3 | doğru |
| 52a08298 | cümle | Algoritma sıralı aralık istemez; ama bütün permütasyonları dolaşmak için aralık önce, algoritmaya verilecek ölçütle sıralanır. | [alg.permutation.generators]/2'de sıralılık ön koşulu yok; ilk permütasyon sıralı olandır (/3) | doğru |
| bbb0993a | cümle | Aralıkta eşdeğer elemanlar varsa yalnızca ölçüte göre birbirinden farklı permütasyonlar dolaşılır; eşdeğer elemanların yer değiştirmesi ayrı bir permütasyon sayılmaz. | [alg.permutation.generators]/3 ve [alg.lex.comparison]/3: eşdeğer dizilişlerden hiçbiri ötekinden sonra gelmez; test/kitap21.cpp ({1,1,2} ve uzunluk ölçütüyle 3 diziliş) | doğru |
| ccb075f0 | cümle | Aşağıdaki `do`-`while` döngüsü (koşul sonda olduğu için başlangıçtaki permütasyon da işlenir), bir fonksiyonu aynı elemanların bütün permütasyonlarıyla denemek için de kullanılabilir. | [stmt.do]: koşul gövdeden sonra değerlendirilir; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | doğru |
| ba19b37d | cümle | `std::next_permutation` çift yönlü iteratör ister ve bir sıralama ölçütü de alabilir; aşağıdaki ikinci döngü, alt bölümün ilk kod bloğundaki `kisa_once` ölçütünü kullanır: | [alg.permutation.generators] imzaları: BidirectionalIterator, Compare | doğru |
| 55e00b57 | kod | 14 satır, ilki: `std::vector<int> d{1, 2, 3};` | Sayaçlar 6 ve 6, d yeniden 1 2 3; test/kitap21.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 265f7f45 | cümle | Son döngüde ölçüt verilmeseydi, `c ab def` `<` sırasına göre ilk permütasyon olmadığı için yalnızca 4 permütasyon dolaşılırdı. | `<` sırasında c ab def üçüncü dizilişten başlar; test/kitap21.cpp: 4 | doğru |
| a3771a21 | atıf | Cilt I, Kısım 23.20 | 23.20 ölçütle sıralamayı ve bölümlemeyi anlatıyor | uygun |
| ec4cf561 | atıf | Cilt I, Kısım 23.13 | 23.13 eşdeğerliği, katı zayıf sıralamayı, üye lower_bound/upper_bound/equal_range/contains/find'ı anlatıyor | uygun |
| 0d1ad7a4 | atıf | Cilt I, Kısım 23.2 | 23.2 std::distance'ı anlatıyor | uygun |
| 81c4a731 | atıf | Cilt I, Kısım 23.8 | 23.8 vektörün insert'ünü anlatıyor | uygun |
| d5d334c6 | atıf | Cilt I, Kısım 23.19 | 23.19 hedefin yalnızca başlangıcıyla verilmesini ve yer sorumluluğunu anlatıyor | uygun |
| 73283b13 | atıf | Cilt I, Kısım 23.11 | 23.11 `merge`'ü anlatıyor | uygun |
| 313141d8 | atıf | Cilt I, Kısım 23.18 | 23.18 sözlük sırasını std::lexicographical_compare ile anlatıyor | uygun |
| a48c8b4e | başlık | 23.21 Sıralı aralık algoritmaları | İkili arama İngilizcesiyle tanıtılmış ve sözlükte (Cilt I 23.21) | uygun |

## 23.22 *Heap* algoritmaları

`cilt-1-temel/kisim-23-stl/23-22-heap-algoritmalari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| b610be9f | cümle | **Bir *heap*, elemanları belirli bir düzende dizilmiş, rastgele erişimli bir aralıktır: `a` aralığın ilk elemanını gösteren iteratör, `N` de aralığın uzunluğuysa, `0 < i < N` olan her `i` için `a[i]` ölçüte göre `a[(i - 1) / 2]`'den büyük değildir.** | [alg.heap.operations]/1.1 | doğru |
| 3801975b | cümle | Ölçüte göre büyük, ölçüte göre sonra gelen demektir; ölçüt verilmezse `<` kullanılır. | [alg.sorting]/2-3; [push.heap]/1 (comp = less{}) | doğru |
| 160dbe8a | cümle | Ölçüt, Kısım 23.20'deki gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13). | [alg.sorting]/3 | doğru |
| 45770063 | cümle | Bu düzen, aralığı ilk elemanı kök olan bir **ikili ağaç** *(binary tree)* gibi görmeye dayanır: `i` konumundaki elemanın çocukları `2 * i + 1` ve `2 * i + 2` konumlarındaki elemanlardır (bu konumlar aralığın içindeyse) ve hiçbir çocuk ölçüte göre üstündeki elemandan büyük değildir. | [alg.heap.operations]/1.1'den: (2i+1-1)/2 ve (2i+2-1)/2 i'dir | doğru |
| 0f0eec85 | cümle | Aralıkta boşluk olmadığı için ağacın son düzeyi dışındaki bütün düzeyleri doludur. | [alg.heap.operations]/1.1'deki 0..N-1 kesintisiz indislemeden çıkar | doğru |
| b09118f8 | cümle | Bu tanımdan, aralık boş değilse ilk elemanın ölçüte göre aralığın en büyük elemanı olduğu çıkar. | [alg.heap.operations]/1.1 ve [alg.sorting]/4 (geçişlilik) | doğru |
| f10ecf5c | cümle | *Heap*'in sıralı olması gerekmez: yalnızca en büyük elemanın yeri bellidir; ölçüte göre büyükten küçüğe sıralı bir aralık ise bir *heap*'tir. | [alg.heap.operations]/1.1; test/kat.cpp (9 7 7 3 1 heap) | doğru |
| f4b9cecd | cümle | Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır ve rastgele erişimli iteratör ister (Kısım 23.2); bu yüzden `std::list` ile kullanılamaz. | [algorithm.syn]; [push.heap], [pop.heap], [make.heap], [sort.heap], [is.heap] imzaları; test/kat.cpp (E2 hata) | doğru |
| 02f10956 | cümle | **`std::make_heap` bir aralığı *heap*'e dönüştürür; `std::is_heap` bir aralığın *heap* olup olmadığını döndürür.** | [alg.heap.operations]/3, [make.heap]/3, [is.heap]/1 | doğru |
| 84d89c8c | cümle | `std::make_heap` en fazla aralığın uzunluğunun üç katı kadar karşılaştırma yapar. | [make.heap]/5: en çok 3(last - first) | doğru |
| 204d71b9 | cümle | Standart, hangi *heap* düzeninin oluşacağını belirtmez; kesin olan sonucun bir *heap* olması, dolayısıyla aralık boş değilse ilk elemanın en büyük eleman olmasıdır: | [make.heap]/3 yalnızca bir heap kurulmasını ister; [alg.heap.operations]/1.1 | doğru |
| 019762a7 | kod | 3 satır, ilki: `std::vector<int> v{3, 8, 1, 9, 4, 7};` | 9 ve true; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 088d7f0e | cümle | **`std::push_heap` aralığın son elemanını, ondan önceki elemanların oluşturduğu *heap*'e yerleştirir; `std::pop_heap` ilk elemanı aralığın sonuna taşır ve kalan elemanları yeniden *heap* yapar.** | [push.heap]/2-3, [pop.heap]/3 | doğru |
| aea0c80d | cümle | İkisi de eleman eklemez ya da silmez; kabın boyutu değişmez. | [push.heap]/3, [pop.heap]/3: yalnızca iteratör aralığı üzerinde çalışır | doğru |
| cfadaf6f | cümle | Bu yüzden `std::push_heap`'ten önce eleman kaba eklenir, `std::pop_heap`'ten sonra da kaptan silinir. | [push.heap]/2-3, [pop.heap]/3; [priqueue.members]/1, /4 (N4950 /6) aynı sıra | doğru |
| ea97db5d | cümle | `std::push_heap` çağrılmadan önce aralık boş olmamalı ve son eleman dışındaki elemanlar bir *heap* olmalıdır; `std::pop_heap` çağrılmadan önce aralık boş olmayan bir *heap* olmalıdır. | [push.heap]/2, [pop.heap]/2 | doğru |
| e67a739b | cümle | Bu koşullar sağlanmazsa davranış tanımsızdır. | [res.on.expects]/1 | doğru |
| 48c9d8cb | cümle | `std::pop_heap` ilk elemanla son elemanı takas eder ve son eleman dışındakileri yeniden *heap* yapar; çağrıdan sonra en büyük eleman aralığın sonundadır. | [pop.heap]/3 | doğru |
| a635e1c7 | cümle | İkisi de en fazla aralığın uzunluğunun logaritmasıyla orantılı sayıda karşılaştırma yapar: | [push.heap]/5 log(N), [pop.heap]/5 2log(N) | doğru |
| f756b8fa | kod | 4 satır, ilki: `v.push_back(10);` | Yorumlar doğru, v 6 elemanlı heap; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | uygun |
| c2c0a5d5 | cümle | `std::pop_heap` ile `pop_back` çağrıları sırayla yinelenirse elemanlar büyükten küçüğe doğru alınır: | [pop.heap]/3'ten çıkar; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | doğru |
| a54fab55 | kod | 6 satır, ilki: `std::vector<int> sonuc;` | sonuc 9 8 7 4 3 1, v boş; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | uygun |
| a3731830 | cümle | **`std::sort_heap` bir *heap*'i ölçüte göre sıralı bir aralığa dönüştürür.** | [sort.heap]/3, [alg.heap.operations]/3 | doğru |
| 408c199a | cümle | Aralık çağrıdan önce bir *heap* olmalıdır; değilse davranış tanımsızdır. | [sort.heap]/2; [res.on.expects]/1 | doğru |
| 34efd38f | cümle | Yukarıdaki döngünün tersine elemanlar kaptan silinmez, aralığın içinde sıralanır; `<` ile sıra küçükten büyüğedir. | [sort.heap]/3; [alg.sorting]/3, /5 | doğru |
| e41a7315 | cümle | Sıralanan aralık genel olarak artık bir *heap* değildir; aynı aralık yeniden bir *heap* olarak kullanılacaksa önce `std::make_heap` çağrılır. | [alg.heap.operations]/1.1: artan sıralı aralık genel olarak koşulu bozar; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | doğru |
| e72bbfef | kod | 3 satır, ilki: `std::vector<int> w{3, 8, 1, 9, 4, 7};` | w 1 3 4 7 8 9; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | uygun |
| 518900a0 | cümle | **Bütün *heap* algoritmaları son argüman olarak bir sıralama ölçütü alabilir; `std::push_heap`, `std::pop_heap` ve `std::sort_heap` çağrılırken aralık (`std::push_heap` için son eleman dışındaki elemanlar) o çağrıda kullanılan ölçüte göre bir *heap* olmalıdır, aksi hâlde davranış tanımsızdır.** | [push.heap]/2, [pop.heap]/2, [sort.heap]/2 (with respect to comp); [res.on.expects]/1; imzalar | doğru |
| d7bcbf2f | cümle | `std::is_heap`'in ise böyle bir ön koşulu yoktur; aralığın kullanılan ölçüte göre *heap* olup olmadığını sınar. | [is.heap]/1, /7: Preconditions yok | doğru |
| 4a175416 | cümle | *Heap* olmak bir ölçüte göre tanımlanır: bir ölçütle kurulmuş bir *heap*, başka bir ölçüte göre *heap* olmayabilir. | [alg.heap.operations]/1; test/kat.cpp (aynı aralık less'e göre heap, greater'a göre değil) | doğru |
| 88b4e4c7 | cümle | `std::greater` ölçütüyle ilk eleman en küçük eleman olur: | [alg.heap.operations]/1.1, [comparisons.greater]/1; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | doğru |
| f6f42268 | kod | 7 satır, ilki: `std::vector<std::string> ad{"kaan", "emine", "tugra"};` | Bütün front/back yorumları doğru; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | uygun |
| f42ca766 | cümle | Aynı döngüde `std::pop_heap`'e `ters` verilirse isimler alfabetik sırayla alınır: | [pop.heap]/3; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | doğru |
| 80467762 | kod | 6 satır, ilki: `std::vector<std::string> isimler;` | emine kaan tugra, ad boş; test/kitap22.cpp, clang++ ve g++-16, C++20/23 | uygun |
| dcbbd2fc | cümle | **`std::priority_queue`'nun (Kısım 23.16) davranışı standartta bu algoritmalarla tanımlanır.** Standart, `std::priority_queue`'nun `push` fonksiyonunu altta kullanılan kaba `push_back` ile ekleyip `std::push_heap` çağırmak, `pop` fonksiyonunu da `std::pop_heap` çağırıp `pop_back` ile silmek olarak tanımlar; bir kap ya da iteratör aralığı alan kurucu işlevleri de `std::make_heap` çağırır. | [priqueue.members]/1-2, /4 (N4950 /6); [priqueue.cons]/2, /4 (N4950 /6, /8), [priqueue.cons.alloc]: make_heap | doğru |
| 4afdc232 | cümle | `std::priority_queue` *heap* düzenini korur ama elemanlara yalnızca `top` üzerinden erişim verir. | [priority.queue] arayüzü: elemana erişen tek public üye top; c protected (23.16'da anlatılmış) | doğru |
| f172dbf0 | cümle | Elemanları dolaşmak ya da sonunda bütün elemanları sıralamak gerekiyorsa kap doğrudan *heap* algoritmalarıyla yönetilir. | Öneri; [priority.queue]'da iteratör ve sıralama üyesi yok, [sort.heap]/3 ile uyumlu | uygun |
| 3222f164 | atıf | Cilt I, Kısım 23.20 | 23.20 ölçüt koşulunu anlatıyor | uygun |
| 70dd086b | atıf | Cilt I, Kısım 23.13 | 23.13 katı zayıf sıralamayı anlatıyor | uygun |
| a59c3f9b | atıf | Cilt I, Kısım 23.2 | 23.2 rastgele erişimli iteratörü ve std::list'in kategorisini anlatıyor | uygun |
| 34e1696a | atıf | Cilt I, Kısım 23.16 | 23.16 std::priority_queue'yu anlatıyor | uygun |
| 3d79e357 | başlık | 23.22 *Heap* algoritmaları | İkili ağaç tanıtılmış; heap (çevrilmedi) ve ikili ağaç sözlükte (Cilt I 23.22) | uygun |

## 23.23 Sayısal algoritmalar

`cilt-1-temel/kisim-23-stl/23-23-sayisal-algoritmalar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bb9e999e | cümle | **`std::accumulate` ve `std::iota`, Kısım 23.18–23.22'deki algoritmaların aksine `<algorithm>` değil, `<numeric>` başlık dosyasındadır.** Bu alt bölüm `<numeric>`'teki algoritmalardan bu ikisini anlatır: bir aralığın elemanlarını tek bir değerde toplayan `std::accumulate` ve bir aralığa ardışık değerler yazan `std::iota`. | [numeric.ops.overview]: iki algoritma da <numeric> özetinde; 23.18–23.22'deki algoritmaların hepsi <algorithm>'de; [accumulate]/2, [numeric.iota]/2 | doğru |
| 98a87483 | cümle | **`std::accumulate` aralığın elemanlarını, verilen ilk değerden başlayarak sırayla toplar ve sonucu döndürür.** Algoritma, ilk değerle başlayan bir toplayıcı tutar ve aralığın her elemanı için baştan sona sırayla toplayıcıya `std::move(toplayıcı) + eleman` sonucunu atar (taşıma: Kısım 13.7). | [accumulate]/2 (N4861, N4950): acc = std::move(acc) + *i, [first, last) içinde sırayla | doğru |
| ef9229c4 | cümle | İlk değer her zaman verilir; aralık boşsa sonuç ilk değerin kendisidir. | [accumulate]/2 ve dipnotu: ilk değer her zaman istenir; test | doğru |
| ee496537 | cümle | Girdi iteratörü yeterlidir (Kısım 23.2): | [accumulate]: InputIterator; [algorithms.requirements] | doğru |
| 547e6f46 | kod | 3 satır, ilki: `std::vector<int> v{1, 3, 5, 7, 9};` | test: 25 ve 100 (iki derleyici, C++20/23) | uygun |
| 26550561 | cümle | **Toplayıcının ve sonucun türü, ilk değerin türüdür.** Her adımın sonucu toplayıcıya atanır; toplayıcının türü değişmez. | [accumulate]: dönüş türü ve acc'nin türü T, init değerle alınan parametre; test | doğru |
| 8f3c1496 | cümle | Bu yüzden `double` elemanları `0` ilk değeriyle toplamak her adımda kesirli kısmı keser; ilk değer `0.0` verilmelidir. | [accumulate]/2: acc = std::move(acc) + *i, acc int; [conv.fpint]/1; test | doğru |
| 33b0c497 | cümle | Aynı nedenle `std::string` elemanları birleştirirken ilk değer bir `std::string` olmalıdır: `"ad: "` gibi bir yazı sabiti verilirse toplayıcının türü `const char*` olur ve `const char*` ile `std::string`'in toplamı olan `std::string` bu toplayıcıya atanamaz: | [accumulate]/2: acc = std::move(acc) + *i ve T, init'in türüdür; const char* ile std::string'in toplamı std::string'dir. Sınandı: yazı sabitiyle çağrı iki derleyicide de derlenmiyor. | doğru |
| 2a0892a4 | kod | 5 satır, ilki: `std::vector<double> d{0.5, 0.5, 0.5};` | test: 0, 1.5, "ad: aliveliayse"; türler static_assert ile sınandı | uygun |
| 7f060c2a | cümle | **`std::accumulate` dördüncü argüman olarak, toplama yerine kullanılacak iki parametreli bir çağrılabilir alabilir.** Çağrılabilirin birinci parametresi toplayıcı, ikincisi sıradaki elemandır; toplayıcı çağrılabilire taşınarak (`std::move(toplayıcı)`) verildiği için birinci parametre `const` olmayan bir L-Value referansı olamaz. | [accumulate]/2: binary_op(std::move(acc), *i); [dcl.init.ref]/5; test: int& parametre iki derleyicide de hata | doğru |
| 8f30b847 | cümle | Çağrılabilirin döndürdüğü değer toplayıcıya atanır. | [accumulate]/2: acc = binary_op(...) | doğru |
| 37389b98 | cümle | Çağrılabilir aralığın elemanlarını değiştirmemeli ve aralığın iteratörlerini geçersiz kılmamalıdır; aksi hâlde davranış tanımsızdır. | [accumulate]/1 (Preconditions): binary_op neither modifies elements nor invalidates iterators or subranges; [res.on.required] | doğru |
| 46a22ce1 | cümle | Elemanları çarpmak için ilk değer elemanların türünden `1` verilir (ör. `double` için `1.0`); elemanların bir özelliğini toplamak için ilk değer o özelliğin türünden seçilir: | [accumulate]/2: sonuç türü T; ilk değerin türü belirler | doğru |
| e85479d1 | kod | 6 satır, ilki: `int carpim = std::accumulate(v.begin(), v.end(), 1,` | test: 945 ve 11 | uygun |
| ee8a666f | not | Standart Notu — C++20 | P0616R0 (hedef C++20); N4659 [accumulate] std::move'suz, N4861 std::move'lu | doğru |
| c4a0f046 | cümle | **C++20 öncesi:** Toplayıcı `std::move` uygulanmadan, L-Value olarak verilirdi: `toplayıcı + eleman`, `çağrılabilir(toplayıcı, eleman)`. | N4659 [accumulate]/2: acc = acc + *i, acc = binary_op(acc, *i) | doğru |
| 1d12bfc7 | cümle | Bu yüzden `std::string` gibi türlerde `+` her adımda toplayıcının bir kopyasını üretirdi; çağrılabilirin birinci parametresi `const` olmayan bir L-Value referansı da olabilirdi. | N4659 [accumulate]/2; P0616R0 §1 (LWG 2055): s+t iki yazıyı da yeni alana kopyalar; L-Value acc T& parametreye bağlanır | doğru |
| 4eb648d4 | cümle | **C++20 ile:** İki biçimde de toplayıcı taşınarak verilir: `std::move(toplayıcı)`; birinci parametre artık `const` olmayan bir L-Value referansı olamaz. | N4861 [accumulate]/2; test: int& parametre hata | doğru |
| 87c4bca5 | cümle | **Neden değişti:** `std::string` gibi türlerde her adımda bütün toplayıcının kopyalanmasını önlemek için (P0616R0). | P0616R0 §1 ve §3: yazı toplamada karesel kopyalamayı önlemek, iç durumun kopyalanmasından kaçınmak | doğru |
| 24352c05 | cümle | **`std::iota` aralığın elemanlarına, verilen değerden başlayarak ardışık değerler atar.** Aralığın her elemanına sırayla değerin o anki hâli atanır ve değere ön ek `++` operatörü uygulanır (`int`, `double` gibi sayısal türlerde bu, 1 eklemektir); aralık kaç elemanlıysa o kadar atama ve artırma yapılır. | [numeric.iota]/2-3: her eleman için *i = value yazılır, value ++value ile artırılır; tam last - first atama ve artırma yapılır. | doğru |
| 498611f6 | cümle | İleri iteratör ister. | [numeric.iota]: ForwardIterator; [algorithms.requirements]. C++23'ün ranges::iota'sı ayrı bir şablon | doğru |
| 227c3812 | cümle | Değerin türü için ön ek `++` geçerli olmalı ve bu tür elemanın türüne dönüşebilmelidir; değilse çağrı sentaks hatasıdır. | [numeric.iota]/1 Mandates: T, iteratörün değer türüne dönüşebilmeli ve ++val geçerli olmalıdır; n4861 ve n4950 aynı. Sınandı. | doğru |
| 5986c85c | cümle | Ön ek `++` operatörünü *overload* eden bir sınıf türü de kullanılabilir (Kısım 14.6). | [numeric.iota]/1 yalnızca ++val'in geçerli olmasını ve dönüşümü ister; ++'yı 10 artıran bir sınıfla 1, 11, 21 elde edildi. 14.6 ön ek ++'yı anlatıyor. | doğru |
| aefda8d1 | cümle | `int` ve `double` ile: | giriş cümlesi | uygun |
| 0283aad7 | kod | 4 satır, ilki: `std::vector<int> n(5);` | test: 10 11 12 13 14; 0.5 1.5 2.5 | uygun |
| 433ba354 | atıf | Cilt I, Kısım 23.18 | 23.18–23.22 <algorithm> algoritmalarını anlatıyor | uygun |
| 689aa274 | atıf | Cilt I, Kısım 13.7 | 13.7 taşımayı ve std::move ile işaretlemeyi anlatıyor | uygun |
| 3df7990d | atıf | Cilt I, Kısım 23.2 | 23.2'de girdi iteratörü tabloda | uygun |
| 7f2b0280 | atıf | Cilt I, Kısım 14.6 | 14.6 önek ++ overload'unu anlatıyor | uygun |
| ddc5a3fa | başlık | 23.23 Sayısal algoritmalar | terimler sözlüğe uygun (tek istisna 0ff26215'te) | uygun |

## 23.24 Bir kap olarak `std::string`

`cilt-1-temel/kisim-23-stl/23-24-bir-kap-olarak-std-string.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2daabc43 | cümle | **`std::string`, karakterleri eleman olarak tutan bir kaptır.** Standart onu bir **bitişik kap** *(contiguous container)* olarak tanımlar: iteratörleri bitişik iteratördür (Kısım 23.2), karakterler bellekte `std::vector`'deki gibi art arda durur. | [basic.string]/2 (N4950 [basic.string.general]/2): contiguous container; [container.requirements.general]; test: contiguous_iterator | doğru |
| 4efad978 | cümle | Kısım 23.4'teki sıralı kaplar arasında sayılmaz, ama Kısım 23.5'teki ortak işlemlerden `emplace` ailesi dışındakiler onda da vardır. | [basic.string.general] özeti: 23.5'teki size, empty, clear, push_back, pop_back, insert, erase, front, back var, emplace ve emplace_back yok; [sequence.reqmts] listesinde değil | doğru |
| 198dd0d2 | cümle | Kısım 23.7'deki algoritmalar onun iteratörleriyle çağrılabilir. | [string.iterators]; [basic.string]/2: iteratörler rastgele erişimli ve bitişik | doğru |
| 98f6b9d7 | cümle | `std::vector`'den bir farkı, karakterlerin ardında (boş yazıda da) her zaman değeri `'\0'` olan bir boş karakter bulunmasıdır; bu karakter `size()`'a katılmaz ve `s[s.size()]`'in boş karakteri vermesinin (Kısım 20.2) nedeni de budur. | [basic.string]/3: data() + size() boş sonlandırıcıyı gösterir; [string.access]/2; test (boş yazı dahil) | doğru |
| 814f0f95 | cümle | **Yazı, kaplar gibi iteratörle ya da aralık tabanlı `for` döngüsüyle dolaşılır (Kısım 23.3).** Kısım 20.2'deki gibi indisle ya da `at` ile de dolaşılabilir; dolaşırken indis `0`'dan başlar ve `size()`'dan küçük kaldıkça (`i < s.size()`) ilerler. | [string.iterators], [string.access]/1-6; [stmt.ranged]/1 | doğru |
| d5aafc89 | cümle | Döngü değişkeni `char` ise karakterin kopyasını alır, `const char&` ise karakteri yalnızca okur; karakterler `char&` ile yerinde değiştirilebilir. | [stmt.ranged]/1: döngü değişkeni *begin ile kurulur; [string.iterators] | doğru |
| 7dbcdab8 | cümle | `front` ve `back` ilk ve son karakterin referansını (`const` bir yazıda `const` referansını) döndürür; boş bir yazıda çağrılmaları tanımsız davranıştır: | [string.access]/7-10 (Preconditions: !empty()); const üye const charT& döndürür | doğru |
| 86924b37 | kod | 8 satır, ilki: `std::string s{"2024"};` | test: 2 0 2 4; 3024; 3025; 3-25 | uygun |
| 1432baa8 | cümle | **Kapasite fonksiyonları `std::vector`'dekilerle aynı adları ve aynı temel anlamı taşır (Kısım 23.8).** `capacity()` yazı için ayrılmış yerin büyüklüğünü (karakter sayısı olarak) verir. | [string.capacity]/7 (N4950 /12): ayrılmış yerin büyüklüğü; [vector.capacity] ile aynı adlar | doğru |
| 4cf35e63 | cümle | `reserve(n)` kapasite `n`'den küçükse yeniden yer ayırıp kapasiteyi en az `n` yapar, değilse yeniden yer ayırmaz ve kapasiteyi değiştirmez; yazının uzunluğu önceden kestirilebiliyorsa yerin bir kerede ayrılması için çağrılır. | [string.capacity]/9 (N4861, N4950 /14): yalnızca kapasite argümandan küçükse yeniden yer ayrılır, değilse capacity() eski değerinde kalır | doğru |
| 5c6c65ed | cümle | `std::vector`'de `reserve`'den sonraki eklemeler kapasite aşılana kadar yeniden yer ayırmaz; standart `std::string` için böyle bir güvence vermez. | [vector.capacity]: "No reallocation shall take place during insertions that happen after a call to reserve()"; [string.capacity] ve [string.require]/4'te karşılığı yok (N4861, N4950) | doğru |
| acbc7b72 | cümle | `shrink_to_fit()`, kapasitenin `size()`'a indirilmesi için bağlayıcı olmayan bir istektir. | [string.capacity]/11 (N4950 /16): non-binding request | doğru |
| 3fca80c9 | cümle | `resize(n)` yazıyı `n` karaktere getirir: kısaltırken sondaki karakterleri siler, uzatırken sona boş karakter, `resize(n, c)` biçiminde ise `c` ekler. | [string.capacity]/5-6: sondakileri siler ya da c ekler; resize(n) = resize(n, charT()) | doğru |
| 1cb1f866 | cümle | Standart, kapasitenin `size()`'dan küçük olmamasını şart koşar; hangi değerleri alacağını ise belirlemez (kısa yazılar için Kısım 20.6): | [basic.string]/3: size() <= capacity(); kapasite değerleri belirlenmemiş ([string.capacity]) | doğru |
| 541abbca | kod | 7 satır, ilki: `std::string t;` | test: yorumlar doğru, reserve(10) kapasiteyi değiştirmedi | uygun |
| 1133a1fe | not | Standart Notu — C++20 | P0966R1; N4659 ile N4861 [string.capacity] farkı; [depr.string.capacity] | doğru |
| 591c3bc0 | cümle | **C++20 öncesi:** `reserve` kapasiteyi küçültmeyi de isteyebilirdi: argüman kapasiteden küçükse çağrı bağlayıcı olmayan bir küçültme isteğiydi; argümanın varsayılan değeri `0` idi. | N4659 [string.capacity]/11 notu: capacity()'den küçük argüman non-binding shrink request; reserve(size_type res_arg = 0) | doğru |
| ed1cf29d | cümle | **C++20 ile:** `reserve(n)` kapasiteyi küçültmez. | N4861 [string.capacity]/9: yeniden yer ayrılmazsa kapasite değişmez | doğru |
| 5c884c06 | cümle | Argümansız `reserve()` artık önerilmiyor; kapasitenin `size()`'a indirilmesi için hâlâ bağlayıcı olmayan bir istektir. | [depr.string.capacity]/1-2 (N4861 ve N4950): Ek D'de, non-binding shrink to fit request | doğru |
| 197c5952 | cümle | Küçültmek için `shrink_to_fit` kullanılır. | [string.capacity]/11; P0966R1 §2 | doğru |
| 7add5a66 | cümle | **Neden değişti:** İsteğe bağlı küçültme beklenmedik yeniden yer ayırmalara yol açıyor, gerçeklemeden gerçeklemeye farklı davranıyor ve `std::vector`'ün `reserve`'iyle tutarsızdı (P0966R1). | P0966R1, 2. bölüm (Summary): beklenmedik ve pahalı yeniden yer ayırmalar, gerçeklemeler arası farklı davranış ve vector::reserve ile tutarsızlık gerekçe olarak sayılıyor. | doğru |
| bde189e6 | cümle | **İteratör geçersizleşmesi kuralları `std::string`'de `std::vector`'dekinden (Kısım 23.6) daha geniştir.** Bir yazının karakterlerini gösteren iteratörler, göstericiler ve referanslar, yazı `const` olmayan bir yazıya referans alan bir standart kütüphane fonksiyonuna (ör. `std::getline`) verildiğinde ya da yazının `const` olmayan bir üye fonksiyonu çağrıldığında geçersizleşebilir. | [string.require]/4.1-4.2 ve dipnotu (getline örneği); N4861 ile N4950 aynı | doğru |
| e6115ee7 | cümle | İstisna olan üye fonksiyonlar, kendileri yazıyı değiştirmeyen erişim fonksiyonlarıdır: `[]`, `at`, `data`, `front`, `back`, `begin`, `end`, `rbegin` ve `rend`. | [string.require]/4.2: liste birebir; cbegin gibi const üyeler zaten kuralın dışında | doğru |
| 93a90df8 | cümle | Örneğin `shrink_to_fit` yeniden yer ayırırsa bütün iteratörler, göstericiler ve referanslar, `end()` iteratörü de dahil, geçersizleşir. | [string.capacity]/13 (N4950 /18): past-the-end iteratör de dahil | doğru |
| e6b83258 | cümle | Yani `push_back`, `+=`, `insert` gibi bir çağrıdan sonra elinizdeki iteratörlere güvenmeyin; Kısım 20.5'teki `c_str()` göstericisi için de kural budur. | [string.require]/4 (References, pointers, and iterators); [string.accessors] | doğru |
| 1d11288d | cümle | **`insert` ve `erase`'in iteratör alan biçimleri de vardır.** Kısım 20.4'teki indis alan biçimler `*this`'i döndürür; iteratör alan biçimler ise kaplardaki gibi (Kısım 23.8) iteratör döndürür. | [string.insert]/10, 13, 17, 20, 24; [string.erase]/3, 7, 11 | doğru |
| f20e752f | cümle | `insert(konum, c)`, `insert(konum, n, c)` ve `insert(konum, {...})` karakterleri verilen konumun önüne ekler ve eklenen ilk karakteri (hiç karakter eklenmezse `konum`'u) gösteren iteratörü döndürür. | [string.insert]/16-20, 25: n == 0 ya da boş listede p döner | doğru |
| bc761282 | cümle | `erase(konum)` ve `erase(ilk, son)` karakterleri siler ve silinenlerden sonra gelen karakteri (`ilk == son` ise `son`'un gösterdiği karakteri) gösteren iteratörü, böyle bir karakter yoksa `end()`'i döndürür; `erase(konum)`'daki `konum` bir karakteri göstermelidir; `erase(end())` tanımsız davranıştır: | [string.erase]/4 (dereferenceable), /7, /11; önkoşula uyulmaması tanımsız | doğru |
| 2147381b | kod | 6 satır, ilki: `std::string a{"berker"};` | test: bütün ara değerler ve *it yorumları doğru | uygun |
| 235e7eeb | cümle | **Algoritmalar `std::string`'e de uygulanır (Kısım 23.20).** `std::reverse` karakterlerin sırasını tersine çevirir. | [alg.reverse]; [basic.string]/2; test | doğru |
| 6c41f80c | cümle | `std::sort` karakterleri `char` değerlerine göre sıralar; standart yalnızca rakamların değerlerinin `'0'`'dan `'9'`'a birer artarak sıralandığını güvence altına alır, harflerin değerleri karakter kodlamasına bağlıdır. | N4861 [lex.charset]/3, N4950 [lex.charset]/9: rakamlar birer artar, gerisi gerçeklemeye bağlı; [alg.sort] | doğru |
| c6935e65 | cümle | Belirli bir değere eşit bütün karakterleri silmek için Kısım 23.7'deki *remove-erase* deyimi ya da C++20'de gelen ve silinen karakter sayısını döndüren `std::erase` kullanılır; `std::erase`'in `std::string` için olan biçimi `<string>` başlık dosyasında bildirilir: | [string.erasure]/1: erase(basic_string&, const U&), size_type döndürür; [string.syn]; C++20'de eklendi | doğru |
| 26b1ae72 | kod | 6 satır, ilki: `std::string b{"30521"};` | test: 12503, 01235, 1235, 135, n == 1 | uygun |
| 4055432b | atıf | Cilt I, Kısım 23.2 | 23.2 bitişik iteratörü tanıtıyor, std::string'i örnek veriyor | uygun |
| 0c8a7c57 | atıf | Cilt I, Kısım 23.4 | 23.4 sıralı kaplar tablosu; std::string listede yok | uygun |
| cb1897a5 | atıf | Cilt I, Kısım 23.5 | 23.5 ortak işlemler ve emplace ailesi | uygun |
| 938e1920 | atıf | Cilt I, Kısım 23.7 | 23.7 algoritmalar ve remove-erase deyimi | uygun |
| 5be5e23b | atıf | Cilt I, Kısım 20.2 | 20.2 indis, at ve s2[s2.size()] | uygun |
| de7ca98b | atıf | Cilt I, Kısım 23.3 | 23.3 aralık tabanlı for | uygun |
| 4f683d1a | atıf | Cilt I, Kısım 23.8 | 23.8 kapasite fonksiyonları, insert ve erase'in dönüş değerleri | uygun |
| 2c665149 | atıf | Cilt I, Kısım 20.6 | 20.6 küçük yazı optimizasyonu | uygun |
| e6b70297 | atıf | Cilt I, Kısım 23.6 | 23.6 vector kuralı; std::string için 23.24'e gönderiyor | uygun |
| 59f878f5 | atıf | Cilt I, Kısım 20.5 | 20.5 c_str() göstericisinin geçersizleşmesi | uygun |
| 2b64b16b | atıf | Cilt I, Kısım 20.4 | 20.4 indis alan insert ve erase | uygun |
| 56c8758b | atıf | Cilt I, Kısım 23.20 | 23.20 std::reverse'ü std::string ile de gösteriyor, std::sort orada | uygun |
| 04930d7e | başlık | 23.24 Bir kap olarak `std::string` | bitişik kap (contiguous container) tanıtılmış, sözlükte var | uygun |

## 23.25 `std::pair`

`cilt-1-temel/kisim-23-stl/23-25-std-pair.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7f5c851e | cümle | **`std::pair`, türleri farklı olabilecek iki değeri tek bir nesnede tutan sınıf şablonudur.** `<utility>` başlık dosyasındadır. | [pairs.pair], [utility.syn] | doğru |
| acc7d193 | cümle | `std::pair<T1, T2>`'nin `T1` türünden `first` ve `T2` türünden `second` adlı iki `public` veri elemanı vardır; bu iki tür `first_type` ve `second_type` tür eş isimleriyle de kullanılabilir (örneğin `std::pair<int, double>::first_type`, `int`'tir). | [pairs.pair] sınıf tanımı: struct, T1 first, T2 second, first_type, second_type | doğru |
| f872748a | cümle | Kısım 23.13'te `insert`'ün dönüş değeri, Kısım 23.14'te `std::map`'in elemanları olarak geçti. | 23.13'te insert'ün dönüş türü, 23.14'te value_type olarak geçiyor | uygun |
| 8c131165 | cümle | **Varsayılan kurucu işlev iki elemanı da value-initialization ile (Kısım 3.3) oluşturur; iki değer alan kurucu işlev elemanları sırayla bu değerlerle kurar:** | [pairs.pair]/6 ve /9: varsayılan kurucu işlev first ve second'a value-initialization uygular, iki değerli olan x ve y ile kurar. n4861 ve n4950 aynı. | doğru |
| 9843f55a | kod | 4 satır, ilki: `std::pair<int, double> p1;                   // p1.first: 0, p1.second: 0.0` | test | uygun |
| f2ba5d56 | cümle | **Şablon argümanları yazılmadan da çift oluşturulabilir.** C++17'den itibaren CTAD (Kısım 22.4) türleri kurucu işlevin argümanlarından çıkarır; C++17 öncesinde türleri yazmadan çift oluşturmanın yolu `std::make_pair`'di. | [pairs.pair]: pair(T1, T2) -> pair<T1, T2>; [over.match.class.deduct]; CTAD C++17, make_pair C++98'den beri | doğru |
| 9390df58 | cümle | `std::make_pair` (Kısım 23.14) de türleri argümanların türlerinden çıkaran bir fonksiyon şablonudur. | [pairs.spec]/5 | doğru |
| c35e6692 | cümle | Aşağıdaki örneklerde ikisi aynı çift türünü verir: ikisi de çiftin eleman türlerini belirlerken dizi türünü gösterici türüne çevirir (Kısım 4.3), bu yüzden `"bir"` yazı sabitinden `const char*` elde edilir: | [pairs.pair] çıkarım kılavuzu parametreyi değerle alır; [pairs.spec]/5 unwrap_ref_decay_t; test | doğru |
| f3b92a75 | kod | 8 satır, ilki: `std::pair p3{12, 5.6};                 // std::pair<int, double>` | test: türler static_assert ile sınandı | uygun |
| 3e31c2a3 | cümle | **Elemanları karşılaştırılabildiği sürece aynı türden iki çift `==`, `!=` ve sıralama operatörleriyle karşılaştırılabilir.** Karşılıklı elemanları `==` ile eşit olan iki çift eşittir. | [pairs.spec]/1-2. C++23'te farklı türden çiftler de karşılaştırılır (LWG 3865), cümle bunu dışlamıyor | doğru |
| 0719cc44 | cümle | Sıralama sözlük sırasıyladır (Kısım 23.18): `first`'ü küçük olan çift küçüktür; `first`'ler eşdeğerse, yani hiçbiri ötekinden küçük değilse, `second`'lar karşılaştırılır. | [pairs.spec]/2 (n4950 /3) ve synth-three-way ([expos.only.func]/2, n4950 [expos.only.entity]/2): sonuç 0'dan farklıysa first belirler, değilse second'a geçilir. Sıralanamaz durum sonraki cümlede ayrılıyor. | doğru |
| 3b2a9b67 | cümle | (Karşılaştırma iki `first`'ü birbirine göre sıralanamaz buluyorsa, örneğin gerçek sayılardan biri NaN ise, C++20'den itibaren `second`'lara bakılmaz, çiftler de birbirine göre sıralanamaz; Cilt II, Kısım 16.4.) | [pairs.spec]/2: c != 0 ise c döndürülür; unordered 0'a eşit olmadığından second'a bakılmaz. Sınandı: NaN'lı çiftlerde <, <=, >= false ve <=> sonucu unordered. | doğru |
| 9304fe50 | cümle | Sıralama operatörlerinin kullanılabilmesi için elemanların `<` ile karşılaştırılabilmesi yeterlidir. | synth-three-way yalnızca t < u ve u < t ister, <=> yoksa < kullanır ([expos.only.func]/2). Yalnızca <'ü olan bir sınıfla sınandı. | doğru |
| 5224638f | cümle | Bu yüzden aşağıdaki `v` gibi, birbirine göre sıralanamayan çiftler içermeyen bir aralık ölçüt verilmeden `std::sort` ile sıralanabilir (Kısım 23.20): | [alg.sorting] katı zayıf sıralama ister; sıralanamayan çift içermeyen std::pair<std::string, int> aralığında varsayılan < bunu sağlar. Örnekteki sıra doğru. | doğru |
| 1c5827b7 | kod | 2 satır, ilki: `std::vector<std::pair<std::string, int>> v{{"alican", 1}, {"ali", 3}, {"ali", 1}};` | test: ali 1, ali 3, alican 1 | uygun |
| 3e1d17aa | cümle | **Elemanları takas edilebildiği sürece aynı türden iki çiftin elemanları `p.swap(q)` ya da `std::swap(p, q)` ile karşılıklı takas edilir.** `first`'ü `const int` olan bir çift, örneğin `std::map<int, std::string>`'in bir elemanı, bu yüzden takas edilemez. | [pairs.pair]/35-36, [pairs.spec]/3-4; N4950 [pairs.pair]/51 (is_swappable_v); test: const int first ile p.swap(q) ve std::swap hata | doğru |
| 7e336009 | cümle | **Elemanları karşılık gelen elemanların `const` hâllerinden kurulabildiği sürece bir çift, başka türlerden bir çiftten kurulabilir; karşılık gelen elemanların `const` hâlleri kendi elemanlarına atanabildiği sürece ona başka türlerden bir çift atanabilir.** Elemanın türü bir referanssa kurma için bu yetmez; o referansın, eleman dönüştürülürken oluşan geçici bir nesneye bağlanması gerekiyorsa sentaks hatası olur. | [pairs.pair]/14 ve /25 (n4950 /15 ve /26) const U1& ve const U2& ile kurma ve atama koşullarını verir. Geçiciye bağlanan referans [class.base.init]/8 gereği, C++23'te ayrıca silinmiş kurucu işlevle hatadır; sınandı. | doğru |
| a67a0982 | cümle | Kaynak çiftin kendisi geçiciyse referans onun elemanına bağlanabilir; bu derlenir, ama kaynak çift yok olunca referans geçersiz kalır. | [pairs.pair]/18 (n4950 /16): first, std::forward<U1>(p.first) ile kurulur, referans kaynak çiftin elemanına bağlanır. Sınandı: C++20 ve C++23'te derleniyor. | doğru |
| cfcfa279 | cümle | Başka türlerden bir çiftle kurmayı ve atamayı sağlayan kurucu işlev ve atama fonksiyonu üye şablonlardır (Kısım 22.4). | [pairs.pair]: başka türden çift alan kurucu işlevler ve operator= template<class U1, class U2> ile bildirilir. 22.4 üye şablonu anlatıyor. | doğru |
| 234dca8b | cümle | `const` olmayan kaynak çift geçici bir nesneyse (Kısım 12.17) ya da `std::move` ile verilmişse (Kısım 2.4.7) elemanları mümkünse taşınarak (Kısım 13.7), değilse kopyalanarak kullanılır; bu yüzden bu durumda *move-only* türden (Kısım 23.13) elemanlar da kullanılabilir. | [pairs.pair]/17-18, /32-33: std::forward<U1>(p.first) | doğru |
| 5263a113 | cümle | `std::pair<long, std::string>` nesnesine `std::pair<int, const char*>` nesnesi atanabilir, çünkü `long`'a `int`, `std::string`'e `const char*` atanabilir. | [pairs.pair]/25-26; test | doğru |
| 1fb13fd5 | cümle | Aşağıdaki son atama ise sentaks hatasıdır: | [pairs.pair]/25: is_assignable_v sağlanmaz, uygun aday kalmaz; test: iki derleyicide hata | doğru |
| 3178ae52 | kod | 6 satır, ilki: `class Veri { };` | test: son satır hata, öbürleri derlendi | uygun |
| 8bd26e3b | cümle | **Bir fonksiyondan iki değer döndürmek için çift döndürülebilir.** Dönen çiftin elemanları yapısal bağlamayla (Kısım 4.7) iki ayrı ada bağlanabilir: | [dcl.struct.bind]/4; [pair.astuple] | doğru |
| cf7beb94 | kod | 8 satır, ilki: `std::pair<int, int> bol(int a, int b)` | test: 3 ve 2 | uygun |
| f26189d2 | cümle | **`std::get` ile elemanlara sıra numarasıyla ya da türüyle de erişilebilir.** `std::get<0>(p)` `first`'e, `std::get<1>(p)` `second`'a bir referanstır. | [pair.astuple]/3-4 | doğru |
| 30da4f6b | cümle | Elemanlardan birinin türü yazılarak da erişilebilir (`std::get<int>(p)` gibi); yazılan tür çiftin eleman türlerinden biriyle (`const` dahil) aynı olmalı ve çiftte yalnızca bir kez geçmelidir, aksi hâlde sentaks hatasıdır. | [pair.astuple]/5-8 (Mandates: T1 and T2 are distinct); test: iki int'li çift ve const int'e get<int> hata | doğru |
| e4f5d26b | cümle | Sıra numarası derleme zamanında bilinen 0 ya da 1 olmalıdır, aksi hâlde sentaks hatasıdır. | [pair.astuple]/3 (Mandates: I < 2); [temp.arg.nontype]; test | doğru |
| 01460f2c | cümle | Sıra numarasıyla kullanılan `std::get`, yapısal bağlamanın `std::pair` için kullandığı arayüzün (Kısım 4.7) bir parçasıdır: | [dcl.struct.bind]/4: get<i>(e); [pair.astuple] | doğru |
| 2ed95858 | kod | 5 satır, ilki: `std::pair<int, std::string> p{3, "uc"};` | test: son satır hata, öbürleri doğru | uygun |
| 3be31af5 | atıf | Cilt I, Kısım 23.13 | 23.13 insert'ün dönüş değeri ve move-only | uygun |
| db7fa435 | atıf | Cilt I, Kısım 23.14 | 23.14 map elemanları ve std::make_pair | uygun |
| cfbf1dd4 | atıf | Cilt I, Kısım 3.3 | 3.3 value-initialization | uygun |
| 13e0410c | atıf | Cilt I, Kısım 22.4 | 22.4 CTAD ve üye şablon | uygun |
| 9085eeb7 | atıf | Cilt I, Kısım 4.3 | 4.3 dizinin göstericiye çürümesi | uygun |
| a8ee4fa2 | atıf | Cilt I, Kısım 23.18 | 23.18 sözlük sırasını lexicographical_compare ile anlatıyor | uygun |
| 925741dd | atıf | Cilt II, Kısım 16.4 | Giderildi: çiftin karşılaştırma kuralı artık 23.25'in kendisinde anlatılıyor. Atıf yalnızca sıralanamama durumu için duruyor; 16.4 bunu std::partial_ordering ve NaN ile veriyor. | uygun |
| 250e4c48 | atıf | Cilt I, Kısım 23.20 | 23.20 std::sort | uygun |
| a56eed62 | atıf | Cilt I, Kısım 12.17 | 12.17 geçici nesneler | uygun |
| 9414deee | atıf | Cilt I, Kısım 2.4.7 | 2.4.7 std::move | uygun |
| f63fe168 | atıf | Cilt I, Kısım 13.7 | 13.7 taşıma; const R-Value'da kopyalayan fonksiyonun seçildiği de orada | uygun |
| 15215c5f | atıf | Cilt I, Kısım 4.7 | 4.7 yapısal bağlama; std::pair'in bir arayüz üzerinden ayrıştırıldığını söylüyor, ayrıntıyı Cilt II 4.14'e bırakıyor | uygun |
| d7f37e42 | başlık | 23.25 `std::pair` | Giderildi: çift, 23.13'te İngilizcesiyle (pair) tanıtılıyor ve sözlükte 23.13, ayrıntısı 23.25 olarak kayıtlı. | uygun |

## 23.26 `std::tuple`

`cilt-1-temel/kisim-23-stl/23-26-std-tuple.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 108da140 | cümle | **`std::tuple`, türleri farklı olabilecek istenen sayıda değeri tek bir nesnede tutan sınıf şablonudur.** `<tuple>` başlık dosyasındadır. | [tuple.syn], [tuple.tuple] | doğru |
| 9cdefc84 | cümle | Bu türden nesnelere **demet** *(tuple)*, demetin tuttuğu değerlere de demetin öğeleri denir. | demet (tuple) tanıtılmış, sözlükte var | uygun |
| 0a2c509b | cümle | `std::tuple`'ın şablon parametresi bir parametre paketidir (Kısım 22.3): `std::tuple<int, double, std::string>` üç öğeli bir demet türüdür. | [tuple.tuple]: template<class... Types> class tuple | doğru |
| b02eebc1 | cümle | İki öğeli bir demet `std::pair`'e (Kısım 23.25) benzer, ama `std::tuple`'ın `first` ve `second` gibi adı olan veri elemanları yoktur; öğelere `std::get` ile erişilir. | [tuple.tuple] üyeleri; [tuple.elem] | doğru |
| 42f95a62 | cümle | **Varsayılan kurucu işlev her öğeyi value-initialization ile (Kısım 3.3) oluşturur; öğe sayısı kadar değer alan kurucu işlev her öğeyi karşılık gelen değerle kurar.** Şablon argümanları yazılmazsa CTAD (Kısım 22.4) öğe türlerini argümanların türlerinden çıkarır; `"ali"` yazı sabitinden, Kısım 23.25'teki gibi, `const char*` elde edilir: | [tuple.cnstr]/6 ve /9 (n4950 /7 ve /10): value-initialization ve karşılık gelen parametreyle kurma. tuple t3{7, 2.5, "ali"} türü tuple<int, double, const char*> olarak sınandı. | doğru |
| 1846656f | kod | 3 satır, ilki: `std::tuple<int, double, std::string> t1;              // 0, 0.0, ""` | test | uygun |
| 8e21816b | cümle | **`std::get<N>(t)`, `t`'nin `N` numaralı öğesine bir referanstır; öğeler 0'dan başlayarak numaralanır.** Referans döndüğü için demet de öğenin türü de `const` değilse öğeye bu yolla değer de atanabilir. | [tuple.elem]/1-4; test | doğru |
| fff0274e | cümle | `N` derleme zamanında bilinen ve öğe sayısından küçük bir değer olmalıdır, aksi hâlde sentaks hatasıdır; bu yüzden öğeler bir döngü değişkeniyle tek tek dolaşılamaz (öğeler üzerinde dolaşmanın bir yolu: Cilt II Kısım 4.13). | [tuple.elem]/1 (Mandates: I < sizeof...(Types)); [temp.arg.nontype]; test | doğru |
| 07c07a18 | cümle | Öğe türü yazılarak da erişilebilir (`std::get<double>(t)` gibi); yazılan tür demetin öğe türlerinden biriyle (`const` ve `&` dahil) aynı olmalı ve demette yalnızca bir kez geçmelidir, aksi hâlde sentaks hatasıdır. | [tuple.elem]/5 (Mandates: exactly once) ve /7 örneği; test: int& öğeye get<int> hata | doğru |
| 1f9305e0 | cümle | Tür eş ismi yeni bir tür oluşturmaz (Kısım 16.1): `using Yas = int;` bildirildiyse `std::get<Yas>(t)` aslında `std::get<int>(t)`'dir; aynı türü gösteren iki eş isim demetin iki öğesinin türü olarak yazılırsa (`using Ucret = int;` ile `std::tuple<Yas, Ucret>` gibi) o tür demette iki kez geçer ve o türle erişim sentaks hatasıdır: | [dcl.typedef]/1; [tuple.elem]/5; test: std::tuple<Yas, Ucret> ile hata | doğru |
| 40a8fb8c | kod | 8 satır, ilki: `std::tuple<int, double, std::string> t{7, 2.5, "ali"};` | test: 8, alican, 2.5, 8; son satır hata | uygun |
| 8ff8cd27 | cümle | **`std::make_tuple`, öğe türlerini argümanların türlerinden çıkararak bir demet oluşturur.** Öğe türleri `std::make_pair`'de olduğu gibi belirlenir (Kısım 23.25). | [tuple.creation]/2 (N4950 /1): unwrap_ref_decay_t; [pairs.spec]/5 ile aynı | doğru |
| 5bf1d739 | cümle | Öğeler argümanlardan kurulan ayrı nesnelerdir; bu yüzden demetin bir öğesini değiştirmek, argüman olarak verilen değişkeni değiştirmez. | [tuple.creation]/2; [tuple.cnstr]/12; test | doğru |
| 1a8be0db | cümle | Argüman `std::ref` ile verilirse (`<functional>`, Kısım 32.1) öğe o değişkene bir referans olur: | [tuple.creation]/2-3 örneği: ref(i) -> int&; [functional.syn]; test | doğru |
| dc34f63c | kod | 6 satır, ilki: `int yas = 31;` | test: 31, sonra 62; türler sınandı | uygun |
| f944995e | cümle | **Bir fonksiyondan birden çok değer döndürmek için demet döndürülebilir.** Dönen demet bir değişkende saklanıp öğeleri `std::get` ile tek tek okunabilir ya da öğeleri yapısal bağlamayla (Kısım 4.7) ayrı adlara bağlanabilir. | [dcl.struct.bind]/4; [tuple.elem] | doğru |
| 2780386b | cümle | Değişkenler önceden tanımlanmışsa `std::tie` kullanılır: `std::tie(a, b, c)`, argümanı olan değişkenlere referanslardan oluşan bir demettir; bu demete bir demet atandığında her öğe karşılık gelen değişkene atanır. | [tuple.creation]/6-7 (N4950 /5-6): tuple<TTypes&...>; [tuple.assign] | doğru |
| ff788b5c | cümle | Her öğenin karşılık gelen değişkene atanması için `std::tie`'nin argüman sayısı atanan demetin öğe sayısıyla aynı olmalıdır; bu yüzden gerekmeyen bir öğenin yerine `std::tie` içinde `std::ignore` yazılır; demetin o öğesine yapılan atamanın etkisi yoktur: | [tuple.assign]/9 (sizeof...(Types) eşitliği); [tuple.creation]/6: ignore'a atamanın etkisi yok; test: iki değişkene üç öğeli demet hata | doğru |
| fab27e52 | kod | 11 satır, ilki: `std::tuple<std::string, int, double> kayit()` | test | uygun |
| 8c62ef60 | cümle | **Öğe sayıları aynı olan iki demet, karşılıklı öğeleri `==` ile karşılaştırılabiliyorsa `==` ve `!=` ile, her iki yönde `<` ile karşılaştırılabiliyorsa sıralama operatörleriyle karşılaştırılabilir; aksi hâlde sentaks hatasıdır.** Öğe türlerinin aynı olması gerekmez: `std::tuple<int, long>` ile `std::tuple<long, int>` karşılaştırılabilir. | [tuple.rel]/1, /4 (N4950 /2, /7); synth-three-way: <=> ya da iki yönde <; test: farklı sayıda öğeyle == ve < hata | doğru |
| 9af1da9a | cümle | Karşılaştırma `std::pair`'deki gibidir (Kısım 23.25): karşılıklı öğeleri `==` ile eşit olan iki demet eşittir; sıralama sözlük sırasıyladır, karşılıklı öğeler eşdeğer olduğu sürece bir sonraki öğeye geçilir. | [tuple.rel]/2-4 | doğru |
| 3eadaa04 | cümle | Bu yüzden `std::tie`, bir sınıfın `<` operatörünü seçilen veri elemanlarını sözlük sırasıyla karşılaştırarak yazmanın kısa bir yoludur: | [tuple.creation]/6; [tuple.rel]/4 | doğru |
| eb3d83af | kod | 9 satır, ilki: `struct Calisan {` | test | uygun |
| 57c1657f | cümle | `static` olmayan bütün veri elemanlarının bildirim sırasıyla karşılaştırılması C++20'den itibaren derleyiciye de yazdırılabilir (Cilt II Kısım 16.4). | [class.compare.default]/6, [class.spaceship]/3; C++20 | doğru |
| 3c8953e6 | cümle | **Demetler bir kapta da tutulabilir.** `emplace_back` demeti öğelerinin değerlerinden kabın içinde kurar (Kısım 23.5); aralık tabanlı `for` döngüsünde (Kısım 23.3) her demetin öğeleri yapısal bağlamayla adlandırılabilir: | [sequence.reqmts] emplace_back; [tuple.cnstr]/11; [dcl.struct.bind]/4 | doğru |
| c3ebcbf6 | kod | 5 satır, ilki: `std::vector<std::tuple<std::string, int, double>> v;` | test | uygun |
| 96d7188e | atıf | Cilt I, Kısım 22.3 | 22.3 parametre paketini tanıtıyor | uygun |
| 74a771e7 | atıf | Cilt I, Kısım 23.25 | 23.25 std::pair | uygun |
| 7f000f68 | atıf | Cilt I, Kısım 3.3 | 3.3 value-initialization | uygun |
| ba4c108b | atıf | Cilt I, Kısım 22.4 | 22.4 CTAD | uygun |
| 21c72bac | atıf | Cilt II, Kısım 4.13 | Cilt II 4.13 std::apply ile öğelerin üzerinde dolaşmayı gösteriyor | uygun |
| ff416b61 | atıf | Cilt I, Kısım 16.1 | 16.1: tür eş ismi yeni bir tür oluşturmaz | uygun |
| 19d9ef0e | atıf | Cilt I, Kısım 32.1 | 32.1 std::ref ve make_tuple | uygun |
| e8b1c34a | atıf | Cilt I, Kısım 4.7 | 4.7 yapısal bağlama | uygun |
| 46a973c2 | atıf | Cilt II, Kısım 16.4 | Cilt II 16.4 = default ile <=>'yu ve bildirim sırasını anlatıyor | uygun |
| 1f0ed3ba | atıf | Cilt I, Kısım 23.5 | 23.5 emplace ailesi | uygun |
| 58277363 | atıf | Cilt I, Kısım 23.3 | 23.3 aralık tabanlı for | uygun |
| ad431a1e | başlık | 23.26 `std::tuple` | demet sözlükte var | uygun |

## 23.27 `std::initializer_list`

`cilt-1-temel/kisim-23-stl/23-27-std-initializer-list.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 04357c81 | cümle | **`std::initializer_list` bir sınıf şablonudur: `std::initializer_list<T>` türünden bir nesne, elemanları `const T` olan bir diziye erişim sağlar.** `<initializer_list>` başlık dosyasındadır. | [support.initlist]/1 ([initializer.list.syn]): const E dizisine erişim | doğru |
| a3a24e57 | cümle | Boş olmayan küme parantezli bir listeden bir `std::initializer_list<T>` nesnesi kurulduğunda arka planda, listedeki değer sayısı kadar `const T` türünden elemanı olan bir dizi oluşturulur; dizinin her elemanı listede karşılık gelen değerle kurulur ve `std::initializer_list` nesnesi bu diziyi gösterir. | [dcl.init.list]/5 (N4861, N4950): N const E'lik dizi, her eleman listedeki karşılığından kopya-ilk değerle; [dcl.init.list]/3 boş listeyi ayırıyor | doğru |
| 5263d24c | cümle | Bir değerin eleman türüne dönüşümü daraltıcıysa (Kısım 3.7) sentaks hatasıdır. | [dcl.init.list]/5: "If a narrowing conversion is required … ill-formed"; test | doğru |
| 5b43b37b | cümle | Böyle bir nesne doğrudan tanımlanabilir; `auto` ile eşittir ve küme parantezi birlikte yazıldığında da çıkarılan tür budur (Kısım 4.5). | [dcl.type.auto.deduct]/4 ve x1, x4 örnekleri; [temp.deduct.call]/1; test | doğru |
| a34f7243 | cümle | `auto` ile yazıldığında eleman türü listedeki değerlerden çıkarılır; değerlerden aynı tür çıkarılamıyorsa (ör. `int` ile `double`) sentaks hatasıdır: | [dcl.type.auto.deduct]/4 örneği: auto x2 = { 1, 2.0 } hata; test | doğru |
| 4efa82fb | kod | 3 satır, ilki: `std::initializer_list<int> a{2, 3, 4, 5};` | test: türler static_assert ile sınandı; son satır iki derleyicide de hata | uygun |
| 31ada269 | cümle | **Elemanlara üç üye fonksiyonla erişilir:** `size` eleman sayısını, `begin` ilk elemanın adresini, `end` son elemandan sonraki konumun adresini döndürür; adreslerin türü `const T*`'dır. | [support.initlist.access]/1-3; [initializer.list.syn]: const E* begin(), end() | doğru |
| d757fe31 | cümle | Bu yüzden bir `std::initializer_list` aralık tabanlı `for` döngüsüyle (Kısım 23.3) dolaşılabilir. | [stmt.ranged]/1 (begin/end üyeleri; CWG 2825 sonrası da); test | doğru |
| 674a0844 | cümle | Nesne boşsa `size` 0 döndürür, `begin` ile `end` ise aynı değeri döndürür. | [support.initlist.cons]/1: size() == 0; [support.initlist.access]/1: değerler belirlenmemiş ama özdeş | doğru |
| 50bab257 | cümle | Küme parantezli bir liste aralık tabanlı `for` döngüsüne doğrudan da verilebilir; liste bu durumda da `auto` ile olduğu gibi bir `std::initializer_list` olarak çıkarılır, bu yüzden değerlerden aynı tür çıkarılabilmelidir; döngü değişkeninin türü bu çıkarıma katılmaz: | [stmt.ranged]/1: auto&& range = for-range-initializer; [dcl.type.auto.deduct]/4; test: for (double x : {1, 2.0}) hata | doğru |
| 9b539622 | kod | 8 satır, ilki: `std::initializer_list<int> a{2, 3, 4, 5};` | test: 4 ve 24 | uygun |
| 8194c506 | cümle | **Elemanlar `const`'tur: okunabilir ama değiştirilemez.** Listedeki değerlerin sabit ifade (Kısım 6.5) olması gerekmez; değişkenler ve ifadeler de kullanılabilir: | [support.initlist]/1 (const E); [dcl.init.list]/5: sabit ifade istenmez; test: *lst.begin() = 10 hata | doğru |
| 625aa44b | kod | 6 satır, ilki: `void f(int x, int y)` | test | uygun |
| 14576fc2 | cümle | **Bir `std::initializer_list` nesnesini kopyalamak elemanları kopyalamaz; kopya aynı diziyi gösterir.** Bu yüzden var olan bir `std::initializer_list` nesnesi değerle alınan bir parametreye verildiğinde elemanlar kopyalanmaz. | Giderildi: dizinin ömrü ve kopyanın onu uzatmadığı 'Kopyalar dizinin ömrünü uzatmaz' paragrafında anlatılıyor. Cümle [support.initlist] özetindeki /1 notuyla uyuşuyor. | doğru |
| 05581020 | cümle | Böyle bir parametreye küme parantezli bir liste argüman olarak verilebilir; fonksiyon böylece istenen sayıda değer alır: | [dcl.init.list]/1.2, /5; [over.ics.list]; test | doğru |
| be6d857f | kod | 14 satır, ilki: `int topla(std::initializer_list<int> lst)` | test: 14 ve 10 | uygun |
| e0fdeb44 | cümle | **Kopyalar dizinin ömrünü uzatmaz.** Dizinin ömrü, referansa bağlanan bir geçici nesneninki gibidir (Kısım 8.3): küme parantezli bir listeyle ilk değer verilen yerel bir `std::initializer_list` değişkeninin dizisi o değişken kadar, bir çağrıya argüman olarak yazılan `{1, 2, 3, 4}` listesinin dizisi ise çağrının bulunduğu ifadenin sonuna kadar yaşar. | C++23 istisnası bütün geçici nesnelere ait bir kural; cümlenin atıf verdiği Kısım 8.3'te Standart Notu kutusuyla anlatılıyor. Cümle örnekteki çağrı için iki standartta da doğru (panel, duz-c1-23 tur 2, I-024: ret). | kapatıldı |
| 836283b0 | cümle | Değişkene sonradan atanan küme parantezli bir listenin (`a = {5, 6};`) dizisi, atamanın bulunduğu ifadenin sonunda yok olur. | [dcl.init.list]/6 ve [class.temporary]/6.9: liste atama fonksiyonunun parametresini kurar, dizi tam ifadenin sonunda yok olur. Sınandı: elemanlar atama deyiminin sonunda yok edildi. | doğru |
| 093b70e5 | cümle | Bu yüzden bir fonksiyondan `std::initializer_list` döndürmeyin, parametre olarak aldığınızı da bir sınıfta saklamayın; dizi yok olduktan sonra elemanlara erişmek tanımsız davranıştır. | [dcl.init.list]/6 dizinin ömrünü yalnızca diziden kurulan nesneye bağlar; ömrü biten nesneye erişmek tanımsız davranıştır ([basic.life]/7). | doğru |
| 176a82d0 | cümle | Elemanlar gerekiyorsa onları `std::vector` gibi bir kaba kopyalayın. | Öneri; std::vector elemanların kendi kopyalarını tutar. | uygun |
| abca537d | cümle | **Bir sınıfa `std::initializer_list` parametreli bir kurucu işlev yazılabilir.** `std::vector` gibi kapların küme parantezli bir listeyle kurulabilmesi bu sayededir. | [dcl.init.list]/2; [vector.cons] | doğru |
| 44d09cfa | cümle | Küme parantezli ilk değer vermede küme parantezi boş değilse aşağıdaki (3) gibi tek parametresi `std::initializer_list` olan bir kurucu işlev, değerler listenin eleman türüne dönüştürülebiliyorsa öteki kurucu işlevlere tercih edilir (boş küme parantezi dahil kuralın tamamı Kısım 3.9'da). | [over.match.list]/1: önce initializer_list kurucuları, uygun yoksa ötekiler; boş liste [dcl.init.list]/3; CWG 2137 bu cümleyi etkilemiyor; test | doğru |
| cf6b2859 | cümle | Normal parantezle ya da küme parantezi olmadan `=` ile yapılan ilk değer vermede ise öteki kurucu işlevler seçilebilir: | [dcl.init]/17 (N4950 /16); [over.match.ctor], [over.match.copy]; test | doğru |
| 97b4a216 | kod | 12 satır, ilki: `class Liste {` | test: seçilen kurucular yorumlardaki gibi (1, 3, 2, 3) | uygun |
| 760fb625 | cümle | `std::string`'in de `std::initializer_list` parametreli bir kurucu işlevi vardır: `std::string s1(49, 'A');` (Kısım 20.2) 49 tane `'A'`'dan oluşan bir yazıdır, `std::string s2{49, 'A'};` ise iki karakterlidir: değeri 49 olan karakter ve `'A'` (`49` sabit bir ifadedir ve `char` türünde tam gösterilebilir, bu yüzden dönüşüm daraltıcı değildir; Kısım 3.7). | [string.cons]; [over.match.list]/1; [dcl.init.list]/7: sabit ifade ve hedef türe sığıyor; test: 49 karakter; iki karakter | doğru |
| 02daa1e4 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşüm | uygun |
| f3ad68df | atıf | Cilt I, Kısım 4.5 | 4.5 auto ile küme parantezi | uygun |
| 9495bf0e | atıf | Cilt I, Kısım 23.3 | 23.3 aralık tabanlı for | uygun |
| 18a03212 | atıf | Cilt I, Kısım 6.5 | 6.5 sabit ifade | uygun |
| a03f9cff | atıf | Cilt I, Kısım 8.3 | 8.3 ömrün uzatılmasını, tam ifadeyi ve C++23'ün aralık tabanlı for istisnasını anlatıyor. | uygun |
| fdda0b91 | atıf | Cilt I, Kısım 3.9 | 3.9 kuralın tamamını, boş küme parantezini de veriyor | uygun |
| 682ccbf7 | atıf | Cilt I, Kısım 20.2 | 20.2 std::string(n, c) | uygun |
| aabb1ad5 | başlık | 23.27 `std::initializer_list` | terimler sözlüğe uygun | uygun |

## 23.28 `std::bitset`

`cilt-1-temel/kisim-23-stl/23-28-std-bitset.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| db5e86f1 | cümle | **`std::bitset<N>`, sayısı derleme zamanında belli olan `N` biti tutan bir sınıf şablonudur** (`<bitset>`). | [bitset.syn], [template.bitset] | doğru |
| 71631328 | cümle | Bir kap değildir: iteratörü yoktur, bitlere konumlarıyla erişilir. | [template.bitset] özetinde begin/end yok; [bitset.members]/44-48 | doğru |
| cb68014b | cümle | Konumlar **en düşük anlamlı bitten** *(least significant bit)*, yani basamak değeri 1 (2'nin 0. kuvveti) olan bitten başlar; 0. bit, yazdırıldığında en sağdaki karakterdir: | [template.bitset]: pos konumu 1 << pos değerine karşılık gelir; to_string'de N - 1 numaralı karakter 0. bittir ([bitset.members]). n4861 ve n4950 aynı. | doğru |
| bd6d7235 | kod | 6 satır, ilki: `std::bitset<8> a;             // 00000000` | test: 00000000, 00101010, 00001101, 0011, 1101 | uygun |
| bf37b588 | cümle | Yazı `N`'den uzunsa baştaki `N` karakteri kullanılır. | [bitset.cons]/3-4: M = min(N, rlen), ilk M karakter | doğru |
| bc88f5c7 | cümle | Kullanılmayan karakterler de içinde olmak üzere yazıda `'0'` ve `'1'` dışında bir karakter varsa `std::invalid_argument` gönderilir. | [bitset.cons]/7: rlen karakterden herhangi biri; test: std::bitset<4> ile "11012" gönderiyor (std::string ve const char*) | doğru |
| 41cd789b | tablo | Fonksiyon: `set()`, `set(i)`; Ne yapar: Bütün bitleri ya da `i`. biti 1 yapar; `set(i, deger)` verilen değeri yazar | [bitset.members]/11-14 | doğru |
| 8319f91f | tablo | Fonksiyon: `reset()`, `reset(i)`; Ne yapar: Bütün bitleri ya da `i`. biti 0 yapar | [bitset.members]/16-19 | doğru |
| 28b70b8c | tablo | Fonksiyon: `flip()`, `flip(i)`; Ne yapar: Bütün bitleri ya da `i`. biti tersine çevirir | [bitset.members]/23-26 | doğru |
| d89e5ac8 | tablo | Fonksiyon: `test(i)`; Ne yapar: `i`. bit 1 ise `true` döndürür | [bitset.members]/37-38 | doğru |
| 8350fc84 | tablo | Fonksiyon: `count()`, `size()`; Ne yapar: 1 olan bitlerin sayısı; bütün bitlerin sayısı (`N`) | [bitset.members]/33-34 | doğru |
| 7add408a | tablo | Fonksiyon: `any()`, `none()`, `all()`; Ne yapar: En az biri, hiçbiri, hepsi 1 mi | [bitset.members]/39-43 | doğru |
| 983c50cb | cümle | Değiştiren fonksiyonlar nesnenin kendisine referans döndürür, bu yüzden çağrılar zincirlenebilir: | [template.bitset] özeti: set, reset, flip bitset<N>& döndürür | doğru |
| 883182a4 | kod | 4 satır, ilki: `std::bitset<8> b;` | test | uygun |
| 4d73d089 | cümle | `test`, `set`, `reset` ve `flip` konumu denetler: geçersiz konumda `std::out_of_range` gönderirler. | [bitset.members]/15, /20, /27, /38; test | doğru |
| e24d9f8c | cümle | **`[]` operatörünün ön koşulu konumun geçerli olmasıdır; değilse davranış tanımsızdır.** | [bitset.members]/44, /47 (Preconditions: pos is valid); [structure.specifications] | doğru |
| 9a51c6fe | cümle | `b[i]`, `const` nesnede doğrudan `bool` döndürür; `const` olmayan nesnede ise bir `bool` değil, o bite erişen `std::bitset<N>::reference` türünden bir vekil nesnedir (Kısım 23.3). | [bitset.members]/44-48; [template.bitset] class reference; test | doğru |
| 05e7a4d5 | cümle | Bite değer atamak bu sayede mümkündür, ama `auto` ile saklanan sonuç bir kopya değildir: | [bitset.members]/48; [template.bitset] class reference; test: auto ile saklanan sonuç bit değişince değişiyor | doğru |
| 62a8d0df | kod | 6 satır, ilki: `std::bitset<4> b{"1000"};` | test: 1100, 1101; vekil false, bool kopya true | uygun |
| d3a13d96 | cümle | `~` ile `&`, `\|`, `^`, `<<`, `>>` operatörleri ve bu son beşinin atamalı biçimleri kullanılabilir; `&`, `\|` ve `^` için iki `std::bitset` aynı uzunlukta olmalıdır. | [template.bitset] özeti; [bitset.operators]/1-3; test: farklı uzunlukta & hata | doğru |
| 69d6f602 | cümle | Kaydırma operatörleri akıma yazan `<<` ile aynı önceliktedir ve soldan sağa gruplanır; bu yüzden kaydırılmış değer yazdırılırken parantez içine alınır. | [expr.shift]/1: group left-to-right | doğru |
| ad063df2 | cümle | `&`, `^` ve `\|` operatörlerinin önceliği `<<`'den düşüktür, bu yüzden onların sonucu da yazdırılırken parantez içine alınır: | [expr.bit.and], [expr.xor], [expr.or]: << bunlardan sıkı bağlanır | doğru |
| 85c56ee8 | kod | 5 satır, ilki: `std::bitset<8> a{0b0000'1101u}, b{0b0000'0110u};` | test: 00000100, 00001011, 01101000, 000011013 | uygun |
| 2250d19e | cümle | `to_ulong()` ve `to_ullong()` işaretsiz tamsayıya, `to_string()` yazıya dönüştürür. | [bitset.members]/28, /30, /32 | doğru |
| 8b3b95f4 | cümle | Değer hedef türe sığmazsa ilk ikisi `std::overflow_error` gönderir. | [bitset.members]/29, /31; test | doğru |
| 0790f0c8 | cümle | Tamsayıların bitlerini doğrudan inceleyen `<bit>` fonksiyonları Kısım 23.29'dadır. | yönlendirme; 23.29 <bit> fonksiyonlarını anlatıyor | uygun |
| a6ac7b99 | cümle | `std::bitset` nesneleri `==` ile karşılaştırılır, ama `<` operatörü yoktur. | [template.bitset] özeti: yalnızca operator== (ve !=); test: < hata | doğru |
| 67f147b0 | cümle | Bu yüzden karşılaştırma ölçütü verilmeden `std::set`'in elemanı ya da `std::map`'in anahtarı olamaz; `std::unordered_set`'te ise doğrudan kullanılabilir, çünkü standart kütüphane `std::bitset` için bir karma fonksiyonu sağlar. | [bitset.hash]; [unord.hash]; [associative.reqmts]; test: std::set'e ekleme hata, std::unordered_set derlendi | doğru |
| a2257356 | cümle | `std::bitset` nesneleri `std::vector` gibi kaplarda eleman olarak saklanabilir: | [vector]; std::bitset kopyalanabilir; test | doğru |
| c309fa4a | kod | 2 satır, ilki: `std::vector<std::bitset<8>> satirlar(4);` | test: 00001000 | uygun |
| bc67c691 | cümle | Bit konumlarına bir numaralandırmayla ad verilirse `std::bitset`, Kısım 14.7'deki elle yazılmış bayrakların yerini tutabilir: | yönlendirme; 14.7 elle yazılmış bayrakları anlatıyor | uygun |
| 0464f01e | kod | 5 satır, ilki: `enum Yetki { Oku, Yaz, Calistir, YetkiSayisi };` | test | uygun |
| e053dfe3 | cümle | Burada numaralar 1, 2, 4 değil, konumlardır: 0, 1, 2. | [dcl.enum]/2: değer verilmeyen ilk sabit 0, sonrakiler birer artar | doğru |
| 6a35974f | cümle | Bu yüzden numaralandırıcılar `\|` ile birleştirilmez, her bit için ayrı `set` çağrılır; `set(Oku \| Yaz)` derlenir, ama yalnızca `Yaz` bitini 1 yapar. | Oku 0, Yaz 1 olduğundan iki numaralandırıcının bit düzeyinde VEYA'sı 1'dir ve set(1) yalnızca o biti yazar ([bitset.members]). Sınandı: sonuç 010. | doğru |
| f9422be1 | cümle | Son numaralandırıcı da bit sayısını verir. | İlk değer verilmeyen numaralandırıcılar 0'dan başlayıp birer artar ([dcl.enum]/2); YetkiSayisi 3'tür. | doğru |
| 547e5c5c | cümle | Örnek, kapsamlandırılmamış `enum` numaralandırıcılarının tamsayıya örtülü dönüşmesine dayanır; `enum class` kullanılırsa numaralandırıcılar `static_cast` ile açıkça dönüştürülmelidir (Kısım 5.3). | [dcl.enum] kapsamlandırılmamış numaralandırmayı tamsayıya örtülü dönüştürür, kapsamlandırılmışta bu dönüşüm yoktur. Sınandı: enum class ile set derlenmiyor; 5.3 static_cast'i anlatıyor. | doğru |
| 214c122f | atıf | Cilt I, Kısım 23.3 | 23.3 vekil nesneyi std::vector<bool> ile anlatıyor | uygun |
| 724b0a8f | atıf | Cilt I, Kısım 23.29 | 23.29 <bit> fonksiyonları | uygun |
| dba9af3b | atıf | Cilt I, Kısım 14.7 | 14.7 bayraklar | uygun |
| c3818b20 | atıf | Cilt I, Kısım 5.3 | 5.3 static_cast ile dönüştürme | uygun |
| 0c225f5f | başlık | 23.28 `std::bitset`; Bitleri değiştirmek ve sorgulamak; tablo: Fonksiyon / Ne yapar; Operatörler ve dönüşümler; Bayraklar | Giderildi: en düşük anlamlı bit 23.28'de, en yüksek anlamlı bit 23.29'da İngilizcesiyle tanıtılıyor; ikisi de sözlükte. | uygun |

## 23.29 Kaydırma operatörleri ve `<bit>`

`cilt-1-temel/kisim-23-stl/23-29-kaydirma-operatorleri-ve-bit-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 831b1dc7 | cümle | `std::bitset` bitlerini kendisi tutar. | geçiş cümlesi; [template.bitset] | uygun |
| bf2f0fbf | cümle | **Bitleri incelenecek değer zaten bir tamsayıysa yerleşik bit operatörleri, işaretsiz bir tamsayıysa `<bit>` başlık dosyasındaki fonksiyonlar da doğrudan ona uygulanır.** | [expr.shift]/1, [expr.bit.and], [expr.unary.op]; [bit.rotate], [bit.count], [bit.pow.two] Constraints: işaretsiz tamsayı türü | doğru |
| 12211adb | cümle | İşaretli tamsayı türlerinde değerler **ikiye tümleyen gösterimiyle** *(two's complement)* tutulur: 8 bitlik bir türde negatif bir `x` değerinin bitleri, işaretsiz `256 + x` değerinin bitleriyle aynıdır (`N` bitlik türde 256'nın yerini 2'nin `N`. kuvveti alır). | N4861 [basic.fundamental]/1-3 (C++20, C++23): 2 üzeri N'ye göre denk işaretsiz değer aynı bitleri taşır; test | doğru |
| fc744b7c | cümle | Bu yüzden negatif sayıların **en yüksek anlamlı biti** *(most significant bit)* 1'dir; `-1`'in ise bütün bitleri 1'dir. | [basic.fundamental]/3: işaretli değerin bitleri, 2'nin N. kuvvetine göre denk olan işaretsiz değerinkilerle aynıdır; -1 en büyük işaretsiz değerle aynı gösterimdedir. n4861 ve n4950 aynı. | doğru |
| c8e16778 | cümle | `a << n` bitleri sola kaydırır, sağdan 0 ekler; sonuç türünün genişliğini aşan bitler atılır. | [expr.shift]/2 ve notu: vacated bits are zero-filled; 2 üzeri N'ye göre | doğru |
| 8aefe55a | cümle | `a`'nın 2'nin `n`. kuvvetiyle çarpımı sonuç türüne sığıyorsa sonuç bu çarpımdır; `a` negatif olabilir. | [expr.shift]/2: E1×2^E2'ye 2 üzeri N'ye göre denk tek değer; negatif E1 ayrık tutulmuyor; test | doğru |
| 57f0e7b8 | cümle | `a >> n` bitleri sağa kaydırır, soldan negatif değerlerde 1, öbürlerinde 0 ekler. | [expr.shift]/3 notu: arithmetic right shift, sign-extension | doğru |
| 6f4d5b88 | cümle | Sonuç, `a`'nın 2'nin `n`. kuvvetine bölümünün aşağıya yuvarlanmışıdır. | [expr.shift]/3: rounded down; CWG 2724: eksi sonsuza doğru | doğru |
| d1a702f4 | cümle | `/` operatörü ise sıfıra doğru yuvarlar; negatif sayılarda ikisi farklı sonuç verebilir: | [expr.mul]/4: kesir kısmı atılır; test: -3 / 2 == -1, -3 >> 1 == -2 | doğru |
| 6870db96 | kod | 6 satır, ilki: `int a = -1;` | test: -2, -8, -2, -1 | uygun |
| 54d553a0 | cümle | **Sağdaki operand negatifse ya da soldaki operandın bit sayısından küçük değilse davranış tanımsızdır.** Bit sayısı, soldaki operandın tamsayı yükseltmesinden (Kısım 9.6) sonraki türüne göre sayılır. | [expr.shift]/1: negatif ya da yükseltilmiş soldaki operandın genişliğine eşit veya büyükse; test: 1 << 32 ve 1 << -1 sabit ifadede reddediliyor | doğru |
| 15bae1c6 | cümle | İşaretli toplama, çıkarma ve çarpmadaki taşma da tanımsız davranıştır (Kısım 2.5); ikiye tümleyen gösterimi bunu değiştirmez. | [expr.pre]/4; [basic.fundamental]/2; test: taşma sabit ifadede reddediliyor | doğru |
| c3930713 | not | Standart Notu — C++20 | P0907R4, P1236R1; N4659 ile N4861 [expr.shift] ve [basic.fundamental] farkı (alt cümleler ayrı denetlendi) | doğru |
| 1fc8124b | cümle | **C++20 öncesi:** Standart, işaretli tamsayılar için ikiye tümleyen dışındaki gösterimlere de izin veriyordu. | N4659 [basic.fundamental]: two's complement, ones' complement, signed magnitude | doğru |
| 0bc42e44 | cümle | İşaretli türlerde negatif bir değeri ya da 2'nin `n`. kuvvetiyle çarpımı sonuç türünün işaretsiz karşılığına da sığmayan pozitif bir değeri sola kaydırmak tanımsız davranıştı; negatif bir değeri sağa kaydırmanın sonucu gerçeklemeye bağlıydı. | N4659 [expr.shift]/2-3: işaretsiz karşılığa sığma koşulu; negatif sağa kaydırma gerçeklemeye bağlı | doğru |
| 4555c60c | cümle | **C++20 ile:** Tek gösterim ikiye tümleyendir; iki işlemin sonucu da yukarıdaki gibi tanımlıdır. | N4861 [basic.fundamental]/1-3, [expr.shift]/2-3 | doğru |
| 29292bdd | cümle | **Neden değişti:** Önergenin saptamasına göre C++ kullanılan modern makinelerin hepsi ikiye tümleyen gösterimini kullanıyordu; öbür gösterimlere verilen izin, uygulamada karşılığı olmayan tanımsız ve gerçeklemeye bağlı davranışlar doğuruyordu (P0907R4, P1236R1). | P0907R4 §1 (yazarın bildiği kadarıyla C++ kullanan modern makinelerde başka gösterim yok) ve §6; P1236R1 standart metni | doğru |
| d2e596f5 | cümle | C++20 ile gelen `<bit>` başlık dosyasındaki aşağıdaki fonksiyon şablonlarının hepsi `constexpr`'dır (Kısım 6.6). | [bit.syn] (N4861, N4950): rotl, rotr, countl/countr, popcount, has_single_bit, bit_floor, bit_ceil constexpr | doğru |
| 350749c9 | cümle | **Aşağıdaki tabloda `x`'in türü işaretsiz bir tamsayı türü olmalıdır:** `unsigned`, `unsigned char`, `std::uint16_t` gibi. | [bit.rotate]/1, [bit.count]/1, [bit.pow.two] Constraints: T is an unsigned integer type; [basic.fundamental]/2 | doğru |
| 6e9d71d3 | cümle | `int`, `char` ya da `bool` türünden bir `x` sentaks hatasıdır. | [basic.fundamental]/2, /7, /10: int, char, bool işaretsiz tamsayı türü değil; test: üçü de hata | doğru |
| 77bbacf3 | cümle | Kaydırma sayısı `n`'nin türü ise `int`'tir. | [bit.syn]: rotl(T x, int s), rotr(T x, int s) | doğru |
| 8e38c600 | tablo | Çağrı: `std::rotl(x, n)`, `std::rotr(x, n)`; Sonuç: `x`'in bitlerinin `n` bit sola ya da sağa **dairesel kaydırılmışı** *(rotate)*: bir uçtan çıkan bit öbür uçtan girer; `n` negatifse yön tersine döner | [bit.rotate]: r negatifse rotr(x, -r); test | doğru |
| b85a3c03 | tablo | Çağrı: `std::popcount(x)`; Sonuç: 1 olan bitlerin sayısı | [bit.count] popcount | doğru |
| 096834b0 | tablo | Çağrı: `std::countl_zero(x)`, `std::countl_one(x)`; Sonuç: En yüksek anlamlı bitten başlayarak art arda gelen 0'ların ya da 1'lerin sayısı | [bit.count] countl_zero, countl_one; test | doğru |
| f83b5163 | tablo | Çağrı: `std::countr_zero(x)`, `std::countr_one(x)`; Sonuç: En düşük anlamlı bitten başlayarak art arda gelen 0'ların ya da 1'lerin sayısı | [bit.count] countr_zero, countr_one; test | doğru |
| 97b8829d | tablo | Çağrı: `std::has_single_bit(x)`; Sonuç: `x`, 2'nin bir kuvveti ise `true` | [bit.pow.two] has_single_bit; test: 0 için false | doğru |
| 09726020 | tablo | Çağrı: `std::bit_floor(x)`; Sonuç: `x`'ten büyük olmayan en büyük 2 kuvveti; `x` 0 ise 0 | [bit.pow.two] bit_floor: x == 0 ise 0; test | doğru |
| 7ae492a6 | tablo | Çağrı: `std::bit_ceil(x)`; Sonuç: `x`'ten küçük olmayan en küçük 2 kuvveti | [bit.pow.two] bit_ceil: x <= 1 ise 1; test | doğru |
| eb8666c0 | kod | 10 satır, ilki: `std::uint16_t x{0b0001'1000'0001'1000};                     // 6168` | test: bütün yorumlar doğru | uygun |
| b32bbbb1 | cümle | `std::bit_ceil`'in ön koşulu sonucun `x`'in türüne sığmasıdır; sığmıyorsa davranış tanımsızdır. | [bit.pow.two] bit_ceil Preconditions: N is representable as a value of type T; test: 200 sabit ifadede reddediliyor | doğru |
| a6fc2564 | cümle | `std::uint8_t` türünden 200 için sonuç 256 olurdu, bu tür ise en çok 255 değerini tutar. | [bit.pow.two]; std::uint8_t tam 8 bit ([cstdint.syn]), en çok 255 | doğru |
| f17eba71 | cümle | Dairesel kaydırmayı `<<` ve `>>` ile yazarken `int`'ten dar türlerde dikkatli olmak gerekir: operand önce `int`'e yükseltildiği için sola kaydırılan bitler atılmaz. | [expr.shift]/1, [conv.prom]/1 | doğru |
| ebe7644d | kod | 3 satır, ilki: `std::uint8_t y{0b1000'0001};` | test: 258 ve 3 | uygun |
| d6428f29 | cümle | `std::has_single_bit(x)`, C++20 öncesinde yaygın olan `x != 0 && (x & (x - 1)) == 0` sınamasının yerini tutar. | [bit.pow.two] has_single_bit; test: 0-4999 arasında iki ifade aynı | doğru |
| 67374fc1 | cümle | Bu ifadede `x - 1`, `x`'in en düşük anlamlı 1 bitini 0, onun sağındaki 0'ları 1 yapar; `x`'te başka 1 biti yoksa `&` işleminin sonucu 0'dır. | işaretsiz çıkarmanın bit düzeyi; [basic.fundamental]/2; test | doğru |
| b084bcd3 | cümle | `x` 0 iken de bu sonuç 0 olduğu için sıfır ayrıca elenir. | 0u - 1 bütün bitleri 1, 0 ile & 0 ([basic.fundamental]/2) | doğru |
| af84fc1b | cümle | Aynı başlık dosyasındaki `std::bit_cast` ve `std::endian`: Cilt II, Kısım 11.8. | [bit.cast], [bit.endian] <bit>'te; atıf doğru | uygun |
| 1a5497b0 | atıf | Cilt I, Kısım 9.6 | 9.6 tamsayı yükseltmesi | uygun |
| 8ba2b04a | atıf | Cilt I, Kısım 2.5 | 2.5 tanımsız davranış, işaretli taşma örneği | uygun |
| 8ba8d47b | atıf | Cilt I, Kısım 6.6 | 6.6 constexpr fonksiyonlar | uygun |
| 07e9d44e | atıf | Cilt II, Kısım 11.8 | Cilt II 11.8 std::bit_cast ve std::endian | uygun |
| c44fcf33 | başlık | 23.29 Kaydırma operatörleri ve `<bit>`; Negatif değerleri kaydırmak; `<bit>` fonksiyonları; tablo: Çağrı / Sonuç | ikiye tümleyen gösterimi ve dairesel kaydırma tanıtılmış; "anlamlı bit" için 0c225f5f'ye bakın | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 0bd7aad5: `auto&&` her kapla bağlanır, ama atama her kapta geçerli değildir

```cpp
#include <set>
#include <vector>

void dene(std::vector<bool> v, std::set<int> s)
{
    for (auto&& x : v) x = false;
    for (auto&& x : s) (void)x;
    for (auto&& x : s) x = 0;      // sentaks hatası
}
```

### Test 2 — 46252599: `std::vector<bool>`'da `auto x` elemanı değil, vekil nesneyi kopyalar

```cpp
#include <type_traits>
#include <vector>

void dene(std::vector<bool> v)
{
    for (auto x : v) static_assert(!std::is_same_v<decltype(x), bool>);
}
```

### Test 3 — 3dd3b015: `std::vector<bool>`'un `reference` türü referans değil, sınıftır

```cpp
#include <type_traits>
#include <vector>

static_assert(std::is_reference_v<std::vector<int>::reference>);
static_assert(std::is_class_v<std::vector<bool>::reference>);
```

### Test 4 — 14576fc2: kopya, gösterdiği dizinin ömrünü uzatmaz

```cpp
#include <initializer_list>

constexpr int f(bool icte)
{
    std::initializer_list<int> k;
    std::initializer_list<int> dis{1, 2, 3};
    if (icte) { std::initializer_list<int> ic{1, 2, 3}; k = ic; }
    else      { k = dis; }
    return *k.begin();
}
static_assert(f(false) == 1);
static_assert(f(true) == 1);      // sentaks hatası
```

66e5543f (23.5) çalışma anında görülür: `std::vector`'ün ortasına `emplace` ile eklenen nesne
iki derleyicide de önce dışarıda kuruldu, sonra taşınarak yerine atandı.

540357ec (23.15): `u.reserve(1000)` kova sayısını iki derleyicide de 1000'in üstüne çıkardı;
ardından `u = b` ya da `u.swap(b)` onu `b`'nin küçük kova sayısına indirdi.

825b0d97 (23.25): `std::pair<const char*, int>`'ten `std::pair<const std::string&, int>`
kurmak C++20'de de C++23'te de derlenmedi, oysa `std::is_constructible_v` ilk eleman için
`true` veriyor.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 79e70edd | İlk elemanı silen ama son elemanı silmeyen bir işlem yalnızca silinen elemanları gösteren iteratörleri, referansları ve göstericileri geçersiz kılar. |  doğru |
| 15bae1c6 | İşaretli toplama, çıkarma ve çarpmadaki taşma da tanımsız davranıştır (Kısım 2.5); ikiye tümleyen gösterimi bunu değiştirmez. |  doğru |
| f5252e81 | `<iterator>` başlık dosyasındadır; `<vector>`, `<string>` gibi kap başlıkları da onu sağlar. |  doğru |
| b465726d | Bitişik iteratör aynı zamanda rastgele erişimli bir iteratördür. |  doğru |
| b0460f99 | Birinci şablon argümanı eleman türü, ikincisi altta kullanılan kabın türüdür. |  doğru |
| a2df6d5d | `std::array` ise çürümez; aynı türden bir `std::array`'e atanabilir, fonksiyona değerle geçirildiğinde bütün elemanlarıyla kopyalanır ve fonksiyondan değerle döndürülebilir. |  doğru |
| 8347b84e | Aynı türden iki `std::stack` ya da iki `std::queue` nesnesi, altta kullanılan kap ilgili operatörü destekliyorsa `==`, `!=`, `<`, `<=`, `>`, `>=` ve `<=>` (Kısım 14.5) ile karşılaştırılabilir; karşılaştırmanın sonucu, altta kullanılan kapların aynı operatörle karşılaştırılmasının sonucudur. |  doğru |
| 0c31a86a | İhtiyacınız: Her seferinde ölçüte göre en büyük eleman çıkacak; elemanlar ayrıca dolaşılmayacak; Seçin: `std::priority_queue`; Ayrıntısı: Kısım 23.16 |  doğru |
| 4b14b679 | **Değiştiren algoritmalar bir aralıktaki elemanlara yeni değer yazar: aralığın kendisine, ayrı bir hedef aralığa ya da (`std::swap_ranges` gibi) ikisine birden.** Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır. |  doğru |
| 42ed14a6 | Ölçüt türünü şablon argümanı olarak yazmak için ikinci şablon argümanı olan kap türü de yazılmalıdır (aşağıdaki `enk`). |  doğru |
| 9be8ac85 | `std::remove_if` kalan elemanların sırasını korur. |  doğru |
| f7cb8033 | Değeri bilinen bir elemanı silmek için o elemandan önceki konumu veren iteratör (ilk eleman için `before_begin()`) gerekir. |  doğru |
| 4356f165 | `std::find` elemanları baştan başlayarak tek tek aranan değerle `==` ile karşılaştırır. |  doğru |
| d273c488 | Çakışma tamamen önlenemez. |  doğru |
| eaa9e467 | `v.rbegin()` `v.end()`'i, `v.rend()` `v.begin()`'i saklar. |  doğru |
| 71d94e09 | `end()` geçerli bir elemanı göstermez; bitiş işaretidir. |  doğru |
| 4f7b5b5c | Aynı kural `[]`'yi salt okuma için uygun olmaktan çıkarır: `sayi["veli"]` ifadesi `veli` yoksa onu ekler ve kabın boyutu bir artar. |  doğru |
| b63dd388 | Aralık başka bir ölçütle sıralandıysa (Kısım 23.20) aynı ölçüt algoritmaya da son argüman olarak verilir. |  doğru |
| cf3b8e8c | Kap her zaman anahtara göre sıralıdır. |  doğru |
| a2257356 | `std::bitset` nesneleri `std::vector` gibi kaplarda eleman olarak saklanabilir: |  doğru |
| 1d4b2a0d | Bir `std::string`'in elemanları da `begin()` ve `end()` ile bir aralık olarak verilebilir: |  doğru |
| 65ee42ee | **Elemanlar kovalara *(bucket)* dağıtılır; aynı karma değerini veren anahtarlar aynı kovaya düşer.** |  doğru |
| 3a41739e | Kap: `std::vector`; Eklemede geçersizleşen iteratörler: Yeniden yer ayrılırsa hepsi, ayrılmazsa eklenen konumdakiler ve sonrakiler; Eklemede geçersizleşen referans ve göstericiler: İteratörlerle aynı; Silmede geçersizleşen iteratör, referans ve göstericiler: Silinen konumdakiler ve sonrakiler |  doğru |
| 1b93ff3d | Yeniden yer ayırmalar seyrek olduğundan boş bir vektöre art arda yapılan bu eklemelerin toplam süresi ekleme sayısıyla orantılıdır (Cilt II, Kısım 8.2). |  biçim |
| ac2a9265 | Bu alt bölümdeki aralık alan algoritmalar, iteratör veren her kapla ve diziyle (`std::begin(a)`, `std::end(a)`) çalışır; başka algoritmalar daha güçlü bir iteratör kategorisi isteyebilir (Kısım 23.2). |  doğru |
| 7dc5555f | `std::vector`'ün `pop_front` üye fonksiyonu olmadığı için `std::queue<int, std::vector<int>>`'te `pop` çağrısı sentaks hatasıdır. |  doğru |
| 63bafaaf | İteratörler takastan sonra da aynı `std::array`'in aynı elemanlarını gösterir; yalnızca gösterdikleri değerler değişir. |  doğru |
| f686e704 | **Eşdeğer anahtarlar için karma fonksiyonu aynı değeri döndürmelidir.** Eşitlik karşılaştırıcısı (varsayılanla kullanılan `==` de) bir eşdeğerlik ilişkisi kurmalıdır: her anahtar kendisine eşdeğerdir, `x` `y`'ye eşdeğerse `y` de `x`'e eşdeğerdir, `x` `y`'ye ve `y` `z`'ye eşdeğerse `x` de `z`'ye eşdeğerdir. |  doğru |
| d31e4d1b | Bunun için dizinin türü boyutuyla birlikte bilinmelidir: fonksiyon parametresinde göstericiye dönüşmüş bir diziyle `std::begin` çağrısı sentaks hatasıdır. |  doğru |
| 356abed3 | `splice`'ın karşılığı `splice_after`'dır: `a.splice_after(konum, b)` `b`'nin bütün elemanlarını, `a.splice_after(konum, b, i)` `i`'den sonraki elemanı, `a.splice_after(konum, b, ilk, son)` `ilk` ile `son` arasındaki elemanları `a`'da `konum`'dan sonraya aktarır ve `b`'den çıkarır. |  doğru |
| e44797fd | Ters iteratörün `++` işlemi sakladığı iteratöre `--` uygular. |  doğru |
| 20d95dd2 | İhtiyacınız: Anahtarla arama, aynı anahtardan birden çok eleman; Seçin: `std::multimap`, yalnızca anahtar varsa `std::multiset`; sıra önemsizse ve anahtarın karma fonksiyonu varsa `std::unordered_multimap`, yalnızca anahtar varsa `std::unordered_multiset`; Ayrıntısı: Kısım 23.13, 23.14, 23.15 |  doğru |
| b7f93bec | Hiçbir `x` için `comp(x, x)` `true` olmamalı; `comp(x, y)` ve `comp(y, z)` `true` ise `comp(x, z)` de `true` olmalı; eşdeğerlik de geçişli olmalıdır (`x` `y`'ye, `y` `z`'ye eşdeğerse `x` `z`'ye eşdeğer). |  doğru |
| 4efad978 | Kısım 23.4'teki sıralı kaplar arasında sayılmaz, ama Kısım 23.5'teki ortak işlemlerden `emplace` ailesi dışındakiler onda da vardır. |  doğru |
| c8e16778 | `a << n` bitleri sola kaydırır, sağdan 0 ekler; sonuç türünün genişliğini aşan bitler atılır. |  doğru |
| 8d9ef163 | Sıralama ölçütüne göre hiçbiri ötekinden önce gelmeyen elemanların kendi aralarındaki sırası korunur. |  doğru |
| bb52e8fe | Tutamaç `insert(std::move(t))` ile aynı kaba ya da uyumlu başka bir kaba (örneğin bir `std::set<std::string>`'ten bir `std::multiset<std::string>`'e) eklenir; tutamaç *move-only*'dir, yani kopyalanamaz ama taşınabilir (Kısım 13.7); eleman bu sırada kopyalanmaz ve taşınmaz. |  doğru |
| 96d6a7a0 | Bu alt bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır. |  doğru |
| 84d89c8c | `std::make_heap` en fazla aralığın uzunluğunun üç katı kadar karşılaştırma yapar. |  doğru |
| c1a801a1 | **`std::map`'in `[]` operatörü, anahtar yoksa önce o anahtarla bir eleman ekler.** `m[k]`, `k`'ye eşdeğer anahtarlı elemanın değerine bir referans döndürür. |  doğru |
| b09118f8 | Bu tanımdan, aralık boş değilse ilk elemanın ölçüte göre aralığın en büyük elemanı olduğu çıkar. |  doğru |
| 7ef771f8 | `key_comp()` kabın kullandığı ölçüt nesnesini döndürür: `b.key_comp()(5, 3)`, ilk örnekteki `b` için `true`'dur. |  doğru |
| 77bbacf3 | Kaydırma sayısı `n`'nin türü ise `int`'tir. |  doğru |
| 4a175416 | *Heap* olmak bir ölçüte göre tanımlanır: bir ölçütle kurulmuş bir *heap*, başka bir ölçüte göre *heap* olmayabilir. |  doğru |
| a89563a4 | `std::is_partitioned` aralık verilen yükleme göre bölümlenmişse `true` döndürür: |  doğru |
| 45770063 | Bu düzen, aralığı ilk elemanı kök olan bir **ikili ağaç** *(binary tree)* gibi görmeye dayanır: `i` konumundaki elemanın çocukları `2 * i + 1` ve `2 * i + 2` konumlarındaki elemanlardır (bu konumlar aralığın içindeyse) ve hiçbir çocuk ölçüte göre üstündeki elemandan büyük değildir. |  doğru |
| 4d73d089 | `test`, `set`, `reset` ve `flip` konumu denetler: geçersiz konumda `std::out_of_range` gönderirler. |  doğru |
| 805a1253 | Eşdeğer olmayan anahtarlar da aynı kovaya düşebilir; buna **çakışma** *(collision)* denir. |  doğru |
| c58353b9 | **`std::unordered_set`, `std::unordered_multiset`, `std::unordered_map` ve `std::unordered_multimap`, elemanlarını anahtarın karma değerine göre gruplayan ve sıralı tutmayan birleşik kaplardır.** İlk ikisi `<unordered_set>`, son ikisi `<unordered_map>` başlık dosyasındadır. |  doğru |
| bbb0993a | Aralıkta eşdeğer elemanlar varsa yalnızca ölçüte göre birbirinden farklı permütasyonlar dolaşılır; eşdeğer elemanların yer değiştirmesi ayrı bir permütasyon sayılmaz. |  doğru |
| 87cafac7 | `std::next(it, n)` ve `std::prev(it, n)`, `it`'i değiştirmez; `n` konum sonraki ya da önceki konumu gösteren yeni bir iteratör döndürür. |  doğru |
| 457883a3 | `std::sort`, `std::vector` için ayrı, `std::deque` için ayrı yazılmamıştır; ikisiyle de çalışır çünkü ikisinin de iteratörleriyle konuşur. |  doğru |
| 29606c0b | **`std::generate`, parametresiz bir çağrılabiliri art arda çağırır ve sonuçları aralığın elemanlarına yazar; `std::generate_n` aynı işi bir başlangıçtan itibaren verilen sayıda eleman için yapar.** `std::generate` bir şey döndürmez; `std::generate_n` yazılan son elemandan sonraki konumu döndürür. |  doğru |
| 138372f7 | Bu koşullardan biri sağlanmazsa davranış tanımsızdır. |  doğru |
| b85a3c03 | Çağrı: `std::popcount(x)`; Sonuç: 1 olan bitlerin sayısı |  doğru |
| 4dae390e | İteratörleri çift yönlüdür (Kısım 23.2): bir elemana indisle ulaşılamaz; eldeki bir iteratörden (ör. `begin()`) adım adım ilerlemek gerekir. |  doğru |
| e41a7315 | Sıralanan aralık genel olarak artık bir *heap* değildir; aynı aralık yeniden bir *heap* olarak kullanılacaksa önce `std::make_heap` çağrılır. |  doğru |
| b3cb84c6 | Aralık son permütasyondaysa, yani ölçüte göre tersten sıralıysa, onu ilk permütasyona, yani ölçüte göre sıralı hâle getirir ve `false` döndürür. |  doğru |
| 1cb1f866 | Standart, kapasitenin `size()`'dan küçük olmamasını şart koşar; hangi değerleri alacağını ise belirlemez (kısa yazılar için Kısım 20.6): |  doğru |
| d3d8ebe4 | Bu parametrenin varsayılan argümanı `std::allocator<T>` olduğu için genellikle yazılmaz; Cilt I'de de değiştirilmez (Cilt II, Kısım 17.7). |  doğru |
| 3b85c4ec | **Aritmetik işlemlerde ve `<`, `==` gibi karşılaştırmalarda `int` ile `unsigned` ya da ondan küçük olmayan bir işaretsiz tür bir araya gelirse `int` operand önce o işaretsiz türe dönüştürülür;** negatif bir değer bu dönüşümde büyük bir pozitif değer olur. |  doğru |
| f42ca766 | Aynı döngüde `std::pop_heap`'e `ters` verilirse isimler alfabetik sırayla alınır: |  doğru |
| 18df697b | Hedef kabın büyümesi isteniyorsa hedef olarak bir **ekleme iteratörü** *(insert iterator)* verilir: `std::back_inserter(e)` (`<iterator>` başlık dosyası), kendisine yapılan her yazmayı `e.push_back` çağrısına çevirir (ayrıntısı Cilt II Kısım 4.12): |  doğru |
| acc7d193 | `std::pair<T1, T2>`'nin `T1` türünden `first` ve `T2` türünden `second` adlı iki `public` veri elemanı vardır; bu iki tür `first_type` ve `second_type` tür eş isimleriyle de kullanılabilir (örneğin `std::pair<int, double>::first_type`, `int`'tir). |  doğru |
| 6ee6f916 | `std::list`'in `sort`, `reverse`, `remove`, `remove_if`, `unique` ve `merge` üye fonksiyonları `std::forward_list`'te de vardır ve aynı biçimde çalışır (Kısım 23.11); `std::erase` ve `std::erase_if` de kullanılabilir. |  doğru |
| d25f6368 | `std::in_range<T>(x)` ise `x`'in değerinin `T` türüne sığıp sığmadığını söyler: |  doğru |
| 3a34c600 | Hedefe yazılan aralık iki kaynak aralıkla da çakışmamalıdır; çakışırsa davranış tanımsızdır. |  doğru |
| e690da10 | `std::copy` gibi algoritmalar kaynaktan yalnızca bir girdi iteratörü, hedeften yalnızca bir çıktı iteratörü ister (Kısım 23.2); ekleme iteratörünün hedef olarak verilebilmesi bundandır. |  doğru |
| 0accfc87 | Eşdeğer eleman yoksa `equal_range`'in döndürdüğü iki iteratör de `end()`'dir. |  doğru |
| 60fc693d | `erase` bir konumdaki elemanı ya da bir aralıktaki elemanları siler ve silinenlerden sonra gelen elemanı gösteren iteratörü döndürür; silinenler sona kadar uzanıyorsa `end()` döner ve bu iteratörün gösterdiği yere erişmek tanımsız davranıştır: |  doğru |
| 0818894e | `std::hash<std::string>{}("ali")` geçici bir karma nesnesi oluşturup çağırır ve bir `std::size_t` döndürür; hangi değeri döndürdüğü standartta belirtilmemiştir. |  doğru |
| 0c13fa67 | `const` bir vektörde `[]`, `at`, `front` ve `back` `const` referans, `data()` `const` elemana gösterici döndürür. |  doğru |
| 9353f214 | Kabın `reverse_iterator` tür eş ismi, `<iterator>`'da bildirilen `std::reverse_iterator` sınıf şablonunun (sınıf şablonları: Kısım 22) kabın iteratör türüyle elde edilen türüdür. |  doğru |
| 5f350fca | Üçüncü şablon argümanı ölçütün türüdür; varsayılanı `std::less<T>`'dir. |  doğru |
| f944995e | **Bir fonksiyondan birden çok değer döndürmek için demet döndürülebilir.** Dönen demet bir değişkende saklanıp öğeleri `std::get` ile tek tek okunabilir ya da öğeleri yapısal bağlamayla (Kısım 4.7) ayrı adlara bağlanabilir. |  doğru |
| 10e45e10 | `const` olmayan bir kapta `rbegin` ve `rend` kabın `reverse_iterator` tür eş isminden, `const` bir kapta `const_reverse_iterator` tür eş isminden iteratör döndürür; `crbegin` ve `crend` ise her durumda `const_reverse_iterator` döndürür. |  doğru |
| fd58bf81 | Bu üç algoritma da `std::sort` gibi son argüman olarak bir sıralama ölçütü alabilir; en iyi onu bulmak için ölçüt, notu yüksek olanı önce getirmelidir. |  doğru |
| 64583f9e | **`std::min` ve `std::max` iki değerden küçüğüne ve büyüğüne `const` referans döndürür; değerler eşdeğerse birinci argümanı döndürür.** |  doğru |

78 iddianın içeriği doğru çıktı; 1b93ff3d'nin atfı yanlış (Cilt II 8.2, "amortize sabit
zaman"ı açıklamıyor). İlk denetim bunu atfın kendi satırına yazmıştı (a6373b68). Kural gereği
kalan 694 "doğru" da yeniden denetlendi: üç yeni hafif madde çıktı (540357ec, 825b0d97,
366f31fe). 3a66c45e, 925741dd'deki atıf sorununun cümledeki karşılığıdır. İki bulgu listede
zaten kendi maddesinde olduğu için yinelenmedi: 42ec40a5 → 0bd7aad5, 8f3c1496 → 0ff26215.

Başka kısma not: Cilt II 4.12 "çıkış iteratörü" diyor; sözlük ve Cilt I "çıktı iteratörü".

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-23.md`'deki 14 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 11 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

Dikkat, c41f1462: önbellek gerekçesi 2026-11'de öğüt olarak bilerek bırakıldı. Cümle silinmemeli;
`std::array`'i dışarıda bırakacak biçimde daraltmak yeter.

## Akıcılık notları
