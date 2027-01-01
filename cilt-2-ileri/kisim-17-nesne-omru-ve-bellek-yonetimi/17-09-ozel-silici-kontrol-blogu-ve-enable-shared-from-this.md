---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.9 Özel silici, kontrol bloğu ve `enable_shared_from_this`"
kaynak: "ders notları"
kutular: ["Standart Notu — C++17"]
son_kontrol: "2027-01 (C++23)"
---

## 17.9 Özel silici, kontrol bloğu ve `enable_shared_from_this`

Cilt I Kısım 25'te akıllı göstericilerin kullanımı anlatılmış, üç ayrıntı buraya
bırakılmıştı. Üçü de akıllı göstericinin nesnenin ömrünü nasıl bitirdiğiyle ilgilidir.

### Özel silici

Akıllı gösterici, sahip olduğu nesnenin ömrünü varsayılan olarak `delete`, dizi
biçimlerinde (`std::unique_ptr<T[]>` gibi) `delete[]` ile bitirir. Kaynak bu yollardan
biriyle geri verilmiyorsa, örneğin bir C kütüphanesinin açma–kapama fonksiyon çiftiyle
yönetiliyorsa, bu iş bir **özel silici** *(custom deleter)* ile yapılır: göstericiyi alıp
kaynağı geri veren bir çağrılabilir.

`std::unique_ptr`'da silici **türün parçasıdır**; silicinin türü ikinci şablon
parametresidir. Varsayılanı `std::default_delete<T>`'dir.

```cpp
struct DosyaKapat {
    void operator()(std::FILE* f) const { if (f) std::fclose(f); }
};

std::unique_ptr<std::FILE, DosyaKapat> dosya{std::fopen("veri.txt", "r")};
```

Fonksiyon ya da lambda da silici olabilir; türü `decltype` ile yazılır ve silicinin
kendisi kurucu işleve verilir:

```cpp
void kapat(std::FILE* f) { if (f) std::fclose(f); }
std::unique_ptr<std::FILE, decltype(&kapat)> d1{std::fopen("a.txt", "r"), kapat};

auto sil = [](std::FILE* f) { if (f) std::fclose(f); };
std::unique_ptr<std::FILE, decltype(sil)> d2{std::fopen("b.txt", "r"), sil};
```

Fonksiyon göstericisinde silici kurucuya verilmek zorundadır, çünkü tür yalnızca imzayı
belirtir, hangi fonksiyonun çağrılacağını belirtmez. C++20'den itibaren *stateless lambda*
(Kısım 12.8) varsayılan olarak kurulabildiğinden `d2` silici verilmeden de kurulabilir.

Silicinin türün parçası olmasının iki sonucu vardır. Silici türleri farklı iki
`std::unique_ptr` farklı türlerdir; silici türü, tutulduğu kabın ve geçirildiği arayüzün
türüne de girer. Taşıyarak atama silici türlerinin birbirine atanabilmesine bağlıdır:
*stateless lambda* fonksiyon göstericisine dönüştüğü için `d1 = std::move(d2);` derlenir,
`DosyaKapat` ile fonksiyon göstericisi arasında böyle bir dönüşüm olmadığı için
`d1 = std::move(dosya);` derlenmez. İkincisi, silici `std::unique_ptr` nesnesinin içinde
saklanır. Yaygın gerçeklemelerde durumsuz bir fonksiyon nesnesi ya da *stateless lambda*
`std::unique_ptr`'ın boyutunu büyütmez (bkz. Kısım 6.8), fonksiyon göstericisi ise bir
gösterici kadar büyütür.

`std::shared_ptr`'da silici **türün parçası değildir**; şablon argümanı olarak değil,
kurucu işleve argüman olarak verilir:

```cpp
std::shared_ptr<std::FILE> dosya{std::fopen("veri.txt", "r"), DosyaKapat{}};
```

