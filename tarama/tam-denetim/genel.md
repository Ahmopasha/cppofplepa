# Tam denetim — Ön metinler ve cilt geçişleri

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** bitti

## C++ — Cilt I

`cilt-1-temel/00-on-metin.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e7ae26ad | cümle | **Necati Ergin'in ders notlarından, izniyle derlenmiştir.** | Kaynak bilgisi, dil iddiası yok; iki cildin ön metninde aynı. | uygun |
| 3787ef69 | cümle | Derleyen: Ahmet Kandemir Pehlivanlı · Sürüm 1.4 · Ocak 2027 | `DEGISIKLIKLER.md`'deki en üst sürüm başlığı da 'Sürüm 1.4 — Ocak 2027'; iki ciltte aynı. | uygun |
| 36b0298b | cümle | Bu cilt, C++ ile doğru kod yazmak için gereken bilgiyi verir. |  | uygun |
| 97630485 | cümle | Her bölüm, o konuyu kullanabilmeniz için yeterli olanı anlatır (yalnızca *concurrency* burada bir girişle sınırlıdır, Kısım 27); araçların iç yapısı, tasarım gerekçeleri ve kütüphane yazarken gereken teknikler **Cilt II**'nin konusudur. | Kısım 27 kendini girişle sınırlı ilan ediyor. Geçiş kutuları iç yapı ve gerekçeleri Cilt II'ye bırakıyor. | uygun |
| 8b629823 | cümle | İki cilt kümülatif okunmak üzere yazıldı: Cilt I'in söylediği hiçbir şey Cilt II'de geri alınmaz. | Çelişki Cilt I 12.6 ve 12.7'de giderildi: C++23'ün açık nesne parametreli fonksiyonları istisna olarak yazıldı, Cilt II 16.3'e atıf verildi (n4950 [expr.prim.this]/3, [dcl.fct]/7). Hedefli taramada başka çelişki çıkmadı; iki cilt cümle cümle karşılaştırılmadı. | doğru |
| 6ee3a6c5 | cümle | Basitleştirme vardır, yanıltma yoktur. |  | uygun |
| 4ea049f4 | cümle | Bu cilt C++20 ve önceki standartlara göre yazıldı; C++23 ile gelenlerden kitapta yer alanların çoğu Cilt II'dedir, Cilt I'de geçenler yerinde belirtilir. | Cilt I'de C++23 geçen yerler (6.6, 8.3, 8.6, 12.6, 12.7, 14.2, 14.5, 23.4, 23.14, 24.2) yerinde belirtilmiş. Özellik adlarıyla yapılan taramada etiketsiz geçen çıkmadı. | uygun |
| 8298db3e | cümle | Bölüm sonlarındaki geçiş kutuları ve metin içindeki atıflar, bir konunun Cilt II'de nereden devam ettiğini gösterir. | Cilt I'in geçiş kutuları ve metin içi atıfları okundu; Cilt II'deki ilgili kısımlara gidiyor. | uygun |
| 07ce5dfe | cümle | Yanlış, eksik ya da eskimiş bir yer bulursanız <https://github.com/Ahmopasha/cppofplepa/issues/new/choose> adresindeki formla bildirebilirsiniz (GitHub hesabı gerekir). | Adres README.md'dekiyle aynı; .github/ISSUE_TEMPLATE/bildirim.yml formu var, config.yml boş bildirimi kapatıyor. Adres canlı açılmadı. | uygun |
| 47563dec | atıf | Cilt I, Kısım 27 | Atıf doğru: Kısım 27, concurrency'ye giriş; kapsamının dar olduğunu kendisi söylüyor. | uygun |
| 5a722a86 | başlık | C++ — Cilt I; Temel |  | uygun |

## Cilt I'den Cilt II'ye

`gecisler/ciltler-arasi/cilt-1-kapanis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 42c4bd67 | cümle | Cilt I burada bitiyor. | derle.py kapanışı son kısımdan sonra koyuyor. | uygun |
| 1f628d7b | cümle | Bu noktaya kadar okuyan biri, C++ ile doğru kod yazmak için gerekenleri görmüş durumdadır: sınıf tasarlamak, kaynakları RAII ile yönetmek, kopyalamanın ve taşımanın ne zaman devreye girdiğini bilmek, hataları yönetmek; standart kütüphanenin kaplarını, algoritmalarını, akıllı göstericilerini ve akımlarını kullanmak. | Sayılan konular yerinde: sınıf tasarımı Kısım 12, RAII 18.6, kopyalama ve taşıma 13.3 ve 13.7, hata yönetimi Kısım 18, kaplar ve algoritmalar Kısım 23, akıllı göstericiler Kısım 25, akımlar Kısım 26. | doğru |
| 9384fcc4 | cümle | Bazı konular bilinçli olarak yarıda bırakıldı. | Cilt I 17.2, 22.6, 24.5, 27.0 ve 27.4 konuyu Cilt II'ye bıraktığını açıkça söylüyor. | doğru |
| 460186d0 | cümle | Bırakılan her yerde anlatılanlar basitleştirildi, ama yanlış anlatılmadı; Cilt II, burada söylenenlerden hiçbirini geri almadan devam eder. | 8b629823 ile aynı çelişki Cilt I 12.6 ve 12.7'de giderildi; metin Cilt II 16.3 ve n4950 [expr.prim.this]/3 ile uyumlu. Hedefli taramada geri alınan başka cümle çıkmadı; tarama eksiksiz değildir. | doğru |
| 791ebe4a | cümle | Bölüm sonlarındaki geçiş kutuları ve metin içindeki atıflar, her konunun Cilt II'de nereden sürdüğünü gösterir. | Betikle sayıldı: Cilt I'de karşılığı olan bütün Cilt II kısımlarına (Kısım 9 dışında hepsi) Cilt I'den en az bir kutu ya da metin içi atıf var; altı kutunun gösterdiği yerler açılıp denetlendi. | doğru |
| 1df2ec02 | cümle | Ana bağların toplu hâli, Cilt II'nin başındaki tablodadır. | Tablo gecisler/ciltler-arasi/cilt-2-acilis.md'de; derleme betiği onu Cilt II'nin başına koyuyor. | uygun |
| 33133e0a | cümle | Cilt II'de soru değişir. |  | uygun |
| fe0afb0a | cümle | Burada gördüğünüz araçların nasıl kullanılacağı değil, neden öyle çalıştığı sorulur: değer kategorilerinin arkasındaki model, taşımanın hangi durumlarda sessizce devre dışı kaldığı, sanal gönderimin maliyeti, şablonların nasıl yazıldığı. | Sayılanların karşılığı var: Cilt II 1.1, 2.7, 6.1 ve Kısım 4. | uygun |
| df917525 | cümle | Bu bilgiye en çok, başkalarının kullanacağı kodu yazarken ihtiyaç duyulur. |  | uygun |
| bcf5e35b | cümle | Cilt I'de anlatılmayan araçlar da (ör. kavramlar *(concepts)*, *coroutine*'ler, `std::optional`) orada, kullanımlarıyla birlikte ele alınır. | Cilt I bu araçları yalnızca adıyla anıyor; Cilt II Kısım 7, 9 ve 11.4 kullanımlarıyla anlatıyor. | uygun |
| 47c22866 | başlık | Cilt I'den Cilt II'ye |  | uygun |

