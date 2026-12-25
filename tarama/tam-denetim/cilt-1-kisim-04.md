# Tam denetim — Cilt I Kısım 4

Maddeleri `araclar/denetim_listesi.py` üretir; elle yalnızca "Dayanak" ve "Sonuç"
sütunları doldurulur. Sonuçların anlamı betiğin başında yazılıdır.

**Durum:** işaretlendi

## Geçiş (kisim-03-04)

`gecisler/cilt-1-temel/kisim-03-04.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| d684d999 | cümle | İlk değer veren ifadenin türünü derleyici zaten bilir; değişkenin türünü ayrıca yazmak çoğu zaman aynı bilgiyi ikinci kez vermektir. | İddia yumuşak ('çoğu zaman'); auto'nun amacıyla uyumlu ([dcl.spec.auto.general]/4). | uygun |
| 0779b96b | cümle | Kısım 3.9'da `auto` ile küme parantezi için verilen uyarının ayrıntısı da bu bölümde, 4.5'te. | Hafif: '4.5'te' yazımında 'Kısım' yok. BAKIM.md atıfların 'Kısım 12.13' biçiminde olmasını istiyor; bu atıf listede de madde olarak çıkmamış, numara kayarsa gözden kaçabilir. İçerik doğru. | biçim |
| 01d44baa | atıf | Cilt I, Kısım 3.9 | 3.9'un son paragrafı auto ile küme parantezi uyarısını veriyor ve 4.5'e yönlendiriyor. | uygun |

## Kısım 4 — Tür Çıkarımı

`cilt-1-temel/kisim-04-tur-cikarimi/04-00-kisim-basligi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| e45bcf47 | atıf | Cilt I, Kısım 4 | Kısım başlığı var. | uygun |
| 7cea7809 | başlık | Kısım 4 — Tür Çıkarımı | Hafif: Kısmın temel terimi 'tür çıkarımı' ne burada ne metinde ilk geçtiği 4.6'da İngilizcesiyle (type deduction) tanıtılıyor; terim_sozlugu.md'de de yok. | biçim |

## 4.1 `auto`

`cilt-1-temel/kisim-04-tur-cikarimi/04-01-auto.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 94ee1655 | cümle | `auto`, değişkenin türünü ilk değer veren ifadeden çıkarmasını derleyiciye bırakır. | [dcl.spec.auto.general]/4; [dcl.type.auto.deduct]/2.2 (N4861 ve N4950). | doğru |
| b06c9031 | kod | 3 satır, ilki: `auto x = 10;          // int` | Türler is_same ile doğrulandı: int, double, const char*. Test: iki derleyici, C++20 ve C++23. | uygun |
| a61283cd | cümle | İlk değer vermek zorunludur; çıkarılacak bir şey olmadan `auto` kullanılamaz. | [dcl.spec.auto.general]/4: her bildirimciyi boş olmayan bir ilk değer izlemeli; bağlam değişken bildirimi. | doğru |
| b5acccc2 | kod | 1 satır, ilki: `auto x;      // sentaks hatası` | İki derleyici de C++17/20/23'te reddediyor; [dcl.spec.auto.general]/4. | uygun |
| 634101f3 | cümle | C ile aynı yazılan bu anahtar sözcüğün C'deki anlamıyla hiçbir ilgisi yoktur; C++11 ile anlamı tamamen değiştirildi. | Hafif: C17'ye göre doğru (ömür belirteci; [diff.cpp03.dcl.dcl], [intro.refs] ISO/IEC 9899:2018), ama C23'te auto tür çıkarımı için de kullanılıyor (WG14 N3007, cppreference c/language/auto; iki derleyicinin C23 kipinde 'auto x = 10;' geçerli). 'Hiçbir ilgisi yoktur' sürüm belirtmeden yazılmış; 'C derken C17' sınırı yalnızca Kısım 1.1'de. | eksik |
| ce182c4f | başlık | 4.1 `auto` | Yeni terim yok. | uygun |

## 4.2 Üç çıkarım kalıbı

