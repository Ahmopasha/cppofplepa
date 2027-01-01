# Tam denetim — Cilt I Kısım 28

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## Geçiş (kisim-27-28)

`gecisler/cilt-1-temel/kisim-27-28.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 9f32e167 | cümle | Kısım 27'nin örneklerinde bir işin ne kadar sürdüğü hiç sorulmadı. | İddia yok; Kısım 27 dosyalarında süre ölçümü ya da std::chrono geçmiyor, cümle doğru | uygun |
| b438c7d5 | cümle | Bu bölüm süreleri, zaman noktalarını ve saatleri ele alıyor: `std::chrono` kütüphanesi bunları ayrı türlerle ifade eder ve birimlerini derleme zamanında denetler. | [time.syn], [time.duration.general]/1 (tik uzunluğu türün parçası), [time.duration.cons]/3 (dönüşüm koşulu türlere göre) | doğru |
| 6c90232b | cümle | Kütüphanenin birim bilgisi derleme zamanında hesaplanan kesirlere dayanır; bölüm onlarla başlıyor. | [ratio.general]/1, [time.duration.general]/1: tik uzunluğu ratio ile verilir | doğru |
| 790cf63e | atıf | Cilt I, Kısım 27 | Kısım 27 (Concurrency'ye Giriş) gösterildiği gibi | uygun |

## Kısım 28 — Zaman Kütüphanesi

`cilt-1-temel/kisim-28-zaman-kutuphanesi/28-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 196c1c2f | atıf | Cilt I, Kısım 28 | Kısım 28 başlığı | uygun |
| 5966dbab | başlık | Kısım 28 — Zaman Kütüphanesi | Başlık içerikle uyuşuyor | uygun |

## 28.1 `std::ratio`

