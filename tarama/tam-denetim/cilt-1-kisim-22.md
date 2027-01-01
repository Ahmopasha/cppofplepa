# Tam denetim — Cilt I Kısım 22

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-21-22)

`gecisler/cilt-1-temel/kisim-21-22.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 98d144ac | cümle | Kısım 21'deki bağlı liste yalnızca `int` tutuyordu. | 21.5'teki BagliListe'nin Dugum'u `int veri` tutuyor. | uygun |
| 74fe7134 | cümle | Aynı listeyi `double` ya da `std::string` için yazmak, yalnızca tür isimleri farklı olan kopyalar üretmek demektir. | Dil iddiası yok; benzetme yerinde. | uygun |
| a2528bd5 | cümle | Şablonlar bu tekrarı ortadan kaldırır; bu bölüm onları kullanmaya yetecek kadarını anlatıyor. | Dil iddiası yok; bölümün kapsamıyla uyuşuyor. | uygun |
| ed0bf09e | atıf | Cilt I, Kısım 21 | Kısım 21.5 bağlı liste örneğini içeriyor. | uygun |

## Kısım 22 — Şablonlara Giriş

`cilt-1-temel/kisim-22-sablonlara-giris/22-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 57450e80 | atıf | Cilt I, Kısım 22 | Kısmın kendi başlığı. | uygun |
| 58019369 | başlık | Kısım 22 — Şablonlara Giriş | Başlık kapsamla uyuşuyor. | uygun |

## 22.1 Jenerik programlama