`cilt-1-temel/kisim-04-tur-cikarimi/04-02-uc-cikarim-kalibi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| be7b30b0 | cümle | `auto`'nun nasıl yazıldığı, çıkarılan türü değiştirir. | [dcl.type.auto.deduct]/3 (N4861'de /4): bildirilen türden P elde edilir, sonuç P'nin biçimine bağlı. | doğru |
| f04d7f37 | cümle | Üç kalıp vardır ve farkları `const`luk ile referanslıkta (Kısım 8) ortaya çıkar. | [temp.deduct.call]/2-3: P referans değil, referans, forwarding reference diye üç durum. Çürüme farkını aynı bölümün tablosu ve 4.3 veriyor. | doğru |
| 7a4c7388 | cümle | Referanslık ve **üst düzey `const`luk** *(top-level const)*, yani nesnenin kendisinin `const` olması **düşer**. | [expr.type]/1 (ifadenin türü referans olamaz), [temp.deduct.call]/2.3 (üst düzey cv yok sayılır); test x2-x6. | doğru |
| 7a2ce086 | cümle | Bir göstericinin gösterdiği nesneye ait `const`luk ise düşmez. | [temp.deduct.call]/2.3 yalnızca üst düzey nitelemeyi yok sayar; test x5, x6: const int*. | doğru |
| b50fbdd2 | kod | 12 satır, ilki: `int a = 10;` | x1-x6 türleri is_same ile doğrulandı; pc/cpc yorumları doğru. Test: iki derleyici, C++20 ve C++23. | uygun |
| 29b5b47f | cümle | `x` bir referans değildir; ilk değer veren ifadeden oluşturulan yeni bir nesnedir. | [dcl.type.auto.deduct]/3: P=U referans değildir; değişken nesnedir ([basic.pre], [dcl.init.general]). | doğru |
| d88e240c | cümle | Gösterici kopyalandığında yalnızca gösterici kopyalanır, gösterilen nesne ortak kalır. | Göstericinin değeri kopyalanır ([basic.compound]/3); gösterilen nesneye dokunulmaz. | doğru |
| 137842d6 | cümle | Sonuç her zaman bir L-Value referanstır ve `const`luk **korunur**. | [temp.deduct.call]/3: P=U& için U, A'nın türüdür (const dahil); test y1-y3. | doğru |
| ea4a8097 | kod | 4 satır, ilki: `auto& y1 = a;      // int&` | y1-y3 türleri doğrulandı, y4 iki derleyicide hata; 2.4.5'e giden yorum atfı bağlama tablosunu gösteriyor. | uygun |
| 0be07293 | cümle | `const auto&` yazımı ise `const` bir L-Value referans üretir, R-Value'ya da bağlanır ve okuma amaçlı en yaygın kullanımdır. | [dcl.type.auto.deduct]/3'teki const auto& örneği; R-Value'ya bağlanma [dcl.init.ref]/5; test c1-c4. 'En yaygın' yazarın gözlemi. | doğru |
| 1da282bd | cümle | Hem L-Value'ya hem R-Value'ya bağlanabilen bir referans üretir; bir forwarding reference'tır (Kısım 8.9). | [dcl.type.auto.deduct]/3 ile P=U&&, [temp.deduct.call]/3 forwarding reference tanımı; test f1-f4. | doğru |
| cb5f5be3 | cümle | Cilt I için bilmeniz gereken, bunun aralık tabanlı `for` döngülerinde güvenli tercih olduğudur (Kısım 23.3). | auto&& L-Value'ya ve geçici vekil nesneye bağlanır ([temp.deduct.call]/3); 23.3'le tutarlı. | doğru |
| 4dc7516d | cümle | Ayrıntısı: **Cilt II, Kısım 1.2.** | Yönlendirme cümlesi; Cilt II 1.2 (özellikle 1.2.7) auto&&'i anlatıyor. | uygun |
| 6e7fccd9 | cümle | Tablo, `x`'in türünü şu bildirimlere göre gösterir: `int a = 10;`, `const int ca = 20;`, `int d[5];`. | Tablonun kurulumu; bildirimler satırlarla uyuşuyor. | uygun |
| 3a4de939 | cümle | Dizinin `auto x` kalıbında göstericiye dönüşmesi Kısım 4.3'te anlatılır. | [temp.deduct.call]/2.1; test: auto x = d için int*. | doğru |
| 0c6f8916 | cümle | `int(&)[5]`, beş elemanlı bir `int` dizisine referanstır (Kısım 8.8). | [dcl.ref], [dcl.array]; test: decltype int(&)[5]. | doğru |
| 11756cd4 | tablo | İlk değer: `a`; `auto x`: `int`; `auto& x`: `int&`; `const auto& x`: `const int&`; `auto&& x`: `int&` | Dört hücre is_same ile doğrulandı. Test: iki derleyici, C++20 ve C++23. | doğru |
| 7d3fdc0b | tablo | İlk değer: `ca`; `auto x`: `int`; `auto& x`: `const int&`; `const auto& x`: `const int&`; `auto&& x`: `const int&` | Dört hücre is_same ile doğrulandı. Test: iki derleyici, C++20 ve C++23. | doğru |
| 76166684 | tablo | İlk değer: `10`; `auto x`: `int`; `auto& x`: sentaks hatası; `const auto& x`: `const int&`; `auto&& x`: `int&&` | Dört hücre doğrulandı; auto& hücresi iki derleyicide hata, [dcl.init.ref]/5. | doğru |
| bbb7210e | tablo | İlk değer: `d`; `auto x`: `int*`; `auto& x`: `int(&)[5]`; `const auto& x`: `const int(&)[5]`; `auto&& x`: `int(&)[5]` | Dört hücre is_same ile doğrulandı; [temp.deduct.call]/2.1 ve /3. | doğru |
| c35b62a7 | cümle | `int& r = a;` bildirilirse `r` için sonuçlar `a` satırıyla aynıdır; `auto x` kalıbında referanslık düşer. | [expr.type]/1; test g1-g4: int, int&, const int&, int&. | doğru |
| 6b253821 | atıf | Cilt I, Kısım 8 | Kısım 8 Referanslar; const ve referans bağlama orada. | uygun |
| e0ec6fe4 | atıf | Cilt I, Kısım 8.9 | 8.9 forwarding reference terimini tanıtıyor (örneği fonksiyon şablonu); auto&& hâli için cümle ayrıca Cilt II 1.2'yi veriyor. | uygun |
| 85d15048 | atıf | Cilt I, Kısım 23.3 | 23.3 aralık tabanlı for'da auto&& kuralını ve vekil nesneyi anlatıyor. | uygun |
| ea4b3cce | atıf | Cilt II, Kısım 1.2 | Cilt II 1.2 forwarding reference; 1.2.7 auto&&. | uygun |
| c34e340e | atıf | Cilt I, Kısım 4.3 | 4.3 dizi ve fonksiyonun çürümesini anlatıyor. | uygun |
| a18c08a0 | atıf | Cilt I, Kısım 8.8 | 8.8 diziye referansı ve int (&)[5] yazımını anlatıyor. | uygun |
| 1b15d400 | başlık | 4.2 Üç çıkarım kalıbı; `auto x = expr;`; `auto& x = expr;`; `auto&& x = expr;`; Kalıpların özeti; tablo: İlk değer / `auto x` / `auto& x` / `const auto& x` / `auto&& x` | 'Üst düzey const' ilk geçtiği yerde İngilizcesiyle tanıtılmış, sözlükte 4.2 olarak kayıtlı; tablo başlıkları tutarlı. | uygun |