`cilt-1-temel/kisim-28-zaman-kutuphanesi/28-01-std-ratio.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 1a6358d0 | cümle | **`std::ratio`, bir kesri derleme zamanında temsil eden sınıf şablonudur.** `<ratio>` başlık dosyasındadır. | [ratio.general]/1, [ratio.syn] | doğru |
| 36084699 | cümle | `std::ratio<N, D>` türü N/D kesrini gösterir. | [ratio.ratio]/2 | doğru |
| d7100642 | cümle | Pay `N` ve payda `D` tür olmayan şablon parametreleridir (Kısım 22.3); türleri `<cstdint>`'te tanımlı bir işaretli tamsayı türü olan `std::intmax_t`'dir ve `D`'nin varsayılan şablon argümanı 1'dir. | [ratio.syn] (template<intmax_t N, intmax_t D = 1>), [cstdint.syn] (intmax_t: signed integer type); 22.3 açıldı | doğru |
| 9941521b | cümle | Kesrin değeri türün kendisindedir; bu yüzden kesrin sadeleştirilmesi de derleme zamanında yapılır. | [ratio.ratio]/2: num ve den static constexpr; değerleri N ve D ile belirlenir | doğru |
| 31040a42 | cümle | **Kesir sadeleştirilmiş olarak saklanır.** Sınıfın `num` ve `den` adlı `static` `constexpr` veri elemanları (Kısım 12.14, Kısım 6.5) sadeleştirilmiş kesrin payı ve paydasıdır: `N` ile `D` mutlak değerlerinin en büyük ortak bölenine bölünür, payda her zaman pozitif olur ve işaret paya geçer. | [ratio.ratio]/2 (2.1, 2.2); test: ratio<3,-6> -> -1/2 | doğru |
| bffac7f9 | cümle | `type` üye türü sadeleştirilmiş kesrin `std::ratio` türüdür. | [ratio.ratio] özeti: using type = ratio<num, den> | doğru |
| c739fc65 | cümle | Payda 0 ise ya da `N` veya `D`'nin mutlak değeri `std::intmax_t` ile gösterilemiyorsa (bu yalnızca `std::intmax_t`'nin en küçük değerinde olur) sentaks hatasıdır. | [ratio.ratio]/1 ve Note 1; test: ratio<1,0> ve ratio<INTMAX_MIN> iki derleyicide de reddedildi | doğru |
| 30cc5586 | kod | 7 satır, ilki: `constexpr auto f = std::ratio<1, 5>::num;      // 1` | Yorumlardaki yedi değer static_assert ile doğrulandı (GCC, Clang; C++20 ve C++23) | uygun |
| 77ad9703 | cümle | `std::ratio<8, 24>` ile `std::ratio<1, 3>` farklı türlerdir; ikisinin de `type`'ı ise `std::ratio<1, 3>`'tür. | [ratio.ratio] özeti; is_same testi | doğru |
| 6bd2a3df | cümle | **Standart kütüphane SI ön eklerine karşılık gelen tür eş isimleri (Kısım 16.1) tanımlar.** | [ratio.syn] ve [ratio.si]/1: SI ön ekleri typedef adları olarak tanımlıdır; 16.1 tür eş isimlerini anlatıyor. | doğru |
| 27a92a4e | tablo | Eş isim: `std::nano`; Tür: `std::ratio<1, 1'000'000'000>`; Eş isim: `std::deca`; Tür: `std::ratio<10, 1>` | [ratio.syn] (n4861 ve n4950 aynı) | doğru |
| e41e370b | tablo | Eş isim: `std::micro`; Tür: `std::ratio<1, 1'000'000>`; Eş isim: `std::hecto`; Tür: `std::ratio<100, 1>` | [ratio.syn] (n4861 ve n4950 aynı) | doğru |
| 0b92bf29 | tablo | Eş isim: `std::milli`; Tür: `std::ratio<1, 1'000>`; Eş isim: `std::kilo`; Tür: `std::ratio<1'000, 1>` | [ratio.syn] (n4861 ve n4950 aynı) | doğru |
| 6ce68d82 | tablo | Eş isim: `std::centi`; Tür: `std::ratio<1, 100>`; Eş isim: `std::mega`; Tür: `std::ratio<1'000'000, 1>` | [ratio.syn] (n4861 ve n4950 aynı) | doğru |
| faebae97 | tablo | Eş isim: `std::deci`; Tür: `std::ratio<1, 10>`; Eş isim: `std::giga`; Tür: `std::ratio<1'000'000'000, 1>` | [ratio.syn] (n4861 ve n4950 aynı) | doğru |
| b88a7a81 | cümle | Bunların dışında `std::atto`, `std::femto`, `std::pico` (10⁻¹⁸, 10⁻¹⁵, 10⁻¹²) ve `std::tera`, `std::peta`, `std::exa` (10¹², 10¹⁵, 10¹⁸) de vardır. | [ratio.syn]: atto, femto, pico, tera, peta, exa | doğru |
| 6181ca8f | cümle | `std::yocto`, `std::zepto`, `std::zetta` ve `std::yotta` (10⁻²⁴, 10⁻²¹, 10²¹, 10²⁴) yalnızca tanımlarındaki pay ve payda `std::intmax_t` ile gösterilebiliyorsa tanımlıdır; `std::intmax_t`'nin genişliği gerçeklemeye bağlı olduğundan bu dört eş isim her ortamda bulunmayabilir. | [ratio.si]/1; [cstdint.syn]: intmax_t için genişlik verilmez | doğru |
| f039f7d6 | cümle | **Kesirlerle aritmetik ve karşılaştırma da derleme zamanında yapılır.** `std::ratio_add`, `std::ratio_subtract`, `std::ratio_multiply` ve `std::ratio_divide`, iki `std::ratio` türünden işlemin sonucunu yine sadeleştirilmiş bir `std::ratio` türü olarak verir. | [ratio.arithmetic]/1: ratio<U, V>, U ve V ratio<X, Y>::num ve ::den | doğru |
| 9d91c215 | cümle | Sonucun payı ya da paydası `std::intmax_t` ile gösterilemiyorsa sentaks hatasıdır. | [ratio.arithmetic]/2: U ya da V intmax_t ile gösterilemiyorsa program hatalıdır. Test: iki derleyici de hata verdi. | doğru |
| ee812224 | cümle | Sonuç gösterilebiliyor, ama hesaptaki sadeleştirilmemiş pay ya da payda gösterilemiyorsa gerçekleme doğru sonucu üretebilir; üretmezse yine sentaks hatasıdır. | [ratio.arithmetic]/2, son cümle: X ya da Y gösterilemiyorsa, gerçekleme doğru U ve V vermedikçe program hatalıdır. | doğru |
| e35b19fa | cümle | `std::ratio_divide`'da ikinci kesir 0 ise de sentaks hatasıdır. | [ratio.arithmetic] tablosunda bölmenin paydası R1::den * R2::num'dur, 0 olur; [ratio.ratio]/1 gereği hatalıdır. Test: iki derleyici de hata verdi. | doğru |
| 7d9ecbda | cümle | `std::ratio_equal`, `std::ratio_not_equal`, `std::ratio_less`, `std::ratio_less_equal`, `std::ratio_greater` ve `std::ratio_greater_equal` iki kesri karşılaştırır; sonuç, örneğin `std::ratio_less<A, B>` türünün `bool` türünden `static` `constexpr` `value` veri elemanıdır. | [ratio.comparison]: bool_constant'tan türer; value static constexpr bool | doğru |
| e5e1cdfe | cümle | Karşılaştırma sadeleştirilmiş değerlere göre yapılır: `std::ratio_equal<std::ratio<8, 24>, std::ratio<1, 3>>::value` `true`'dur. | [ratio.comparison] (num ve den üzerinden); static_assert testi | doğru |
| b8ab176d | cümle | `std::ratio_less_v<A, B>` gibi `_v` ile biten adlar aynı değerin kısa yazımıdır. | [ratio.syn]: ratio_less_v = ratio_less<R1, R2>::value | doğru |
| 3d237a1a | kod | 7 satır, ilki: `using A = std::ratio<17, 23>;` | 818/391, true, true ve ratio<1, 2> static_assert ile doğrulandı | uygun |
| a4b34877 | cümle | `std::ratio`'nun asıl kullanıldığı yer `std::chrono`'dur: bir sürenin birimi, saniyenin katı ya da kesri olarak bir `std::ratio` türüyle belirtilir. | [time.duration.general]/1: tik uzunluğu saniye biriminde ratio ile verilir | doğru |
| a9f63bf2 | cümle | Bölümün geri kalanı `std::chrono`'yu anlatıyor. | Yönlendirme cümlesi | uygun |
| 2b61374b | atıf | Cilt I, Kısım 22.3 | 22.3 tür olmayan parametreleri ve varsayılan şablon argümanını anlatıyor | uygun |
| b9085cca | atıf | Cilt I, Kısım 12.14 | 12.14 static ve constexpr static veri elemanlarını anlatıyor | uygun |
| aea3550e | atıf | Cilt I, Kısım 6.5 | 6.5 constexpr değişkenler | uygun |
| f83704b9 | atıf | Cilt I, Kısım 16.1 | 16.1 tür eş isimleri | uygun |
| 0b2cd1a3 | başlık | 28.1 `std::ratio`; tablo: Eş isim / Tür / Eş isim / Tür | Başlık ve tablo başlığı içerikle uyuşuyor | uygun |

