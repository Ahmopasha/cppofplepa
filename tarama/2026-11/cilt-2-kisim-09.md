# Tarama — Cilt II Kısım 9 (Kasım 2026)

Kısım 9'daki normatif iddialar. "Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda
aykırı), **eksik** (doğru ama standardın söylediğinden dar ya da geniş), **gerçekleme**
(standardın söylemediği bir gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim
tanıtımı, atıf, yazım). Kaynaklar C++23 (N4950) bölüm adlarıyla. 9.0 normatif iddia
içermiyor. 9.6'daki "Bloklayan" sözcüğünde görünmeyen bir yumuşak tire (U+00AD) var
(biçim).

**İşlem (2026-11):** "düzeltilmeli", "eksik", "gerçekleme" ve "biçim" sonuçlu bütün
iddialar düzeltildi; metinler AI hakem panelinden geçti
(`~/ai-panel/calismalar/2026-11-26_c2-09-tarama`, üç hakem, beş hakem turu; durma kuralı
tur 5'te sağlandı; uzunluk 930 → 999 brief v2, orkestratörün kısaltma maddesi plandan
çıkarıldı; bitişte kısaltma gerekmedi, 964 kelime). 21 numaralı yargı doğrulanamadığı için
çıkarıldı; 23 numaralı gerekçe N3858 §1'e dayandırıldı. Panel ayrıca şunları düzeltti:
statik olmayan üye işlevlerde nesne parametresinin türü (`const`/`volatile`/referans
niteleyicisi; `this` ile bildirilen parametre), özelleştirmenin program tanımlı türe
*bağlı* olması, `await_transform`'un örtük `co_await`'lerde atlanması, son askıya alma
noktasında devam ettirmenin tanımsız davranış olması, sonuna ulaşmadan bırakılan
eşyordamın yok edilme sorumluluğu, `operator delete` araması, şablonlu olmayan `constexpr`
(Kısım 7.2). Açık kalan: 9.2'de parça dışı "Bunun bir sonucu" cümlesinin göndergesi
genişleyen `co_yield` paragrafına kayıyor; özgün metinde de vardı, akıcılık aşamasına
bırakıldı.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | 9.1, 9.4 | "Yığında bir çerçeve oluşur, işlev bitince çerçeve yok olur"; "Sıradan işlevin çerçevesi yığındadır" | Standart otomatik ömürden söz eder ([basic.stc.auto]); çağrı yığını gerçekleme kavramı (Kısım 6'daki vtable kararı emsal: yaygın gerçekleme diye işaretlenir) | gerçekleme |
| 2 | 9.1 | Eşyordam askıya alınıp kaldığı yerden sürer; yerel değişkenler korunur | [dcl.fct.def.coroutine]/1, [expr.await]/5.1.3 (denetim "hiçbir kapsamdan çıkmadan" çağırana döner) | doğru |
| 3 | 9.1 | "`<coroutine>` başlığının dahil edilmesi gerekir" | [dcl.fct.def.coroutine]/3 `promise_type`'ı `std::coroutine_traits` ile bulur; [coroutine.traits.primary]/1 onu `<coroutine>`'da tanımlar. Test: başlıksız eşyordam sentaks hatası | doğru |
| 4 | 9.2 | Gövdede üç anahtar sözcükten biri geçen işlev eşyordamdır | [dcl.fct.def.coroutine]/1 | doğru |
| 5 | 9.2 | Tablo: `co_await` "Akışı askıya alır"; `co_yield` "askıya alır **ve** bir değer üretir"; `co_return` "Eşyordamı bitirir" | [expr.await]/5: `await_ready` doğruysa ya da `await_suspend` `false` dönerse askıya alma olmaz; [expr.yield]/1: askıya alma `yield_value`'nun döndürdüğüne bağlı; [stmt.return.coroutine]/2: `co_return` gövdeyi bitirir, ardından `final_suspend` | eksik |
| 6 | 9.2 | "`co_yield`, `co_await`'in bir kısaltmasıdır; ürettiği değeri çağırana ilettikten sonra askıya alır" | [expr.yield]/1: `co_yield e` ≡ `co_await p.yield_value(e)`; değeri çağırana dil iletmez, `yield_value` saklar. Test: `yield_value` `std::suspend_never` döndürünce `co_yield` askıya almıyor | düzeltilmeli |
| 7 | 9.2 | "İkinci sonucu, eşyordamların bazı şeyleri yapamamasıdır: `main`, kurucu, sonlandırıcı ve `constexpr` işlevler eşyordam olamaz" | [basic.start.main]/3, [class.ctor.general]/7, [class.dtor]/20, [dcl.constexpr]/3 (yalnızca şablon olmayan `constexpr`/`consteval` işlevler; "constexpr-suitable"); liste eksik: [dcl.spec.auto.general]/15 (yer tutucu dönüş türü), [dcl.fct.def.coroutine]/1 (C tarzı `...`), [stmt.return.coroutine]/1 (`return` deyimi). Kısıtlar arayüzden görünmemenin sonucu değil | eksik |
| 8 | 9.3 | "Geri dönüş türü, `promise_type` adında içsel bir tür barındırmalıdır" | [dcl.fct.def.coroutine]/3: `promise_type`, `std::coroutine_traits<R, P...>::promise_type`; birincil şablon `R::promise_type` kullanır, özelleştirilebilir ([coroutine.traits.primary]/1–2). Test: `promise_type`'sız dönüş türü, özelleştirmeyle eşyordam oluyor | eksik |
| 9 | 9.3 | Tablo: `get_return_object` "Eşyordam nesnesi çağırana döndürülürken" | [dcl.fct.def.coroutine]/7: çağrının sonuç nesnesine ilk değer vermek için; `initial_suspend`'den önce, en fazla bir kez | eksik |
| 10 | 9.3 | Tablo: `return_value` / `return_void` "`co_return` kullanıldığında" | [stmt.return.coroutine]/3: `return_void` geçerliyse gövdenin sonuna ulaşmak `co_return;` ile eşdeğer, değilse tanımsız davranış; [dcl.fct.def.coroutine]/6: ikisi birden bildirilirse sentaks hatası (test) | eksik |
| 11 | 9.3 | `initial_suspend` `std::suspend_always` → tembel; `std::suspend_never` → hemen başlar | [dcl.fct.def.coroutine]/5 | doğru |
| 12 | 9.4 | "çerçevesi **yığında tutulamaz**"; "Derleyici … çerçeveyi dinamik bellekte ayırır"; "Derleyicinin bu ayırmayı eleme hakkı vardır; eşyordamın ömrü çağıranın ömrünü aşmıyorsa … Buna *HALO* denir" | [dcl.fct.def.coroutine]/9: gerçekleme eşyordam durumu *(coroutine state)* için ek bellek ayırması gerekebilir; gerekirse ayırma işleviyle alınır. Ne zaman gerekmediğini standart belirtmez; koşul ve *HALO* adı standartta yok | gerçekleme |
| 13 | 9.4 | `operator new` kullanılır (Kısım 17.1); `promise_type` içinde kendi `operator new`'ü | [dcl.fct.def.coroutine]/9 (önce `promise_type`'ın kapsamında, sonra global kapsamda aranır) | doğru |
| 14 | 9.4 | `resume()`, `done()`, `destroy()` | [coroutine.handle.resumption], [coroutine.handle.observers] | doğru |
| 15 | 9.4 | "Çerçevenin yok edilmesi sizin sorumluluğunuzdadır" | [dcl.fct.def.coroutine]/11: akış eşyordamın sonuna ulaşınca durum kendiliğinden yok edilir (`final_suspend` askıya almıyorsa); askıya alınmamış eşyordamda `destroy` tanımsız davranış. Test: `std::suspend_never` ile `promise_type` nesnesi kendiliğinden yok ediliyor | eksik |
| 16 | 9.5 | "`co_await` operatörünün operandı bir beklenebilir nesne olmalıdır. Beklenebilir bir nesne, üç üye işlev sunar" | [expr.await]/3: üç üye, operandın `await_transform` ve `operator co_await` ile dönüştürülmüş hâlinde aranır; `await_suspend` `void`, `bool` ya da `std::coroutine_handle<Z>` döndürür | eksik |
| 17 | 9.5 | "Yanlış dönerse `await_suspend` çağrılır ve eşyordam askıya alınır" | [expr.await]/5.1: eşyordam önce askıya alınmış sayılır, sonra `await_suspend` çağrılır; `bool` `false` ise devam eder, tutamak dönerse o eşyordam devam ettirilir. Test: `false` dönen `await_suspend` | düzeltilmeli |
| 18 | 9.5 | `std::suspend_always`, `std::suspend_never`; `operator co_await` | [coroutine.trivial.awaitables], [expr.await]/3.3 | doğru |
| 19 | 9.6 | "bir iş parçacığında askıya alınan eşyordam, başka bir iş parçacığında devam ettirilebilir" | [coroutine.handle.resumption]/1: iki yan da `std::thread`/`std::jthread` ya da `main`'i çalıştıran iş parçacığı değilse gerçeklemeye bağlı; Not 2: eşzamanlı devam ettirme *data race* doğurabilir. Test: `std::thread` içinde devam | eksik |
| 20 | 9.6 | `std::future::get` bloklar (Kısım 15.5); `co_await` bloklamaz | [futures.unique.future]; [expr.await]/5 | doğru |
| 21 | 9.7 | "Bu, dilin en çok eleştirilen kararlarından biridir" | Doğrulanamaz | düzeltilmeli (doğrulanamıyor) |
| 22 | 9.7 | `std::generator` bir aralıktır, görünümlerle zincirlenir; `task` benzeri türler standart dışı | [coro.generator.class]/3 (`view` ve `input_range`); C++23'te eşzamansız görev türü yok | doğru |
| 23 | 9.7 | C++20 kutusu: "**Neden değişti:** Geri çağırma zincirleri okunabilirliği bozuyordu; kontrol akışı kaynak kodunda görünmez hâle geliyordu." | N3858 ("Resumable Functions"), §1 *The Problem*: eşzamansız işlemleri yalnızca kütüphaneyle (`then` devam işlevleri) birleştirmek alışılmış denetim akışı araçlarının kullanılmasını engelliyor, hata ayıklarken bağlam kayboluyor. N4134 motivasyonu N3858'e bırakıyor. Gerekçe önergeyle yeniden yazılır | düzeltilmeli (önergeye dayandırılmalı) |

Testler (Apple clang 21, `-std=c++23 -pedantic-errors`): `main` dışındaki kısıtların hepsi
sentaks hatası veriyor (şablon olmayan `constexpr`, `consteval`, yer tutucu dönüş türü,
`...`, kurucu, `return` deyimi, `return_value` ile `return_void` birlikte). Şablon olan
bir `constexpr` eşyordamı da reddediliyor; N4950 [dcl.constexpr]/3 bu durumu yasaklamıyor
("Except for instantiated constexpr functions, non-templated constexpr functions shall be
constexpr-suitable"), kitap standardı izler. `yield_value` `std::suspend_never` döndürünce
`co_yield` askıya almıyor; `final_suspend` `std::suspend_never` iken `promise_type`
nesnesi kendiliğinden yok ediliyor; `std::coroutine_traits` özelleştirmesiyle
`promise_type`'sız dönüş türü eşyordam oluyor; `false` dönen `await_suspend` eşyordamı
hemen sürdürüyor; `std::thread` içinde `resume()` çalışıyor; `<coroutine>` eklenmemişken
eşyordam sentaks hatası. `std::generator` bu kütüphanede yok; 9.7 örneği derlenemedi.