## 4.3 Dizi ve fonksiyon isimlerinin çürümesi

`cilt-1-temel/kisim-04-tur-cikarimi/04-03-dizi-ve-fonksiyon-isimlerinin-curumesi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 7a7d0856 | cümle | `auto x = expr;` kalıbında dizi göstericiye, fonksiyon da fonksiyon göstericisine dönüşür. | [temp.deduct.call]/2.1-2.2, [conv.array]/1, [conv.func]/1; test. | doğru |
| 6da6bcb8 | cümle | Bu dönüşüme **çürüme** *(decay)* denir. | Terim tanıtımı; sözlükteki karşılıkla (decay, 4.3) uyuşuyor. | uygun |
| 93f07468 | cümle | Referans kalıplarında (`auto&`, `const auto&`, `auto&&`) çürüme olmaz. | [temp.deduct.call]/2 dönüşümleri yalnızca P referans değilse uygular; dizi ve fonksiyonla üç kalıp da test edildi. | doğru |
| 724b21b9 | kod | 6 satır, ilki: `int a[5]{};` | p, r, fp, fr türleri is_same ile doğrulandı. Test: iki derleyici, C++20 ve C++23. | uygun |
| 14fb0d96 | cümle | Dizinin boyutunu tür bilgisi olarak korumak istiyorsanız `auto&` kullanmalısınız. | Öneri cümlesi; auto& ile dizi türünün korunduğu doğrulandı (int(&)[5]); önceki cümle öteki referans kalıplarını da sayıyor. | uygun |
| da732c86 | başlık | 4.3 Dizi ve fonksiyon isimlerinin çürümesi | 'Çürüme' sözlükte ve metinde tanıtılmış. | uygun |

## 4.4 `auto` ne zaman kullanılmalı

`cilt-1-temel/kisim-04-tur-cikarimi/04-04-auto-ne-zaman-kullanilmali.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 5d2f59fc | cümle | `auto` kodu kısaltmak için değil, **doğru tür yazmayı garantilemek** için vardır. | Hafif: Yazarın öğüdü dilin amacı gibi yazılmış; standart böyle bir amaç söylemiyor. Özelliğin önergesi N1607 (2.1) tersine, karmaşık türleri yazmanın zahmetini de gerekçe sayıyor; hemen alttaki ilk madde de uzun tür adını kısaltmayı öneriyor. 'Garanti' de fazla: std::vector<bool>'da auto x = v[0]; bool değil vekil nesne türü verir (test). | gerçekleme |
| 6b8e4e3c | cümle | Kullanılması gereken yerler: | Liste girişi. | uygun |
| ad1316d0 | cümle | Tür ismi uzun ve açıkça yazmanın hiçbir bilgi katmadığı durumlar (`std::vector<int>::iterator` yerine `auto`; iteratörler: Kısım 23.2) | Öneri; 23.2 atfı iteratörleri gösteriyor. | uygun |
| 298ec5e5 | cümle | Adıyla yazılamayan türler (lambda ifadelerinin türü, Kısım 24) | [expr.prim.lambda.closure]/1: 'unique, unnamed non-union class type'. | doğru |
| 5e63f236 | cümle | Şablon kodunda (Kısım 22), türün bağlama göre değiştiği durumlar | Öneri; iddia yok. | uygun |
| 7f7e7e18 | cümle | Kaçınılması gereken yer, türün okuyucu için önemli olduğu ve ilk değer veren ifadeden anlaşılmadığı durumlardır. | Öneri; iddia yok. | uygun |
| 06ca5058 | cümle | `auto x = foo();` satırında `x`'in ne olduğu okunmuyorsa, `auto` kodu kısaltmış ama okunmaz hâle getirmiştir. | Üslup öğüdü; iddia yok. | uygun |
| c3899f3a | cümle | Bir de sessiz dönüşüm tuzağı vardır: | Giriş cümlesi. | uygun |
| 1db2764b | kod | 3 satır, ilki: `std::vector<int> v;` | boyut'un türü vector<int>::size_type olarak doğrulandı; int boyut2 derleniyor, yorumlar doğru. Test: iki derleyici, C++20 ve C++23. | uygun |
| b9c46505 | cümle | `size_type` işaretsiz bir tamsayı türüdür; hangisi olduğu gerçeklemeye bağlıdır. | [vector.overview]: size_type implementation-defined; [container.reqmts]/9 (N4861 container tablosu): işaretsiz tamsayı türü. | doğru |
| 0afd0020 | cümle | Burada `auto` doğru türü verir; açıkça `int` yazmak, `int`'ten geniş olabilen işaretsiz bir türdeki değeri `int`'e daraltıcı bir dönüşümle çevirir (Kısım 3.7). | [dcl.init.list]/7.4: kaynağın bütün değerlerini tutamayan tamsayı türüne dönüşüm daraltıcıdır; size_type işaretsiz; decltype testiyle auto doğrulandı. | doğru |
| 49d5c590 | cümle | Değer sığmazsa sonuç tanımsız davranış değildir, ama değer değişir (Kısım 3.7). | [conv.integral]/3 (N4861 ve N4950): sonuç 2^N'ye göre eşdeğer tek değer, tanımsız değil; test: 2^32+5 -> 5. | doğru |
| fe1db464 | cümle | Boyutu işaretli bir tamsayı olarak almak için `std::ssize` kullanılır (Kısım 23.17). | [iterator.range]/18: common_type_t<ptrdiff_t, make_signed_t<...>>; C++20; işaretlilik test edildi. | doğru |
| f8f10757 | atıf | Cilt I, Kısım 23.2 | 23.2 İteratörler. | uygun |
| d0067bf7 | atıf | Cilt I, Kısım 24 | Kısım 24; 24.1 kapanış türünün adıyla yazılamadığını söylüyor ve 4.4'e geri atıf veriyor. | uygun |
| da7754aa | atıf | Cilt I, Kısım 22 | Kısım 22 Şablonlara Giriş. | uygun |
| c389e737 | atıf | Cilt I, Kısım 3.7 | 3.7 daraltıcı dönüşümü ve sığmayan değerin tanımsız davranış olmadığını anlatıyor. | uygun |
| f38008d1 | atıf | Cilt I, Kısım 23.17 | 23.17'nin alt başlığı std::ssize'ı anlatıyor. | uygun |
| cad7517e | başlık | 4.4 `auto` ne zaman kullanılmalı | Yeni terim yok. | uygun |

