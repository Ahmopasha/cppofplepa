---
cilt: "II — İleri"
kisim: "18 — Derleme Zamanı Hesaplamanın Evrimi"
baslik: "18.5 Sabit ifadede tanımsız davranış"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 18.5 Sabit ifadede tanımsız davranış

Tanımsız davranışta standart, gerçeklemenin sizi uyarmasını istemez (Cilt I, Kısım 2.5).
Sabit ifadelerde durum değişir: değerlendirilmesi sırasında dilin tanımsız bıraktığı bir
işlem yapılan ifade **sabit ifade değildir.** Bunun `[[noreturn]]` ve `[[assume]]` ile
ilgili iki istisnası vardır; onlarda ifadenin sabit ifade olup olmadığı belirtilmemiştir
(bu alt başlığın sonundaki üçüncü sınır). Sabit ifade olmayan bir ifadeyi sabit ifade
gereken bir yerde kullanmak sentaks hatasıdır:

```cpp
constexpr int eleman(int i)
{
    int d[] = {2, 3, 5, 7, 11};
    return d[i];
}

constexpr int arttir(int x) { return x + 1; }
constexpr int kaydir(int x, int n) { return x << n; }

static_assert(eleman(4) == 11);
static_assert(eleman(5) == 11);        // sentaks hatası: dizinin dışından okuma
static_assert(arttir(INT_MAX) > 0);    // sentaks hatası: işaretli tamsayı taşması
static_assert(kaydir(1, -1) == 0);     // sentaks hatası: negatif kaydırma miktarı
```

Sıfıra bölme, boş gösterici üzerinden erişim, ömrü bitmiş bir nesneye erişim ve ilk değer
almamış bir değişkeni okuma da böyledir.

**Aynı çağrı, sabit ifade gerekmeyen yerde yine tanımsız davranıştır.** `constexpr`
fonksiyonu kendiliğinden güvenli yapmaz; hata yalnızca sabit ifade gereken yerde ortaya
çıkar:

```cpp
int a = eleman(5);                     // derlenir: tanımsız davranış
const int b = eleman(5);               // bu da derlenir: tanımsız davranış
constinit int c = eleman(5);           // sentaks hatası: ilk değer sabit ifade değil
```

`const` yetmez: ilk değeri sabit ifade olmayan `const` değişken geçerlidir, ilk değerini
çalışma zamanında alır (Cilt I, Kısım 6.5). Hatanın derlemede yakalanmasını istiyorsanız
değişkeni `constexpr` ile, statik ya da iş parçacığı ömürlüyse isterseniz `constinit`
(Kısım 18.4) ile bildirin.

**`throw` ile bir ön koşul iki zamanda da denetlenebilir.** `constexpr` bir fonksiyonda
`throw` ifadesi bulunabilir. Çalışma zamanında hata gönderir; sabit ifadenin
değerlendirilmesi sırasında ona gelinirse ifade sabit ifade olmaz, çevresinde bir `catch`
bloğu bulunması bunu değiştirmez:

<!-- kod-baglam
int oku();
-->
```cpp
constexpr int faktoriyel(int n)
{
    if (n < 0)
        throw std::invalid_argument{"negatif sayı"};
    int sonuc = 1;
    for (int i = 2; i <= n; ++i)
        sonuc *= i;
    return sonuc;
}

static_assert(faktoriyel(5) == 120);
static_assert(faktoriyel(-1) == 1);    // sentaks hatası: throw ifadesine gelindi
static_assert(faktoriyel(100) > 0);    // sentaks hatası: işaretli tamsayı taşması

int n = oku();
int f = faktoriyel(n);                 // n negatifse hata gönderilir
```

Buradaki `throw` denetimi yalnızca negatif değeri yakalar; çalışma zamanında büyük bir
`n` ile çarpımın taşması tanımsız davranıştır.

**Bellek hataları da yakalanır.** C++20'den itibaren sabit ifadede bellek ayrılabilir,
`std::vector` ile `<algorithm>` (Kısım 12.7) ve `<numeric>` içindeki algoritmaların çoğu
kullanılabilir. Sabit ifadede ayrılan bellek aynı değerlendirme içinde geri verilmelidir
(Kısım 18.1). Belleği geri vermeyi unutmak tanımsız davranış değildir, ama ifade yine
sabit ifade olmaz; `new[]` ile ayrılan belleği `delete` ile geri vermek ise tanımsız
davranıştır:

```cpp
constexpr int toplam(int n)
{
    int* p = new int[n];
    std::iota(p, p + n, 1);                      // 1, 2, ..., n
    int t = std::accumulate(p, p + n, 0);
    delete[] p;          // yazılmazsa toplam(4) sabit ifade olmaz
    return t;
}

static_assert(toplam(4) == 10);
```

Bu özellik `static_assert`'i bir sınama aracı yapar. Derlenen bir `static_assert` hem
sonucu hem de o çağrıda yürütülen kodda dilin tanımsız bıraktığı bir işlem yapılmadığını,
aşağıdaki sınırlarla doğrular:

```cpp
constexpr int ortanca(std::vector<int> v)
{
    std::sort(v.begin(), v.end());
    return v[v.size() / 2];
}

static_assert(ortanca({5, 1, 4, 2, 3}) == 3);
```

Üç sınırı vardır. Birincisi, yalnızca verilen argümanlarla yürütülen yol denetlenir;
`static_assert(eleman(4) == 11);` satırının derlenmesi, `eleman(5)` çağrısı hakkında bir
şey söylemez. İkincisi, güvence dilin kurallarıyla sınırlıdır: standart kütüphanenin
tanımsız bıraktığı bir işlem (ör. `ortanca` boş bir `std::vector` ile çağrıldığında `v[0]`
erişiminin ön koşulunun çiğnenmesi) yapılırsa ifadenin sabit ifade olup olmadığı
belirtilmemiştir. Üçüncüsü, dilin iki tanımsız davranışında da bu belirtilmemiştir:
`[[noreturn]]` ile bildirilmiş bir fonksiyonun geri dönmesi (Cilt I, Kısım 31.2; bu
istisna sonradan bir kusur raporuyla geldi) ve C++23'ün `[[assume(koşul)]]`
*attribute*'unda yazılan koşulun sağlanmaması.
