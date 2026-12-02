# Tarama — tarama sonu düzeltmeleri (Aralık 2026)

Klasör klasör tarama sırasında farklı kısımlarda not edilip sona bırakılan iddialar.
"Sonuç" sütunu: **doğru**, **düzeltilmeli** (standarda aykırı), **eksik** (doğru ama
standardın söylediğinden dar ya da geniş), **gerçekleme** (standardın söylemediği bir
gerçekleme ayrıntısı standart gibi yazılmış), **biçim** (terim tanıtımı, atıf, yazım).
Kaynaklar C++23 (N4950) bölüm adlarıyla.

**İşlem (2026-12):** #1–#10 için yedi parça AI hakem panelinden geçti (dört tur, üç hakem,
650 kelime sınırı, kısaltma yok). Panelin ek düzeltmeleri: `std::make_shared`'de son sahip
nesneyi yok eder ([util.smartptr.shared.create]/7.11), `delete` değil; `use_count`
sahipliği paylaşanların sayısı; kurucu göstericiyi statik türüyle sahiplenir, önceden
`Base*`'a dönüştürülmüş adres `Base*` üzerinden silinir; göstericiden kurulum yeni bir
kontrol bloğu oluşturur; ikinci silme tanımsız davranıştır; 9.3'te "sözleşme" yerine
`promise_type`; Cilt I 17.4'ün üçüncü satırı da "geçerli". #11'de değişiklik yok.

| # | Yer | İddia | Kaynak | Sonuç |
|---|---|---|---|---|
| 1 | Cilt II 1.1.3 | "Geri dönüş türü `T&&` olan (`T` referans olmayan bir tür) işlev çağrısı X-Value üretir" | [expr.call]/13: nesne türüne R-Value referans → X-Value; işlev türüne R-Value referans → L-Value | düzeltilmeli (test 1) |
| 2 | Cilt II 17.5 | "`std::cout` ve diğer akım nesneleri böyle [Nifty Counter ile] kurulmuştur" | [iostream.objects.overview]/3, /5: yalnızca davranış istenir ("as if ... ios_base::Init"); Kısım 14.5 doğru biçimi veriyor | gerçekleme |
| 3 | Cilt II 17.9 | "Blokta iki sayaç vardır"; gösterici, silici ve ayırıcı blokta durur; blok son `std::weak_ptr` ile geri verilir | [util.smartptr.shared] "control block" demez; standart davranışı belirler ([util.smartptr.shared.dest]/1, [util.smartptr.weak.obs]/1–2) | gerçekleme (test 2) |
| 4 | Cilt II 17.9 | "Blok silinecek göstericiyi özgün türüyle tuttuğu için `std::shared_ptr<Base> p{new Derived}` nesneyi `Derived` olarak yok eder" | Sonuç doğru; gerekçe [util.smartptr.shared.const]/6 (kurucu `Y* p`'yi sahiplenir) ve [util.smartptr.shared.dest]/1 (`delete p`) | gerçekleme (test 2) |
| 5 | Cilt II 17.9 | "`std::make_shared`, nesneyi ve kontrol bloğunu tek bir bellek bloğunda ayırır" | [util.smartptr.shared.create]/7.1: "should perform no more than one memory allocation" | gerçekleme |
| 6 | Cilt II 17.9 | "Kontrol bloğu, nesneye sahip olan ilk `std::shared_ptr` kurulurken oluşur"; çifte yıkım iki kontrol bloğundan | [util.smartptr.shared.const]/7: göstericiden kurulan nesnede `use_count() == 1` | gerçekleme |
| 7 | Cilt II 17.9 | "Cilt I Kısım 25.3'te `std::shared_ptr`'ın sayacını ayrı bir kontrol bloğunda tuttuğu söylenmişti"; "Cilt I Kısım 25.5'teki maliyet eşitliği" | Cilt I 25.3 artık "standart belirtmez" diyor; 25.5'te maliyet eşitliği yok | biçim |
| 8 | Cilt I 17.4 | Kod yorumunda `// OK` | Kitabın terimi "geçerli" | biçim |
| 9 | Cilt II 6.13 | "CRTP Kısım 14.8'de ... ayrıntılı olarak ele alınıyor" | 14.8 CRTP'yi yalnızca mixin ile karşılaştırıyor; CRTP 6.13'te anlatılıyor (14.1 tablosu da 6.13'ü gösterir) | biçim |
| 10 | Cilt II 9.3 | "program tanımlı tür" tanıtımsız ilk geçiş | Terim Kısım 14.7'de tanıtılıyor; [defns.prog.def.type] | biçim |
| 11 | Kitap geneli | On "standart belirtmez" kullanımı (Cilt I 19.1; Cilt II 3.6, 5.6, 6.1, 7.1, 9.4, 11.2, 11.3, 11.6, 14.2) | İlgili bölümler okundu; hiçbirinde standart "unspecified" demiyor: 3.6 izin verir ([class.copy.elision]/1), 9.4 "may need to allocate" ([dcl.fct.def.coroutine]/9), 11.3 [span.overview] boyut saklamayı belirtmez, öbürleri (tanı içeriği, gerçekleme yolu, hız, ikili uyumluluk, ayırma) standardın konusu değil | doğru |

Testler (`-std=c++23 -pedantic-errors`; test 1 ayrıca `-std=c++20`):

1. `decltype((baz()))` `int&&`; `using F = void(); F&& fr();` için `decltype((fr()))` `F&`;
   `decltype((std::move(moo)))` ve `decltype((static_cast<void(&&)()>(moo)))` L-Value
   referans.
2. Sanal olmayan sonlandırıcılı `Base` ile `{ std::shared_ptr<Base> p{new Derived}; }`
   bitince `Derived`'ın sonlandırıcısı çalışır (adres ve tanımsız davranış denetleyicileri
   temiz). `auto a = std::make_shared<int>(1); std::weak_ptr<int> w = a; a.reset();`
   sonrası `w.expired()` `true`, `w.use_count()` 0.