## 4.5 `auto x{...}` tuzağı

`cilt-1-temel/kisim-04-tur-cikarimi/04-05-auto-x-tuzagi.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 2361ac2e | cümle | Kısım 3.9'da değinilmişti. | 3.9'da gerçekten değinilmiş. | uygun |
| 52085de7 | cümle | Küme parantezi `auto` ile birlikte farklı davranır: | Giriş cümlesi; aşağıda ayrıntılanıyor. | uygun |
| 957767af | kod | 4 satır, ilki: `auto a1 = 10;      // int` | a1-a3 türleri is_same ile doğrulandı, a4 iki derleyicide hata (C++17/20/23). | uygun |
| 38bdd6ca | cümle | Kural: `auto` ile küme parantezi yerine eşittir ve tek değer yazın: `auto a1 = 10;`. | Öneri; 3.9'daki öneriyle tutarlı. | uygun |
| 9f832f25 | not | Standart Notu — C++17 | Hafif: Sürüm ve eski/yeni davranış doğru (N3922, C++17; [diff.cpp14.dcl.dcl]). 'Neden değişti'deki 'sık hataya yol açıyordu' gerekçesi N3681, N3912 ve N3922'de yok (bkz. 04590629). | gerçekleme |
| 3b3849d8 | cümle | **C++17 öncesi:** `auto a2{10};` ve `auto a4{10, 20};` yazımları da `std::initializer_list<int>` üretiyordu. | N3337 [dcl.spec.auto]/6 ve N4140 /7: küme parantezli her ilk değer için initializer_list<U>; N4659 [diff.cpp14.dcl.dcl] örneği. | doğru |
| 92f799f4 | cümle | **C++17 ile:** Eşittirsiz yazılan tek elemanlı küme parantezi türü tek elemandan, `auto x = eleman;` yazımındaki gibi çıkarır (`auto a2{10};` → `int`); çok elemanlı olan sentaks hatasıdır. | N3922; [dcl.type.auto.deduct]/2.2 (N4950 2.2.2); [diff.cpp14.dcl.dcl]; test a2, a4. | doğru |
| 2f6c7368 | cümle | `auto a3 = {10};` ise hâlâ `std::initializer_list<int>` üretir. | [dcl.type.auto.deduct]/3 örneği (x4); test a3. | doğru |
| 04590629 | cümle | **Neden değişti:** Önceki davranış sezgiye aykırıydı ve `auto` ile küme parantezini bir arada kullanan kodda sık hataya yol açıyordu. | Hafif: İlk yarı dayanaklı (N3681 'counter-intuitive and surprising'; [diff.cpp14.dcl.dcl] 'More intuitive deduction behavior'). 'Sık hataya yol açıyordu' önergelerde yok: N3681 öğretilebilirlik ve ömür sorunlarından söz ediyor, N3912'deki ölçüm bu kullanımın çok seyrek olduğunu söylüyor. | gerçekleme |
| 159ae9ab | atıf | Cilt I, Kısım 3.9 | 3.9 auto ile küme parantezi uyarısını içeriyor. | uygun |
| 0ed70f7a | başlık | 4.5 `auto x{...}` tuzağı | Yeni terim yok. | uygun |

## 4.6 Sondan yazılan geri dönüş türü