## C++ — Cilt II

`cilt-2-ileri/00-on-metin.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e7ae26ad | cümle | **Necati Ergin'in ders notlarından, izniyle derlenmiştir.** | Kaynak bilgisi, dil iddiası yok; iki cildin ön metninde aynı. | uygun |
| 3787ef69 | cümle | Derleyen: Ahmet Kandemir Pehlivanlı · Sürüm 1.4 · Ocak 2027 | `DEGISIKLIKLER.md`'deki en üst sürüm başlığı da 'Sürüm 1.4 — Ocak 2027'; iki ciltte aynı. | uygun |
| 54b62f49 | cümle | Bu cilt **Cilt I**'in devamıdır. |  | uygun |
| 93f14745 | cümle | Orada araçların nasıl kullanılacağı anlatılmıştı; burada nasıl çalıştıkları, neden öyle tasarlandıkları ve kütüphane yazarken gereken teknikler ele alınıyor. |  | uygun |
| aa2b8c15 | cümle | Cilt I C++20 ve önceki standartlara göre yazıldı; bu cilt C++23'ten seçilmiş özellikleri de kapsar. | Kod denetimi Cilt I'i C++20, Cilt II'yi C++23 ile derliyor (BAKIM.md); Cilt II'de 19 "Standart Notu — C++23" kutusu var (ör. 8.6, 11.9, 11.10, 18.6, 19.1). | doğru |
| 9a1a37ac | cümle | C++23 ile gelen bir özellik, asıl anlatıldığı yerde **Standart Notu — C++23** kutusuyla işaretlenir; geçerken anıldığı yerde o bölüme bir atıf bulunur. | Giderildi: 10.7 artık std::print için Kısım 10.6'yı, 11.1 std::mdspan ile std::expected için 11.10 ve 11.9'u gösteriyor ve C++23'ü söylüyor. Cilt II taramasında asıl anlatım yerlerinde kutu var, kurala aykırı başka yer bulunmadı. | uygun |
| 64f2197a | cümle | Küçük değişikliklerin C++23 ile geldiği, kutu açılmadan metinde söylenir. | Küçük değişiklikler metinde C++23 diye belirtilmiş; örnekler 2.9, 10.3, 10.4, 12.1, 16.2 ve 18.5. | uygun |
| 47cf612c | cümle | Her bölüm, Cilt I'deki karşılığının bilindiğini varsayar. |  | uygun |
| cdf50892 | cümle | Karşılığı olmayan bölümler de vardır: kavramlar *(concepts)*, C++20 ile gelen aralık kütüphanesi *(ranges)*, *coroutine*'ler ve *vocabulary* türleri (ör. `std::optional`) yalnızca bu ciltte anlatılır; deyimlerin çoğu da buradadır. | Cilt I kavramları, ranges'i, coroutine'leri ve vocabulary türlerini anlatmıyor, yalnızca anıyor. Deyimlerin çoğu Cilt II Kısım 14'te. | uygun |
| 9810b931 | başlık | C++ — Cilt II; İleri |  | uygun |

## Geçiş (cilt-2-acilis)

`gecisler/ciltler-arasi/cilt-2-acilis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 908ccbd1 | cümle | **Cilt I ile bağı.** Bu cildin bölümlerinin çoğu, Cilt I'deki bir konunun kaldığı yerden devam eder. | Tabloda 19 kısmın 15'inin Cilt I karşılığı yazılı, dördü "yok" (7, 8, 9, 14); Kısım 11 sayılmasa da çoğunluk değişmiyor. | doğru |
| 78ec5023 | cümle | Aşağıdaki tablo bu bağları bir arada gösteriyor; Cilt I'deki geçiş kutuları ve metin içi atıflar aynı bağları ters yönden kurar. | Tablodaki satırların Cilt I'deki kutu ve atıfları karşılaştırıldı. Karşılığı olan her kısma Cilt I'den ters yönde atıf var. | uygun |
| e22b5418 | tablo | Bu ciltte: Kısım 1 — Değer Kategorileri ve Referans Semantiği; Cilt I'deki karşılığı: 2.4 ve 8.9 | 2.4 değer kategorilerini, 8.9 şablonda T&&'yi (forwarding reference) anlatıyor; Cilt II 1.1 ve 1.2 bunların devamı. Kısım adı dosyadakiyle aynı. | doğru |
| ea32c24d | tablo | Bu ciltte: Kısım 2 — Taşıma Semantiği ve Bildirim Kuralları; Cilt I'deki karşılığı: Kısım 13 | Kısım 13 özel üye fonksiyonları ve taşımayı anlatıyor; Cilt II Kısım 2 girişi "Cilt I, Kısım 13'ün devamıdır" diyor. Kısım adı dosyadakiyle aynı. | doğru |
| c3e34edd | tablo | Bu ciltte: Kısım 3 — Kopyalama Eliminasyonu; Cilt I'deki karşılığı: 13.12 | 13.12 değer döndürmede kopyalamanın elenmesini anlatıyor, nedenini Cilt II 3.5'e bırakıyor. Kısım adı dosyadakiyle aynı. | doğru |
| b72333d4 | tablo | Bu ciltte: Kısım 4 — İleri Şablon Teknikleri; Cilt I'deki karşılığı: Kısım 22 | Kısım 22 şablonlara giriş; Cilt II Kısım 4 girişi onun devamı olduğunu söylüyor. Kısım adı dosyadakiyle aynı. | doğru |
| cb6ec5a5 | tablo | Bu ciltte: Kısım 5 — Derleme Zamanı Araçları; Cilt I'deki karşılığı: Kısım 22 | 22.6, derleme zamanı araçları için Cilt II Kısım 4 ve 5'i gösteriyor. Kısım adı dosyadakiyle aynı. | doğru |
| 37c4ea89 | tablo | Bu ciltte: Kısım 6 — Kalıtımın İç Yapısı ve İleri Kullanımları; Cilt I'deki karşılığı: Kısım 17 | Cilt II Kısım 6 girişi "Cilt I, Kısım 17'nin devamıdır" diyor; 17 sonundaki kutu Kısım 6'yı gösteriyor. Kısım adı dosyadakiyle aynı. | doğru |
| 5720919f | tablo | Bu ciltte: Kısım 7 — Concepts; Cilt I'deki karşılığı: yok; Kısım 22'ye dayanır | Cilt I'de kavramlar anlatılmıyor, 22.2 ve 22.6'da yalnızca Cilt II Kısım 7'ye atıfla geçiyor. Kısım adı dosyadakiyle aynı. | doğru |
| e957f196 | tablo | Bu ciltte: Kısım 8 — Ranges ve Views; Cilt I'deki karşılığı: yok; 23.7'ye dayanır | 23.7 algoritmaları iteratör çiftiyle anlatıyor ve ranges için Cilt II Kısım 8'i gösteriyor; Cilt II 8.1 23.7'den başlıyor. Kısım adı dosyadakiyle aynı. | doğru |
| 2f40a4f9 | tablo | Bu ciltte: Kısım 9 — Coroutines; Cilt I'deki karşılığı: yok | Cilt I'de coroutine yalnızca 0.2'deki standartlar tablosunda anılıyor. Kısım adı dosyadakiyle aynı. | doğru |
| 21b72385 | tablo | Bu ciltte: Kısım 10 — `std::format`; Cilt I'deki karşılığı: 26.8 | 26.8 std::format'ı tanıtıp Cilt II Kısım 10'u gösteriyor; 10.1 26.8'den başlıyor. Kısım adı dosyadakiyle aynı. | doğru |
| 1c4e7926 | tablo | Bu ciltte: Kısım 11 — Vocabulary Türleri; Cilt I'deki karşılığı: yok; 20.6'da `std::string_view` yalnızca adıyla anılır | Cilt I 20.6 std::string_view'u yalnızca anıp Cilt II Kısım 11'e gönderiyor. | uygun |
| 6fd7a635 | tablo | Bu ciltte: Kısım 12 — İleri Lambda Teknikleri; Cilt I'deki karşılığı: Kısım 24 | Kısım 24 lambda ifadeleri; 24.5 Cilt II Kısım 12'yi gösteriyor. Kısım adı dosyadakiyle aynı. | doğru |
| 65b82071 | tablo | Bu ciltte: Kısım 13 — İleri Hata Yönetimi; Cilt I'deki karşılığı: Kısım 18 | Kısım 18 hata yönetimi; sonundaki kutu Cilt II Kısım 13'ü gösteriyor, 13.1 18'den başlıyor. Kısım adı dosyadakiyle aynı. | doğru |
| 139bf316 | tablo | Bu ciltte: Kısım 14 — Deyimler ve Kalıplar; Cilt I'deki karşılığı: yok; Kısım 12, 17, 18 ve 23'e dayanır | Cilt II Kısım 14, Cilt I'in 12, 17, 18 ve 23. kısımlarına atıf veriyor; Cilt I'de ayrı bir deyimler kısmı yok. | uygun |
| fb0cc2e5 | tablo | Bu ciltte: Kısım 15 — *Concurrency*; Cilt I'deki karşılığı: Kısım 27 | Cilt II Kısım 15 girişi "Cilt I Kısım 27'nin devamıdır" diyor; 27.4 oraya atıf veriyor. Kısım adı dosyadakiyle aynı. | doğru |
| 1e6ae223 | tablo | Bu ciltte: Kısım 16 — Sınıfların ve Operatörlerin İleri Araçları; Cilt I'deki karşılığı: 3.10, Kısım 12 ve 14 | 3.10 bileşik türler (16.6), Kısım 12 sınıflar (16.1, 16.2, 16.7), Kısım 14 operatörler (16.4, 16.8). Kısım adı dosyadakiyle aynı. | doğru |
| 699d5403 | tablo | Bu ciltte: Kısım 17 — Nesne Ömrü ve Bellek Yönetimi; Cilt I'deki karşılığı: 8.3, Kısım 15 ve 25 | Cilt II Kısım 17, Cilt I 8.3, Kısım 15 ve Kısım 25'e atıf veriyor; konular örtüşüyor. | uygun |
| f0a794c9 | tablo | Bu ciltte: Kısım 18 — Derleme Zamanı Hesaplamanın Evrimi; Cilt I'deki karşılığı: 6.6 | 6.6 constexpr fonksiyonlar; Cilt II Kısım 18'i gösteriyor, 18.1 6.6'dan başlıyor. Kısım adı dosyadakiyle aynı. | doğru |
| 5e39e8e7 | tablo | Bu ciltte: Kısım 19 — Flat Container'lar; Cilt I'deki karşılığı: 23.13, 23.14 ve 23.16 | 23.13 set, 23.14 map (Kısım 19'a atıf var), 23.16 kap uyumlandırıcıları; 19.1 flat container'ların uyumlandırıcı olduğunu 23.16 ile söylüyor. Kısım adı dosyadakiyle aynı. | doğru |
| fafb61a9 | cümle | Tablo yalnızca ana bağları gösterir; daha ince bağlar metin içindeki atıflarla kurulur. | Tabloda olmayan bağlar metin içi atıfla kurulmuş: ör. 8.3 -> 17.6, 10.4 -> 11.7, 4.7 -> 4.14, 16.5 -> 14.4. | doğru |
| 70025b6e | atıf | Cilt II, Kısım 1 |  | uygun |
| b6b8b673 | atıf | Cilt II, Kısım 2 |  | uygun |
| 5bcbecfb | atıf | Cilt I, Kısım 13 |  | uygun |
| f20d52c5 | atıf | Cilt II, Kısım 3 |  | uygun |
| a7156027 | atıf | Cilt II, Kısım 4 |  | uygun |
| 41219185 | atıf | Cilt I, Kısım 22 |  | uygun |
| 20722a37 | atıf | Cilt II, Kısım 5 |  | uygun |
| dada7c02 | atıf | Cilt II, Kısım 6 |  | uygun |
| 92da4424 | atıf | Cilt I, Kısım 17 |  | uygun |
| 443080c0 | atıf | Cilt II, Kısım 7 |  | uygun |
| c6e6b9c8 | atıf | Cilt II, Kısım 8 |  | uygun |
| c79f68bb | atıf | Cilt II, Kısım 9 |  | uygun |
| 0b9ec3e0 | atıf | Cilt II, Kısım 10 |  | uygun |
| 7a35ae6f | atıf | Cilt II, Kısım 11 |  | uygun |
| bf485517 | atıf | Cilt II, Kısım 12 |  | uygun |
| 3265c7bf | atıf | Cilt I, Kısım 24 |  | uygun |
| 56902a3a | atıf | Cilt II, Kısım 13 |  | uygun |
| aeb50f80 | atıf | Cilt I, Kısım 18 |  | uygun |
| 79e122d7 | atıf | Cilt II, Kısım 14 |  | uygun |
| 02807d8a | atıf | Cilt I, Kısım 12 |  | uygun |
| 190eac08 | atıf | Cilt I, Kısım 23 | Atıf doğru: Cilt I Kısım 23, STL. | uygun |
| dcfa937f | atıf | Cilt II, Kısım 15 |  | uygun |
| da78a940 | atıf | Cilt I, Kısım 27 |  | uygun |
| 6d3b1de2 | atıf | Cilt II, Kısım 16 |  | uygun |
| 414c7f9f | atıf | Cilt I, Kısım 14 |  | uygun |
| 5fcf89b0 | atıf | Cilt II, Kısım 17 |  | uygun |
| 76f1c14b | atıf | Cilt I, Kısım 15 |  | uygun |
| fd4c3a3d | atıf | Cilt I, Kısım 25 |  | uygun |
| 53c96aff | atıf | Cilt II, Kısım 18 |  | uygun |
| e3652b88 | atıf | Cilt II, Kısım 19 |  | uygun |
| 90255e95 | başlık | tablo: Bu ciltte / Cilt I'deki karşılığı |  | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 1e6ae223 | Bu ciltte: Kısım 16 — Sınıfların ve Operatörlerin İleri Araçları; Cilt I'deki karşılığı: 3.10, Kısım 12 ve 14 |  doğru |
| fafb61a9 | Tablo yalnızca ana bağları gösterir; daha ince bağlar metin içindeki atıflarla kurulur. |  doğru |
| 5e39e8e7 | Bu ciltte: Kısım 19 — Flat Container'lar; Cilt I'deki karşılığı: 23.13, 23.14 ve 23.16 |  doğru |
| 1b2bb260 | Bu ciltte: Kısım 14 — Deyimler ve Kalıplar; Cilt I'deki karşılığı: yok; Kısım 12 ve 18'e dayanır |  eksik |
| 791ebe4a | Bölüm sonlarındaki geçiş kutuları ve metin içindeki atıflar, her konunun Cilt II'de nereden sürdüğünü gösterir. |  doğru |
| 65b82071 | Bu ciltte: Kısım 13 — İleri Hata Yönetimi; Cilt I'deki karşılığı: Kısım 18 |  doğru |
| 1f628d7b | Bu noktaya kadar okuyan biri, C++ ile doğru kod yazmak için gerekenleri görmüş durumdadır: sınıf tasarlamak, kaynakları RAII ile yönetmek, kopyalamanın ve taşımanın ne zaman devreye girdiğini bilmek, hataları yönetmek; standart kütüphanenin kaplarını, algoritmalarını, akıllı göstericilerini ve akımlarını kullanmak. |  uygun |
| cb6ec5a5 | Bu ciltte: Kısım 5 — Derleme Zamanı Araçları; Cilt I'deki karşılığı: Kısım 22 |  doğru |
| 37c4ea89 | Bu ciltte: Kısım 6 — Kalıtımın İç Yapısı ve İleri Kullanımları; Cilt I'deki karşılığı: Kısım 17 |  doğru |
| a1df3fd5 | Derleyen: Ahmet Kandemir Pehlivanlı · Sürüm 1.3 · Aralık 2026 |  doğru |

İkinci göz 1b2bb260'ta hafif bir eksik bulduğu için kalan 16 "doğru" iddia yeniden denetlendi: 14'ü
doğru, biri uygun, biri (ff04760d) hafif eksik çıktı. Listede 81 satır, 79 tekil madde var; künye
ve sürüm satırları iki ciltte aynı.

Gözlem, eaf339dd (karşılık tablosu, Cilt II Kısım 17): 17.6, Cilt I 8.3'ün devamı ve iki yer
birbirine gönderiyor, ama satırda 8.3 yok. Tablonun altındaki "yalnızca ana bağları gösterir"
kaydı yüzünden "doğru" kaldı; tablo düzeltilirken 1b2bb260 ile birlikte bakılmalı.

## Akıcılık notları
