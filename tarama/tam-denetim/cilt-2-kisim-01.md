# Tam denetim — Cilt II Kısım 1

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Kısım 1 — Değer Kategorileri ve Referans Semantiği

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 4697d60c | atıf | Cilt II, Kısım 1 | Kısım başlığı dosyası açıldı; Cilt II Kısım 1 var. | uygun |
| 48491cf3 | başlık | Kısım 1 — Değer Kategorileri ve Referans Semantiği |  | uygun |

## 1.1 Değer Kategorilerinin Tam Modeli

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-00-deger-kategorilerinin-tam-modeli.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 6a02e179 | cümle | Cilt I, Kısım 2.4'ün devamıdır. | Cilt I 2.4 okundu; konu oradan devam ediyor. | uygun |
| f4eed320 | cümle | Oradaki üç kategori, referans bağlama kuralları ve `std::move` davranışı burada varsayılıyor. | Cilt I 2.4.2–2.4.7: üç kategori, bağlama tablosu, std::move orada anlatılıyor. | uygun |
| 8a1e105f | atıf | Cilt I, Kısım 2.4 | Cilt I 2.4 açıldı; söylenen üç konu da orada. | uygun |
| 5871d62c | başlık | 1.1 Değer Kategorilerinin Tam Modeli |  | uygun |

## 1.1.1 Modeli üreten iki eksen

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-01-modeli-ureten-iki-eksen.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| a9b39b99 | cümle | Cilt I'de üç kategori operasyonel olarak sıralanmıştı. | Cilt I 2.4.2–2.4.3 ile uyumlu. | uygun |
| 66f40398 | cümle | Bu üçlü keyfi değildir; iki ikili sorunun kesişiminden doğar: | [basic.lval]/1.1 (kimlik), /1.3 (kaynağı yeniden kullanılabilen), /1.5; üç sınıf /2. İki eksen, standardın tanımlarının özetidir; standarda mal edilmiyor. | doğru |
| e9f2d3f7 | cümle | İfadenin bir **kimliği** var mı? | Soru; iddia yok. | uygun |
| 3a763638 | cümle | Yani belirli bir nesneye ya da fonksiyona karşılık geliyor mu? | [basic.lval]/1.1: glvalue, değerlendirilmesi bir nesnenin ya da fonksiyonun kimliğini belirleyen ifade. | doğru |
| 971ab1bb | cümle | Bir isimle temsil edilmesi şart değildir. | [expr.unary.op]/1: *p adsız bir L-Value'dur; [basic.lval]/4.2 adsız X-Value. | doğru |
| 74aed2f8 | cümle | L-Value'ların adresi yerleşik `&` işleciyle alınabilir; X-Value'ların kimliği olduğu hâlde adresi alınamaz. | Hafif: bit alanı da L-Value'dur, ama yerleşik & uygulanamaz ([expr.unary.op]/5: "operand of & shall not be a bit-field"; iki derleyicide de hata). Cümle bütün L-Value'lar için söylüyor; Cilt I 2.4.2 ise "çoğunun adresini alabilirsiniz" diyor. X-Value bölümü doğru ([expr.unary.op]/3: operand L-Value olmalı). | eksik |
| 73ba9f12 | cümle | İfadenin **kaynakları devralınabilir** mi? | Soru; iddia yok. | uygun |
| d122ed7c | tablo | **Kaynağı devralınabilir**; Kimliği var: X-Value; Kimliği yok: PR-Value | [basic.lval]/1.1, /1.3, /1.5; [dcl.init.ref]/5.3: R-Value referans her iki kategoriye de bağlanır (PR-Value materialization ile). | doğru |
| e526b911 | tablo | **Kaynağı devralınamaz**; Kimliği var: L-Value; Kimliği yok: *(tanımsız)* | [basic.lval]/1.1, /1.4: L-Value, X-Value olmayan glvalue; dördüncü sınıf yok (/2). | doğru |
| aa1ac4c9 | cümle | Dördüncü göze karşılık gelen bir kategori yoktur. | [basic.lval]/2: her ifade lvalue, xvalue, prvalue sınıflarından tam birindedir. | doğru |
| b6859ddb | cümle | Kimliği de olmayan, kaynağı da devralınamayan bir ifade dilde tanımlanmamıştır. | Hafif: Dördüncü birleşime ayrılmış bir kategori yoktur (önceki cümle doğru), ama böyle ifadeler dilde vardır: türü void olan ifadenin ([basic.lval]/1.2, /5) ve statik olmayan üye fonksiyona nesne üzerinden erişen ifadenin ([expr.ref]/6.3.2) ne kimliği ne devralınacak kaynağı var; standart ikisini de PR-Value sayar. Cümle, bölümün kendi sözleriyle (1.1.5 "Türü void olan ifadeler de PR-Value'dur", 1.1.3 "Nesne üzerinden erişen ifade PR-Value'dur") çelişiyor. | eksik |
| 516f8094 | cümle | Cilt I'de "R-Value" diye tek kalemde geçen şey aslında bu tablonun **üst satırıdır**: | [basic.lval]/1.5; Cilt I 2.4.2–2.4.3 R-Value'yu bu ikisinin ortak adı olarak kullanıyor. | doğru |
| cb2906c0 | cümle | **R-Value** = PR-Value ∪ X-Value — kaynağı devralınabilenler | [basic.lval]/1.5: rvalue = prvalue ya da xvalue. | doğru |
| 8802e254 | cümle | **GL-Value** = L-Value ∪ X-Value — kimliği olanlar | [basic.lval]/1.1, /1.3, /1.4: glvalue = lvalue ∪ xvalue. | doğru |
| b7fd30df | cümle | Bunlara **bileşik** kategoriler denir; ilk üçü ise **birincil** kategorilerdir. | [basic.lval]/2: lvalue, xvalue, prvalue "fundamental classifications"; glvalue ve rvalue bunların birleşimi (/1). Terimlerin tanıtımı için 13be0468'e bakın. | doğru |
| 8032d26d | cümle | Bir ifade her an birincil kategorilerden tam olarak birine aittir. | [basic.lval]/2. | doğru |
| 8f62d0d1 | cümle | Aşağıdaki şekil iki bileşik kategorinin nasıl kesiştiğini gösterir; örneklerdeki `x` bir `int` değişkenidir: | Şekli tanıtıyor; x int değişkeni. | uygun |
| 9abede9d | şekil | deger-kategorileri.svg: GL-Value kümesi (kimliği var) L-Value ile X-Value'yu, R-Value kümesi (kaynağı devralınabilir) X-Value ile PR-Value'yu içerir; X-Value iki kümenin kesişimindedir. Örnekler: L-Value için x, X-Value için std::move(x), PR-Value için 10. | SVG ve alternatif metin uyuşuyor; x L-Value, std::move(x) X-Value, 10 PR-Value (iki derleyicide decltype((e)) ile sınandı). | uygun |
| bcbe02fa | cümle | X-Value her iki bileşiğe de dahildir. | [basic.lval]/1.3, /1.5. | doğru |
| 17c4cd49 | cümle | Modelin gerilim noktası orasıdır ve taşıma semantiğinin tamamı o gözün üzerine kurulur. | Yazarın değerlendirmesi; [dcl.init.ref]/5.3'e göre T&&'ye bağlanan PR-Value da önce X-Value olur, yanıltmıyor. | uygun |
| c8b92b8e | cümle | Cilt I'deki "geçici olan" tarifi, PR-Value'nun kaba karşılığıydı. | Cilt I 2.4.2–2.4.3: "bir R-Value ya geçici bir şeydir ya da std::move ile işaretlenmiş nesnedir"; ilk yarısı PR-Value. | uygun |
| 75c73d58 | cümle | Kesin tarif tablodaki gibidir. | Tabloya gönderme. | uygun |
| 13be0468 | başlık | 1.1.1 Modeli üreten iki eksen; tablo:  / Kimliği var / Kimliği yok | Hafif: "birincil" ve "bileşik" kategori yeni terim olarak kalın yazılıyor, ama İngilizcesi verilmiyor ve sözlükte yok (standardın birincilere verdiği ad "fundamental classifications"). Ayrıca 74aed2f8'deki "işleç", kitabın geri kalanında (ve sözlükte) "operatör"dür. | biçim |

