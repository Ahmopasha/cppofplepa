# Tam denetim — Ön metinler ve cilt geçişleri

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## C++ — Cilt I

`cilt-1-temel/00-on-metin.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e7ae26ad | cümle | **Necati Ergin'in ders notlarından, izniyle derlenmiştir.** | README.md ve LICENSE aynı kaynağı ve izni yazıyor; iznin kendisi depodan denetlenemez. İki ciltte aynı satır. | uygun |
| a1df3fd5 | cümle | Derleyen: Ahmet Kandemir Pehlivanlı · Sürüm 1.3 · Aralık 2026 | İki ön metin aynı; derle.py kunye_bilgisi kapağı bu satırdan üretiyor; cikti/release-1.3.md de Sürüm 1.3; tarih Aralık 2026. | doğru |
| 36b0298b | cümle | Bu cilt, C++ ile doğru kod yazmak için gereken bilgiyi verir. |  | uygun |
| f1d9cfda | cümle | Her bölüm, o konuyu kullanabilmeniz için yeterli olanı anlatır; araçların iç yapısı, tasarım gerekçeleri ve kütüphane yazarken gereken teknikler **Cilt II**'nin konusudur. | Hafif: "Her bölüm, o konuyu kullanabilmeniz için yeterli olanı anlatır" kitabın kendi metniyle çelişiyor. Cilt I Kısım 27 girişi, bölümün bilerek dar olduğunu, concurrent kod yazmaya değil yalnızca okumaya yetecek asgari kavramları verdiğini, kalanının Cilt II Kısım 15'te olduğunu söylüyor. İkinci yarı (iç yapı, gerekçe, kütüphane yazımı Cilt II'de) doğru. | eksik |
| 8b629823 | cümle | İki cilt kümülatif okunmak üzere yazıldı: Cilt I'in söylediği hiçbir şey Cilt II'de geri alınmaz. | "Hiçbir şey geri alınmaz" bugünkü metinde tutmuyor. Cilt I 12.6 "Her static olmayan üye fonksiyonun gövdesinde this ... nesnenin adresini verir" diyor; Cilt II 16.3 ise açık nesne parametreli (static olmayan) üye fonksiyonda "this göstericisi kullanılamaz" diyor ([expr.prim.this]/3, [dcl.fct]/7 N4950; iki derleyiciyle sınandı). Cilt I 12.7'deki "const nesne üzerinden static olmayan üye fonksiyonlardan yalnızca const olanlar çağrılabilir" de aynı nedenle C++23'te geçerli değil (this const M& parametreli fonksiyon). Asıl düzeltme yeri 12.6 ve 12.7 olabilir. | eksik |
| 6ee3a6c5 | cümle | Basitleştirme vardır, yanıltma yoktur. |  | uygun |
| 058cee48 | cümle | Bu cilt C++20 ve önceki standartlara göre yazıldı; C++23 ile gelenlerden kitapta yer alanlar Cilt II'dedir. | İkinci yarı yanlış: Cilt I'de anlatılan bazı C++23 yenilikleri Cilt II'de hiç yok. 24.2 (Standart Notu — C++23): parametresiz lambdada geri dönüş türü ya da mutable varken parantezlerin yazılmaması; 14.2: operator() ve operator[]'in static olabilmesi; 14.3: operator!= bildirilince ters çevrilmiş == adayının düşmesi. Cilt I 0.2 de C++23 özelliklerinin ilk geçtiği yerlerin kutuyla gösterildiğini söylüyor. İlk yarı doğru. | eksik |
| 80f1eaef | cümle | Bölüm sonlarındaki geçiş kutuları, o konunun Cilt II'de nereden devam ettiğini gösterir. | Hafif: Geçiş kutusu 33 kısımdan yalnızca beşinin (9, 12, 13, 17, 18) ve bir alt başlığın (2.4) sonunda var. Cilt II'de süren öteki konularda (ör. 15, 20, 22-27) devam yeri kutuyla değil metin içi atıfla veriliyor; cümle atıflardan söz etmediği için okur olmayan kutuyu arar. Cilt I kapanışı (791ebe4a) ikisini birlikte anıyor. | eksik |
| 07ce5dfe | cümle | Yanlış, eksik ya da eskimiş bir yer bulursanız <https://github.com/Ahmopasha/cppofplepa/issues/new/choose> adresindeki formla bildirebilirsiniz (GitHub hesabı gerekir). | Adres README.md'dekiyle aynı; .github/ISSUE_TEMPLATE/bildirim.yml formu var, config.yml boş bildirimi kapatıyor. Adres canlı açılmadı. | uygun |
| 5a722a86 | başlık | C++ — Cilt I; Temel |  | uygun |

## Cilt I'den Cilt II'ye

`gecisler/ciltler-arasi/cilt-1-kapanis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 42c4bd67 | cümle | Cilt I burada bitiyor. | derle.py kapanışı son kısımdan sonra koyuyor. | uygun |
| 1f628d7b | cümle | Bu noktaya kadar okuyan biri, C++ ile doğru kod yazmak için gerekenleri görmüş durumdadır: sınıf tasarlamak, kaynakları RAII ile yönetmek, kopyalamanın ve taşımanın ne zaman devreye girdiğini bilmek, hataları yönetmek; standart kütüphanenin kaplarını, algoritmalarını, akıllı göstericilerini ve akımlarını kullanmak. | Sayılan konular yerinde: sınıf tasarımı Kısım 12, RAII 18.6, kopyalama ve taşıma 13.3 ve 13.7, hata yönetimi Kısım 18, kaplar ve algoritmalar Kısım 23, akıllı göstericiler Kısım 25, akımlar Kısım 26. | doğru |
| 9384fcc4 | cümle | Bazı konular bilinçli olarak yarıda bırakıldı. | Cilt I 17.2, 22.6, 24.5, 27.0 ve 27.4 konuyu Cilt II'ye bıraktığını açıkça söylüyor. | doğru |
| 460186d0 | cümle | Bırakılan her yerde anlatılanlar basitleştirildi, ama yanlış anlatılmadı; Cilt II, burada söylenenlerden hiçbirini geri almadan devam eder. | 8b629823 ile aynı çelişki: Cilt I 12.6'daki "Her static olmayan üye fonksiyonun gövdesinde this ..." ve 12.7'deki "yalnızca const olanlar çağrılabilir" cümlelerini Cilt II 16.3'teki açık nesne parametresi geçersiz kılıyor ([expr.prim.this]/3, [dcl.fct]/7 N4950). "Hiçbirini geri almadan" bugünkü metinde tutmuyor. | eksik |
| 791ebe4a | cümle | Bölüm sonlarındaki geçiş kutuları ve metin içindeki atıflar, her konunun Cilt II'de nereden sürdüğünü gösterir. | Betikle sayıldı: Cilt I'de karşılığı olan bütün Cilt II kısımlarına (Kısım 9 dışında hepsi) Cilt I'den en az bir kutu ya da metin içi atıf var; altı kutunun gösterdiği yerler açılıp denetlendi. | doğru |
| 8580098d | cümle | Aynı bağların toplu hâli, Cilt II'nin başındaki tabloda. | Hafif: Tablo "aynı bağların toplu hâli" değil. Kendi altındaki cümle (fafb61a9) yalnızca ana bağları gösterdiğini söylüyor. Kutusu olan Cilt I Kısım 9 tabloda hiç yok; 8.3 -> 17.6, 10.4 -> 11.7 ve 11.8, 23.2 -> 4.11 gibi metin içi bağlar da yok. | eksik |
| 33133e0a | cümle | Cilt II'de soru değişir. |  | uygun |
| ff04760d | cümle | Bir aracın nasıl kullanılacağı değil, neden öyle çalıştığı sorulur: değer kategorilerinin arkasındaki model, taşımanın hangi durumlarda sessizce devre dışı kaldığı, sanal gönderimin maliyeti, şablonların nasıl yazıldığı. | Hafif: 'nasıl kullanılacağı değil, neden öyle çalıştığı sorulur' cildin bir bölümüne uymuyor. Cilt I'de hiç anlatılmayan araçların kullanımı ilk kez Cilt II'de öğretiliyor (7 concepts, 8 ranges, 10.2 'Temel kullanım', 11.2-11.6 string_view, span, optional, variant, any, 15.4-15.7, 19); Cilt II'nin ön metni de karşılığı olmayan bölümler bulunduğunu söylüyor. Cilt I'i bitiren okur bu gündelik araçların Cilt II'de öğretildiğini cümleden çıkaramaz, tersini anlar. Sayılan dört örnek yerinde: 1.1, 2.7, 6.1, Kısım 4 girişi. | eksik |
| df917525 | cümle | Bu bilgiye en çok, başkalarının kullanacağı kodu yazarken ihtiyaç duyulur. |  | uygun |
| 47c22866 | başlık | Cilt I'den Cilt II'ye |  | uygun |