## 28.2 Süreler: `std::chrono::duration`

`cilt-1-temel/kisim-28-zaman-kutuphanesi/28-02-sureler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2c9f5111 | cümle | **`std::chrono::duration<Rep, Period>` bir süreyi, tik *(tick)* sayısı ve bir tikin uzunluğuyla temsil eder.** | [time.duration]/1 (n4950 [time.duration.general]): süre, tik sayısı ve tik uzunluğuyla temsil edilir. | doğru |
| abfcf9af | cümle | **Tik**, sürenin sayıldığı birimdir. | [time.duration]/1: temsil tiklerin sayısını tutar, bir tikin uzunluğu saniye cinsinden Period'dur. | doğru |
| e3eb0d34 | cümle | Bu sınıf şablonu `<chrono>` başlık dosyasındadır ve C++11'de eklenmiştir; zaman kütüphanesinin türleri ve fonksiyonları `std::chrono` isim alanındadır; süre son ekleri ise ayrı bir isim alanındadır (aşağıda). | [time.syn]: bildirimler std::chrono'da, son ekler std::literals::chrono_literals'ta. duration n3337 [time.duration]'da da var (C++11). | doğru |
| 26ef39e2 | cümle | `Rep` tik sayısının türüdür; genellikle bir aritmetik türdür, aritmetik tür gibi davranan bir sınıf da olabilir. | [time.duration.general]/2 | doğru |
| 63bc1c50 | cümle | Bu bölümdeki kurallar aritmetik tik türleri için anlatılıyor. | Kapsam cümlesi | uygun |
| 67007e67 | cümle | `Period` bir tikin kaç saniye olduğunu gösteren pozitif bir `std::ratio` türüdür (Kısım 28.1); varsayılan şablon argümanı `std::ratio<1>`, yani bir saniyedir. | [time.duration.general]/3 (Period ratio özelleştirmesi, num pozitif) ve özet: class Period = ratio<1> | doğru |
| 291831c2 | cümle | Tik sayısını `count` üye fonksiyonu verir; sürenin kendisi tik sayısı ile bir tikin uzunluğunun çarpımıdır. | [time.duration.observer]/1, [time.duration.general]/1 | doğru |
| 7ffc21c2 | cümle | **Sık kullanılan birimler için tür eş isimleri vardır.** Tik türleri işaretli tamsayı türleridir; standart hangi tür olduğunu belirtmez, yalnızca aşağıdaki en az genişlikleri belirler: | [time.syn]: "signed integer type of at least N bits" | doğru |
| 36619644 | tablo | Eş isim: `std::chrono::nanoseconds`; Bir tik: `std::nano`; Tik türü en az: 64 bit | [time.syn] n4861 ve n4950: 64 bit; LWG 2592 bu satırı değiştirmiyor | doğru |
| 122f16d1 | tablo | Eş isim: `std::chrono::microseconds`; Bir tik: `std::micro`; Tik türü en az: 55 bit | [time.syn] n4861 ve n4950: 55 bit; LWG 2592 bu satırı değiştirmiyor | doğru |
| adb48c5d | tablo | Eş isim: `std::chrono::milliseconds`; Bir tik: `std::milli`; Tik türü en az: 45 bit | [time.syn] n4861 ve n4950: 45 bit. LWG 2592 (WP, Kasım 2026) çalışma taslağı için en azı 46 bite çıkardı; WP durumu "Technical Corrigendum olarak kabul edilmedi" demektir, N4861 ve N4950 metni değişmedi | doğru |
| 81e41dc9 | tablo | Eş isim: `std::chrono::seconds`; Bir tik: `std::ratio<1>`; Tik türü en az: 35 bit | [time.syn] n4861 ve n4950: 35 bit. LWG 2592 (WP, Kasım 2026) çalışma taslağı için en azı 37 bite çıkardı; WP durumu "Technical Corrigendum olarak kabul edilmedi" demektir, N4861 ve N4950 metni değişmedi | doğru |
| aa72b80a | tablo | Eş isim: `std::chrono::minutes`; Bir tik: `std::ratio<60>`; Tik türü en az: 29 bit | [time.syn] n4861 ve n4950: 29 bit. LWG 2592 (WP, Kasım 2026) çalışma taslağı için en azı 32 bite çıkardı; WP durumu "Technical Corrigendum olarak kabul edilmedi" demektir, N4861 ve N4950 metni değişmedi | doğru |
| 055525c5 | tablo | Eş isim: `std::chrono::hours`; Bir tik: `std::ratio<3600>`; Tik türü en az: 23 bit | [time.syn] n4861 ve n4950: 23 bit. LWG 2592 (WP, Kasım 2026) çalışma taslağı için en azı 27 bite çıkardı; WP durumu "Technical Corrigendum olarak kabul edilmedi" demektir, N4861 ve N4950 metni değişmedi | doğru |
| bbf5925f | cümle | **Süreler son ekli sayılarla da yazılabilir (C++14'ten itibaren).** `h`, `min`, `s`, `ms`, `us` ve `ns` son ekleri bir tamsayı sabitine eklendiğinde yukarıdaki türlerden birinin değerini verir: `76324721ns` bir `std::chrono::nanoseconds`, `45min` bir `std::chrono::minutes` değeridir. | [time.duration.literals]/1; bölüm n4140'ta var, n3337'de yok (C++14). Türler static_assert ile sınandı. | doğru |
| 792ae694 | cümle | Son ek bir gerçek sayı sabitine eklenirse (`2.5s`) tik türü, belirtilmemiş bir gerçek sayı türü olur (standart hangisi olduğunu söylemez). | [time.duration.literals]/2: kayan noktalı sabitte tik türü belirtilmemiş bir kayan noktalı türdür. | doğru |
| c62f6c8c | cümle | Bu son ekler `std::chrono_literals` isim alanındadır ve `using namespace std::chrono_literals;` ya da `using namespace std::chrono;` direktifiyle (Kısım 16.3) kullanılabilir. | [time.syn]: literals ve chrono_literals inline isim alanlarıdır, std::chrono da bunun için using direktifi içerir. İki direktif de geçerlidir. | doğru |
| 4e06a18d | cümle | Son ekin nasıl tanımlandığı Cilt II Kısım 16.5'te. | Cilt II 16.5 kullanıcı tanımlı literal operatörlerini ve std::chrono son eklerini anlatıyor. | uygun |
| 02982366 | cümle | **İstenen birimde bir süre türü tanımlanabilir.** Tik türü ve tikin uzunluğu şablon argümanı olarak verilir: | [time.duration.general]/1 ve Example 1 | doğru |
| 0429645c | kod | 8 satır, ilki: `using YarimSaniye = std::chrono::duration<long long, std::ratio<1, 2>>;` | Çalıştırıldı: 129, 645, 0 (GCC, Clang; C++20 ve C++23) | uygun |
| c1cd3f3d | cümle | Süre türleri arasındaki dönüşüm, `std::chrono::duration_cast` ve `++` aşağıda anlatılıyor. | Yönlendirme cümlesi | uygun |
| 76f16b6f | cümle | **Kesir atılamayacak dönüşüm örtülü yapılır.** Hedefin tik türü bir gerçek sayı türüyse ya da kaynağın tik türü tamsayı ve kaynağın bir tiki hedefin tam sayıda tikine karşılık geliyorsa bir süre başka bir süre türüne örtülü olarak dönüşür. | [time.duration.cons]/3: rep kayan noktalıysa ya da ratio_divide paydası 1 ve Rep2 kayan noktalı değilse dönüşüm vardır. is_convertible ile sınandı. | doğru |
| d04dc16c | cümle | `std::chrono::seconds` türünden `std::chrono::milliseconds` türüne dönüşüm böyledir; tersi ise kesir atılabileceği için örtülü yapılmaz. | [time.duration.cons]/3 ve Note 1; test | doğru |
| 89be80f8 | cümle | Karar değere değil, iki sürenin türlerine göre verilir: | [time.duration.cons]/3: koşul yalnızca Rep ve Period üzerinden | doğru |
| 1ef5c014 | kod | 6 satır, ilki: `using namespace std::chrono;` | Hata yorumlu iki satır iki derleyicide de reddedildi; ötekiler 3000, 3.5, 65500 | uygun |
| 843ce50a | cümle | **Kesir atılabilecek dönüşüm fonksiyonlarla yapılır.** Koşul sağlanmıyorsa ilk bloktaki `Kare{x}` gibi bir yazım da sentaks hatasıdır: `std::chrono::seconds{3500ms}` ya da `static_cast<std::chrono::seconds>(3500ms)` derlenmez; dönüşüm aşağıdaki fonksiyonlarla yapılır. | [time.duration.cons]/1 ve /3 (iki kurucu da kısıtlı); test: iki yazım da reddedildi | doğru |
| 857e4833 | cümle | `std::chrono::duration_cast<Hedef>`, hedefin tik türü tamsayıysa kesri sıfıra doğru atar. | [time.duration.cast]/2 (tamsayı bölmesi ya da static_cast); test: -1500ms -> -1s | doğru |
| 91c4ed9c | cümle | Aynı durumda `std::chrono::floor` aşağıya, `std::chrono::ceil` yukarıya yuvarlar; `std::chrono::round` en yakın değere yuvarlar, iki değer eşit uzaklıktaysa tik sayısı çift olanı seçer (`std::chrono::floor`, `std::chrono::ceil` ve `std::chrono::round` C++17'den itibaren vardır; `std::chrono::round` yalnızca hedefin tik türü tamsayıysa kullanılabilir): | [time.duration.cast]/4-9; n4659'da var, n4140'ta yok; round<duration<double>> reddedildi | doğru |
| 92e5a787 | kod | 9 satır, ilki: `microseconds us{7654777};` | Sekiz yorum da çalıştırılarak doğrulandı | uygun |
| d86b8137 | cümle | **Sürelerle aritmetik yapılır ve farklı birimdeki süreler karşılaştırılabilir.** İki sürenin toplamı ve farkı, tiki iki tik uzunluğunu da tam bölen en uzun süre olan bir türdedir: `1s + 500ms` 1500 milisaniyedir. | [time.duration.nonmember]/2-3, [time.traits.specializations]/1-2; test: 1/2 ile 1/3 -> 1/6 | doğru |
| a8b7665c | cümle | Süre bir sayıyla çarpılıp bölünebilir; iki sürenin bölümü bir sayıdır (iki tik türü de tamsayıysa kesir atılır: `10s / 4s` 2'dir); `%` kalanı yine bir süre olarak verir (iki tarafın da türü tamsayıysa: iki sürenin tik türleri ya da sürenin tik türü ile sayının türü). | [time.duration.nonmember]/4-14; test: 10s / 4s = 2, 2.5s % 1s ve 2s % 1.5 reddedildi | doğru |
| 317da9e9 | cümle | `++` ve `--` tik sayısını bir artırır ya da azaltır. | [time.duration.arithmetic]/3-8 | doğru |
| 7c089a29 | cümle | Karşılaştırma operatörleri iki süreyi ortak birime çevirip tik sayılarını karşılaştırır: `1s == 1000ms` doğrudur. | [time.duration.comparisons]/1-7 | doğru |
| b4ab7eab | cümle | `std::chrono::duration_cast` ve `%` ile bir süre büyük birimden küçüğe doğru parçalarına ayrılabilir: | [time.duration.cast]/2, [time.duration.nonmember]/14; sonraki blok çalıştırıldı | doğru |
| b3f71e68 | kod | 5 satır, ilki: `milliseconds sure{123'456'789};` | 34h 17min 36s 789ms çıktısı doğrulandı | uygun |
| 1449d39f | cümle | **C++20'den itibaren süreler akıma doğrudan yazdırılabilir.** Önce tik sayısı, ardından birimin kısaltması yazılır (mikrosaniyenin kısaltması gerçeklemeye bağlı olarak `µs` ya da `us` olur): `std::cout << 11ms` `11ms`, `std::cout << 2min` `2min` yazar. | [time.duration.io]/1 (1.5: implementation-defined); n4659'da operator<< yok | doğru |
| 489f466e | cümle | `std::atto`'dan `std::exa`'ya kadar SI ön eklerinin (Kısım 28.1) ve günün de kısaltması vardır (`std::cout << Gun{2}` `2d` yazar). | [time.duration.io]/1.1-1.17 ve /1.20: atto'dan exa'ya kısaltmalar ve ratio<86400> için d. Test: Gun{2} iki derleyicide 2d yazdı. | doğru |
| 9dae7f50 | cümle | Hazır bir kısaltması olmayan birimde tikin uzunluğu köşeli parantez içinde yazılır ve ardından `s` gelir; payda 1 ise yalnızca pay yazılır: `std::cout << YarimSaniye{3}` `3[1/2]s`, tiki 300 saniye olan iki tiklik bir süre `2[300]s` yazar. | [time.duration.io]/1 (1.21, 1.22); test: 3[1/2]s, 2[300]s | doğru |
| 5e1d0e76 | atıf | Cilt I, Kısım 28.1 | 28.1 std::ratio ve SI önekleri | uygun |
| 400dcda9 | atıf | Cilt I, Kısım 16.3 | 16.3 using direktifini anlatıyor | uygun |
| 07fabcff | atıf | Cilt II, Kısım 16.5 | Cilt II 16.5 kullanıcı tanımlı literal operatörlerini anlatıyor ve std::chrono'yu örnek veriyor (orada "son ek", burada "sonek" yazılmış) | uygun |
| 5181b1a9 | başlık | 28.2 Süreler: `std::chrono::duration`; tablo: Eş isim / Bir tik / Tik türü en az | Giderildi: tik ilk cümlede İngilizcesiyle tanıtılıyor, sözlükte Cilt I 28.2 satırı var. Tablo [time.syn] ile uyumlu. | uygun |

## 28.3 Zaman Noktaları ve Saatler

`cilt-1-temel/kisim-28-zaman-kutuphanesi/28-03-zaman-noktalari-ve-saatler.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| db8a5242 | cümle | **Zaman noktası** *(time point)*, zaman çizgisi üzerindeki bir andır; bir **başlangıç noktası** *(epoch)* ile o an arasındaki süreyle temsil edilir. | [time.clock.req]/1: saatin zaman noktalarının başlangıcı epoch'tur; [time.point]: time_since_epoch o andan geçen süreyi verir. | doğru |
| 5593165f | cümle | `std::chrono::time_point<Clock, Duration>` sınıf şablonu bir zaman noktasını, `Clock` saatinin başlangıç noktasından geçen ve `Duration` türünde tutulan bir süre olarak saklar. | [time.point] (n4950 [time.point.general]): sınıf Duration türünde bir d_ saklar; varsayılan kurulan nesnenin değeri epoch'tur. | doğru |
| c500c9c0 | cümle | `Duration`'ın varsayılan şablon argümanı saatin kendi süre türüdür. | [time.point.general]: class Duration = typename Clock::duration | doğru |
| c3a11fe7 | cümle | Saklanan süreyi `time_since_epoch` üye fonksiyonu verir. | [time.point.observer]/1 | doğru |
| f8409dff | cümle | Varsayılan kurucu işlev başlangıç noktasını, süre alan kurucu işlev başlangıç noktasından o süre sonrasını gösteren zaman noktasını kurar. | [time.point.cons]/1-2 | doğru |
| 2ffb519e | cümle | Süre alan kurucu işlev `explicit`'tir: | [time.point.general]: constexpr explicit time_point(const duration& d) | doğru |
| a7de3011 | kod | 5 satır, ilki: `using namespace std::chrono;` | Hata yorumlu satır reddedildi; gecen 90s | uygun |
| f95d4ce7 | cümle | **Saat, bir süre türünü, bir zaman noktası türünü ve şimdiki zamanı veren bir fonksiyonu bir araya getirir.** Zaman noktalarının başlangıç noktası, saatin başlangıç noktasıdır. | [time.clock.req]/1 | doğru |
| fc44921d | cümle | Standart kütüphanenin saatleri şu üyeleri bildirir: | [time.clock.req] Tablo 99; [time.clock.system.overview], [time.clock.steady], [time.clock.hires] | doğru |
| fc95d26b | tablo | Üye: `rep`, `period`; Anlamı: Saatin tik türü ve bir tikin uzunluğu | [time.clock.req] Tablo 99 | doğru |
| 964afe3c | tablo | Üye: `duration`; Anlamı: `std::chrono::duration<rep, period>` | [time.clock.req] Tablo 99 | doğru |
| 0897097e | tablo | Üye: `time_point`; Anlamı: Saatin zaman noktası türü | [time.clock.req] Tablo 99 | doğru |
| fb33adfb | tablo | Üye: `is_steady`; Anlamı: Saat geri gitmiyor, tikleri eşit aralıklıysa `true` olan statik sabit | [time.clock.req] Tablo 99: t1 <= t2 her zaman true ve tikler arası süre sabit | doğru |
| 3b79765b | tablo | Üye: `now`; Anlamı: Şimdiki zamanı gösteren zaman noktasını döndüren statik üye fonksiyon | [time.clock.req] Tablo 99, [time.clock.system.overview] | doğru |
| a34159b8 | cümle | **Bu bölüm standart kütüphanenin saatlerinden üçünü anlatır.** `std::chrono::system_clock` sistem genelindeki gerçek zaman saatinin gösterdiği zamanı verir. | [time.clock.system.overview]/1 | doğru |
| 9ba9bd80 | cümle | Standart `std::chrono::system_clock::is_steady`'nin değerini belirtmez; yani `now`'ın ardışık iki çağrısında ikincisinin ilkinden küçük olmayacağı güvence altında değildir. | [time.clock.system.overview]: is_steady = unspecified; [time.clock.req] Tablo 99 | doğru |
| d1f48cf8 | cümle | C++20 öncesinde standart `std::chrono::system_clock`'un başlangıç noktasını belirtmiyordu; C++20'den itibaren `std::chrono::system_clock`'un başlangıç noktası 1970-01-01 00:00:00 UTC'dir ve UTC'nin ayarlama için araya soktuğu artık saniyeler sayılmaz; bu ölçüye Unix zamanı denir. | [time.clock.system.overview]/1; n4659 [time.clock.system]/1'de başlangıç noktası yok | doğru |
| 16279bff | cümle | `std::chrono::steady_clock`'un zaman noktaları fiziksel zaman ilerledikçe hiç azalmaz ve gerçek zamana göre sabit hızla ilerler; bu saat ayarlanamaz ve `is_steady` değeri `true`'dur. | [time.clock.steady]/1 ve özet: is_steady = true | doğru |
| f6710323 | cümle | Başlangıç noktası belirtilmemiştir; standart bu saatin zaman noktalarının hangi tarihe karşılık geldiğini söylemez, bu yüzden bunlar ölçümde birbirinden çıkarılarak kullanılır. | [time.clock.steady] başlangıç noktası vermiyor | doğru |
| 4715d7e6 | cümle | `std::chrono::high_resolution_clock` tik uzunluğu en kısa olan saattir; öteki iki saatten birinin tür eş ismi olabilir ve `is_steady` değeri belirtilmemiştir. | [time.clock.hires]/1; is_steady = unspecified | doğru |
| 54f7ae5f | cümle | **Aynı saatin iki zaman noktasının farkı bir süredir.** Burada "aynı saat", iki `std::chrono::time_point` türünün `Clock` şablon argümanının aynı olması demektir. | [time.point.nonmember]/4: iki time_point aynı Clock ile | doğru |
| 05446a13 | cümle | Bir zaman noktasına süre eklenir ya da ondan süre çıkarılır; sonuç aynı saatin bir zaman noktasıdır ve onun süre türü de, iki zaman noktasının farkının türü de iki sürenin toplamındaki kurala göre belirlenir (Kısım 28.2). | [time.point.nonmember]/1-4, [time.traits.specializations] | doğru |
| 69bdbb25 | cümle | `+=` ve `-=`, C++20'den itibaren de `++` ve `--` (bir tik) saklanan süreyi değiştirir; zaman noktasının süre türü değişmez, bu yüzden eklenen ya da çıkarılan süre bu türe örtülü dönüşebilmelidir. | [time.point.arithmetic]/1-10; n4659'da += ve -= var, ++ ve -- yok; u += 500ms reddedildi | doğru |
| be7b01ea | cümle | Aynı saatin iki zaman noktası birbirinden çıkarılabilir ve karşılaştırılabilir; farklı saatlerin zaman noktaları için bu işlemler yoktur. | [time.point.nonmember], [time.point.comparisons]; test: farklı saatlerle - ve == reddedildi | doğru |
| 3550b4ab | cümle | İki zaman noktasını toplayan bir operatör de yoktur: | [time.point.nonmember]: yalnızca time_point + duration | doğru |
| 2519a1d4 | kod | 8 satır, ilki: `time_point<system_clock, seconds> u = t + 30min;  // 30 dakika sonrası` | Hata yorumlu iki satır reddedildi; 1800s, 500ms, true ve milli tik doğrulandı | uygun |
| 1c1d19be | cümle | Aynı saatin zaman noktaları arasındaki dönüşüm, süre türleri arasındaki dönüşümün kuralına uyar (Kısım 28.2): `std::chrono::time_point<std::chrono::system_clock, std::chrono::seconds>` örtülü olarak `std::chrono::time_point<std::chrono::system_clock, std::chrono::milliseconds>` türüne dönüşür, tersi örtülü yapılmaz. | [time.point.cons]/3: is_convertible_v<Duration2, duration> | doğru |
| 5458ada1 | cümle | Ters yöndeki dönüşüm `std::chrono::time_point_cast` ile yapılır; `std::chrono::floor`, `std::chrono::ceil` ve `std::chrono::round` zaman noktaları için de vardır (C++17'den itibaren); bu fonksiyonların hepsi hedef süre türünü şablon argümanı olarak alır. | [time.point.cast]/1-8; floor, ceil, round n4659'da var, n4140'ta yok | doğru |
| 1dfbfda0 | kod | 1 satır, ilki: `auto s = time_point_cast<seconds>(v);  // başlangıç noktasından 90 s sonra; kesir atılır` | 90s doğrulandı | uygun |
| 8062b3d8 | cümle | **Bir işin süresini ölçmek için `std::chrono::steady_clock` kullanılır.** Ölçüm sırasında sistem saati ayarlansa da bu saat etkilenmez. | [time.clock.steady]/1: "the clock may not be adjusted" | doğru |
| defda687 | cümle | İşin başında ve sonunda `now` çağrılır; iki zaman noktasının farkı işin süresidir: | [time.clock.req] Tablo 99, [time.point.nonmember]/4 | doğru |
| 7ce8f669 | kod | 13 satır, ilki: `long long fib(int n)` | İki derleyici ve iki standartla derlenip çalıştırıldı | uygun |
| b630d608 | cümle | `std::chrono::steady_clock`'un tik türü ve tik uzunluğu belirtilmemiştir. | [time.clock.steady]: rep = unspecified, period = ratio<unspecified, unspecified> | doğru |
| e9adcbe4 | cümle | Bu yüzden farkı `std::chrono::milliseconds` gibi tik türü tamsayı olan bir türe örtülü dönüştüren `std::chrono::milliseconds ms = bit - bas;` satırının derleneceği güvence altında değildir. | [time.duration.cons]/3 ve [time.clock.steady] | doğru |
| dcf9fe40 | cümle | Hedefin tik türü bir gerçek sayı türüyse (`std::chrono::duration<double>`) ya da dönüşüm `std::chrono::duration_cast` ile yapılırsa satır her gerçeklemede derlenir. | [time.duration.cons]/3 ve [time.duration.cast]: gerçek sayı tikli hedefe dönüşüm örtülüdür, duration_cast oran koşulu aramaz. Aritmetik tik varsayımı 28.2'de söyleniyor. | doğru |
| 4c41fa36 | cümle | **`std::chrono::system_clock`'un zaman noktaları C'nin `std::time_t` türüne çevrilebilir.** `std::time_t`, `<ctime>` başlık dosyasındaki C fonksiyonlarının (yerel saati veren `std::localtime` gibi) kullandığı türdür. | [time.clock.system.members]/2-3, [ctime.syn] | doğru |
| cee8acba | cümle | `std::chrono::system_clock::to_time_t`, `std::chrono::system_clock::time_point` türündeki bir zaman noktasını `std::time_t` türüne çevirir; `std::chrono::system_clock::from_time_t` da bir `std::time_t` değerini bu türden bir zaman noktasına çevirir. | [time.clock.system.members]/2-3 | doğru |
| d5cefb53 | cümle | Bu iki dönüşümde `std::time_t` ile `std::chrono::system_clock::time_point`'un duyarlılığından kaba olanı kullanılır; değerin yuvarlanması ya da kesrin atılması gerçeklemeye bağlıdır. | [time.clock.system.members]/2-3 (coarser of the precisions; implementation-defined) | doğru |
| acec87b1 | cümle | Aşağıdaki örnekte `simdi - 35min` bir zaman noktasıdır; süre türü toplam kuralına göre belirlenir ve `std::chrono::system_clock::duration` türüne örtülü dönüşmeyebilir. | [time.point.nonmember]/3, [time.point.cons]/3; system_clock::rep ve period belirtilmemiş | doğru |
| df3a87ad | cümle | Bu yüzden örnek bu zaman noktasını önce `std::chrono::time_point_cast<std::chrono::system_clock::duration>` ile `std::chrono::system_clock::time_point` türüne çevirir (gerekirse kesir atılır). | [time.point.cast]/2 | doğru |
| 46cde6b2 | cümle | Örneğin son satırı `time_since_epoch` ile, C++20'den itibaren 1970-01-01'den bu yana geçen tam gün sayısını verir: | [time.clock.system.overview]/1, [time.duration.cast]/2 | doğru |
| d9c287ce | kod | 6 satır, ilki: `using Gun = duration<int, std::ratio<86400>>;` | Derlendi ve çalıştırıldı; geri == t35 false çıktı, yorumla uyuşuyor | uygun |
| bb706fa1 | cümle | **C++20'den itibaren `std::chrono::system_clock`'un zaman noktaları, belli koşullar altında, akıma tarih ve saat olarak yazdırılabilir.** `std::chrono::sys_seconds` (C++20'den itibaren), `std::chrono::time_point<std::chrono::system_clock, std::chrono::seconds>` için bir tür eş ismidir. | [time.clock.system.nonmembers]/1-2, [time.syn]: sys_seconds; n4659'da yok | doğru |
| 01cf1cb0 | cümle | `std::cout << std::chrono::sys_seconds{0s}` `1970-01-01 00:00:00`, `std::cout << std::chrono::floor<std::chrono::seconds>(std::chrono::system_clock::now())` şimdiki zamanı UTC olarak yazar. | [time.clock.system.nonmembers]/2-3, [time.clock.system.overview]/1; test | doğru |
| c47c3688 | cümle | Bunun için zaman noktasının tik türü gerçek sayı türü sayılmamalı, bir tiki de bir günden kısa olmalıdır; `std::chrono::system_clock`'un tik türü ve uzunluğu belirtilmediği için ikinci örnek, `std::chrono::floor<std::chrono::seconds>` ile zaman noktasını bu koşulları sağlayan `std::chrono::sys_seconds` türüne çevirir (aşağı yuvarlanır). | [time.clock.system.nonmembers]/1, [time.clock.system.overview] (rep ve period) ve [time.point.cast] floor; n4861 ve n4950'de aynı. İki derleyicide C++20 ve C++23 ile sınandı. | doğru |
| ad22ed5d | cümle | C++20'de eklenen takvim türleri (`std::chrono::year_month_day` gibi), saat dilimleri ve öteki saatler (`std::chrono::utc_clock` gibi) bu bölümde anlatılmıyor. | n4861 [time.syn], [time.cal], [time.zone], [time.clock.utc]; n4659'da yok | doğru |
| 386ba9ec | atıf | Cilt I, Kısım 28.2 | 28.2 toplam türünü ve dönüşüm kuralını anlatıyor | uygun |
| a14bf272 | başlık | 28.3 Zaman Noktaları ve Saatler; tablo: Üye / Anlamı | Giderildi: zaman noktası ilk cümlede İngilizcesiyle tanıtılıyor, sözlükte Cilt I 28.3 satırı var. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 28.2'deki "Tik türü en az" tablosu (N4861 ve N4950)

```cpp
#include <chrono>
#include <limits>

template <typename Sure>
constexpr int bit = std::numeric_limits<typename Sure::rep>::digits + 1;

static_assert(bit<std::chrono::nanoseconds> >= 64 && bit<std::chrono::microseconds> >= 55);
static_assert(bit<std::chrono::milliseconds> >= 45 && bit<std::chrono::seconds> >= 35);
static_assert(bit<std::chrono::minutes> >= 29 && bit<std::chrono::hours> >= 23);
```

LWG 2592 (21 Kasım 2026, WP) son dört değeri 46, 37, 32 ve 27 yapar. Kitabın ufkundaki iki
standart da eski değerleri taşır; bu tür kütüphane kararlarının kitaba girip girmeyeceği
kullanıcıya soruldu.

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| d86b8137 | **Sürelerle aritmetik yapılır ve farklı birimdeki süreler karşılaştırılabilir.** İki sürenin toplamı ve farkı, tiki iki tik uzunluğunu da tam bölen en uzun süre olan bir türdedir: `1s + 500ms` 1500 milisaniyedir. |  doğru |
| c739fc65 | Payda 0 ise ya da `N` veya `D`'nin mutlak değeri `std::intmax_t` ile gösterilemiyorsa (bu yalnızca `std::intmax_t`'nin en küçük değerinde olur) sentaks hatasıdır. |  doğru |
| 857e4833 | `std::chrono::duration_cast<Hedef>`, hedefin tik türü tamsayıysa kesri sıfıra doğru atar. |  doğru |
| 317da9e9 | `++` ve `--` tik sayısını bir artırır ya da azaltır. |  doğru |
| 05446a13 | Bir zaman noktasına süre eklenir ya da ondan süre çıkarılır; sonuç aynı saatin bir zaman noktasıdır ve onun süre türü de, iki zaman noktasının farkının türü de iki sürenin toplamındaki kurala göre belirlenir (Kısım 28.2). |  doğru |
| d1f48cf8 | C++20 öncesinde standart `std::chrono::system_clock`'un başlangıç noktasını belirtmiyordu; C++20'den itibaren `std::chrono::system_clock`'un başlangıç noktası 1970-01-01 00:00:00 UTC'dir ve UTC'nin ayarlama için araya soktuğu artık saniyeler sayılmaz; bu ölçüye Unix zamanı denir. |  doğru |
| 8d1c72df | `std::atto`'dan `std::exa`'ya kadar SI öneklerinin (Kısım 28.1) ve günün de kısaltması vardır (`std::cout << Gun{2}` `2d` yazar). |  doğru |
| 31040a42 | **Kesir sadeleştirilmiş olarak saklanır.** Sınıfın `num` ve `den` adlı `static` `constexpr` veri elemanları (Kısım 12.14, Kısım 6.5) sadeleştirilmiş kesrin payı ve paydasıdır: `N` ile `D` mutlak değerlerinin en büyük ortak bölenine bölünür, payda her zaman pozitif olur ve işaret paya geçer. |  doğru |
| 449915e3 | Bu sonekler `std::chrono_literals` isim alanındadır ve `using namespace std::chrono_literals;` ya da `using namespace std::chrono;` direktifiyle (Kısım 16.3) kullanılabilir. |  doğru |
| 1c1d19be | Aynı saatin zaman noktaları arasındaki dönüşüm, süre türleri arasındaki dönüşümün kuralına uyar (Kısım 28.2): `std::chrono::time_point<std::chrono::system_clock, std::chrono::seconds>` örtülü olarak `std::chrono::time_point<std::chrono::system_clock, std::chrono::milliseconds>` türüne dönüşür, tersi örtülü yapılmaz. |  doğru |

## Akıcılık notları