## 1.1.2 Tür ve kategori bağımsız özelliklerdir

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-02-tur-ve-kategori-bagimsiz-ozelliklerdir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| daf9501c | cümle | C++ standardı her ifadeyi iki **bağımsız** özellikle tanımlar: bir türü vardır, bir de değer kategorisi. | [expr.type]/1 (tür), [basic.lval]/2 (değer kategorisi); [expr.prop]. | doğru |
| 727f3873 | cümle | Bu ikisinin karıştırılması, şablon kodu yazarken en çok hataya yol açan yerlerden biridir. | Yazarın değerlendirmesi. | uygun |
| b9b7a189 | cümle | **Bir ifadenin türü asla referans olamaz.** Değişkenin türü referans olabilir, ifadenin türü olamaz. | [expr.type]/1: "reference to T" türü, başka çözümlemeden önce T'ye uyarlanır; değişken referans türünden olabilir ([basic.pre]). | doğru |
| 98d3fdfa | kod | 3 satır, ilki: `int x = 6;` | [expr.type]/1; derlendi, decltype((rx)) int& (tür int, L-Value). | uygun |
| 2c389f91 | cümle | Kısıtlama göstericiler için geçerli değildir: | [expr.type]/1 yalnızca referansı düşürür; gösterici türü kalır. | doğru |
| 85d9f4a3 | kod | 2 satır, ilki: `int* px = &x;` | Derlendi; px ifadesi int* türünde L-Value. | uygun |
| c6214279 | cümle | **Değişkenlerin değer kategorisi yoktur, ifadelerin vardır.** Bir bildirim tek başına ifade oluşturmaz: | [basic.lval]/2: kategori ifadenin özelliğidir; değişkenin türü bildirimden gelir. | doğru |
| a68ab94f | kod | 10 satır, ilki: `int x = 31;     // "x" burada ifade oluşturmuyor: kategori yok, tür "int".` | İki derleyicide derlendi; +x PR-Value ([expr.unary.op]/2), x, rr, p L-Value ([expr.prim.id.unqual]/3). | uygun |
| 017046a3 | cümle | `int&& rr` bildirimindeki `rr`'nin bir ifade olarak L-Value olması, ilk bakışta çelişkili görünür. | Köprü cümlesi; içindeki iddia [expr.prim.id.unqual]/3 ile doğru. | uygun |
| a7d14819 | cümle | Çelişki değildir: `rr` bir değişkenin adıdır. | [basic.pre]: referans bildirimi değişken tanıtır; [basic.lval]/4 not: adı olan R-Value referans L-Value sayılır. | doğru |
| 9e57081b | cümle | Değişkenlerin kimliği vardır, ama adları kaynaklarının devralınabileceğini kendiliğinden bildirmez; bu yüzden değişken adları (aşağıdaki `return` ve `throw` istisnası dışında) L-Value'dur. | [expr.prim.id.unqual]/3: değişken adı L-Value, move-eligible ise X-Value; /4 yalnızca return, co_return, throw. | doğru |
| 9bdb9963 | cümle | (Her isim böyle değildir; örneğin bir numaralandırma sabitinin adı PR-Value'dur.) | Hafif: İddia doğru ([expr.prim.id.unqual]/3.2 "a prvalue otherwise"; test). Ama enumerator'ın sözlükteki ve Cilt I 1.8'deki karşılığı "numaralandırıcı"; burada "numaralandırma sabiti" yazılmış. | biçim |
| 2de4b0e4 | cümle | Bu yüzden `T&&` parametreli bir fonksiyonun gövdesinde parametreyi başka bir fonksiyona R-Value olarak aktarmak için `std::move` (parametre forwarding reference ise, çağrıya R-Value geldiyse R-Value olarak iletmek için `std::forward`; bkz. Kısım 1.2.1 ve 1.2.5) yazmanız gerekir. | [expr.prim.id.unqual]/3 (ad L-Value); std::move ve std::forward: [forward]. | doğru |
| dd9161cd | cümle | `return` (ya da *coroutine*'lerde `co_return`; bkz. Kısım 9.2) ile döndürülen ya da `throw` ile atılan yalın bir ad, en içteki fonksiyonun ya da lambdanın içinde bildirilmiş, otomatik ömürlü bir yerel değişkeni ya da parametreyi gösterebilir. | Hafif: "yalın bir ad" parantezli adı dışarıda bırakıyor gibi okunuyor. Standart parantezliyi de kapsar: "id-expression (possibly parenthesized)" ([expr.prim.id.unqual]/4.1–4.2; N4861 [class.copy.elision]/3 de öyle). Kısım 1.2.8 bu bilgi için buraya gönderiyor, ama burada yazmıyor. Kalan parçalar doğru: en içteki fonksiyon/lambda, otomatik ömür, parametre, co_return. | eksik |
| 669b2c9f | cümle | Bu değişken `volatile` olmayan bir nesneyse ya da (C++20'den itibaren) `volatile` olmayan bir nesne türüne R-Value referanssa ad **taşınmaya uygundur** *(move-eligible)*. | [expr.prim.id.unqual]/4; R-Value referans C++20'de geldi: N4861 [class.copy.elision]/3, P1825R0 (N4659'da yalnızca "non-volatile automatic object"). | doğru |
| 84d16031 | cümle | `throw`'da bir koşul daha vardır: `throw`'u saran `try` blokları varsa, değişken en içtekinin içinde bildirilmiş olmalıdır; `throw` ile atılan parametreler de C++20'den itibaren bu kapsamdadır. | Hafif: İçerik doğru ([expr.prim.id.unqual]/4.2; n4861 [class.copy.elision]/3.2; n4659'da parametreler dışarıda; CWG2549 koşulu değiştirmiyor; testler: throw_param, throw_param_try, throw_param_ftry). Ama sözlükte throw'un karşılığı "hata göndermek"; kitapta "throw ile atılan" yalnızca bu paragrafta geçiyor. | biçim |
| 5bed91ac | cümle | Bu durumlarda `std::move` gerekmez; C++23'ten itibaren ifade X-Value'dur. | [expr.prim.id.unqual]/3–4 (P2266R3); yalnızca taşınabilir türle return ve throw sınandı. | doğru |
| 98ff897c | cümle | L-Value referanslar (L-Value argüman almış forwarding reference dahil) ve `static` yerel değişkenler bu kapsamda değildir. | [expr.prim.id.unqual]/4: "variable of automatic storage duration", nesne ya da R-Value referans; static ile sınandı, kopya istiyor. | doğru |
| 3c361ae0 | not | Standart Notu — C++23 | P2266R3, C++23; N4950 [expr.prim.id.unqual]/3–4 ve [diff.cpp20.expr]/1; N4861'de kural [class.copy.elision]/3'teydi. Gerekçe P2266R3 özetinde. | doğru |
| 8d191225 | cümle | **C++23 öncesi:** Taşınmaya uygun ad L-Value'dur; örtülü taşıma kuralı uygulanır (bkz. Kısım 3.4). | N4861 [class.copy.elision]/3: ifade "as if … an rvalue" diye önce R-Value, olmazsa L-Value sayılır; kategorisi L-Value. | doğru |
| 30bb1956 | cümle | **C++23 ile:** Ad X-Value'dur. | N4950 [expr.prim.id.unqual]/3. | doğru |
| a4a94699 | cümle | Bu yüzden `int& f(int&& r) { return r; }` artık sentaks hatasıdır. | [diff.cpp20.expr]/1'deki g örneğinin aynısı; C++20'de derlendi, C++23'te iki derleyicide de hata. | doğru |
| d0844958 | cümle | **Neden değişti:** Eski kural karmaşıktı ve referans döndüren fonksiyonlarda işlemiyordu; örneğin `int&& g(int&& r) { return r; }` sentaks hatasıydı, C++23'te geçerlidir. | P2266R3 özeti ve §2 (Widget&& four örneği), §3.3; C++20'de hata, C++23'te derlendi. | doğru |
| 0e6b5b93 | cümle | Kural değer kategorisiyle ifade edilerek sadeleştirildi. | P2266R3 özeti: "simplify the spec by saying that a returned move-eligible id-expression is always an xvalue"; [diff.cpp20.expr]/1. | doğru |
| df2e5a48 | atıf | Cilt II, Kısım 1.2.1 | 1.2.1 forwarding reference'ı anlatıyor. | uygun |
| ea3e3d31 | atıf | Cilt II, Kısım 1.2.5 | 1.2.5 std::forward'ı anlatıyor. | uygun |
| b23ed1ac | atıf | Cilt II, Kısım 9.2 | 9.2 co_return'ü anlatıyor. | uygun |
| d00b1368 | atıf | Cilt II, Kısım 3.4 | 3.4 örtülü taşımayı ve C++20/C++23 farkını anlatıyor. | uygun |
| 40a08b55 | başlık | 1.1.2 Tür ve kategori bağımsız özelliklerdir | Hafif: "numaralandırma sabiti" (9bdb9963) sözlükte "numaralandırıcı"dır (Cilt I 1.8). Yeni terim "taşınmaya uygun (move-eligible)" İngilizcesiyle tanıtılmış, 1.2.8 ve 3.4'te de geçiyor, ama sözlükte yok. | biçim |

## 1.1.3 Köşe durumlar

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-03-kose-durumlar.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 70726c32 | cümle | Cilt I'deki liste sık karşılaşılanlarla sınırlıydı. | Cilt I 2.4.4 ile uyumlu. | uygun |
| 1343df03 | cümle | Aşağıdakiler kütüphane yazarken karşınıza çıkar. |  | uygun |
| 05041e6f | cümle | **Fonksiyon isimleri L-Value'dur**, geri dönüş türlerinden bağımsız olarak: | [expr.prim.id.unqual]/3, [expr.prim.id.qual]/5.1: fonksiyon adı L-Value; dönüş türü ayrımı yok. | doğru |
| c6880e09 | kod | 5 satır, ilki: `void moo();  int foo();  int& bar();  int&& baz();` | Dört ad da sınandı: L-Value. | uygun |
| c9aaa57b | cümle | İstisna statik olmayan üye fonksiyonlardır. | İstisnayı tanıtıyor; içeriği izleyen cümlelerde. | uygun |
| 6b022415 | cümle | Böyle bir fonksiyona ister nesne üzerinden (`nesne.uye`, `p->uye`) ister nitelenmiş adla (`Myclass::uye`; tekli `&`'nin operandı olduğu durum dışında) başvuran ifade L-Value değildir. | [expr.ref]/6.3.2; [expr.prim.id.qual]/5.1–5.2 (CWG2458): statik olmayan üye fonksiyon yalnızca tekli &'nin operandıyken L-Value. | doğru |
| dc370e78 | cümle | Nesne üzerinden erişen ifade PR-Value'dur ve yalnızca bir çağrının sol tarafında kullanılabilir. | [expr.ref]/6.3.2: PR-Value, yalnızca üye fonksiyon çağrısının sol operandı olabilir. | doğru |
| 0224eff4 | cümle | Statik üye fonksiyona nesne üzerinden erişilse bile ifade L-Value'dur. | Hafif: L-Value olduğu doğru ([expr.ref]/6.3.1). Ama "yalnızca çağrının sol tarafında kullanılabilir" sınırı hemen önce yalnızca statik olmayan için söylendiğinden, statik üyenin nesne üzerinden başka yerde de kullanılabileceği (ör. &nesne.f) sanılıyor. CWG2725 (DR, Kasım 2023) sınırı bütün üye fonksiyon erişimlerine koydu; derleyiciler henüz kabul ediyor. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2725), işlenmeyecek. | kapatıldı |
| 42cc04bc | cümle | **Geri dönüş türü bir nesne türüne R-Value referans olan (`T&&`, `T` bir nesne türü) fonksiyon çağrısı X-Value üretir:** | [expr.call]/13; [basic.lval]/4.2. | doğru |
| a13f9e69 | kod | 1 satır, ilki: `baz()   // X-Value` | Sınandı: X-Value. | uygun |
| fc8908f7 | cümle | **Geri dönüş türü bir fonksiyon türüne R-Value referans olan çağrı ise L-Value üretir.** **Fonksiyona L-Value ya da R-Value referans türüne dönüştürülen bir fonksiyon da L-Value kalır:** | [expr.call]/13 (fonksiyon türüne R-Value referans döndüren çağrı L-Value), [expr.static.cast]/1, [expr.cast]/1; [basic.lval]/4 not. Sınandı. | doğru |
| 5141eea1 | kod | 2 satır, ilki: `std::move(moo)                   // L-Value — X-Value değil` | İkisi de sınandı: L-Value. | uygun |
| 519f8a96 | cümle | **Lambda ifadesi PR-Value'dur:** | [expr.prim.lambda.general]/2. | doğru |
| 8e7a22db | kod | 1 satır, ilki: `[]() { return 31; }   // PR-Value` | Sınandı: PR-Value. | uygun |
| 67037885 | cümle | **Sınıf öğelerine erişimde kategori, nesnenin kategorisine bağlıdır:** | Hafif: Kural yalnızca statik olmayan, referans türünden olmayan veri elemanları içindir ([expr.ref]/6.2). Statik eleman örnekte, referans türünden eleman sonraki cümlede ayrılıyor; ama sınıf içindeki numaralandırıcıya nesne üzerinden erişim nesnenin kategorisinden bağımsız olarak PR-Value'dur ([expr.ref]/6.5; test: neco.A) ve bu söylenmiyor. "Öğe" Cilt I 12.2'de üye fonksiyonları da kapsıyor; onlarda da kategori nesneye bağlı değildir ([expr.ref]/6.3). | eksik |
| 6894514b | kod | 6 satır, ilki: `struct Nec { int x{}; static int sx; };` | Dört ifade de sınandı; [expr.ref]/6.1–6.2, Nec{} için [basic.lval]/7. | uygun |
| 8af6c56f | cümle | R-Value bir nesnenin non-static veri elemanı **referans türündense**, o erişim ifadesi yine L-Value olur. | [expr.ref]/6: E2 "reference to T" ise E1.E2 L-Value; Nec{..}.r ve std::move(n).r sınandı. | doğru |
| c96b8a74 | cümle | **Üçlü operatörde** ikinci ve üçüncü operand aynı türden ve aynı kategoriden GL-Value ise sonuç o tür ve kategoridedir (L-Value ya da X-Value). | [expr.cond]/5. | doğru |
| aa24cafc | cümle | Türler farklıysa bir operand öbürünün türüne ve kategorisine dönüştürülmeye çalışılır. | [expr.cond]/4; koşulları izleyen iki cümlede. | doğru |
| e4177773 | cümle | Sınıf türü olmayan operandlarda bu yalnızca ikisi aynı kategoriden GL-Value ise ve türleri yalnızca cv nitelemesiyle farklıysa olur (ör. `int` ile `const int`). | [expr.cond]/4: "glvalues of the same value category and the same type except for cv-qualification"; int/const int sınandı, const int L-Value. | doğru |
| 835823e0 | cümle | Operandlardan biri sınıf türündense, öbürü onun türüne o kategoride bir referansla doğrudan bağlanabilmelidir (ör. türemiş ile taban sınıf ya da `operator A&()` gibi bir dönüşüm fonksiyonu). | Hafif: yalnızca öbür operandın sınıf türüne bağlanmasını anlatıyor. [expr.cond]/4 denemeyi iki yönde de yapar; sınıf türündeki operand, sınıf olmayan öbürünün türüne de bağlanabilir. Örnek: operator int&() olan c ve int i için b ? c : i, int türünde L-Value'dur (iki derleyicide sınandı); metne göre PR-Value çıkar. | eksik |
| 9117aa4a | cümle | Bu bağlanma kurulamazsa (ya da hedef operand PR-Value ise), öbür operandın türüne PR-Value olarak dönüşüm de denenir (ör. dönüştüren bir kurucuyla). | İki operand cv dışında aynı sınıf türündense PR-Value denemesi yalnızca daha çok cv nitelemeli türe doğru yapılır; öbür yönde hiçbir dönüşüm oluşmaz ([expr.cond]/4.3.1, CWG2865 DR; taban sınıfta hedefin cv'si kaynaktan alınır, /4.3.2). Metin bunu söylemediği için, izleyen "iki yönde de … sentaks hatasıdır" cümlesiyle birlikte b ? s : cs (S ile const S) ve b ? cs : S{} yanlışlıkla hata sayılır. İkisi de geçerlidir: const S L-Value ve const S PR-Value (iki derleyicide sınandı). | eksik |
| 5eb13408 | cümle | Bu denemeler iki yönde de bir dönüşüm buluyorsa ya da dönüşüm belirsizse ifade sentaks hatasıdır. | [expr.cond]/4: iki sıra da kurulabiliyorsa ya da kurulan tek sıra belirsizse ill-formed. | doğru |
| a72ad518 | cümle | Yalnızca bir yönde buluyorsa o operand dönüştürülür; operandlar böylece aynı tür ve kategoriden GL-Value olursa sonuç o tür ve kategoridedir. | [expr.cond]/4 son bölümü, /5. | doğru |
| 031da454 | cümle | Diğer durumlarda, ifade geçerliyse sonuç PR-Value'dur. | [expr.cond]/6; void operandlar /2.2 (PR-Value). | doğru |
| 8e5bc11c | cümle | Operandlardan biri `throw` ifadesiyse sonuç diğer operandın türünde ve kategorisindedir: | [expr.cond]/2.1 (CWG1560); ikisi de throw ise /2.2, void PR-Value. X-Value ve PR-Value ile de sınandı. | doğru |
| 5b6a06df | kod | 7 satır, ilki: `int i{}, j{}, k{};` | Beş satır da sınandı; yorumlar doğru ([expr.cond]/2.1, /5–7). | uygun |
| 670e862b | cümle | **Virgül operatörünün sonucu, sağ operandın kategorisidir.** Sol operandın kategorisi sonucu etkilemez. | Hafif: Yalnızca yerleşik virgül operatörü için doğru ([expr.comma]/1). Virgül operatörü overload edilebilir; o zaman sonucun kategorisini fonksiyonun geri dönüş türü belirler ([basic.lval]/2 notu, [expr.call]/13; test: int operator,(C,C) ile sağ operand L-Value, sonuç PR-Value). Cilt I 2.4.4 aynı kuralı "yerleşik türler içindir" kaydıyla veriyor, 1.1.1 de "yerleşik &" diyor; burada kayıt yok. | eksik |
| 15c576fa | başlık | 1.1.3 Köşe durumlar | Hafif: "üçlü operatör" yalnızca burada geçiyor; kitabın öbür yerleri "koşul operatörü (?:)" diyor (Cilt I 1.7, 2.4.4; Cilt II 12.5) ve burada ?: imi de verilmiyor. Aynı dosyada "statik olmayan" ile "non-static", "veri elemanı" ile "öğe" karışık; sözlükte data member "veri elemanı"dır. | biçim |

## 1.1.4 `decltype` ile ilişkisi

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-04-decltype-ile-iliskisi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| dc69d20b | cümle | `decltype` operatörünün sonucu, operandının **isim mi ifade mi** olduğuna göre değişir. | [dcl.type.decltype]/1.1–1.3 (parantezsiz ad/üye erişimi) ve /1.4–1.6 (öbür ifadeler); kesin biçimi izleyen cümlede. | doğru |
| 761d1143 | cümle | Değer kategorisinin dile en doğrudan yansıdığı yer burasıdır. | Yazarın değerlendirmesi. | uygun |
| c560b2aa | cümle | Operand parantezsiz bir **isim** ya da parantezsiz bir sınıf üyesi erişimiyse (`s.m`, `p->m`), sonuç o ismin ya da üyenin bildirildiği türdür: | Hafif: Eski tablonun bulgusu (2026-10, satır 15). Yapısal bağlama adında `decltype` bu kurala uymaz, başvurulan türü verir ([dcl.type.decltype]/1.1; iki derleyicide sınandı). 2026-10'da yazar kararıyla dışarıda kalmıştı, çünkü konu kitapta yoktu; artık Cilt I 4.7 ve Cilt II 4.14'te var. Kararın geri alınması kullanıcıya sorulacak. | eksik |
| 1bc86bd4 | kod | 6 satır, ilki: `int x = 10;` | b ve c satırları iki derleyicide de hata; [dcl.init.ref]/3. | uygun |
| 83ab0c6e | cümle | Operand parantezsiz bir **isim** ya da parantezsiz bir sınıf üyesi erişimi (`s.m`, `p->m`) **değilse**, ifadenin değer kategorisine bakılır: | [dcl.type.decltype]/1.4–1.6. | doğru |
| 3cba0876 | tablo | İfadenin kategorisi: PR-Value; `decltype` sonucu: `T` | [dcl.type.decltype]/1.6. | doğru |
| 3c18f82c | tablo | İfadenin kategorisi: L-Value; `decltype` sonucu: `T&` | [dcl.type.decltype]/1.5. | doğru |
| 9e6671c2 | tablo | İfadenin kategorisi: X-Value; `decltype` sonucu: `T&&` | [dcl.type.decltype]/1.4. | doğru |
| 16ba064c | kod | 8 satır, ilki: `int&& foo();` | Beş tür de static_assert ile sınandı. | uygun |
| bd794357 | cümle | `decltype(x)` ile `decltype((x))` arasındaki fark buradan gelir ve kasıtlıdır. | [dcl.type.decltype]/1.3 ile /1.5; standardın örneğinde decltype(a->x) ile decltype((a->x)) ayrımı açıkça gösteriliyor. | doğru |
| ec91e557 | cümle | Bir sonraki bölümde bu farkı kategori tespiti için kullanacağız. | Kategori tespiti bir sonraki bölümde değil: sonraki bölüm 1.1.5 (C++17'nin PR-Value tanımı), tespit 1.1.7'de. | biçim |
| 5d211e43 | başlık | 1.1.4 `decltype` ile ilişkisi; tablo: İfadenin kategorisi / `decltype` sonucu |  | uygun |

## 1.1.5 C++17: PR-Value artık bir nesne belirtmiyor

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-05-cpp17-pr-value-artik-bir-nesne-belirtmiyor.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 114f3c50 | cümle | C++17 öncesinde sınıf türünden bir PR-Value, geçici bir nesneyi temsil ediyordu. | N4140 [basic.lval]/1.4–1.5, [class.temporary]/1; P0135R0. | doğru |
| f44b8ddd | cümle | C++17 ile tanım değişti: **PR-Value artık bir nesne değil, bir nesneye ilk değer vermek ya da bir işlecin operandının değerini hesaplamak için kullanılan bir reçetedir.** | Hafif: İddia doğru ([basic.lval]/1.2, P0135R1). Ama kitap operator için "operatör" kullanıyor (bu bölümde "üçlü operatör", "virgül operatörü"); "işleç" bütün kitapta yalnızca üç yerde geçiyor, biri burası. | biçim |
| 37bc8e76 | cümle | Türü `void` olan ifadeler de PR-Value'dur; bunlar bir nesneye ilk değer vermez. | [basic.lval]/1.2, /5 (void PR-Value'nun sonucu ve sonuç nesnesi yok), /9. | doğru |
| cb0bd282 | cümle | PR-Value'nun ilk değer verdiği nesneye *result object* denir. | [basic.lval]/5. | doğru |
| 113e867d | cümle | Bu nesne PR-Value ile (cv nitelemesi dışında) aynı türden bir değişken, fonksiyon parametresi ya da geri dönüş değeriyse PR-Value onu doğrudan kurar; standart arada başka bir nesne gerektirmez. | Hafif: Fonksiyon parametresi ve geri dönüş değeri için [class.temporary]/3'teki istisna söylenmiyor: uygun kopyalayan/taşıyan kurucularının hepsi trivial, sonlandırıcısı trivial ya da silinmiş sınıflarda gerçekleme araya geçici nesne koyabilir; o zaman nesneyi PR-Value doğrudan kurmaz. "Standart gerektirmez" bunu dışlamıyor ama "doğrudan kurar" istisnasız; Kısım 3.3 bunu "doğrudan kurma kuralının istisnası" diye anlatıyor. Kuralın kendisi: [dcl.init.general]/16.6.1. | eksik |
| c1fb91e3 | cümle | Ancak bir **geçici** nesne gerektiğinde reçete o geçici nesneye dönüştürülür. | [conv.rval]/1, [class.temporary]/2. | doğru |
| 34770467 | cümle | Buna *materialization* denir ve bir PR-Value → X-Value dönüşümüdür. | [conv.rval]/1: "A prvalue of type T can be converted to an xvalue of type T". | doğru |
| 7b42cff8 | cümle | Materialization başlıca şu durumlarda olur: PR-Value bir referansa bağlanırken, sınıf türündeki bir PR-Value'nun bir üyesine erişilirken, dizi türündeki bir PR-Value indislenirken ya da göstericiye dönüştürülürken, küme parantezli bir listeden `std::initializer_list` kurulurken ve `void` türünden olmayan bir PR-Value'nun değeri atılırken *(discard)*. | Hafif: "bir üyesine erişilirken" fazla geniş. CWG2813 (DR, Mart 2024) [class.temporary]/2 notunu "certain member accesses" diye daralttı: açık nesne parametreli üye fonksiyon değerle alınıyorsa (Kısım 12.6) X{}.f() materialization yapmaz, PR-Value parametreyi doğrudan kurar (kopyası silinmiş X ile iki derleyicide sınandı). Öbür durumlar doğru: [class.temporary]/2.1, 2.3, 2.4, 2.6, [conv.array], [expr.sub], [expr.context]/2. Karar (kullanıcı, 2026-12-25): cümle C++23 metnine uyuyor; tek dayanak C++23'ten sonraki kusur raporu (CWG 2813), işlenmeyecek. | kapatıldı |
| 8ea5a579 | kod | 11 satır, ilki: `class Myclass {` | İki derleyicide C++17/23 ile derlendi; çıktı iki kez "Myclass(int)", nesne başına bir. | uygun |
| a9b42f6a | cümle | C++17 öncesinde bu kod, kopyalayan kurucu işlev `delete` edildiği için sentaks hatası verirdi. | N4140 [class.temporary]/1, [class.copy]; C++11 ve C++14 kiplerinde iki derleyicide de silinmiş kurucu hatası. | doğru |
| e93167b0 | cümle | Artık vermiyor; PR-Value'lar `mx`'i ve `my`'yi doğrudan kurar, kopyalanacak bir ara nesne hiç oluşmaz. | [dcl.init.general]/16.6.1; kopyalayan kurucu silinmiş (uygun değil) olduğu için [class.temporary]/3 izni de yok. Çıktı doğruladı. | doğru |
| 6baece48 | not | Standart Notu — C++17 | Hafif: Sürüm (C++17, P0135R1) ve "Neden değişti" (P0135R0: eleme gerçeklemenin tercihindeydi, değer kategorileri yeniden tanımlandı) doğrulandı. Ancak "C++17 ile" bölümündeki "kopyalayan veya taşıyan kurucu işlevin çağrılabilir olması gerekmez" sözünün throw istisnası yok: hata nesnesi PR-Value'dan kurulsa da kurucu silinmemiş ve erişilebilir olmalıdır ([except.throw]/5). Kısım 3.2, 3.3 ve 3.7 istisnayı veriyor. | eksik |
| 7adc4646 | cümle | **C++17 öncesi:** Sınıf türünden bir PR-Value geçici bir nesneyi temsil eder. | N4140 [basic.lval]/1.4–1.5, [class.temporary]/1. | doğru |
| 361bc544 | cümle | Yukarıdaki gibi kodlarda kopyalayan veya taşıyan kurucu işlevin *çağrılabilir olması* gerekir. | N4140 [class.temporary]/1: geçici nesnenin oluşması elense de anlamsal kısıtlara uyulmalı; C++14'te derlenmedi. | doğru |
| 156f6bb3 | cümle | Standart çağrının elenmesine izin verir, ama bunu garanti etmez. | N4140 [class.copy]/31: "an implementation is allowed to omit". | doğru |
| 89c922b6 | cümle | **C++17 ile:** PR-Value bir reçetedir ve ilk değer verdiği nesne aynı türdense onu doğrudan kurar; standart arada başka bir nesne gerektirmez. | Hafif: 113e867d'deki kuralın daha gevşek yinelemesi: "(cv nitelemesi dışında)" kaydı düşmüş (const T bir nesne de T PR-Value'suyla doğrudan kurulur, [dcl.init.general]/16.6.1) ve parametre ile dönüş nesnesindeki [class.temporary]/3 istisnası (Kısım 3.3) söylenmiyor. | eksik |
| 076501c0 | cümle | Geçici bir nesne gerektiğinde, materialization ile oluşur. | [conv.rval]/1, [class.temporary]/2. | doğru |
| faef280e | cümle | Kopyalayan veya taşıyan kurucu işlevin çağrılabilir olması **gerekmez**. | Yukarıdaki gibi kodlar için: [dcl.init.general]/16.6.1; kopyası silinmiş sınıfla sınandı. throw istisnası 3.3'te. | doğru |
| 8bc5e483 | cümle | **Neden değişti:** Kopyalamanın elenmesi gerçeklemenin tercihine bırakılmış bir optimizasyondu. | P0135R0: elenip elenmeyeceği gerçeklemeye kalıyordu; N4140 [class.copy]/31. | doğru |
| 29fd5c27 | cümle | Değer kategorisinin tanımı değiştirilerek, PR-Value'nun aynı türden bir nesneye ilk değer verdiği durumlarda bu optimizasyon olmaktan çıkarıldı ve dilin garantisi haline getirildi. | Hafif: Gerekçe P0135R0/R1'e uyuyor, ama "dilin garantisi" istisnasız söylenmiş: [class.temporary]/3, trivial kopyalanan sınıflarda parametre ve dönüş nesnesi için araya geçici nesne konmasına hâlâ izin veriyor. Kısım 3.2 ("istisna: Kısım 3.3") ve 3.3 bunu açıkça ayırıyor. | eksik |
| 13ee3f1a | cümle | Bunun doğrudan devamı zorunlu kopyalama eliminasyonu ile RVO/NRVO ayrımıdır: Kısım 3. | Kısım 3 iki türü ve RVO/NRVO ayrımını anlatıyor. | uygun |
| 21cad4b6 | atıf | Cilt II, Kısım 3 | Kısım 3 açıldı (3.2–3.4). | uygun |
| d1a711d9 | başlık | 1.1.5 C++17: PR-Value artık bir nesne belirtmiyor | Hafif: f44b8ddd'deki "işleç" kitabın geri kalanında (ve sözlükte) "operatör"dür. materialization ve result object sözlükte var. | biçim |

## 1.1.6 *Function overload resolution* içindeki rolü

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-06-function-overload-resolution-icindeki-rolu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| df07956c | cümle | Kategori, hangi *overload*'un seçileceğini belirler. | [over.ics.rank]/3.2.3, /3.2.6; [dcl.init.ref]/5. | doğru |
| b78a7704 | cümle | Dört *overload*'un bulunduğu durumda tercih sırası (1 en yüksek, X bağlanamaz): | Tabloyu tanıtıyor; açıklama tabloyla uyumlu. | uygun |
| 69ec86b5 | tablo | Argümanın kategorisi: L-Value; `T&`: 1; `const T&`: 2; `T&&`: X; `const T&&`: X | [dcl.init.ref]/5.1, /5.4.4; [over.ics.rank]/3.2.6; sınandı. | doğru |
| 64a957b8 | tablo | Argümanın kategorisi: const L-Value; `T&`: X; `const T&`: 1; `T&&`: X; `const T&&`: X | [dcl.init.ref]/5.1–5.2, /5.4.4; sınandı. | doğru |
| fbccdd9c | tablo | Argümanın kategorisi: R-Value; `T&`: X; `const T&`: 3; `T&&`: 1; `const T&&`: 2 | [dcl.init.ref]/5.2–5.3; [over.ics.rank]/3.2.3 (&& önce), /3.2.6 (daha az cv önce); sınandı. | doğru |
| 2ebd00d6 | tablo | Argümanın kategorisi: const R-Value; `T&`: X; `const T&`: 2; `T&&`: X; `const T&&`: 1 | [dcl.init.ref]/5.2–5.3 (cv düşürülemez); [over.ics.rank]/3.2.3; sınandı. | doğru |
| 55453a9d | kod | 12 satır, ilki: `struct S {};` | İki derleyicide çalıştırıldı; dört yorum da doğru. | uygun |
| dd44b098 | cümle | Tablodan çıkan tasarım kuralı, Cilt I, Kısım 2.4.6'daki tavsiyenin gerekçesidir: `const T&` her şeye bağlandığı için güvenli varsayılandır, `T&&` ise yalnızca kaynağı devralınabilir olanları yakalar. | Hafif: `const T&` her şeye bağlanmaz: `volatile` nitelikli bir T (L-Value da R-Value da) `const T&`ye bağlanamaz ([dcl.init.ref]/5.4.3; örnekteki `const int& r2 = cvi; // error`; iki derleyicide sentaks hatası). Bölümün kendisi 1.2.4'te bir volatile istisnası veriyor, burada kural istisnasız yineleniyor. Ayrıca `T&&`, türü farklı ama T'ye dönüştürülebilen bir L-Value argümanı da geçici nesne üzerinden kabul eder (Cilt I 2.4.5 bunu söylüyor) | eksik |
| 70a833bd | cümle | `const T&&` *overload*'u pratikte nadiren yazılır. | Yazarın değerlendirmesi. | uygun |
| a2445627 | cümle | Yazıldığı yer, `const` bir nesnenin taşınmaya çalışıldığı durumu ayırt etmek istediğiniz zamandır. | Hafif: tek kullanım gibi yazılmış. Standart kütüphanenin kendi const T&& overload'ları başka amaçlıdır: std::ref, std::cref ([functional.syn]) ve std::as_const ([utility.syn]) bunu = delete ederek const olsun olmasın bütün R-Value'ları reddeder. | eksik |
| 04a11b17 | atıf | Cilt I, Kısım 2.4.6 | Cilt I 2.4.6 parametre seçimini anlatıyor. | uygun |
| fb677311 | başlık | 1.1.6 *Function overload resolution* içindeki rolü; tablo: Argümanın kategorisi / `T&` / `const T&` / `T&&` / `const T&&` |  | uygun |

## 1.1.7 Kategoriyi derleme zamanında tespit etmek

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-01-07-kategoriyi-derleme-zamaninda-tespit-etmek.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| bc392907 | cümle | `decltype((e))` kategoriye özgü bir tür ürettiğine göre, kısmi özelleştirmeyle bunu yakalayabiliriz: | [dcl.type.decltype]/1.4–1.6; kısmi özelleştirme sınandı. | doğru |
| c608f5ed | kod | 9 satır, ilki: `#include <iostream>` | İki derleyicide derlendi; dört ifadede doğru sonuç. | uygun |
| 2957097f | cümle | `#e` önişlemcinin *stringizing* operatörüdür, argümanı olduğu gibi yazıya çevirir. | [cpp.stringize]/1–2: argümanın yazımı korunur, makro açılımı yapılmaz (yalnızca aradaki boşluklar teke iner); sınandı. | doğru |
| b1d7ece7 | cümle | `decltype((e))` içindeki iç parantez zorunludur: `e` parantezsiz bir isim ya da üye erişimiyse `decltype` kategoriye göre değil, bildirilen türe göre sonuç verir. | [dcl.type.decltype]/1.1–1.3. | doğru |
| 3e7d5e99 | cümle | Makroya hangi ifadenin geleceği bilinmediği için parantez her durumda konur. | Önceki cümlenin sonucu. | uygun |
| f1715f99 | cümle | Aynı işi `if constexpr` ile de yapabiliriz: |  | uygun |
| e0a97f41 | kod | 16 satır, ilki: `#include <type_traits>` | Çalıştırıldı: PR-Value, L-Value. | uygun |
| aae1714f | başlık | 1.1.7 Kategoriyi derleme zamanında tespit etmek | Hafif: 2957097f'de tanıtılan stringizing terimi sözlükte yok (çevrilmeyen terimler de sözlüğe yazılıyor). | biçim |

## 1.2 Forwarding Reference

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-00-forwarding-reference.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 06b5fc27 | başlık | 1.2 Forwarding Reference | Terim sözlükte var (Cilt I 8.9; ayrıntısı 1.2.1). | uygun |

## 1.2.1 `T&&`'nin şablondaki anlamı

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-01-ucuncu-referans-turu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0757dc14 | cümle | Cilt I'de iki referans türü tanıtılmıştı: `T&` ve `T&&`. | Cilt I 8.9 ve 2.4.5 ile uyumlu; [dcl.ref]/2. | uygun |
| cefc3cd9 | cümle | Bir fonksiyon şablonunda, çağrıdan çıkarılan ve cv nitelemesiz bir şablon parametresi için yazılan `T&&`, ikincisinin özel bir kullanımına karşılık gelir: | [temp.deduct.call]/3: cv nitelemesiz şablon parametresine R-Value referans; "fonksiyon şablonunda" kaydı CTAD istisnasını dışarıda bırakıyor. | doğru |
| 5507b28b | kod | 3 satır, ilki: `template<typename T>` | Yorumlar doğru; [temp.deduct.call]/3, [dcl.ref]/2. | uygun |
| 7a4cb9d0 | cümle | İkisi de türü bakımından R-Value referanstır; fark, `T`'nin nasıl çıkarıldığındadır. | [temp.deduct.call]/3 ("a forwarding reference is an rvalue reference to..."), [dcl.ref]/2; N4164 §1.1. | doğru |
| 68d794a9 | cümle | `bar` yalnızca R-Value alır. | Hafif: `Myclass&&` parametresi aynı türden (ya da türemiş) L-Value'yu reddeder; türü farklı ama Myclass'a dönüştürülebilen bir L-Value argüman geçerlidir, parametre oluşan geçici nesneye bağlanır ([dcl.init.ref]/5.3.2, 5.4.1-5.4.2; `double&& rrd3 = i3` örneği; test: `operator Myclass()` olan sınıftan L-Value ve `std::string&&`e `const char*` L-Value iki derleyicide geçerli). Cilt I 2.4.5 kuralı "aynı türden L-Value" diye sınırlıyor; burada sınırsız yineleniyor | eksik |
| 70ce453b | cümle | `foo`'da ise argüman L-Value olduğunda `T` bir L-Value referans türüne çıkarılır ve referans çökmesiyle (bkz. Kısım 1.2.2) parametre L-Value referans olur. | [temp.deduct.call]/3 ("lvalue reference to A" kullanılır) ve [dcl.ref]/6; test (iki derleyici). | doğru |
| da2e0e4a | cümle | Böylece `foo`, `const` olsun olmasın, hem L-Value hem R-Value argümanları kabul eder. | Hafif: Eski tablonun bulgusu (2026-10, satır 26). `const` olmayan bit alanı L-Value'dur ama `T&&`'e bağlanamaz ([dcl.init.ref]/5.1.1, [class.bit]/3; `foo(s.b)` iki derleyicide de hata). 2026-10'da yazar kararıyla dışarıda kalmıştı, çünkü bit alanı kitapta yoktu; artık Cilt I 12.11'de var. Kararın geri alınması kullanıcıya sorulacak. | eksik |
| a0a8e144 | cümle | Küme parantezli bir ilk değer listesi ise bu yolla geçirilemez; ondan `T` çıkarılamaz. | [temp.deduct.call]/1 ve [temp.deduct.type]/5.6: çıkarılmayan bağlam; test: sentaks hatası. | doğru |
| fa008964 | cümle | Bu kullanıma standart metninde **forwarding reference** denir. | [temp.deduct.call]/3; terim N4659'dan (C++17) beri metinde, N4140'ta yok. | doğru |
| 39b849f0 | cümle | Literatürde **universal reference** adı da yaygındır; ikisi aynı şeydir. | N4164 §1.1 ve §3.1: aynı yapının iki adı, "universal reference" S. Meyers'ın yaygınlaştırdığı ad. | doğru |
| 2159ffd9 | cümle | Bu kitapta forwarding reference kullanılacak. | Kitabın terim seçimi; sözlükle uyumlu. | uygun |
| dff8e338 | cümle | Forwarding reference yalnızca iki yerde oluşur: | [temp.deduct.call]/3 ve [dcl.type.auto.deduct]/3 (auto, uydurulmuş şablon parametresiyle çıkarılır). Genel lambda parametresi ve deduction guide parametresi 1. maddeye girer; N4164 §3.3. | doğru |
| 4696343f | kod | 8 satır, ilki: `template<typename T>` | Yorumlar doğru: kısaltılmış fonksiyon şablonu N4861 [dcl.fct]'te var, N4659'da yok (P1141R2); const T&& ve sınıf parametresi T&& forwarding reference değil ([temp.deduct.call]/3). | uygun |
| af57f598 | atıf | Cilt II, Kısım 1.2.2 | 1.2.2 referans çökmesini anlatıyor. | uygun |
| 4ee389d9 | başlık | 1.2.1 `T&&`'nin şablondaki anlamı | Başlık içerikle uyumlu; terim ve eş anlamlısı burada tanıtılıyor. | uygun |

## 1.2.2 Referans çökmesi

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-02-referans-cokmesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 81a60289 | cümle | Kendi elinizle referansa referans yazamazsınız; `int& &` sentaks hatasıdır. | [dcl.ref]/5: "There shall be no references to references"; test: iki derleyicide sentaks hatası. | doğru |
| 33438225 | cümle | Ama tür çıkarımı, `typedef` ve `decltype` yoluyla dolaylı olarak ortaya çıkabilir. | [dcl.ref]/6: typedef-name ([dcl.typedef], [temp.param]/3: şablon tür parametresi de typedef-name'dir) ve decltype-specifier. | doğru |
| aecb8289 | cümle | Bu durumda diller **referans çökmesi** *(reference collapsing)* kuralını uygular: | Hafif: "Bu durumda diller ... kuralını uygular" yazım hatası; kastedilen "dil". İçerik doğru ([dcl.ref]/6, Note 3). | biçim |
| 86ea55c3 | tablo | Ortaya çıkan: `T&  &`; Çöker: `T&` | [dcl.ref]/6: "lvalue reference to cv TR" → "lvalue reference to T"; static_assert ile sınandı. | doğru |
| caecfd4b | tablo | Ortaya çıkan: `T&  &&`; Çöker: `T&` | [dcl.ref]/6: "rvalue reference to cv TR" → TR (= T&); static_assert ile sınandı. | doğru |
| 9e278afc | tablo | Ortaya çıkan: `T&& &`; Çöker: `T&` | [dcl.ref]/6, Example 3 (RRI& r4 → int&); static_assert ile sınandı. | doğru |
| b209d18d | tablo | Ortaya çıkan: `T&& &&`; Çöker: `T&&` | [dcl.ref]/6, Example 3 (RRI&& r5 → int&&); static_assert ile sınandı. | doğru |
| c6a1cdfc | cümle | Tek cümlelik kuralı şudur: **ikisinden biri sol taraf referansıysa sonuç sol taraf referansıdır.** | Hafif: kural doğru ([dcl.ref]/6), terim tutarsız. Kısmın tamamı ve sözlük "L-Value referans" diyor (L-Value çevrilmeyen terim); "sol taraf referansı" hiçbir yerde tanıtılmamış. | biçim |
| c343215f | cümle | Yalnızca ikisi de sağ taraf referansıysa sonuç sağ taraf referansı olur. | Hafif: kural doğru ([dcl.ref]/6), terim tutarsız: "sağ taraf referansı" tanıtılmamış; kitabın terimi "R-Value referans". | biçim |
| 9b728a74 | cümle | Forwarding reference'ın çalışma biçimi tamamen bu kurala dayanır. | Hafif: "tamamen bu kurala dayanır" fazla geniş. Çökme tek başına yetmez; L-Value argümanda A yerine "lvalue reference to A" kullanılmasını söyleyen ayrı çıkarım kuralı da gerekir ([temp.deduct.call]/3). const T&& ve sınıf parametresi T&& de çökmeye tabidir ama forwarding reference değildir. | eksik |
| 6c46e444 | başlık | 1.2.2 Referans çökmesi; tablo: Ortaya çıkan / Çöker | Terim İngilizcesiyle tanıtılmış, sözlükte var (1.2.2). | uygun |

## 1.2.3 Tür çıkarımının dört hâli

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-03-tur-cikariminin-dort-hali.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7241a139 | cümle | `foo(T&& arg)` şablonuna dört farklı kategoride argüman geçirildiğinde `T` ve `arg` şu değerleri alır: | Hafif: "dört farklı kategoride argüman" deyişi 1.1.1–1.1.2 ile çelişiyor: birincil kategori üçtür ve const'luk kategorinin değil türün özelliğidir ([basic.lval]/2). Tablodaki dört hâl L-Value/R-Value ile const olan/olmayanın birleşimidir. | biçim |
| 3233031a | kod | 2 satır, ilki: `template<typename T>` | Tabloyu kuran bildirim; sorun yok. | uygun |
| 5d6f169b | tablo | Argüman: `Myclass m;` → `foo(m)`; `T`: `Myclass&`; Çökme öncesi `arg`: `Myclass& &&`; Çökme sonrası `arg`: `Myclass&` | [temp.deduct.call]/3, [dcl.ref]/6; static_assert ile sınandı (iki derleyici). | doğru |
| 8bec4efb | tablo | Argüman: `foo(Myclass{})`; `T`: `Myclass`; Çökme öncesi `arg`: `Myclass&&`; Çökme sonrası `arg`: `Myclass&&` | [temp.deduct.call]/3; static_assert ile sınandı. | doğru |
| 72347264 | tablo | Argüman: `const Myclass cm;` → `foo(cm)`; `T`: `const Myclass&`; Çökme öncesi `arg`: `const Myclass& &&`; Çökme sonrası `arg`: `const Myclass&` | [temp.deduct.call]/3, [dcl.ref]/6; static_assert ile sınandı. | doğru |
| 4161f6c5 | tablo | Argüman: `foo(std::move(cm))`; `T`: `const Myclass`; Çökme öncesi `arg`: `const Myclass&&`; Çökme sonrası `arg`: `const Myclass&&` | [temp.deduct.call]/3, [forward]/10; static_assert ile sınandı. | doğru |
| 4855340c | cümle | Tablodan okunacak kural: **argüman L-Value ise `T` referans türüne çıkarılır, R-Value ise referanssız çıkarılır.** | [temp.deduct.call]/3: L-Value için "lvalue reference to A", aksi hâlde A. | doğru |
| 49b656fc | cümle | Çökme kuralı gerisini halleder. | [dcl.ref]/6. | doğru |
| 9eaf6834 | cümle | Sonuç olarak `T`'nin kendisi iki bilgiyi birden taşır: argümanın **L-Value mı R-Value mi** olduğunu ve **cv nitelemesini** (`const`/`volatile`). | [temp.deduct.call]/3: P referans olduğundan A'nın cv nitelemesi düşmez; test edildi. | doğru |
| 5ac0f290 | cümle | PR-Value ile X-Value ayrımı korunmaz; ikisi de aynı `T`'yi verir. | [temp.deduct.call]/3 yalnızca "lvalue" ayrımı yapar; foo(Myclass{}) ve foo(std::move(m)) aynı T'yi verdi (test). | doğru |
| b83eaae6 | cümle | Bölümün tamamı bu tek gözlemin üzerine kuruludur. | Anlatım cümlesi. | uygun |
| 62fc1297 | başlık | 1.2.3 Tür çıkarımının dört hâli; tablo: Argüman / `T` / Çökme öncesi `arg` / Çökme sonrası `arg` | Başlık ve sütun adları içerikle uyumlu. | uygun |

## 1.2.4 Neden `const T&` yetmiyor

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-04-neden-const-t-yetmiyor.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 91afa5cb | cümle | `T&&` parametreli bir fonksiyona gönderebildiğiniz ifadeleri, `const T&` parametreli bir fonksiyona da gönderebilirsiniz (`volatile` nitelikli R-Value'lar dışında). | [dcl.init.ref]/5.1–5.3 (volatile'siz const referans volatile R-Value'ya bağlanamaz), volatile L-Value'da T = volatile çıkarılır; L-Value, R-Value, dizi, fonksiyon, volatile ve yalnızca taşınabilir tür iki derleyicide sınandı. | doğru |
| 055e3411 | cümle | Öyleyse fark nedir? | Soru cümlesi. | uygun |
| 42726035 | cümle | Fark, **gövdenin içinde** ortaya çıkar. | Geçiş cümlesi. | uygun |
| 44609b88 | cümle | `const T&` parametreli fonksiyonun gövdesinde argümanın değer kategorisi ve `const`luğu **kaybolmuştur**; elinizde yalnızca "bir şeye `const` referans" vardır. | [temp.deduct.call]/3 Example 3: f(5) ve f(i) aynı f<int>(const int&); test: const olan ve olmayan argümanda T aynı. | doğru |
| c89bcb5b | cümle | `T&&` parametreli fonksiyonun gövdesinde ise bu iki bilgi `T`'nin içinde korunur. | Eski tablonun bulgusu (2026-10, satır 31). `T` değer kategorisini değil yalnızca L-Value/R-Value ayrımını taşır: PR-Value ile X-Value aynı `T`'yi verir ([temp.deduct.call]/3; iki derleyicide sınandı). 1.2.3 düzeltilmişti; bu cümle onunla çelişiyor. | eksik |
| f5a31fdd | cümle | Bilgiyi korumak tek başına bir amaç değildir. | Anlatım cümlesi. | uygun |
| cc3c40f5 | cümle | Amaç, o bilgiyi **bir sonraki fonksiyona aktarabilmektir.** | Anlatım cümlesi; [forward]/1 ile uyumlu. | uygun |
| 71cba015 | başlık | 1.2.4 Neden `const T&` yetmiyor | Başlık içerikle uyumlu. | uygun |

## 1.2.5 `std::forward` ve mükemmel gönderim

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-05-std-forward-ve-mukemmel-gonderim.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 71499b19 | cümle | Aktarmanın önünde bir engel var. | Geçiş cümlesi. | uygun |
| 9581781d | cümle | `arg` bir değişken adıdır ve Kısım 1.1.2'de görüldüğü gibi değişken adları (`return` ve `throw` istisnası dışında) L-Value'dur. | Hafif: İstisna listesi eksik: `co_return` da taşınmaya uygunluk bağlamıdır ([expr.prim.id.unqual]/4.1; test: `co_return arg;` yalnızca taşınabilen parametreyi X-Value olarak iletiyor). Atıf yapılan 1.1.2 `co_return`'ü sayıyor; burada istisna yalnızca `return` ve `throw` diye yineleniyor | eksik |
| 572f57f7 | cümle | Parametrenin türü `Myclass&&` olsa bile, gövdede `arg` yazdığınızda elde ettiğiniz ifade L-Value'dur. | [expr.type]/1, [basic.lval]/4 Note 3 ve Example 1 (ar L-Value). | doğru |
| b9e875ba | kod | 5 satır, ilki: `template<typename T>` | Hafif: "bar hep kopyalar" yorumu kendi başına doğru değil. arg'ın L-Value olması kopyalamayı gerektirmez: bar const T& alıyorsa kopya oluşmaz; bölümde (1.2.1) bildirilen tek bar olan bar(Myclass&&) ile ise çağrı sentaks hatasıdır ([dcl.init.ref]/5.4.4; test). Kopyalama ancak bar değerle alıyorsa ya da kopyalayan/taşıyan overload'ları varsa olur ve bu söylenmemiş. | sorun |
| 2d1f3b8d | cümle | `std::forward` bu bilgiyi geri kazandırır. | [forward]/3. | doğru |
| 7ae7f12b | cümle | `T`'ye bakarak koşullu bir dönüşüm yapar: `T` referans türüne çıkarılmışsa ifadeyi L-Value olarak, çıkarılmamışsa R-Value olarak geçirir. | [forward]/3: static_cast<T&&>(t); [dcl.ref]/6; [expr.static.cast]: nesneye R-Value referansa dönüşüm X-Value ([basic.lval]/4.3). Fonksiyon argümanında T her zaman L-Value referanstır. | doğru |
| 4e716676 | kod | 5 satır, ilki: `template<typename T>` | [forward]/4 Example 1'deki kullanımla aynı. | uygun |
| 3dfd8b25 | cümle | Artık argümanın türü, `const`luğu ve L-Value mı R-Value mi olduğu `bar`'a olduğu gibi ulaşır. | [forward]/3 ve Example 1; PR-Value/X-Value farkı hemen ardından ayrıca söyleniyor. | doğru |
| c2549312 | cümle | Buna **mükemmel gönderim** *(perfect forwarding)* denir. | Terim İngilizcesiyle tanıtılmış; sözlükte var. | uygun |
| 0517b227 | cümle | Adına rağmen her farkı ortadan kaldırmaz; başlıcaları: | Aşağıdaki üç madde doğrulandı; "başlıcaları" listenin eksiksiz olmadığını söylüyor (bit alanı ve overload edilmiş fonksiyon adı da iletilemez; test). | doğru |
| 42ee5155 | cümle | PR-Value bir argüman parametreye bağlanırken geçici bir nesneye dönüşür ve X-Value olarak iletilir. | [dcl.init.ref]/5.3, [conv.rval]/1, [class.temporary]/2.1, [forward]/3. | doğru |
| 6b6fcf97 | cümle | Son alıcı parametreyi değerle alıyorsa ve argüman parametreyle (cv nitelemesi dışında) aynı sınıf türündense, doğrudan çağrıda PR-Value parametreyi doğrudan kurar (bkz. Kısım 1.1.5). | [dcl.init.general]/16.6.1; test: kopyalanamayan ve taşınamayan sınıf doğrudan çağrıda geçiyor, iletilince sentaks hatası. [class.temporary]/3'teki izin (trivial türlerde ek geçici) sadeleştirme sayıldı. | doğru |
| ab1e7509 | cümle | İletilen çağrıda ise parametre bu X-Value'dan kurulur ve kurucuyu *overload resolution* seçer (çoğu durumda taşıyan kurucu; taşıyan kurucu `const` olmayan bir R-Value referans alıyorsa ve X-Value `const` ise kopyalayan kurucu). | [dcl.init.general]/16.6.2 ve 16.6.2.1; const X-Value'nun T&& kurucusuna bağlanamaması [dcl.init.ref]/5.3, 5.4.3. | doğru |
| b073efea | cümle | Seçilen kurucu silinmiş ya da erişilemezse çağrı sentaks hatasıdır. | [dcl.fct.def.delete]/2, [class.access]; test: silinmiş kurucuda iki derleyici de sentaks hatası verdi. | doğru |
| 66162ee4 | cümle | `0` sabiti iletildiğinde artık boş gösterici sabiti sayılmaz; iletilen ifade `arg` parametresini gösteren bir X-Value'dur, değeri sıfır olan bir tamsayı değişmezi değildir. | Hafif: iddia doğru ([conv.ptr]/1: boş gösterici sabiti değeri sıfır olan "integer literal"dır; test: iletilen 0 int*'a dönüşmüyor). Terim tutarsız: "tamsayı değişmezi" kitapta yalnızca burada geçiyor; literal karşılığı her yerde "sabit" (Cilt I 2.8 ve 28.2, aynı cümledeki "0 sabiti"), "değişmez" başka anlamda kullanılıyor. | biçim |
| ed800006 | cümle | Küme parantezli ilk değer listeleri iletilemez. | Hafif: Genel yazılmış, ama forwarding reference parametresinin şablon parametresinin varsayılan argümanı varsa küme parantezli liste geçirilebilir: çıkarım yapılamaz, varsayılan tür kullanılır ve oluşan nesne iletilir ([temp.deduct.call]/1, [utility.exchange]: `class U = T`, `U&& new_val`). Aynı cildin 2.9 bölümü tam bunu (`std::exchange(v, {})`) anlatıyor; istisna burada söylenmiyor. Test: iki derleyicide geçerli | eksik |
| 5793e509 | cümle | Standart kütüphanedeki kanonik örneği kapların `emplace` fonksiyonlarıdır. | Örnek seçimi; [sequence.reqmts]/20–22 ile uyumlu. | uygun |
| ab5bc928 | cümle | `emplace`'e geçirdiğiniz argümanlar, kabın içinde oluşturulacak nesnenin kurucu işlevine, L-Value mı R-Value mi oldukları ve `const`lukları bozulmadan iletilir. | [sequence.reqmts]/22: "Inserts an object of type T constructed with std::forward<Args>(args)..." | doğru |
| 13e2500f | cümle | İki kullanım kuralı vardır. | Geçiş cümlesi. | uygun |
| d5e44f52 | cümle | **Şablon argümanını her zaman açıkça yazın**; `std::forward<T>` doğru, `std::forward` değil. | [forward]: parametre remove_reference_t<T>&, yani çıkarılmayan bağlam ([temp.deduct.type]/5.1); std::forward(a) iki derleyicide sentaks hatası. | doğru |
| 47c8560e | cümle | Ve **her argümanı yalnızca bir kez iletin**; iki kez iletirseniz ilk alıcı nesneyi taşımışsa, ikinci kullanımda kaynağı devralınmış olabilir. | [forward]/3: R-Value argüman her iletimde X-Value olur; [lib.types.movedfrom] ve Cilt I 2.4.7 ile uyumlu, "olabilir" kaydı yerinde. | doğru |
| c75988b1 | atıf | Cilt II, Kısım 1.1.2 | 1.1.2 değişken adlarının L-Value olmasını ve return/throw istisnasını anlatıyor. | uygun |
| 847fe6b3 | atıf | Cilt II, Kısım 1.1.5 | 1.1.5 PR-Value'nun aynı türden parametreyi doğrudan kurmasını anlatıyor. | uygun |
| 346abca4 | başlık | 1.2.5 `std::forward` ve mükemmel gönderim | Başlıktaki terim metinde İngilizcesiyle tanıtılmış. | uygun |

## 1.2.6 Her `&&` forwarding reference değildir

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-06-her-ref-ref-forwarding-reference-degildir.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 72bc7385 | cümle | Bu, konunun en çok hata yapılan yeridir. | Yazarın değerlendirmesi. | uygun |
| 574cbd59 | cümle | `&&` yazılışı forwarding reference için yeterli değildir; **tür çıkarımı o parametre için, o çağrıdan yapılıyor olmalıdır.** | Hafif: kalın yazılan ölçüt gerekli ama yeterli değil ve CTAD istisnası hiç söylenmemiş. Sınıf şablonunun kurucusundaki T&&, T o çağrıdan CTAD ile çıkarılsa bile forwarding reference değildir ([temp.deduct.call]/3, Example 4 #1). template<class T> struct W { W(T&&); }; için int x; W w(x); iki derleyicide sentaks hatası. f3'ün gerekçesi ("çağrıda çıkarılmıyor") okura tersini düşündürür; 4.7'de de yok. | eksik |
| 79abf416 | cümle | Aşağıdakilerin hiçbiri forwarding reference değildir, hepsi düz R-Value referanstır: | Hafif: "Hiçbiri forwarding reference değildir" doğru; "hepsi düz R-Value referanstır" `f3` ve `f1` için koşulsuz doğru değil. Sınıf bir L-Value referans türüyle örneklenirse (`Myclass<int&>`) `f3`'ün `T&&` parametresi referans çökmesiyle `int&` olur ve yalnızca L-Value alır; `f1<int&>` açıkça yazılınca da parametre `int&`dir ([dcl.ref]/1, /6). Kural 1.2.2'de anlatılmış, istisna burada anılmıyor. Test: static_assert ve çağrılar iki derleyicide | eksik |
| 24d1bff3 | kod | 10 satır, ilki: `template<typename T>` | Dört örnek de doğru; [temp.deduct.call]/3, [dcl.ref]/2. | uygun |
| ff13fccc | cümle | Üçüncüsü özellikle sinsidir: `Myclass<int>` nesnesi oluşturulduğunda `T` çoktan `int` olmuştur, dolayısıyla `f3`'ün parametresi `int&&`'dir. | [temp.inst]: sınıf özelleştirmesi örneklenince T = int; [temp.deduct.call]/3. Test: f3(x) sentaks hatası. | doğru |
| b7b42cf4 | cümle | Aynı sınıfın üye fonksiyonunu forwarding reference yapmak için ona **kendi** şablon parametresi verilmelidir: | Hafif: "üye fonksiyonunu forwarding reference yapmak" özneyi karıştırıyor; forwarding reference fonksiyonun değil parametresinin niteliğidir ([temp.deduct.call]/3). Söylenen çözüm doğru. | biçim |
| 93396c4d | kod | 6 satır, ilki: `template<typename T>` | U üye şablonun kendi parametresi; [temp.deduct.call]/3 Example 4 (U&&). | uygun |
| 4f097b5f | başlık | 1.2.6 Her `&&` forwarding reference değildir | Başlık içerikle uyumlu. | uygun |

## 1.2.7 `auto&&`

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-07-auto-ref-ref.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| ad234eb2 | cümle | `auto&&` de forwarding reference'tır ve küme parantezli ilk değer listeleri (bkz. Cilt I, Kısım 4.5) dışında aynı çıkarım kurallarına uyar. | [dcl.type.auto.deduct]/3: P'de auto yerine U konur, fonksiyon çağrısı kuralları uygulanır; kopya liste ilk değer vermede std::initializer_list<U>. Test: auto&& r = {1,2} → std::initializer_list<int>&&. | doğru |
| 316a38ab | cümle | Pratik sonucu, L-Value ya da R-Value, `const` olsun olmasın, hemen her ifadeye bağlanabilen bir referans elde etmenizdir. | [dcl.type.auto.deduct]/3, [temp.deduct.call]/3; "hemen her" kaydı istisnaları (bit alanı, overload kümesi) kapsıyor. | doğru |
| c4197b49 | kod | 5 satır, ilki: `auto&& r1 = 31;          // int&&` | Yorumlar static_assert ile doğrulandı. | uygun |
| 596b3f57 | cümle | En sık kullanıldığı yer aralık tabanlı `for` döngüleridir. | Kullanım değerlendirmesi. Döngüdeki geçici nesnelerin ömrü (P2718R0) hakkında iddia yok. | uygun |
| f85859bd | cümle | `auto&` bazı kaplarda çalışmaz, çünkü o kapların `operator[]` ve iteratörleri gerçek bir elemana değil bir vekil nesneye *(proxy)* erişir; vekil nesne geçicidir ve `auto&` ona bağlanamaz. | Hafif: gerekçe std::vector<bool> için doğru ([vector.bool]: reference ayrı sınıf), ama "o kapların operator[]'ı" genellemesi C++23'ün vekil çift döndüren kaplarına uymuyor: std::flat_map'te auto& döngüde derlenmez (reference = pair<const key_type&, mapped_type&>), operator[] ise gerçek elemana mapped_type& döndürür ([flat.map.defn]; test). 19.1 bu bölüme atıf veriyor. Döngüyü bozan operator[] değil, iteratörün *'ıdır ([stmt.ranged]/1). | eksik |
| 76c14227 | cümle | `auto&&` her iki durumda da çalışır. | [dcl.init.ref]/5.3; test: std::vector<bool> ve std::flat_map ile derleniyor. | doğru |
| e18090e6 | cümle | Bir değişkeni `auto&&` ile tanımlayıp sonra başka bir fonksiyona iletiyorsanız, orada da `std::forward<decltype(r)>(r)` yazmanız gerekir. | [forward]/3, [dcl.ref]/6: decltype(r) L-Value referans ise L-Value, R-Value referans ise X-Value; test (l1, l2). | doğru |
| 2d12b228 | atıf | Cilt I, Kısım 4.5 | Cilt I 4.5 auto ile küme parantezini ve std::initializer_list çıkarımını anlatıyor. | uygun |
| ed4543b0 | başlık | 1.2.7 `auto&&` | Başlık içerikle uyumlu. | uygun |

## 1.2.8 `decltype(auto)` ve *perfect returning*

`cilt-2-ileri/kisim-01-deger-kategorileri-ve-referans-semantigi/01-02-08-decltype-auto-ve-perfect-returning.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 8b1bae6b | cümle | C++14'ten itibaren kullanılabilen `decltype(auto)`, `auto` gibi türü ilk değer veren ifadeden çıkarır; ama bunu `auto`'nun değil **`decltype`'ın kurallarıyla** yapar: tür çıkarımında ifade `decltype`'ın operandıymış gibi ele alınır (Kısım 1.1.4). | [dcl.type.auto.deduct]/4; N4140 [dcl.spec.auto]'da var, N3337'de yok (N3638). | doğru |
| 3f21e090 | cümle | `auto` referanslığı ve üst düzey `const`luğu düşürür (Cilt I, Kısım 4.2), `decltype(auto)` ikisini de korur: | [temp.deduct.call]/2.3 ve [expr.type]/1 (auto), [dcl.type.decltype]/1.3 (decltype(auto)); test. | doğru |
| 4ee70d53 | kod | 12 satır, ilki: `int&& foo();` | Yedi satırın türü ve "auto olsaydı" yorumları static_assert ile doğrulandı. | uygun |
| 9876cd27 | cümle | `decltype(auto)` tek başına yazılır; `const`, `&` ya da `*` ile birleştirilemez. | [dcl.type.auto.deduct]/4: "T shall be the placeholder alone"; test. (Yalnızca kavram kısıtı eklenebilir; o da yer tutucunun parçasıdır.) | doğru |
| cb1f5694 | cümle | İlk değeri de bir ifade olmalıdır, `=` ardına küme parantezli liste yazılamaz: | [dcl.type.auto.deduct]/2.2.1, 4 ve Example 3 ({1, 2} is not an expression); test. "= ardına" kaydı yerinde: decltype(auto) j{x} geçerli (2.2.2). | doğru |
| f7936885 | kod | 3 satır, ilki: `decltype(auto)& h = x;         // sentaks hatası` | Üç satır da iki derleyicide sentaks hatası. | uygun |
| bf5a0a2b | cümle | Bir fonksiyonun geri dönüş türü olarak yazıldığında aynı kural `return` deyimindeki ifadeye uygulanır. | [dcl.type.auto.deduct]/2.1, 4. | doğru |
| 0a7c92aa | cümle | Çıkarılan tür referanssa ve ifade otomatik ömürlü bir yerel nesneyi, değerle alınan bir parametreyi, geçici bir nesneyi ya da bunların bir parçasını (örneğin bir veri elemanını ya da dizi elemanını) gösteriyorsa fonksiyon **dangling reference** döndürür: | Hafif: değerle alınan parametrede söylenen kesin değil. Parametrenin ömrünün fonksiyon dönünce mi, çağrıyı içeren tam ifadenin sonunda mı bittiği gerçeklemeye bağlıdır ([expr.call]/6; C++17'den beri). Kitap bunu ne burada ne başka yerde söylüyor. Yerel nesne, geçici nesne ve parçaları için iddia doğru ([stmt.return]/5, [class.temporary]/6.11). Koddaki f5, f6, f8 yorumları da buna dayanıyor. | eksik |
| 7cd404f1 | kod | 9 satır, ilki: `struct Myclass { int i = 0; };` | Sekiz türün hepsi static_assert ile doğrulandı (f8: C++23'te Myclass&&, C++20'de Myclass&); [dcl.type.auto.deduct]/4 Example 3. Parametrenin ömrü için bkz. 0a7c92aa. | uygun |
| b50fdafe | cümle | `f2` ile `f8` arasındaki tek fark parantezdir. | Kod; [dcl.type.decltype]/1.3–1.4. | doğru |
| 5feac93d | cümle | `return m;` nesneyi değerle döndürür; `return (m);` içindeki `(m)` ise isim kuralının dışında kalır ve parantez `m`'nin taşınmaya uygunluğunu (Kısım 1.1.2) etkilemediği için C++23'ten itibaren X-Value'dur. | [dcl.type.decltype]/1.3–1.4, [expr.prim.id.unqual]/4.1 ("possibly parenthesized"), [class.copy.elision]/3 Example 2 (h2, h3); C++20'de L-Value (N4861). | doğru |
| 86d7a14d | cümle | `f7`'de de belirleyici olan parantezdir: `return Myclass{}.i;` parantezsiz üye erişimi olduğu için `int` döndürürdü; parantezli biçim ise X-Value olduğu için `int&&` verir ve `return` deyimindeki tam ifadenin sonunda yok edilen geçici nesnenin üyesine referans döndürür. | [dcl.type.decltype]/1.3–1.4, [expr.ref]/6.2, [class.temporary]/4 ve 6.11, [stmt.return]/5; CWG2813 veri elemanı erişimini değiştirmiyor; test (f7, parantezsiz biçim). | doğru |
| f1e70a4b | cümle | Geri dönüş türü `auto` olsaydı parantezin bir etkisi olmazdı. | [dcl.type.auto.deduct]/3, [expr.prim.paren]/1; test: auto ile iki yazım da aynı tür. | doğru |
| d14fc9f1 | cümle | **Asıl kullanım yeri, başka bir fonksiyonu çağırıp sonucunu olduğu gibi geri veren fonksiyonlardır.** Mükemmel gönderim (Kısım 1.2.5) argümanları olduğu gibi iletir; sonucun türünü ve değer kategorisini bozmadan döndürmeye de *perfect returning* denir. | Hafif: Eski tablonun bulgusu (2026-10, satır 34). Mükemmel gönderim PR-Value'yu olduğu gibi iletmez, X-Value olarak iletir ([class.temporary]/2.1, [dcl.init.general]/16.6.1; aracıyla çağrıda bir taşıma var, doğrudan çağrıda yok, iki derleyicide sınandı). 1.2.5 düzeltilmişti; bu cümle oraya atıf veriyor. | eksik |
| 6bf1a8ab | cümle | (`Args&&... args` bir parametre paketidir; bkz. Kısım 4.5.) | 4.5 parametre paketini anlatıyor. | uygun |
| 4b36873b | kod | 5 satır, ilki: `template<typename F, typename... Args>` | Derlendi; dört dönüş türüyle sınandı. | uygun |
| be7257e2 | cümle | `f` `int&` döndürüyorsa `cagir` da `int&`, `int` döndürüyorsa `int`, `int&&` döndürüyorsa `int&&` döndürür; `f`'nin geri dönüş türü `void` ise `cagir`'ınki de `void` olur. | [expr.call]/13, [dcl.type.decltype]/1, [dcl.type.auto.deduct]/2.1 (void); dört durum static_assert ile sınandı. | doğru |
| 4692fe6f | cümle | Geri dönüş türü `auto` olsaydı referanslar düşer, sonuç değerle döndürülürdü; `auto&&` olsaydı, değer döndüren bir `f` için *dangling reference* oluşurdu; çağrının ürettiği geçici nesnenin ömrü `return` ile uzamaz. | [dcl.type.auto.deduct]/3, [class.temporary]/6.11. P2748R5 (bağlamayı sentaks hatası yapar) C++26 değişikliği, ufuk dışı. | doğru |
| a027df7f | cümle | Geri dönüş türü yazılmayan bir lambda da türü `auto` kurallarıyla çıkarır; sonucu olduğu gibi döndürmek için türü sondan yazmak gerekir: | [expr.prim.lambda.general]: sondan yazılan tür yoksa "-> auto" sayılır; test. | doğru |
| 8640e9ae | kod | 5 satır, ilki: `int& bar(int& r);` | l1(x) int, l2(x) int& (static_assert). | uygun |
| e35c3430 | cümle | Çağrıyla `return` arasında bir iş yapılacaksa sonuç `decltype(auto)` ile bildirilen bir değişkende tutulur ve **parantezsiz** döndürülür: | Yöntem cümlesi; koşulları izleyen cümlelerde. Test edildi. | uygun |
| 1b760185 | kod | 7 satır, ilki: `template<typename F, typename... Args>` | C++23'te int&, int, int&& ile derleniyor ve aynı türü veriyor. | uygun |
| 6fb5e74e | cümle | `f` `int&`, `int` ya da `int&&` döndürdüğünde `return sonuc;` aynı türü verir; `int&&` durumunda deyimi geçerli kılan, `sonuc`'un C++23'ten itibaren `return`'de X-Value olmasıdır. | [dcl.type.decltype]/1.3, [expr.prim.id.unqual]/4.1; test: int&& durumu C++20'de sentaks hatası, C++23'te geçerli. | doğru |
| 9af0e633 | cümle | `return (sonuc);` yazılsaydı, `f` değer döndürdüğünde *dangling reference* oluşurdu. | [expr.prim.id.unqual]/4.1, [dcl.type.decltype]/1.4: (sonuc) X-Value → yerel nesneye int&&. | doğru |
| a021e12f | cümle | Bu biçim `void` döndüren bir `f` için kullanılamaz: `sonuc` `void` türünden olamaz, böyle bir çağrı sentaks hatasıdır. | [dcl.type.auto.deduct]/4, [basic.fundamental] (void tamamlanmamış tür), [basic.def]; test: iki derleyicide sentaks hatası. | doğru |
| 5bb82337 | cümle | **`decltype(auto)` geri dönüş türü, sonucu olduğu gibi iletmek için yazılmalı.** Yerel bir nesneyi ya da hesaplanan bir değeri döndüren fonksiyonda `auto` ya da açıkça yazılan tür yeterlidir. | Öneri cümlesi. | uygun |
| affb3766 | not | Standart Notu — C++23 | Sürüm doğru: değişiklik P2266R3 ile C++23'te; önceki sürümlere kusur raporu olarak uygulanması EWG oylamasında kabul görmedi (P2266R3 §4). Kutunun cümleleri aşağıda tek tek denetlendi. | doğru |
| cf7d2a63 | cümle | **C++23 öncesi:** `return` deyimindeki `(m)` ve `sonuc` L-Value'dur. | N4861 [expr.prim.id.unqual]/2: değişken adı L-Value; [diff.cpp20.expr]/1. | doğru |
| 804b1d48 | cümle | Bu yüzden `f8`'in geri dönüş türü `Myclass&` olur; `cagir_ve_kaydet`'te `f` R-Value referans döndürüyorsa `return sonuc;` sentaks hatasıdır. | [diff.cpp20.expr]/1; C++20 kipinde test: f8 Myclass&, cagir_ve_kaydet int&& için sentaks hatası (iki derleyici). | doğru |
| dc24934d | cümle | C++17'den itibaren bu durum `if constexpr` (Kısım 5.4) ve `std::is_rvalue_reference_v<decltype(sonuc)>` (Kısım 5.3) ile ayrılır, yalnızca o dalda `return std::move(sonuc);`, diğer dalda `return sonuc;` yazılırdı. | [stmt.if] (N4659'dan beri if constexpr; atılan daldaki return çıkarıma girmez), _v biçimi C++17; anlatılan sürüm C++20 kipinde üç dönüş türüyle sınandı. | doğru |
| 3165e0f3 | cümle | **C++23 ile:** Taşınmaya uygun isim `return`'de X-Value'dur (Kısım 1.1.2). | [expr.prim.id.unqual]/3–4.1. | doğru |
| 406c2ec5 | cümle | `f8` `Myclass&&` döndürür, `return sonuc;` bu üç durumda da (`int&`, `int`, `int&&`) geçerlidir. | [class.copy.elision]/3 Example 2 (h3); C++23 kipinde test. | doğru |
| fbf084d6 | cümle | **Neden değişti:** Örtülü taşıma kuralı değer kategorisiyle ifade edilerek sadeleştirildi (Kısım 1.1.2). | [diff.cpp20.expr]/1 Rationale: "Simplify the rules for implicit move"; P2266R3 özeti. | doğru |
| c418961a | atıf | Cilt II, Kısım 1.1.4 | 1.1.4 decltype kurallarını (isim / ifade ayrımı) anlatıyor. | uygun |
| 86cf76d9 | atıf | Cilt I, Kısım 4.2 | Cilt I 4.2 referanslığın ve üst düzey const'un düşmesini anlatıyor. | uygun |
| 0d32f49d | atıf | Cilt II, Kısım 1.1.2 | 1.1.2 taşınmaya uygunluğu ve C++23 değişikliğini anlatıyor. | uygun |
| 5ce92ad4 | atıf | Cilt II, Kısım 1.2.5 | 1.2.5 mükemmel gönderimi anlatıyor. | uygun |
| 2d324a58 | atıf | Cilt II, Kısım 4.5 | 4.5 parametre paketini anlatıyor. | uygun |
| e2f8d6a8 | atıf | Cilt II, Kısım 5.4 | 5.4 if constexpr'i anlatıyor. | uygun |
| 156ddb2b | atıf | Cilt II, Kısım 5.3 | 5.3 type_traits'i ve _v kısaltmasını anlatıyor; std::is_rvalue_reference_v orada adıyla geçmiyor, 1.1.7'de kullanılmış. | uygun |
| f9dd1bad | başlık | 1.2.8 `decltype(auto)` ve *perfect returning* | Terim metinde tanıtılıyor, sözlükte var. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 4 — c89bcb5b: `T`, PR-Value ile X-Value'yu ayırmaz

```cpp
#include <type_traits>
#include <utility>
template <typename T> constexpr int tur(T&&) { return std::is_same_v<T, int> ? 1 : 2; }
constexpr int hepsi()
{
    int y = 0;
    return tur(5) * 100 + tur(std::move(y)) * 10 + tur(y);
}
static_assert(hepsi() == 112);   // PR-Value ve X-Value: T = int; L-Value: T = int&
```

### Test 5 — da2e0e4a, 68d794a9, 670e862b: bit alanı, dönüşen L-Value ve overload edilmiş virgül

```cpp
#include <string>
#include <type_traits>
struct S { unsigned b : 3; };
template <typename T> void foo(T&&) {}
void bar(std::string&&) {}
struct V {};
int operator,(V, V) { return 0; }
int main()
{
    S s{};
    foo(s.b);               // sentaks hatası
    const char* p = "ab";   // p bir L-Value
    bar(p);                 // geçerli: dönüşümün geçici nesnesine bağlanır
    V v;
    static_assert(!std::is_reference_v<decltype((v, v))>);   // sağ operand L-Value, sonuç PR-Value
}
```

### Test 6 — ed800006, 79abf416: varsayılan argümanlı parametre ve referans çökmesi

```cpp
#include <utility>
#include <vector>
template <typename T> struct Sinif { void f3(T&&) {} };
int main()
{
    std::vector<int> v{1, 2};
    std::exchange(v, {});   // U = T varsayılan argümanı: liste geçirilebilir
    int x = 0;
    Sinif<int&> n;
    n.f3(x);                // f3'ün parametresi int& oldu
    n.f3(5);                // sentaks hatası
}
```

### Test 1 — 9117aa4a: yalnızca `const`'u farklı iki operand sentaks hatası değildir (CWG 2865)

```cpp
#include <type_traits>

struct S { };

void dene(bool b, S s, const S cs)
{
    static_assert(std::is_same_v<decltype(b ? s : cs), const S&>);
    static_assert(std::is_same_v<decltype(b ? cs : S{}), const S>);
}
```

### Test 2 — 835823e0: sınıf türündeki operand da öbürünün türüne bağlanabilir

```cpp
#include <type_traits>

struct C { int n = 0; operator int&() { return n; } };

void dene(bool b, C c, int i)
{
    static_assert(std::is_same_v<decltype(b ? c : i), int&>);
}
```

### Test 3 — 574cbd59: sınıf şablonunun `T&&` parametresi, CTAD'de de forwarding reference değildir

```cpp
#include <utility>

template <typename T>
struct W { W(T&&) { } };

void dene()
{
    int x = 1;
    W a{std::move(x)};
    W b{x};      // sentaks hatası
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 8af6c56f | R-Value bir nesnenin non-static veri elemanı **referans türündense**, o erişim ifadesi yine L-Value olur. |  doğru |
| aa24cafc | Türler farklıysa bir operand öbürünün türüne ve kategorisine dönüştürülmeye çalışılır. |  doğru |
| b7fd30df | Bunlara **bileşik** kategoriler denir; ilk üçü ise **birincil** kategorilerdir. |  doğru |
| d5e44f52 | **Şablon argümanını her zaman açıkça yazın**; `std::forward<T>` doğru, `std::forward` değil. |  doğru |
| 5feac93d | `return m;` nesneyi değerle döndürür; `return (m);` içindeki `(m)` ise isim kuralının dışında kalır ve parantez `m`'nin taşınmaya uygunluğunu (Kısım 1.1.2) etkilemediği için C++23'ten itibaren X-Value'dur. |  doğru |
| 4692fe6f | Geri dönüş türü `auto` olsaydı referanslar düşer, sonuç değerle döndürülürdü; `auto&&` olsaydı, değer döndüren bir `f` için *dangling reference* oluşurdu; çağrının ürettiği geçici nesnenin ömrü `return` ile uzamaz. |  doğru |
| 3c361ae0 | Standart Notu — C++23 |  doğru |
| 8bc5e483 | **Neden değişti:** Kopyalamanın elenmesi gerçeklemenin tercihine bırakılmış bir optimizasyondu. |  doğru |
| 76c14227 | `auto&&` her iki durumda da çalışır. |  doğru |
| e4177773 | Sınıf türü olmayan operandlarda bu yalnızca ikisi aynı kategoriden GL-Value ise ve türleri yalnızca cv nitelemesiyle farklıysa olur (ör. `int` ile `const int`). |  doğru |
| 33438225 | Ama tür çıkarımı, `typedef` ve `decltype` yoluyla dolaylı olarak ortaya çıkabilir. |  doğru |
| faef280e | Kopyalayan veya taşıyan kurucu işlevin çağrılabilir olması **gerekmez**. |  doğru |
| 7ae7f12b | `T`'ye bakarak koşullu bir dönüşüm yapar: `T` referans türüne çıkarılmışsa ifadeyi L-Value olarak, çıkarılmamışsa R-Value olarak geçirir. |  doğru |
| 8d191225 | **C++23 öncesi:** Taşınmaya uygun ad L-Value'dur; örtülü taşıma kuralı uygulanır (bkz. Kısım 3.4). |  doğru |
| caecfd4b | Ortaya çıkan: `T&  &&`; Çöker: `T&` |  doğru |

İkinci göz temizdi, ama eski tabloyla karşılaştırma bu kısımda dört cümlenin düştüğünü gösterdi. Bu
yüzden kalan 131 "doğru" iddia yeniden denetlendi: 115'i doğru, biri uygun, 15'i hafif sorunlu çıktı.
Denetçiden bu kez, istisnası kitabın başka yerinde anlatılan cümleleri de yazması istendi.

Verilmeyen bir cümlede gözlem (1.1.5): "sınıf türündeki bir PR-Value'nun bir üyesine erişilirken"
sözü CWG 2813'ten (kusur raporu, Mart 2024) sonra geniş kalıyor; açık nesne parametresini değerle
alan üye fonksiyonun çağrısında geçici nesne gerekmez.

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-10/cilt-2-kisim-01.md`'deki 41 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 5 ayrılık çıktı. 7 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski sorun duruyordu**, c89bcb5b (satır 31; eski denetim haklı): Eski tablo `T`'nin değer
  kategorisini değil yalnızca L-Value/R-Value ayrımını taşıdığını bulmuştu; 1.2.3 düzeltilmiş
  (5ac0f290), ama 1.2.4 hâlâ argümanın "değer kategorisi" bilgisinin `T`'nin içinde korunduğunu
  söylüyor. Yeni liste cümleye "doğru" demiş; cümle 1.2.3 ile de çelişiyor. Öneri: "L-Value mı
  R-Value mu olduğu ve `const`luğu".
- **Eski sorun duruyordu**, da2e0e4a (satır 26; eski denetim haklı): Eski tablo `foo(T&&)`'nin
  bit alanı L-Value'sunu kabul etmediğini bulmuş, bit alanı kitapta anlatılmadığı için istisnayı
  yazar kararıyla dışarıda bırakmıştı; Cilt I 12.11 artık bit alanlarını anlatıyor, 1.2.1 ise
  hâlâ istisnasız "hem L-Value hem R-Value argümanları kabul eder" diyor. Yeni liste istisnayı
  görüp "sadeleştirme" sayarak "doğru" yazmış; aynı istisnayı 74aed2f8'de "eksik" saymış.
- **Eski sorun duruyordu**, c560b2aa (satır 15; eski denetim haklı): Eski tablo, yapısal bağlama
  adında `decltype`'ın bildirimdeki türü değil başvurulan türü verdiğini bulmuş, konu kitapta
  olmadığı için yazar kararıyla dışarıda bırakmıştı; konu artık Cilt I 4.7 ve Cilt II 4.14'te
  var, 1.1.4'teki kural ise istisnasız duruyor. Yeni liste farkı dayanakta anıp "doğru" demiş.
  Hafif: 4.14 `decltype(id)`'yi doğru anlatıyor, 1.1.4'e kısa bir atıf yeter.
- **Eski sorun duruyordu**, d14fc9f1 (satır 34; eski denetim haklı): Sınırda: eski tablo mükemmel
  gönderimin farksız olduğu iddiasını düzeltilmeli bulmuş, 1.2.5 düzeltilmişti; 1.2.8 ise hâlâ
  "Mükemmel gönderim (Kısım 1.2.5) argümanları olduğu gibi iletir" diyor ve yeni liste "uygun"
  demiş. PR-Value argüman X-Value olarak iletilir; cümle 1.2.5'e atıf verdiği için önemi düşük.
- **Eski kararı etkiliyor**, 74aed2f8 ("İşlem" paragrafı; yeni denetim haklı): Yeni liste
  "L-Value'ların adresi yerleşik & ile alınabilir" cümlesini bit alanı yüzünden "eksik" saymış;
  düzeltme, eski İşlem paragrafında yazar kararıyla dışarıda bırakılan bit alanını 1. kısma
  sokar. Kararın gerekçesi (bit alanı kitapta anlatılmıyor) Cilt I 12.11 eklenince (d54ab80,
  2026-12-23) ortadan kalktı; karar kaldırılacaksa 1.2.1 (da2e0e4a) ile birlikte ele alınmalı.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

## Akıcılık notları