Bu yüzden silicileri farklı iki `std::shared_ptr<std::FILE>` aynı türdendir ve aynı kapta
tutulabilir; silicinin türü *type erasure* ile gizlenir (bkz. Kısım 14.3). Yaygın
gerçeklemelerde silici, aşağıda anlatılan kontrol bloğunda saklanır. `std::make_shared`
özel silici kabul etmez; silici gerekiyorsa `std::shared_ptr` doğrudan kurulur.

Örneklerdeki `if (f)` denetimi `std::shared_ptr` için gereklidir. `std::unique_ptr` boş
bir göstericiyi siliciye vermez; `std::shared_ptr` ise silicisini boş gösterici için de
çağırır ve `std::fclose`'a boş gösterici vermek tanımsız davranıştır. Silici çağrısı hata
göndermemelidir. Bu yüzden `std::fclose`'un bildirdiği kapatma hatası silicide kaybolur;
hatanın kullanıcıya iletilmesi gerekiyorsa ayrıca açık bir kapatma fonksiyonu sunulur.

### Kontrol bloğu

Cilt I Kısım 25.3'te, `std::shared_ptr`'ın sayacı ve öteki yönetim bilgilerini tuttuğu
yapıya kontrol bloğu dendiği ve standardın bu bilgilerin nerede tutulacağını belirtmediği
söylenmişti. Standart davranışı belirler: sahipliği kaç `std::shared_ptr`'ın paylaştığı
`use_count` ile sorulabilir, son sahip yok olunca silici çağrılır (göstericiden silici
verilmeden kurulmuşsa `delete`, dizi biçiminde (C++17'den itibaren) `delete[]`;
`std::make_shared`'de nesne yok edilir), bir `std::weak_ptr` (Cilt I Kısım 25.4) ise
sahipliğin sona erip ermediğini `expired()` ile sorabilir. Bu yüzden yaygın
gerçeklemelerde blokta iki sayaç bulunur: bu sahipliği paylaşan `std::shared_ptr`'ların ve
onu gözleyen `std::weak_ptr`'ların sayısı. Göstericiden kurulan bir `std::shared_ptr`'da
silinecek gösterici ve (verilmişse) silici de bu blokta tutulur; `std::make_shared` ise
nesneyi genellikle kontrol bloğuyla aynı bellek ayırmasında kurar (aşağıya bakın). Son
sahip yok olduktan sonra kontrol bloğu, son `std::weak_ptr` da yok olana kadar yaşar.

Yalnızca gösterici alan kurucu işlev, verilen göstericiyi statik türüyle sahiplenir ve son
sahip yok olurken silme bu gösterici üzerinden yapılır. Bu yüzden
`std::shared_ptr<Base> p{new Derived}`, `Base`'in sonlandırıcı işlevi sanal olmasa da
nesneyi `Derived` olarak yok eder. Kurucu işleve önceden `Base*`'a dönüştürülmüş bir adres
verilirse silme `Base*` üzerinden yapılır. `std::unique_ptr<Derived>`'dan
`std::unique_ptr<Base>`'e dönüşümde de silici `std::default_delete<Base>` olur; dönüşüm
derlenir, ama `Base`'in sonlandırıcı işlevi sanal değilse nesnenin `Base*` üzerinden
silinmesi tanımsız davranıştır (bkz. Cilt I Kısım 17.7).

Göstericiden kurulan bir `std::shared_ptr` yeni bir kontrol bloğu oluşturur ve sahipliği
o anda var olan hiçbir `std::shared_ptr` ile paylaşmaz; `use_count` değeri 1'dir. Aynı
çıplak adresten iki ayrı `std::shared_ptr` kurmak bu yüzden Cilt I Kısım 25.5'teki
çifte yıkıma yol açar: ikisi de kendini tek sahip sayar ve ikisi de nesneyi siler; ikinci
silme tanımsız davranıştır.

Standart, `std::make_shared`'in en fazla bir bellek ayırması yapmasını önerir (Cilt I
Kısım 25.3); yaygın gerçeklemeler nesneyi ve kontrol bloğunu tek bir bellek bloğunda
ayırır. Bunun bir bedeli vardır: nesne son `std::shared_ptr` ile yok edilir, ama ortak
bellek bloğu son `std::weak_ptr` da yok olana kadar geri verilemez. `sizeof`'u büyük bir
nesne uzun yaşayan `std::weak_ptr`'larla gözleniyorsa, `std::shared_ptr`'ı `new` ile
oluşturulan nesneden kurmak nesnenin belleğinin daha erken geri verilmesini sağlar;
geç geri verilen yalnızca nesnenin kendi belleğidir, nesnenin sonlandırıcı işlevinde
geri verdiği kaynaklar (ör. bir `std::vector` üyesinin elemanları) son `std::shared_ptr`
ile birlikte geri verilir.

### `enable_shared_from_this`

Bir üye fonksiyonun içinde, fonksiyonun çağrıldığı nesneyi gösteren bir `std::shared_ptr`
gerekebilir; örneğin nesne kendisini, sonra çalışacak bir işe vermek istediğinde.
`std::shared_ptr<Gorev>(this)` yazmak aynı adres için ikinci bir kontrol bloğu oluşturur
ve çifte yıkıma yol açar.

Çözüm, sınıfı `std::enable_shared_from_this`'ten türetmektir. Taban sınıf şablonuna
türemiş sınıfın kendisi argüman olarak verilir; bu, Kısım 6.13'teki CRTP kalıbıdır. Taban,
`std::shared_ptr`'ın kurucu işlevinin erişebileceği ve çift anlamlı olmayan bir taban
olmalıdır; bu yüzden kalıtım `public` olmalıdır.

```cpp
class Gorev : public std::enable_shared_from_this<Gorev> {
public:
    void kaydet(std::vector<std::shared_ptr<Gorev>>& kuyruk)
    {
        kuyruk.push_back(shared_from_this());     // var olan kontrol bloğunu paylaşır
    }
};

auto g = std::make_shared<Gorev>();
std::vector<std::shared_ptr<Gorev>> kuyruk;
g->kaydet(kuyruk);                                // g.use_count() == 2
```

Mekanizma şudur: taban sınıf, nesneyi gözleyen bir `std::weak_ptr` tutar. Nesneye sahip
olan ilk `std::shared_ptr` kurulurken bu `std::weak_ptr` doldurulur; `shared_from_this`
ondan yeni bir `std::shared_ptr` üretir. Bu yüzden **`shared_from_this` yalnızca nesne
zaten bir `std::shared_ptr` tarafından sahiplenilmişse çağrılabilir.** Sahiplenilmemiş bir
nesnede (örneğin otomatik ömürlü ya da `new` ile oluşturulup henüz bir `std::shared_ptr`'a
verilmemiş) ya da kurucu işlevin içinde çağrılırsa `std::bad_weak_ptr` gönderilir. Hata
göndermeden denetlemek için C++17 ile gelen `weak_from_this` kullanılır; nesnenin sahibi
yoksa döndürdüğü `std::weak_ptr`'ın `expired()` sonucu `true` olur (hiç sahiplenilmemiş
nesnede bu `std::weak_ptr` boştur), bu yüzden denetim `expired()` ya da `lock()` ile
yapılır. `class` bildiriminde `public` unutulursa kod yine derlenir, ama
`std::shared_ptr`'ın kurucu işlevi tabanı göremediği için `std::weak_ptr` doldurulmaz ve
`shared_from_this` C++17'den itibaren çalışma zamanında `std::bad_weak_ptr` gönderir.

> **Standart Notu — C++17**
> **C++17 öncesi:** Sahiplenilmemiş bir nesnede `shared_from_this` çağırmak tanımsız
> davranıştı.
> **C++17 ile:** `std::bad_weak_ptr` gönderilir.
> **Neden değişti:** C++17, taban sınıfın tuttuğu `std::weak_ptr`'ın ne zaman
> doldurulacağını kesinleştirdi. Sahiplenilmemiş nesnede bu `std::weak_ptr` boş kalır ve
> `shared_from_this`, süresi dolmuş bir `std::weak_ptr`'dan `std::shared_ptr` kurmakla
> aynı sonucu verir.