`cilt-1-temel/kisim-04-tur-cikarimi/04-06-sondan-yazilan-geri-donus-turu.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| 0de4ef70 | cümle | Geri dönüş türü, parametre listesinden **sonra** yazılabilir: | [dcl.fct]/2: trailing-return-type parametre bildiriminden sonra gelir. | doğru |
| 98828a03 | kod | 1 satır, ilki: `auto func(int x, int y) -> int;` | Derleniyor; geri dönüş türü int. Test: iki derleyici, C++20 ve C++23. | uygun |
| fc5f688f | cümle | Buradaki `auto` bir tür çıkarımı yapmaz; yalnızca "geri dönüş türü ileride yazılacak" işaretidir. | [dcl.spec.auto.general]/2-3 ve [dcl.fct]/2: tür sondaki yazımdan alınır. | doğru |
| 49a92d33 | cümle | Faydası, geri dönüş türünün parametrelere bağlı olduğu durumlarda ortaya çıkar. | Hafif: Fayda parametreye bağlı türlerle sınırlı gösteriliyor. [dcl.fct]'in notu, geri dönüş türünün karmaşık olduğu durumları da sayıyor (auto fpif(int)->int(*)(int)); kitabın 8.8'deki tablo3 örneği de bu yazımı dizi referansı için kullanıp buraya atıf veriyor. | eksik |
| 086001ff | cümle | Normal yazımda parametreler henüz bildirilmemiş olduğu için isimlerine başvuramazsınız; sondan yazımda başvurabilirsiniz. | N4861 [basic.scope.param]/1, N4950 [basic.scope.param]/1.1: kapsam parametre listesinde başlar, bildirimin sonuna uzanır. | doğru |
| c3465d0b | cümle | Bu, esas olarak şablon yazarken (Kısım 22) gerekir: geri dönüş türü parametrelerden `decltype` ile hesaplanır (Cilt II, Kısım 1.1.4). | [dcl.fct] notu: auto add(T t, U u) -> decltype(t + u) örneği; test derlendi. | doğru |
| 3cd63e84 | cümle | C++14'ten itibaren geri dönüş türü tamamen çıkarılabilir: | N3638; N4140 [dcl.spec.auto]/2. | doğru |
| 2b09141d | kod | 1 satır, ilki: `auto kare(int x) { return x * x; }    // int çıkarılır` | Geri dönüş türü int olarak doğrulandı. Test: iki derleyici, C++20 ve C++23. | uygun |
| 3902c8df | cümle | Bu kullanımda geri dönüş türü tanımdaki `return` deyiminden çıkarılır, hiç `return` deyimi yoksa `void` olur; bu yüzden fonksiyonu kullanan bir ifadeden (örneğin çağrıdan) önce türün çıkarılmış olması gerekir. | [dcl.spec.auto.general]/3, /9 (auto için void), /11 (türü çıkarılmamış fonksiyon ifadede kullanılamaz); test. | doğru |
| 9bb6b365 | cümle | Fonksiyonun dışında bu, tanımın önce gelmesi demektir. | [dcl.spec.auto.general]/11; tanımdan önce çağrı iki derleyicide hata. | doğru |
| 964a9284 | cümle | Fonksiyon kendi gövdesinde ise türü bir `return` deyiminden çıkarıldıktan sonra kendini çağırabilir. | [dcl.spec.auto.general]/11 sum örneği; çalıştırıldı. | doğru |
| 60103b8e | cümle | Başlık ve kaynak dosyasıyla çalışırken bu kural, tanımın aynı çeviri biriminde (Kısım 0.3) bulunması demektir. | [dcl.spec.auto.general]/11; cümle başlık/kaynak düzeniyle sınırlı, dışa aktarılan modül fonksiyonunu (/10) kapsamıyor. | doğru |
| 5d6d5319 | cümle | Başlık dosyasında yalnızca bildirimini verip kaynak dosyada tanımladığınız bir fonksiyonda bu yazım işe yaramaz: fonksiyon başka kaynak dosyalardan çağrılamaz. | [dcl.spec.auto.general]/11; yalnızca bildirimi görülen fonksiyonu çağırmak iki derleyicide hata. | doğru |
| 745dcda8 | cümle | Tanımı birden çok kaynak dosyanın dahil ettiği bir başlık dosyasına yazacaksanız fonksiyonu `inline` tanımlayın (Kısım 11.1). | [basic.def.odr]: inline olmayan fonksiyonun tek tanımı olur, inline olanın tanımı her kullanan birimde erişilebilir olmalı; [dcl.inline]. | doğru |
| 76e71139 | cümle | Birden çok `return` deyimi varsa geri dönüş türü her birinden ayrı ayrı çıkarılır ve hepsi aynı olmalıdır; türler arasında dönüşüm aranmaz (atılan `if constexpr` dallarındaki `return` deyimleri sayılmaz; Cilt II, Kısım 5.4): | [dcl.spec.auto.general]/8 (non-discarded return'ler, her biri için ayrı çıkarım, farklıysa ill-formed); [stmt.if]/2; if constexpr'li şablon test edildi. | doğru |
| d8a85ec0 | kod | 6 satır, ilki: `auto kirp(double x)` | Hata yorumdaki satırda, iki derleyicide de (int / double uyuşmazlığı). | uygun |
| 5d4de26f | cümle | İkinci deyimi `return 0.0;` yapmak ya da geri dönüş türünü yazmak (`auto kirp(double x) -> double`) yeter. | İki düzeltme de derlendi ve çalıştırıldı (kirp, kirp2). | doğru |
| b9e435be | cümle | Kural, geri dönüş türü yazılmamış lambda ifadelerinde de aynıdır (Kısım 24.2). | [expr.prim.lambda]: tür yazılmamışsa auto sayılır, [dcl.spec.auto] uygulanır; test: double/int karışımı hata. | doğru |
| 174a09e3 | atıf | Cilt I, Kısım 22 | Kısım 22 Şablonlara Giriş. | uygun |
| 84b7c8ed | atıf | Cilt II, Kısım 1.1.4 | Cilt II 1.1.4 decltype'ın sonucunu nasıl bulduğunu anlatıyor. | uygun |
| 4313c25b | atıf | Cilt I, Kısım 0.3 | 0.3 'çeviri birimi' terimini tanıtıyor. | uygun |
| b8dff315 | atıf | Cilt I, Kısım 11.1 | 11.1 inline'ın birden çok çeviri biriminde tanıma izin verdiğini anlatıyor. | uygun |
| ae81fad9 | atıf | Cilt II, Kısım 5.4 | Cilt II 5.4 if constexpr'i anlatıyor (orada 'seçilmeyen dal' deniyor); atıf if constexpr'in kendisi için. | uygun |
| cc89c5cb | atıf | Cilt I, Kısım 24.2 | 24.2 lambdada geri dönüş türünün return'lerden çıkarıldığını söylüyor, 4.6'ya geri atıf veriyor. | uygun |
| 47f2cd1d | başlık | 4.6 Sondan yazılan geri dönüş türü | Hafif: 'Sondan yazılan geri dönüş türü' burada ilk kez geçiyor ama İngilizcesi (trailing return type, [dcl.fct]) ne bölümde ne kitabın başka yerinde veriliyor; sözlükte de yok. | biçim |

## 4.7 Yapısal bağlama

`cilt-1-temel/kisim-04-tur-cikarimi/04-07-yapisal-baglama.md`

| Özet | Tür | Madde | Dayanak | Sonuç |
|---|---|---|---|---|
| c641a892 | cümle | **Yapısal bağlama** *(structured binding)*, C++17'den beri, bir dizinin ya da bir sınıf nesnesinin öğelerine tek bir bildirimle isim verir. | P0217R3 (C++17); [dcl.struct.bind]/1; N4659'da var, N4140'ta yok. | doğru |
| e0d7045b | cümle | `struct` ile tanımlanan yapılar C++'ta birer sınıf türüdür; sınıf ile `struct` ilişkisi Kısım 12.1'de, veri elemanları Kısım 12.2'de, `static` veri elemanları Kısım 12.14'te anlatılıyor. | [class.pre]/1: class-key struct bir sınıf tanımlar. | doğru |
| ceb2ab31 | cümle | İsimler köşeli parantezde yazılır: | Giriş cümlesi; söz dizimi örnekte görülüyor. | uygun |
| ea19e2e7 | kod | 10 satır, ilki: `struct Veri { int m1, m2, m3; };` | Çalıştırıldı, yorumlardaki dokuz değer doğru. Test: iki derleyici, C++20 ve C++23. | uygun |
| 9c8bf55d | cümle | İlk değer `=` ile, `{}` ile ya da `()` ile verilebilir; her biçimde ilk değer tek bir ifadedir ve bu ifade bir dizi ya da bir sınıf türünden olmalıdır. | Hafif: [dcl.pre] (N4950 /6, N4861 /8) 'array or non-union class type' der. union da bir sınıf türü olduğu için ([class.pre]/1) 'sınıf türünden' koşulu fazla geniş; union nesnesi iki derleyicide de reddediliyor. | eksik |
| 5a1eea88 | cümle | **İsimler ayrı değişkenler değildir.** Derleyici önce koddan adıyla erişilemeyen bir değişken oluşturur ve ilk değeri ona verir; köşeli parantezdeki isimler bu gizli değişkenin öğelerine bağlanır. | [dcl.struct.bind]/1 (benzersiz adlı e değişkeni), /3-5 (v_i'ler e'nin öğelerini gösteren adlar). Bu kural N4861 ile N4950'de aynı. | doğru |
| 0fda9bf5 | cümle | `auto` ile bu değişken ilk değerden kurulan ayrı bir nesnedir; `a` gibi bir diziyle ilk değer verildiğinde dizi göstericiye çürümez, kopyalanır. | [dcl.struct.bind]/1: ref-qualifier yoksa e, A dizi türündendir ve elemanlar tek tek ilk değer alır; CWG2506 bunu değiştirmiyor; test. | doğru |
| 3a25d234 | cümle | Özgün nesnenin öğelerini değiştirmek için referans biçimi kullanılır: | Yönlendirme cümlesi; örnekte doğrulandı. | uygun |
| bbc535eb | kod | 9 satır, ilki: `int main()` | Çalıştırıldı: a[0] önce 0, ++rx sonrası 1; cx, a[0]'ın adresini gösteriyor, türü const int. Test: iki derleyici, C++20 ve C++23. | uygun |
| 0d066a41 | cümle | Yapısal bağlama bildirimindeki `const` ve `&` doğrudan isimlere değil, gizli değişkene uygulanır; isimler ancak o değişkenin öğelerine bağlandıkları için bundan etkilenir. | [dcl.struct.bind]/1: cv ve ref-qualifier e'nin bildirimine girer; P0217R3 girişinde de aynı. | doğru |
| 9abf8a04 | cümle | Bu örnekte `auto&` ile isimler `a`'nın elemanlarına, `const auto&` ile aynı elemanlara salt okunur olarak bağlanır. | [dcl.struct.bind]/1, /3; test: adresler aynı, cx const int. | doğru |
| a0b6c0dc | cümle | **İsim sayısı öğe sayısına eşit olmalıdır.** Dizide eleman sayısına, veri elemanları üzerinden ayrıştırılan bir sınıfta `static` olmayan veri elemanlarının sayısına eşit olmayan bir isim listesi sentaks hatasıdır. | [dcl.struct.bind]/3 ve /5; eksik isimle test hata. | doğru |
| 77801563 | cümle | Kullanmayacağınız bir öğe için de bir isim yazılır; bunun için çoğu zaman `_` seçilir. | [dcl.struct.bind]/3-5: isim sayısı eşit olmalı, C++20/23'te atlama yazımı yok; '_' seçimi alışkanlık. | doğru |
| 2bd86933 | cümle | Bir fonksiyonun içinde `_` sıradan bir isimdir, aynı kapsamda ikinci kez bildirilemez: | [lex.name]/3.2 '_' ile başlayan adları yalnızca global isim alanında ayırır; N4861 [basic.scope.declarative]/4 notu, N4950 [basic.scope.scope]; test. P2169 C++26'dır, kusur raporu değil. | doğru |
| 766b6b63 | kod | 7 satır, ilki: `struct Nokta { int x, y, z; };` | İki hata satırı iki derleyicide C++17/20/23'te (pedantic-errors) hata; ortadaki satır geçerli. | uygun |
| f27d03f2 | cümle | **Veri elemanları üzerinden ayrıştırılan bir sınıfta isimler `static` olmayan veri elemanlarına bildirim sırasıyla bağlanır.** Sıradan veri elemanlarına (referans ve `mutable` olmayan elemanlar; bkz. Kısım 12.10, Kısım 12.15) bağlanan bir ismin türü, elemanın bildirilen türüdür; gizli değişken `const` ise (örneğin `const auto` ya da `const auto&` yazıldığında, ya da `auto&` bir `const` nesneye bağlandığında) bu türe `const` eklenir. | [dcl.struct.bind]/5 (N4861: cv T_i; N4950, CWG2312: e.m_i'nin türü); referans ve mutable'ın dışlanması iki metinle de uyumlu; test ci, di: const int. | doğru |
| 75be6982 | cümle | Veri elemanı bir diziyse ismin türü de o dizi türüdür, gösterici türü değildir: | [dcl.struct.bind]/5: tür elemanın bildirilen türü; test: decltype(p) int[10]. | doğru |
| 8bf0ba44 | kod | 8 satır, ilki: `struct Kayit { int x; int a[10]; };` | decltype(i) int, decltype(p) int[10], decltype(ci) const int olarak doğrulandı. Test: iki derleyici, C++20 ve C++23. | uygun |
| f91fd86d | cümle | Bir sınıfın veri elemanları üzerinden ayrıştırılabilmesi için bütün `static` olmayan veri elemanları yapısal bağlama bildiriminin bulunduğu yerde erişilebilir olmalı ve hepsi aynı sınıfta bildirilmiş olmalıdır; erişim denetimi Kısım 12.3'te, kalıtım Kısım 17'de anlatılıyor. | Hafif: Koşul listesi eksik. [dcl.struct.bind]/5 ayrıca sınıfın isimsiz union üyesi olmamasını ister; bütün elemanları erişilebilir ve aynı sınıfta olan struct S { int a; union { int b; float c; }; }; ayrıştırılamıyor (iki derleyicide test). | eksik |
| 76cbcc36 | cümle | Standart kütüphanedeki `std::pair` ve `std::tuple` gibi bazı türler de, veri elemanları üzerinden değil kütüphanenin sağladığı bir arayüz üzerinden ayrıştırılabilir; bu türlerde öğe sayısını ve sırasını bu arayüz belirler (Cilt II, Kısım 4.14). | [dcl.struct.bind]/4: tuple_size<E> tamamlanmışsa sayı ve öğeler tuple_size, tuple_element ve get'ten gelir; pair ile test. | doğru |
| 1f3127f6 | atıf | Cilt I, Kısım 12.1 | 12.1 class ile struct farkını anlatıyor. | uygun |
| 542b5551 | atıf | Cilt I, Kısım 12.2 | 12.2 veri elemanlarını tanıtıyor. | uygun |
| 0f42fe8f | atıf | Cilt I, Kısım 12.14 | 12.14 static veri elemanlarını anlatıyor. | uygun |
| 4d451e01 | atıf | Cilt I, Kısım 12.10 | 12.10 referans veri elemanlarına değiniyor (ilk değer verme listesi). | uygun |
| a8b0640b | atıf | Cilt I, Kısım 12.15 | 12.15 mutable'ı anlatıyor. | uygun |
| 3c89033a | atıf | Cilt I, Kısım 12.3 | 12.3 erişim kontrolünü anlatıyor. | uygun |
| e860a3f7 | atıf | Cilt I, Kısım 17 | Kısım 17 Kalıtım. | uygun |
| 0fa8ff4f | atıf | Cilt II, Kısım 4.14 | Cilt II 4.14 tuple_size/tuple_element/get arayüzünü anlatıyor. | uygun |
| 34efc1a9 | başlık | 4.7 Yapısal bağlama | 'Yapısal bağlama' ilk cümlede İngilizcesiyle tanıtılmış, sözlükte var. | uygun |
<!-- Bu satırın altı elle yazılır; betik dokunmaz. -->

## Test kodları

### Test 1 — 9c8bf55d: ilk değer `union` türünden olamaz

```cpp
union Deger { int x; };

void dene()
{
    Deger d{1};
    auto [p] = d;      // sentaks hatası
}
```

### Test 2 — f91fd86d: isimsiz `union` üyesi olan sınıf ayrıştırılamaz

```cpp
struct Kayit { int x; union { int y; int z; }; };

void dene()
{
    Kayit k{1, {2}};
    auto [p, q] = k;      // sentaks hatası
}
```

### Test 3 — 5d2f59fc: `auto` öğenin türünü değil, ifadenin türünü verir

```cpp
#include <type_traits>
#include <vector>

void dene(std::vector<bool> v)
{
    auto x = v[0];
    static_assert(!std::is_same_v<decltype(x), bool>);
}
```

## İkinci göz

| Özet | Madde | İkinci sonuç |
|---|---|---|
| 3b3849d8 | **C++17 öncesi:** `auto a2{10};` ve `auto a4{10, 20};` yazımları da `std::initializer_list<int>` üretiyordu. |  doğru |
| bbb7210e | İlk değer: `d`; `auto x`: `int*`; `auto& x`: `int(&)[5]`; `const auto& x`: `const int(&)[5]`; `auto&& x`: `int(&)[5]` |  doğru |
| 75be6982 | Veri elemanı bir diziyse ismin türü de o dizi türüdür, gösterici türü değildir: |  doğru |
| 29b5b47f | `x` bir referans değildir; ilk değer veren ifadeden oluşturulan yeni bir nesnedir. |  doğru |
| 9abf8a04 | Bu örnekte `auto&` ile isimler `a`'nın elemanlarına, `const auto&` ile aynı elemanlara salt okunur olarak bağlanır. |  doğru |
| 0be07293 | `const auto&` yazımı ise `const` bir L-Value referans üretir, R-Value'ya da bağlanır ve okuma amaçlı en yaygın kullanımdır. |  doğru |
| 137842d6 | Sonuç her zaman bir L-Value referanstır ve `const`luk **korunur**. |  doğru |
| c35b62a7 | `int& r = a;` bildirilirse `r` için sonuçlar `a` satırıyla aynıdır; `auto x` kalıbında referanslık düşer. |  doğru |
| 1da282bd | Hem L-Value'ya hem R-Value'ya bağlanabilen bir referans üretir; bir forwarding reference'tır (Kısım 8.9). |  doğru |
| 92f799f4 | **C++17 ile:** Eşittirsiz yazılan tek elemanlı küme parantezi türü tek elemandan, `auto x = eleman;` yazımındaki gibi çıkarır (`auto a2{10};` → `int`); çok elemanlı olan sentaks hatasıdır. |  doğru |

## Eski tabloyla karşılaştırma

2026-12-25: `tarama/2026-11/cilt-1-kisim-04.md`'deki 19 satırın hepsi yeni sonuçlarla
karşılaştırıldı; 3 ayrılık çıktı. 1 yerde yeni denetim eski sonuca bir istisna ekledi; bunlar
çelişki değildir.

- **Eski kararı etkiliyor**, 634101f3 (satır 3; kuralda ayrılık yok, seçim): Eski tablo iddiayı
  C17'ye göre 'doğru' saydı, panel özeti 'C23'ün `auto`'su'nu bilerek kapsam dışı bıraktı; yeni
  liste C23 yüzünden 'eksik' diyor. İki denetim olgularda uyuşuyor (C17'de doğru, C23'te değil);
  soru, 1.1'deki '"C" derken C17' kaydının 4.1'i de kapsayıp kapsamadığı.
- **Eski kararı etkiliyor**, 5d2f59fc (satır 10-13; kuralda ayrılık yok, seçim): Yeni liste
  4.4'ün '`auto` ... doğru tür yazmayı garantilemek için vardır' cümlesini 'gerçekleme' sayıyor.
  Panel özeti `auto`'nun ne zaman kullanılacağına dair öğütleri 'yazarın görüşü' diye inceleme
  dışı bırakmıştı; eski tabloda da satırı yok. Zayıf karar: cümlenin doğruluğu o gün
  tartışılmamış.
- **Eski kararı etkiliyor**, 3902c8df ("İşlem" paragrafı; kuralda ayrılık yok, seçim): Eski
  'İşlem': 'geri dönüş türü çıkarımının kuralları ve `decltype` Cilt I'de anlatılmıyor; Aşama 3'e
  bırakıldı.' Bugün 4.6 birden çok `return` kuralını, Cilt II 1.2.8 de `auto` geri dönüş türünde
  referansın düştüğünü anlatıyor. 4.6 ise referansın düştüğünü söylemiyor ve 1.2.8'e atıf
  vermiyor; yeni liste bunu anmadan 'doğru' demiş. Panel bu bilgiyi o gün reddetmişti, gerekçe
  yeniden bakılmayı hak ediyor.

Kararı etkileyen maddeler düzeltmeden önce kullanıcıya sorulacak (`tarama/duzeltme-sorulari.md`).

Gözlem, 3902c8df (4.6): `auto` geri dönüş türünde referansın düştüğü 4.6'da söylenmiyor; yalnızca
Cilt II 1.2.8'de var, 4.6 oraya atıf vermiyor.

## Akıcılık notları