## C++ — Cilt II

`cilt-2-ileri/00-on-metin.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e7ae26ad | cümle | **Necati Ergin'in ders notlarından, izniyle derlenmiştir.** | README.md ve LICENSE aynı kaynağı ve izni yazıyor; iznin kendisi depodan denetlenemez. İki ciltte aynı satır. | uygun |
| a1df3fd5 | cümle | Derleyen: Ahmet Kandemir Pehlivanlı · Sürüm 1.3 · Aralık 2026 | İki ön metin aynı; derle.py kunye_bilgisi kapağı bu satırdan üretiyor; cikti/release-1.3.md de Sürüm 1.3; tarih Aralık 2026. | doğru |
| 54b62f49 | cümle | Bu cilt **Cilt I**'in devamıdır. |  | uygun |
| 93f14745 | cümle | Orada araçların nasıl kullanılacağı anlatılmıştı; burada nasıl çalıştıkları, neden öyle tasarlandıkları ve kütüphane yazarken gereken teknikler ele alınıyor. |  | uygun |
| aa2b8c15 | cümle | Cilt I C++20 ve önceki standartlara göre yazıldı; bu cilt C++23'ten seçilmiş özellikleri de kapsar. | Kod denetimi Cilt I'i C++20, Cilt II'yi C++23 ile derliyor (BAKIM.md); Cilt II'de 19 "Standart Notu — C++23" kutusu var (ör. 8.6, 11.9, 11.10, 18.6, 19.1). | doğru |
| 50e0df46 | cümle | C++23 ile gelen bir özellik, ilk geçtiği yerde **Standart Notu — C++23** kutusuyla işaretlenir; asıl anlatıldığı yerde de bu kutu yer alabilir. | "İlk geçtiği yerde kutuyla işaretlenir" tutmuyor. Açık nesne parametresi Cilt II'de ilk olarak 9.3'te (C++23 olduğu bile söylenmeden), sonra 12.1'de kutusuz geçiyor; ilk kutu 12.6'da. std::exchange'in C++23'te gelen koşullu noexcept'i 2.9'da anlatılıyor ve hiçbir yerde kutusu yok ([utility.exchange]/2 N4950, N4861'de bu paragraf yok). | eksik |
| 47cf612c | cümle | Her bölüm, Cilt I'deki karşılığının bilindiğini varsayar. |  | uygun |
| 0a88a972 | cümle | Karşılığı olmayan bölümler de vardır: kavramlar, aralıklar, *coroutine*'ler ve deyimler yalnızca bu ciltte bulunur. | Hafif: "deyimler yalnızca bu ciltte bulunur" kitapla çelişiyor. Cilt II 14.1'deki tablo RAII (Cilt I 18.6) ve Rule of Zero'yu (Cilt I 13.9) daha önce anlatılan deyimler diye sayıyor, Cilt I 23.7 de remove-erase deyimini anlatıyor. "aralıklar" da belirsiz: Cilt I 23.7'de "aralık" iteratör çiftiyle belirtilen aralıktır, burada C++20 ranges kastediliyor. Kavramlar ve coroutine'ler için doğru. | eksik |
| 9810b931 | başlık | C++ — Cilt II; İleri |  | uygun |

## Geçiş (cilt-2-acilis)

`gecisler/ciltler-arasi/cilt-2-acilis.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 908ccbd1 | cümle | **Cilt I ile bağı.** Bu cildin bölümlerinin çoğu, Cilt I'deki bir konunun kaldığı yerden devam eder. | Tabloda 19 kısmın 15'inin Cilt I karşılığı yazılı, dördü "yok" (7, 8, 9, 14); Kısım 11 sayılmasa da çoğunluk değişmiyor. | doğru |
| 9f5f15e8 | cümle | Aşağıdaki tablo bu bağları bir arada gösteriyor; Cilt I'deki geçiş kutuları aynı bağları ters yönden kurar. | İkinci yarı tutmuyor: Cilt I'de yalnızca altı geçiş kutusu var (2.4, 9, 12, 13, 17, 18). Tabloda Cilt I karşılığı yazılı 5, 10, 11, 12, 15, 17, 18 ve 19. kısımlara ve 8. kısma giden kutu yok; bu bağları ters yönden metin içi atıflar kuruyor. Kısım 9'un kutusu (Cilt II 4, 7, 16.2) ise tabloda karşılıksız. | eksik |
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
| 70e6ce22 | tablo | Bu ciltte: Kısım 11 — Vocabulary Türleri; Cilt I'deki karşılığı: 20.6 | Hafif: 20.6 "Küçük yazı optimizasyonu"dur; vocabulary türlerini anlatmaz, yalnızca std::string_view'ün adını anar (Cilt II 11.2 de "yalnızca adı geçmişti" diyor). std::span, std::optional, std::variant, std::any, std::expected ve std::mdspan Cilt I'de hiç anlatılmıyor. Aynı durumdaki 7, 8 ve 14. kısımlarda "yok; ... dayanır" yazılmış. | eksik |
| 6fd7a635 | tablo | Bu ciltte: Kısım 12 — İleri Lambda Teknikleri; Cilt I'deki karşılığı: Kısım 24 | Kısım 24 lambda ifadeleri; 24.5 Cilt II Kısım 12'yi gösteriyor. Kısım adı dosyadakiyle aynı. | doğru |
| 65b82071 | tablo | Bu ciltte: Kısım 13 — İleri Hata Yönetimi; Cilt I'deki karşılığı: Kısım 18 | Kısım 18 hata yönetimi; sonundaki kutu Cilt II Kısım 13'ü gösteriyor, 13.1 18'den başlıyor. Kısım adı dosyadakiyle aynı. | doğru |
| 1b2bb260 | tablo | Bu ciltte: Kısım 14 — Deyimler ve Kalıplar; Cilt I'deki karşılığı: yok; Kısım 12 ve 18'e dayanır | Hafif: Ad doğru; Kısım 12 (14.2, 14.9, 14.14) ve 18 (14.3, 14.5, 14.6) bağları gerçek. Ama kısım en az onlar kadar Kısım 17'ye (sanal fonksiyon ve kalıtım: 14.3, 14.8, 14.9, 14.11, 14.16) ve Kısım 23'e (14.7, 14.12, 14.13, 14.15) dayanıyor; ikisi de satırda yok. 14.7 ayrıca Cilt I 23.15'in açıkça buraya bıraktığı konunun devamı, 14.12 de Cilt I 23.7, 23.19 ve 23.21'deki üç kap deyimini sürdürüyor. Satır, kısımdan önce neyin bilinmesi gerektiğini dar gösteriyor. | eksik |
| fb0cc2e5 | tablo | Bu ciltte: Kısım 15 — *Concurrency*; Cilt I'deki karşılığı: Kısım 27 | Cilt II Kısım 15 girişi "Cilt I Kısım 27'nin devamıdır" diyor; 27.4 oraya atıf veriyor. Kısım adı dosyadakiyle aynı. | doğru |
| 1e6ae223 | tablo | Bu ciltte: Kısım 16 — Sınıfların ve Operatörlerin İleri Araçları; Cilt I'deki karşılığı: 3.10, Kısım 12 ve 14 | 3.10 bileşik türler (16.6), Kısım 12 sınıflar (16.1, 16.2, 16.7), Kısım 14 operatörler (16.4, 16.8). Kısım adı dosyadakiyle aynı. | doğru |
| eaf339dd | tablo | Bu ciltte: Kısım 17 — Nesne Ömrü ve Bellek Yönetimi; Cilt I'deki karşılığı: Kısım 15 ve 25 | Kısım 15 new/delete ve ömür (17.1, 17.4, 17.5), Kısım 25 akıllı göstericiler (17.9); 15.5 ve 25.5 oraya atıf veriyor. Kısım adı dosyadakiyle aynı. | doğru |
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