`cilt-1-temel/kisim-22-sablonlara-giris/22-01-jenerik-programlama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 65133e8f | cümle | **Şablonlar** *(templates)*, tek bir kodun birden fazla türe hizmet etmesini sağlar. | [temp.pre]/1: şablon bir sınıf, fonksiyon ya da değişken ailesi tanımlar. Terim İngilizcesiyle tanıtılmış, sözlükte var. | doğru |
| 25719e01 | cümle | Kodu belirli bir türe bağlamadan yazmaya **jenerik programlama** *(generic programming)* denir. | Terim tanımı; İngilizcesiyle tanıtılmış, sözlükte Cilt I 22.1 ile kayıtlı. Standarda dayanan bir iddia yok. | uygun |
| a7caed09 | cümle | Aynı algoritmayı her tür için ayrı ayrı yazmak yerine, türü bir parametre hâline getirirsiniz: | İddia içermeyen giriş cümlesi. | uygun |
| c93c6bb3 | kod | 3 satır, ilki: `int    enbuyuk(int a, int b)       { return a > b ? a : b; }` | İki overload geçerli. | uygun |
| a7831b94 | kod | 2 satır, ilki: `template<typename T>` | Derlendi (iki derleyici, C++20 ve C++23). | uygun |
| d0cfa096 | cümle | `typename` yerine `class` yazmak da mümkündür; ikisi bu bağlamda aynıdır. | [temp.param]/2: type-parameter-key içinde class ile typename arasında anlam farkı yoktur (N4861 ve N4950 aynı); 'bu bağlamda' kaydı doğru. | doğru |
| 369c17d3 | cümle | Yeni kodda `typename` tercih edilir, çünkü parametre bir sınıf olmak zorunda değildir. | Yazım önerisi; gerekçesi [temp.arg.type]/1 ile uyumlu (argüman herhangi bir type-id olabilir). | uygun |
| d1f355c6 | başlık | 22.1 Jenerik programlama | Giderilmiş: 22.1'in ilk paragrafı "Şablonlar (templates)" ve "jenerik programlama (generic programming)" terimlerini tanıtıyor. İkisi de sözlükte var. | uygun |

## 22.2 Fonksiyon şablonları

`cilt-1-temel/kisim-22-sablonlara-giris/22-02-fonksiyon-sablonlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bb3f93a3 | cümle | Çağrı yapıldığında derleyici, argümanlara bakarak `T`'nin ne olduğunu çıkarır. | [temp.deduct.call]/1 ve [temp.deduct.type]/2: T, çağrının argümanlarından çıkarılır; açıkça yazma seçeneği hemen altta veriliyor. | doğru |
| 2ae6b6d5 | cümle | Buna **şablon argüman çıkarımı** *(template argument deduction)* denir. | [temp.deduct]: standart terim template argument deduction; sözlükte Cilt I 22.2 ile kayıtlı. | doğru |
| 4bedef40 | kod | 3 satır, ilki: `enbuyuk(3, 5);        // T = int` | static_assert ile sınandı: int, double, const char* (iki derleyici, C++20 ve C++23). | uygun |
| 2aad2ed3 | cümle | Çıkarımı istemiyorsanız türü açıkça yazabilirsiniz: | [temp.arg.explicit]/1, /3. | doğru |
| 5b850b67 | kod | 1 satır, ilki: `enbuyuk<double>(3, 5.2);` | T = double; derlendi (iki derleyici, C++20 ve C++23). | uygun |
| 049ab93e | cümle | Çıkarımın başarısız olduğu bir durum yaygındır: iki argümandan `T` için farklı türler çıkarılırsa derleyici birini seçemez. | [temp.deduct.type]/2: farklı P/A çiftleri farklı değer verirse çıkarım başarısız olur (N4861 ve N4950). enbuyuk(3, 5.2) iki derleyicide de hata. | doğru |
| bce711b3 | kod | 2 satır, ilki: `enbuyuk(3, 5.2);           // sentaks hatası` | İlk çağrı iki derleyicide de hata, ikincisi geçerli (iki derleyici, C++20 ve C++23). | uygun |
| 6da4b060 | cümle | Şablon argüman çıkarımının kuralları, Kısım 4.2'deki `auto` kurallarıyla aynı temele dayanır. | [dcl.type.auto.deduct]: auto için çıkarım, fonksiyon çağrısındaki şablon argüman çıkarımı kurallarıyla ([temp.deduct.call]) yapılır; N4861 ve N4950'de aynı. Küme parantezi farkı Kısım 4.5'te; 'aynı temele dayanır' bunu dışlamıyor. | doğru |
| 8b29e982 | cümle | **Fonksiyon şablonları, aynı isimli şablon olmayan fonksiyonlarla ve başka fonksiyon şablonlarıyla *overload* edilebilir.** | [temp.pre]/7, [temp.over.link]/1, [temp.over]/1. | doğru |
| e4eb5a83 | cümle | Derleyici her şablon için çıkarım yapar; başarılıysa üretilecek fonksiyon aday olur, değilse o şablondan aday çıkmaz. | [temp.over]/1: çıkarım başarısızsa ya da bildirim geçersiz olacaksa o şablondan aday eklenmez; kısıtlar da çıkarımın parçası ([temp.deduct.general]/5). | doğru |
| c6cd6a1c | cümle | Seçimi *overload resolution* (Kısım 9) yapar: | [temp.over]/1: üretilen bildirimler öteki adaylarla birlikte overload resolution'a girer. | doğru |
| 6737ed1b | kod | 6 satır, ilki: `template<typename T>` | Üç çağrının seçimi sizeof ile sınandı (iki derleyici, C++20 ve C++23). | uygun |
| 88216790 | cümle | **Dönüşümler bakımından eşit iki uygun adaydan şablon olmayan fonksiyon seçilir.** | [over.match.best.general]/2.4 (N4861 [over.match.best]/2.4); 2.2 ve 2.3 yalnızca dönüşümle ilk değer verme bağlamlarıdır. | doğru |
| f2f28b13 | cümle | Bu kuralla `int` dışındaki türden bir argümanla çağrılamayan bir fonksiyon yazılabilir. | [over.match.best.general]/2.1 ve 2.4; double, char, long, bool, enum, enum class ve int'e dönüşen sınıf argümanlarıyla sınandı, hepsi reddediliyor. Küme parantezli listenin türü yoktur, cümlenin kapsamı dışındadır. | doğru |
| 9ce89cfc | cümle | Şablonu silinmiş (Kısım 13.10) bildirirseniz çıkarılan `T` `int` değilse şablondan üretilen fonksiyon tam uyumla seçilir; silinmiş fonksiyonu çağırmak sentaks hatasıdır: | [over.ics.scs] (T parametresi için tam uyum), [over.match.best.general]/2.1, [dcl.fct.def.delete]/2; sınandı. | doğru |
| a3abb713 | kod | 7 satır, ilki: `template<typename T>` | Yorumlar doğru: ci geçerli, 1.2 ve 'A' silinmiş fonksiyon hatası (iki derleyici, C++20 ve C++23). | uygun |
| 380e9ebe | cümle | **İki şablon dönüşümler bakımından eşitse daha özel *(more specialized)* olan seçilir.** | [over.match.best.general]/2.5, [temp.func.order]/2. | doğru |
| 0317b01d | kod | 15 satır, ilki: `template<typename T>` | Dört çağrının seçimi ve goster(a)'nın çift anlamlılığı sınandı (iki derleyici, C++20 ve C++23). | uygun |
| 2fcac797 | cümle | 3'teki `N`, dizinin eleman sayısını alan tür olmayan bir şablon parametresidir (Kısım 22.3). | Koda uygun; atıf 22.3'te karşılanıyor. | uygun |
| 665068e0 | cümle | Hangisinin daha özel olduğuna **kısmi sıralama** *(partial ordering)* karar verir. | [temp.func.order]/1, /2. | doğru |
| 929e00fb | cümle | Derleyici bir şablonun tür parametreleri yerine kendi uydurduğu benzersiz türler, `N` gibi tür olmayan parametreleri yerine benzersiz değerler koyar ve böylece elde edilen fonksiyon parametresi türüyle ötekinde çıkarım yapmayı dener; sonra aynısını ters yönde yapar. | [temp.func.order]/3, /4; [temp.deduct.partial]/2. Şablon şablon parametresi de aynı biçimde ele alınır; cümle örneklerdeki iki biçimle sınırlı. | doğru |
| 2838b880 | cümle | Çıkarım yalnızca bir yönde başarılıysa, kendi türüyle ötekinde çıkarım yapılabilen şablon daha özeldir: 2'nin gösterici türüyle 1'de çıkarım başarılı, 1'in gösterici olmayan türüyle 2'de başarısızdır. | [temp.deduct.partial]/8, /10; [temp.func.order]/4'teki f(T), f(T*) örneği. | doğru |
| 6306498d | cümle | İki yönde de başarısızsa hiçbiri daha özel değildir. | [temp.deduct.partial]/10; ek ölçütler (/11 ve [temp.func.order]/6) yalnızca iki yön de başarılıysa işler. | doğru |
| 2da53082 | cümle | İki yönde de başarılıysa (buradaki örneklerde böyle bir çift yoktur) ek ölçütlere bakılır; örneğin kavramlarla kısıtlanmış şablonlarda kısıtlar karşılaştırılır (Cilt II, Kısım 7.7). | [temp.deduct.partial]/9 ve 11, [temp.func.order]/2 ve 6 (N4861 ve N4950 aynı). goster'in altı çifti tek tek denetlendi, iki yönde başarılı çift yok. | doğru |
| 1ea3c7cc | cümle | Dönüşümleri eşit en iyi uygun adaylar kısmi sıralamayla da ayrılamıyorsa çağrı çift anlamlıdır. | [over.match.best.general]/2-/3: sıradan çağrıda kısmi sıralamadan sonra gelen ölçütler (miras alınan kurucu, yeniden yazılmış aday, deduction guide) buradaki şablonlara uygulanmaz. | doğru |
| 0f8c31a1 | cümle | `goster(a)` çağrısında dizinin göstericiye çürümesi tam uyum sayıldığı (Kısım 9.6) ve dönüşümler karşılaştırılırken hesaba katılmadığı için 2 ile 3 dönüşümlerle ayrılmaz; kısmi sıralamada ise 2 ile 3'te iki yön de başarısızdır, çünkü orada dizi türü göstericiye çürümez, gösterici türü de diziye referansla eşleşmez. | [over.ics.rank]/3.2.1 (Lvalue Transformation hesaba katılmaz), [over.ics.scs]; [temp.deduct.partial]/5, /8: diziden göstericiye dönüşüm uygulanmaz. Yalnız 2 ile 3 varken de çift anlamlı; sınandı. | doğru |
| fe374ebe | cümle | Yalnızca 1 ile 3 olsaydı `goster(a)` 3'ü seçerdi: 3'ün dizi türüyle 1'de çıkarım başarılıdır, tersi değil. | [temp.deduct.partial]/8, /10; yalnız 1 ile 3 bırakılarak sınandı, 3 seçiliyor. | doğru |
| 4ba12dfb | cümle | Fonksiyon şablonlarında geri dönüş türü ve `template<...>` başlığı da imzanın parçasıdır (Kısım 9.2'deki tablo). | [defns.signature.templ]: geri dönüş türü ve template-head (N4950: [defns.signature.template.head], adlar ve varsayılan argümanlar dışında) imzaya girer. | doğru |
| 4a3fdcf4 | cümle | Bu yüzden fonksiyon parametreleri ve geri dönüş türleri aynı olsa da biri tür, öteki değer bekleyen iki fonksiyon şablonu birbirini *overload* eder; aşağıdaki örnekte hangisinin kastedildiği, açıkça belirtilen şablon argümanının tür mü değer mi olduğundan anlaşılır: | [temp.over.link]/3'ün notu aynı örneği verir; ayrım açık şablon argümanıyla ([temp.arg.general]/8, [temp.deduct.general]/2). | doğru |
| 2ad815a2 | kod | 4 satır, ilki: `template<typename T> int uret();   // 1` | Çalıştırıldı: uret<int>() 1'i, uret<3>() 2'yi çağırıyor (iki derleyici, C++20 ve C++23). | uygun |
| bbe1f319 | atıf | Cilt I, Kısım 4.2 | 4.2 auto çıkarım kalıplarını anlatıyor. | uygun |
| edb4e26e | atıf | Cilt I, Kısım 9 | Kısım 9 overload resolution'ı anlatıyor. | uygun |
| b4d90207 | atıf | Cilt I, Kısım 13.10 | 13.10 = delete'i anlatıyor. | uygun |
| c52b8e1a | atıf | Cilt I, Kısım 22.3 | 22.3 tür olmayan parametreleri anlatıyor. | uygun |
| f2ca9371 | atıf | Cilt II, Kısım 7.7 | II 7.7 kısıtla sıralamayı anlatıyor. | uygun |
| 2ffc6d16 | atıf | Cilt I, Kısım 9.6 | 9.6 dizinin çürümesini tam uyum sayıyor. | uygun |
| 199a9e0e | atıf | Cilt I, Kısım 9.2 | 9.2'deki tablo geri dönüş türü için buraya geri atıf veriyor. | uygun |
| 61f7480e | başlık | 22.2 Fonksiyon şablonları | Giderilmiş: ilk paragraf "şablon argüman çıkarımı (template argument deduction)" terimini tanıtıyor. Sözlükte Cilt I 22.2 ile kayıtlı. | uygun |

## 22.3 Şablon parametresi türleri

`cilt-1-temel/kisim-22-sablonlara-giris/22-03-sablon-parametresi-turleri.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c37fd213 | cümle | Şablon parametreleri üç biçimde bildirilir: **tür parametreleri** *(type parameters)*, **tür olmayan parametreler** *(non-type template parameters)* ve **şablon şablon parametreleri** *(template template parameters)*. | [temp.param]/1 ve [temp.arg.general]/1 (type, non-type, template); C++20 ve C++23'te üç biçim. | doğru |
| 27e74195 | cümle | Her biri `...` ile bildirilirse bir **parametre paketi** *(parameter pack)* olur ve sıfır ya da daha fazla argüman alır (Cilt II, Kısım 4.5). | [temp.param]/17 (N4861 /18), [temp.variadic]/1. | doğru |
| 77757836 | cümle | Cilt I'de ilk ikisiyle karşılaşırsınız. | Cilt I'de şablon şablon parametresi bildirimi yok (dosyalarda arandı). | doğru |
| 3dc58781 | cümle | **Tür parametreleri** — şimdiye kadarki örneklerin çoğu. | 22.1-22.2 örnekleriyle uyuşuyor. | uygun |
| d73743fd | kod | 1 satır, ilki: `template<typename T>` | Bildirim başlığı; geçerli. | uygun |
| 8e3a3503 | cümle | **Tür olmayan parametreler** — derleme zamanında bilinen bir değer. | [temp.arg.nontype]/2: argüman converted constant expression olmalıdır (N4861'de de). | doğru |
| 6765a66b | kod | 5 satır, ilki: `template<typename T, std::size_t N>` | Derlendi (iki derleyici, C++20 ve C++23). | uygun |
| 3db2473f | cümle | `std::array` (Kısım 23) da bu parametre biçimiyle bildirilir; boyut tür bilgisinin parçasıdır. | [array.syn]: template<class T, size_t N> struct array; [array.overview]/1; farklı N farklı türdür ([temp.type]). | doğru |
| 4553306b | cümle | **Şablon parametrelerinin de varsayılanı olabilir.** Fonksiyon parametrelerindeki gibi (Kısım 7), parametrenin ardına `=` ile yazılan **varsayılan şablon argümanı** *(default template argument)*, o parametre için argüman açıkça verilmediğinde ve çıkarım ona hiçbir şablon argümanı bulmadığında kullanılır. | [temp.param]/12, [temp.deduct.general]/5: çıkarılamayan ve açıkça verilmeyen parametre varsayılandan gelir; çelişkili çıkarımda varsayılana geçilmez, 'hiçbir argüman bulmadığında' kaydı bunu karşılıyor. | doğru |
| f69e3289 | cümle | Parametre paketleri dışında her biçimdeki parametreye verilebilir: | [temp.param]/12: tür, tür olmayan ve şablon parametrelerine, paket olmamak koşuluyla. | doğru |
| c67afaff | kod | 9 satır, ilki: `template<typename T = int, std::size_t N = 10>` | t1-t4'ün türleri static_assert ile, t5'in hatası derlenerek sınandı (iki derleyici, C++20 ve C++23). | uygun |
| bd60f560 | cümle | Sınıf şablonunu argüman listesiyle yazarken bütün argümanlar varsayılandan gelse de `<>` yazılır; `t4`'teki gibi `<>` yazılmayan kullanım, C++17'deki sınıf şablonu argüman çıkarımıdır (Kısım 22.4) ve argümanlar burada varsayılanlardan gelir. | [temp.arg.general]/5 (N4861 [temp.arg]/4); t4: [dcl.type.class.deduct]/1, [over.match.class.deduct]/1.1-1.2 (kurucu şablonu C'nin parametrelerini varsayılanlarıyla alır). | doğru |
| 18c1ef98 | cümle | **Sınıf şablonunda varsayılan şablon argümanı olan bir parametreden sonraki her parametrenin de varsayılanı olmalıdır** (parametre paketi değilse; Cilt II, Kısım 4.5). | [temp.param]/14; C++20 ve C++23'te aynı. | doğru |
| c4ea6721 | cümle | Varsayılan şablon argümanı önceki şablon parametrelerini kullanabilir: | N4861 [basic.scope.temp]/3 notu; N4950 [basic.scope.temp]/2 (kapsam parametre listesinin başından bildirimin sonuna kadar). | doğru |
| 99e0b2b3 | kod | 4 satır, ilki: `template<typename T = int, typename U> class Hatali;  // sentaks hatası: U varsayılansız` | Hatali iki derleyicide de hata; Uclu<long>'un türleri static_assert ile sınandı (iki derleyici, C++20 ve C++23). | uygun |
| 7ee4d044 | cümle | **Fonksiyon şablonlarına da varsayılan şablon argümanı verilebilir.** Fonksiyon şablonunda varsayılan şablon argümanı olan bir şablon parametresinden sonra varsayılansız bir şablon parametresi gelebilir: | [temp.param]/12, /14: sıra koşulu yalnızca sınıf, değişken ve eş isim şablonları için; donustur örneği derlendi. C++11'den beri (N3337 [temp.param]/11). | doğru |
| a19bbb4b | kod | 10 satır, ilki: `template<typename T = int>` | Dört değişkenin türü static_assert ile sınandı (iki derleyici, C++20 ve C++23). | uygun |
| f3d9fe0d | cümle | Şablon şablon parametreleri ve parametre paketleri: **Cilt II, Kısım 4.** | II 4.1 ve 4.5 bu iki konuyu anlatıyor. | uygun |
| f732a9cb | atıf | Cilt II, Kısım 4.5 | II 4.5 parametre paketlerini anlatıyor. | uygun |
| 0c335f70 | atıf | Cilt I, Kısım 23 | std::array Kısım 23.10'da. | uygun |
| cd8a3e44 | atıf | Cilt I, Kısım 7 | Kısım 7 varsayılan argümanları anlatıyor. | uygun |
| 0d847800 | atıf | Cilt I, Kısım 22.4 | 22.4 CTAD'ı tanıtıyor. | uygun |
| 733f2deb | atıf | Cilt II, Kısım 4 | II Kısım 4 iki konuyu da anlatıyor. | uygun |
| 646b0cf0 | başlık | 22.3 Şablon parametresi türleri | Yeni terimler İngilizcesiyle tanıtılmış, sözlükte 22.3 ile kayıtlı. | uygun |

## 22.4 Sınıf şablonları

`cilt-1-temel/kisim-22-sablonlara-giris/22-04-sinif-sablonlari.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1cb97dfd | cümle | Sınıflar da şablonlaştırılabilir. | [temp.pre]/1 ile uyumlu giriş cümlesi. | uygun |
| 1ce19349 | cümle | Standart kütüphanenin kapları böyle tanımlanmıştır. | [vector.syn], [array.syn], [deque.syn], [list.syn], [forward.list.syn], [associative.map.syn], [associative.set.syn], [queue.syn], [stack.syn]: hepsi sınıf şablonu. | doğru |
| 71a84d38 | kod | 9 satır, ilki: `template<typename T>` | Derlendi (iki derleyici, C++20 ve C++23). | uygun |
| 28d1c664 | cümle | C++17'den itibaren, kurucu işlev argümanlarından çıkarım yapılabilir: | N4659 [over.match.class.deduct] ve [dcl.type.class.deduct] var, N4140'ta bu bölümler yok; N4950 [over.match.class.deduct]/1. | doğru |
| 9ba1cee7 | kod | 1 satır, ilki: `Kutu k3{42};      // Kutu<int> — C++17` | decltype(k3) == Kutu<int> sınandı (iki derleyici, C++20 ve C++23). | uygun |
| 9ac2b2ed | cümle | Bu mekanizmaya **CTAD** *(class template argument deduction)* denir; sınırları: **Cilt II, Kısım 4.7.** | Terim standardın adıyla: [over.match.class.deduct] 'Class template argument deduction'; atıf 4.7'ye doğru. | doğru |
| 78cb241e | cümle | **Sınıf şablonunun üye fonksiyonları sınıf dışında da tanımlanabilir.** Tanım, sınıf şablonunun `template<...>` başlığıyla başlar (varsayılan şablon argümanları burada yazılamaz); fonksiyonun adı `Sayac<T>::` ile nitelenir (Kısım 12.5). | [temp.mem.func]/1 ve [temp.param]/12 (sınıf dışındaki üye tanımında varsayılan şablon argümanı yazılamaz; N4861 ve N4950). Yazılınca iki derleyici de hata verdi. | doğru |
| eefdf4dd | cümle | Tanımlar yine başlık dosyasına konur (Kısım 22.5): | 22.5'teki 'genellikle' ve açık örnekleme istisnasına atıf veriyor; [temp.pre]/10 ile uyumlu. | uygun |
| b12ee268 | kod | 20 satır, ilki: `template<typename T>` | Derlendi ve çalıştırıldı; son ek ++ eski değeri döndürüyor (iki derleyici, C++20 ve C++23). | uygun |
| 77ca28e2 | cümle | Sınıf şablonunun kapsamında şablonun adı tek başına tür adı olarak kullanılırsa, ardına şablon parametreleri açılı parantez (`<>`) içinde eklenmiş gibi anlaşılır: `Sayac`, `Sayac<T>` demektir. | [temp.local]/1: tür adı olarak kullanılan sınıf adı, şablon adının ardına <> içinde parametreler eklenmiş hâline eşdeğerdir (N4950 aynı kuralı şablon argüman listesiyle söyler). is_same ile sınandı. | doğru |
| 97464a4d | cümle | Sınıf dışındaki tanımda sınıf kapsamı, fonksiyonun nitelenmiş adından (`Sayac<T>::operator++`) sonra başlar. | N4950 [basic.scope.class]/1 (declarator-id'den sonraki kısım), N4861 [basic.scope.class]/4. | doğru |
| 37848a7c | cümle | Parametre listesi ve gövde kapsamın içindedir; ondan önce yazılan geri dönüş türü ise dışındadır; orada `Sayac` adı `<T>` olmadan yazılırsa sentaks hatası olur. | [basic.scope.class]; dönüş türünde yalın `Sayac` sınıf türü yer tutucusu olur ve orada kullanılamaz ([dcl.type.class.deduct]/2); iki derleyici de hata veriyor. Sondan yazılan dönüş türü kapsamın içindedir, cümle 'ondan önce yazılan' diyor. | doğru |
| a9325bd9 | cümle | **Bir sınıfın ya da sınıf şablonunun içinde şablon bildirilebilir.** Böyle bir şablona **üye şablon** *(member template)* denir. | [temp.mem]/1. /2 (yerel sınıf, sonlandırıcı) ve /3 (virtual) sınırları var; cümle 'bildirilebilir' der, bunları yalanlamaz. | doğru |
| 6d6ef513 | cümle | Sınıf şablonunun parametresini kullanan sıradan bir üye fonksiyon üye şablon değildir; aşağıdaki `Kap<int>` için `ekle`'nin parametre türü `const int&` olarak bellidir; üye şablon `donusturup_ekle`'nin `U`'su ise her çağrıda, açıkça yazılmamışsa argümandan çıkarılır (Kısım 22.2): | [temp.mem]/1, [temp.class.general]; Kap<int>::ekle'nin türü void (const int&) olarak static_assert ile sınandı; U çıkarımı [temp.deduct.call]. | doğru |
| 87356e2b | kod | 12 satır, ilki: `class Yazici {` | Derlendi (iki derleyici, C++20 ve C++23). | uygun |
| bc031ee7 | cümle | Üye şablonların tipik bir kullanımı, aynı sınıf şablonundan farklı şablon argümanlarıyla üretilmiş sınıfları birbirine bağlamaktır. | Kullanım tanıtımı; örnek anlatılanı gösteriyor. | uygun |
| e08fcc15 | cümle | `Sayac<long>` ile `Sayac<int>` ayrı sınıflardır; derleyicinin yazdığı kopyalayan atama fonksiyonu (Kısım 13.2) `Sayac<long>` için `const Sayac<long>&` parametrelidir; `Sayac<int>` nesnesi bu parametreye bağlanamaz, bu yüzden `Sayac<int>` nesnesini `Sayac<long>` nesnesine atamak sentaks hatasıdır. | [temp.type] (ayrı türler), [class.copy.assign]/2 (biçim const X&); örtülü bildirilen taşıyan atamanın Sayac<long>&& parametresi de bağlanmaz, sonuç değişmez. is_assignable ve derlemeyle sınandı. | doğru |
| 1fbe5840 | cümle | `Sayac`'a eklenen şablon bir atama fonksiyonu bunu mümkün kılar: | Örnek bunu gösteriyor. | uygun |
| 8d987643 | kod | 18 satır, ilki: `template<typename T>` | Çalıştırıldı: sl = si sonrası 5 (iki derleyici, C++20 ve C++23). | uygun |
| 8b0bbebd | cümle | Gövde `diger.deger` yerine `diger.al()` kullanıyor: `U` ile `T` farklıysa `Sayac<U>` başka bir sınıftır ve onun `private` elemanına `Sayac<T>`'nin üye fonksiyonu erişemez (Kısım 12.3). | [class.access.general]/1, [temp.type]; `diger.deger` yazılınca iki derleyicide de erişim hatası. | doğru |
| b2b5661b | cümle | `sl = ss;` yazılırsa şablon `U = std::string` ile örneklenir (Kısım 22.5) ve gövdedeki `deger = diger.al();` ataması sentaks hatası olur: `long`'a `std::string` atanamaz. | [temp.inst]/5; hata gövdede olduğundan aday düşmez ([temp.deduct.general]: yalnızca doğrudan bağlam); iki derleyicide de hata. | doğru |
| eb093420 | cümle | **Şablon bir atama fonksiyonu kopyalayan atama fonksiyonu sayılmaz.** Bu yüzden şablon bir atama fonksiyonunun varlığı, derleyicinin kopyalayan atama fonksiyonunu yazmasını engellemez. | [class.copy.assign]/1 (non-template member function), /2 ve dipnot 95 (N4861 dipnot 104). | doğru |
| b05cbe09 | cümle | `Sayac<long>` türünden bir değişken `sl`'ye atanırken şablondan üretilen aday ile kopyalayan atama fonksiyonu dönüşümler bakımından eşittir ve şablon olmayan fonksiyon seçilir (Kısım 22.2). | [over.match.best.general]/2.4; değişken L-Value olduğundan taşıyan atama aday değil. Şablonun çağrılmadığı sayaçla sınandı. | doğru |
| 64d64092 | cümle | Kurucu işlev şablonu da aynı biçimde kopyalayan kurucu işlev sayılmaz. | [class.copy.ctor]/1: 'A non-template constructor ...'; N4861'de aynı. | doğru |
| 6059213c | cümle | Şablon içinde, şablon parametresine bağlı bir tür ya da o türden bir nesne üzerinden üye şablona şablon argümanlarını açıkça yazarak (`<...>`) erişirken gerekebilen `template` sözcüğü: **Cilt II, Kısım 4.9.** | [temp.names] ile uyumlu; 'gerekebilen' kaydı yerinde, atıf II 4.9'da karşılanıyor. | uygun |
| ffb9af72 | atıf | Cilt II, Kısım 4.7 | II 4.7 CTAD'ı, örtülü kuralların yetmediği durumları ve deduction guide'ı anlatıyor. | uygun |
| 76594798 | atıf | Cilt I, Kısım 12.5 | 12.5 sınıf dışında tanımı ve nitelenmiş adı gösteriyor. | uygun |
| 55a9d57c | atıf | Cilt I, Kısım 22.5 | 22.5 örneklemeyi ve tanımların yerini anlatıyor. | uygun |
| 42519263 | atıf | Cilt I, Kısım 22.2 | 22.2 çıkarımı ve şablon olmayan fonksiyonun seçilmesini anlatıyor. | uygun |
| 062b36b0 | atıf | Cilt I, Kısım 13.2 | 13.2 derleyicinin yazdığı kopyalama fonksiyonlarını anlatıyor. | uygun |
| 641ae095 | atıf | Cilt I, Kısım 12.3 | 12.3 private erişimi anlatıyor. | uygun |
| 06eda662 | atıf | Cilt II, Kısım 4.9 | II 4.9 bağımlı üye şablonda template sözcüğünü anlatıyor. | uygun |
| a1b14e93 | başlık | 22.4 Sınıf şablonları | Giderilmiş: 22.4 artık "açılı parantez" diyor, Cilt I 29.2 ve Cilt II 4.3 ile aynı. Kitapta "açılı ayraç" kalmadı. | uygun |

## 22.5 Örnekleme

`cilt-1-temel/kisim-22-sablonlara-giris/22-05-ornekleme.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8814f503 | cümle | Şablon bir kod değil, **kod üreten bir şablondur.** | Betimleme; dil iddiası yok. | uygun |
| 6f0bbfad | cümle | Derleyici, tanımını gerektirecek biçimde kullanıldığını gördüğü her farklı şablon argümanı bileşimi için ayrı bir sürüm üretir. | [temp.inst]/2, 4 ve 5: tanımı gerektiren bağlamda, bildirilmiş özelleştirmesi olmayan her bileşim için örtülü örnekleme yapılır (N4861 ve N4950). | doğru |
| 50bcfa4d | cümle | Buna **örnekleme** *(instantiation)* denir. | Terim tanıtımı; sözlükle uyumlu ([temp.spec.general]). | uygun |
| cf8e2453 | cümle | (Örneğin yalnızca `Kutu<int>*` türünden bir gösterici tanımlamak `Kutu<int>` sınıfının üretilmesini gerektirmez.) | [temp.inst]/2: sınıf şablonu yalnızca tamamlanmış tür gerektiğinde ya da tamlık anlamı etkilediğinde örneklenir. Tanımı int için geçersiz bir şablona gösterici tanımlamak iki derleyicide de derlendi. | doğru |
| 9f4f3325 | cümle | Derleyicinin kullanıma bakarak yaptığı örnekleme **örtülü örneklemedir** *(implicit instantiation)*; programcı da bir bildirimle örnekleme isteyebilir, bu **açık örneklemedir** *(explicit instantiation)*. | [temp.inst]/2-5 ve [temp.explicit]/1-2; açık örnekleme dilbilgisinde bir bildirimdir ([dcl.pre]). İki terim de sözlükte Cilt I 22.5 ile kayıtlı. | doğru |
| ca65a573 | cümle | Örneklemenin iki sonucu vardır. | Sonraki iki paragrafı tanıtan cümle; normatif iddia yok. | uygun |
| 7816f4f0 | cümle | **Bir sınıf şablonu örtülü olarak örneklendiğinde, sanal olmayan üye fonksiyonlarının tanımları yalnızca gerektiğinde üretilir.** Bu örneklemede üye fonksiyonların yalnızca bildirimleri üretilir; bir üye fonksiyonun tanımı, fonksiyon çağrıldığında ya da başka bir yolla tanımına gerek duyulduğunda üretilir (sanal üye fonksiyonlar kullanılmasalar da üretilebilir). | [temp.inst]/3.1, /4, /11 (sanal üyeler için belirtilmemiş). Silinmiş üyelerin tanımı da örneklenir (/3.2), ama gövdeleri yoktur; anlatılan sonucu değiştirmez. | doğru |
| 78276875 | cümle | Bu yüzden bir sınıf şablonu, sanal olmayan bazı üye fonksiyonlarının tanımı (gövdesi) belirli şablon argümanları için geçersiz olsa bile, o fonksiyonlar kullanılmadıkça kullanılabilir; bir üye fonksiyonun parametre ya da dönüş türü o argümanlar için geçersizse sınıf şablonunun o argümanlarla örneklenmesi sentaks hatasıdır. | [temp.inst]/3 ve Örnek 3 (C<void>); gövdesi geçersiz üyeli S<int> derlendi, parametre türü geçersiz P<int> iki derleyicide de hata. | doğru |
| bedfacb0 | cümle | **Şablon tanımları genellikle başlık dosyasına konur.** Derleyici, örnekleme yapabilmek için şablonun tanımını görmek zorundadır; yalnızca bildirimi görmesi yetmez. | [temp.pre]/10, [temp.inst]/2 (yalnız bildirilmiş şablon tamamlanmamış tür verir). | doğru |
| c6477cd8 | cümle | Fonksiyon şablonunun ya da sınıf şablonu üye fonksiyonunun tanımını yalnızca bir kaynak dosyaya koyar, onu başka bir çeviri biriminde tanımını gerektirecek biçimde kullanırsanız (örneğin çağırırsanız) ve kullanılan şablon argümanları için açık örnekleme yapılmamışsa program hatalıdır (C++20'nin adlandırılmış modüllerinde kurallar farklıdır; Kısım 2.7). | n4861 ve n4950 [temp.pre]/10 (iki metin aynı): tanım, örtülü örneklendiği her tanım bölgesinin sonundan erişilebilir olmalı, özelleştirme bir çeviri biriminde açıkça örneklenmişse gerekmez. 'Tanımını gerektirecek biçimde' koşulu [temp.inst]/4-5 ile uyumlu; Kısım 2.7 modül kaydını içeriyor. | doğru |
| 44ce2e3c | cümle | Standart bu hatanın bildirilmesini istemez, bağlayıcı bildirebilir (Kısım 0.3). | n4861 ve n4950 [temp.pre]/10 'no diagnostic is required' diyor. Test: kullanan dosya tek başına uyarısız derlendi, hata bağlamada çıktı, açık örneklemeyle bağlandı; Kısım 0.3 eksik tanımı bağlayıcının bildirebileceğini söylüyor. | doğru |
| 7a3d6958 | cümle | Sınıf şablonunun kendi tanımı görünmüyorsa tamamlanmış tür gerektiren kullanım (Kısım 2.6) sentaks hatasıdır. | [temp.inst]/2 ve Örnek 2; Bil<int> b; iki derleyicide de hata. | doğru |
| d7ab3484 | cümle | Fonksiyon şablonunun ya da sınıf şablonu üye fonksiyonlarının tanımlarını kaynak dosyada tutmanın yolu, kullanılacak şablon argümanları için tanımın bulunduğu kaynak dosyada açık örnekleme yapmaktır; sınıf şablonunun açık örneklenmesi, kendisinden önce tanımlanmış üye fonksiyonların tanımlarını kullanılmasalar da üretir: Cilt II, Kısım 4.2. | [temp.pre]/10, [temp.explicit]/7, /10, /11; iki dosyalı denemeyle ve kullanılmayan üyesi geçersiz S<int>'in açık örneklenmesiyle sınandı. inline, constexpr ve dönüş türü çıkarılan fonksiyonların dışarıda kaldığını atıf verilen II 4.2 söylüyor. | doğru |
| c1693214 | cümle | Şablonlar, Kısım 2.7'deki ODR istisnasının kapsamındadır: sınıflar ve `inline` fonksiyonlar (Kısım 11) gibi, bütün tanımlar aynı olmak koşuluyla birden fazla çeviri biriminde tanımlanabilirler. | [basic.def.odr]/14 (N4861 /13): templated entity; modül istisnası atıf verilen 2.7'de söyleniyor. | doğru |
| efcdb932 | atıf | Cilt I, Kısım 2.7 | 2.7 ODR istisnasında şablonları sayıyor. | uygun |
| b0b3a7b0 | atıf | Cilt I, Kısım 0.3 | 0.3 bağlayıcının ODR ihlallerini bildirebileceğini anlatıyor. | uygun |
| b299fce6 | atıf | Cilt I, Kısım 2.6 | 2.6 tamamlanmış türü anlatıyor. | uygun |
| 2cdaf33b | atıf | Cilt II, Kısım 4.2 | II 4.2 açık örneklemeyi ve sınırlarını anlatıyor. | uygun |
| 453f5408 | atıf | Cilt I, Kısım 11 | Kısım 11 inline ile ODR ilişkisini anlatıyor. | uygun |
| e188161a | başlık | 22.5 Örnekleme | Giderilmiş: ilk paragraf örtülü (implicit instantiation) ve açık örneklemeyi (explicit instantiation) tanımlarıyla tanıtıyor. İkisi de sözlükte Cilt I 22.5 ile kayıtlı. | uygun |

## 22.6 Bundan sonrası

`cilt-1-temel/kisim-22-sablonlara-giris/22-06-bundan-sonrasi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 84f38800 | cümle | Şablonlar C++'ın en derin konusudur ve bu bölüm yalnızca kapıyı açtı. | Yazarın değerlendirmesi. | uygun |
| ac78bcda | cümle | Tam ve kısmi özelleştirme, değişken sayıda parametre, **SFINAE** *(substitution failure is not an error)* ve derleme zamanı araçları için **Cilt II, Kısım 4 ve 5**; kavramlar için **Cilt II, Kısım 7**; derleme zamanı hesaplama için **Cilt II, Kısım 18.** | SFINAE'nin açılımı doğru; II 4.3, 4.4, 4.5, 4.8, 5, 7 ve 18 sayılan konuları anlatıyor. | uygun |
| b3f5b0a4 | cümle | Cilt I için bilmeniz gereken, şablon **kullanabilmektir**; standart kütüphanenin büyük bölümü şablonlardan oluşur ve onu kullanmak bu bölümdeki bilgiyle mümkündür. | Genel değerlendirme; kap ve algoritma şablonlarıyla uyumlu, sayısal iddia yok. | uygun |
| fa8b57e6 | cümle | Şablon **yazmak** Cilt II'nin konusudur. | Kapsam bildirimi. | uygun |
| 3e98b164 | atıf | Cilt II, Kısım 4 | II Kısım 4: özelleştirme, paketler, SFINAE. | uygun |
| 87fd92b7 | atıf | Cilt II, Kısım 5 | II Kısım 5: derleme zamanı araçları. | uygun |
| 4797e313 | atıf | Cilt II, Kısım 7 | II Kısım 7: Concepts. | uygun |
| 31a93dbe | atıf | Cilt II, Kısım 18 | II Kısım 18: derleme zamanı hesaplama. | uygun |
| f2e3da13 | başlık | 22.6 Bundan sonrası | SFINAE açılımıyla verilmiş; kavram ve özelleştirme ileri atıflı. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 3983d28c: argüman türleri farklı olsa da `T` aynı çıkabilir

```cpp
template <typename T>
constexpr T enbuyuk(T a, T b) { return a > b ? a : b; }

constexpr const int ci = 3;
static_assert(enbuyuk(ci, 5) == 5);

void dene() { enbuyuk("a", "bcd"); }
```

### Test 2 — 987d0025: varsayılan şablon argümanı üye tanımında yinelenemez

```cpp
template <typename T = int>
struct Tampon { void yaz(); void sil(); };

template <typename T>
void Tampon<T>::yaz() { }

template <typename T = int> void Tampon<T>::sil() { }      // sentaks hatası
```

### Test 3 — 336c4513: gösterici bildirimi örnekleme yapmaz

```cpp
template <typename T>
struct Z { static_assert(sizeof(T) > 1); };

Z<char>* p = nullptr;
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| bedfacb0 | **Şablon tanımları genellikle başlık dosyasına konur.** Derleyici, örnekleme yapabilmek için şablonun tanımını görmek zorundadır; yalnızca bildirimi görmesi yetmez. |  doğru |
| 929e00fb | Derleyici bir şablonun tür parametreleri yerine kendi uydurduğu benzersiz türler, `N` gibi tür olmayan parametreleri yerine benzersiz değerler koyar ve böylece elde edilen fonksiyon parametresi türüyle ötekinde çıkarım yapmayı dener; sonra aynısını ters yönde yapar. |  doğru |
| 37848a7c | Parametre listesi ve gövde kapsamın içindedir; ondan önce yazılan geri dönüş türü ise dışındadır; orada `Sayac` adı `<T>` olmadan yazılırsa sentaks hatası olur. |  doğru |
| 64d64092 | Kurucu işlev şablonu da aynı biçimde kopyalayan kurucu işlev sayılmaz. |  doğru |
| 77757836 | Cilt I'de ilk ikisiyle karşılaşırsınız. |  uygun |
| f69e3289 | Parametre paketleri dışında her biçimdeki parametreye verilebilir: |  doğru |
| 7ee4d044 | **Fonksiyon şablonlarına da varsayılan şablon argümanı verilebilir.** Fonksiyon şablonunda varsayılan şablon argümanı olan bir şablon parametresinden sonra varsayılansız bir şablon parametresi gelebilir: |  doğru |
| 18c1ef98 | **Sınıf şablonunda varsayılan şablon argümanı olan bir parametreden sonraki her parametrenin de varsayılanı olmalıdır** (parametre paketi değilse; Cilt II, Kısım 4.5). |  doğru |
| 0f8c31a1 | `goster(a)` çağrısında dizinin göstericiye çürümesi tam uyum sayıldığı (Kısım 9.6) ve dönüşümler karşılaştırılırken hesaba katılmadığı için 2 ile 3 dönüşümlerle ayrılmaz; kısmi sıralamada ise 2 ile 3'te iki yön de başarısızdır, çünkü orada dizi türü göstericiye çürümez, gösterici türü de diziye referansla eşleşmez. |  doğru |
| 8b0bbebd | Gövde `diger.deger` yerine `diger.al()` kullanıyor: `U` ile `T` farklıysa `Sayac<U>` başka bir sınıftır ve onun `private` elemanına `Sayac<T>`'nin üye fonksiyonu erişemez (Kısım 12.3). |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-22.md`'deki 14 satırın hepsi yeni sonuçlarla
karşılaştırıldı; ayrılık çıkmadı. 2 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

## Akıcılık notları
