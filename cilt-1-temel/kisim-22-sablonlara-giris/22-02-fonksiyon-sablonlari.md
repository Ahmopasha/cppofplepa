---
cilt: "I — Temel"
kisim: "22 — Şablonlara Giriş"
baslik: "22.2 Fonksiyon şablonları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 22.2 Fonksiyon şablonları

Çağrı yapıldığında derleyici, argümanlara bakarak `T`'nin ne olduğunu çıkarır. Buna
**şablon argüman çıkarımı** *(template argument deduction)* denir.

<!-- kod-baglam
template<typename T>
T enbuyuk(T a, T b) { return a > b ? a : b; }
-->
```cpp
enbuyuk(3, 5);        // T = int
enbuyuk(3.1, 5.2);    // T = double
enbuyuk("a", "b");    // T = const char* — muhtemelen istediğiniz bu değil
```

Çıkarımı istemiyorsanız türü açıkça yazabilirsiniz:

<!-- kod-baglam
template<typename T>
T enbuyuk(T a, T b) { return a > b ? a : b; }
-->
```cpp
enbuyuk<double>(3, 5.2);
```

Çıkarımın başarısız olduğu bir durum yaygındır: iki argümandan `T` için farklı türler
çıkarılırsa derleyici birini seçemez.

<!-- kod-baglam
template<typename T>
T enbuyuk(T a, T b) { return a > b ? a : b; }
-->
```cpp
enbuyuk(3, 5.2);           // sentaks hatası
enbuyuk<double>(3, 5.2);   // açıkça belirtince çalışır
```

Şablon argüman çıkarımının kuralları, Kısım 4.2'deki `auto` kurallarıyla aynı temele
dayanır.

**Fonksiyon şablonları, aynı isimli şablon olmayan fonksiyonlarla ve başka fonksiyon
şablonlarıyla *overload* edilebilir.** Derleyici her şablon için çıkarım yapar;
başarılıysa üretilecek fonksiyon aday olur, değilse o şablondan aday çıkmaz. Seçimi
*overload resolution* (Kısım 9) yapar:

```cpp
template<typename T>
void yaz(T x);          // 1

void yaz(int x);        // 2

yaz(2.3);    // 1 (T = double): tam uyum; 2 sıradan dönüşüm gerektirir
yaz('A');    // 1 (T = char): tam uyum; 2 tam uyum değil
yaz(999);    // 2: ikisi de tam uyum
```

**Dönüşümler bakımından eşit iki uygun adaydan şablon olmayan fonksiyon seçilir.**

Bu kuralla `int` dışındaki türden bir argümanla çağrılamayan bir fonksiyon yazılabilir.
Şablonu silinmiş (Kısım 13.10) bildirirseniz çıkarılan `T` `int` değilse şablondan
üretilen fonksiyon tam uyumla seçilir; silinmiş fonksiyonu çağırmak sentaks hatasıdır:

```cpp
template<typename T>
void yalniz_int(T) = delete;

void yalniz_int(int x) { /* ... */ }

const int ci{5};

yalniz_int(ci);     // geçerli: T = int, şablon olmayan fonksiyon seçilir
yalniz_int(1.2);    // sentaks hatası: T = double, silinmiş
yalniz_int('A');    // sentaks hatası: T = char, silinmiş
```

**İki şablon dönüşümler bakımından eşitse daha özel *(more specialized)* olan seçilir.**

```cpp
template<typename T>
void goster(T);                 // 1

template<typename T>
void goster(T*);                // 2

template<typename T, std::size_t N>
void goster(T (&)[N]);          // 3: diziye referans (Kısım 8.8)

template<typename T>
void goster(T**);               // 4

int x{};
int a[12]{};
int* p = &x;
goster(x);     // 1: 2, 3 ve 4 için çıkarım başarısız
goster(&x);    // 2 (T = int): 1 de tam uyum, 2 daha özel
goster(a);     // çift anlamlılık hatası: 2 ile 3 ayrılamaz
goster(&p);    // 4 (T = int): 1, 2 ve 4 tam uyum, 4 en özel
```

3'teki `N`, dizinin eleman sayısını alan tür olmayan bir şablon parametresidir
(Kısım 22.3).

Hangisinin daha özel olduğuna **kısmi sıralama** *(partial ordering)* karar verir.
Derleyici bir şablonun tür parametreleri yerine kendi uydurduğu benzersiz türler, `N` gibi
tür olmayan parametreleri yerine benzersiz değerler koyar ve böylece elde edilen fonksiyon
parametresi türüyle ötekinde çıkarım yapmayı dener; sonra aynısını ters yönde yapar.
Çıkarım yalnızca bir yönde başarılıysa, kendi türüyle ötekinde çıkarım yapılabilen şablon
daha özeldir: 2'nin gösterici türüyle 1'de çıkarım başarılı, 1'in gösterici olmayan
türüyle 2'de başarısızdır. İki yönde de başarısızsa hiçbiri daha özel değildir. İki yönde
de başarılıysa (buradaki örneklerde böyle bir çift yoktur) ek ölçütlere bakılır; örneğin
kavramlarla kısıtlanmış şablonlarda kısıtlar karşılaştırılır (Cilt II, Kısım 7.7).
Dönüşümleri eşit en iyi uygun adaylar kısmi sıralamayla da ayrılamıyorsa çağrı çift
anlamlıdır. `goster(a)` çağrısında dizinin göstericiye çürümesi tam uyum sayıldığı
(Kısım 9.6) ve dönüşümler karşılaştırılırken hesaba katılmadığı için 2 ile 3 dönüşümlerle
ayrılmaz; kısmi sıralamada ise 2 ile 3'te iki yön de başarısızdır, çünkü orada dizi türü
göstericiye çürümez, gösterici türü de diziye referansla eşleşmez. Yalnızca 1 ile 3
olsaydı `goster(a)` 3'ü seçerdi: 3'ün dizi türüyle 1'de çıkarım başarılıdır, tersi değil.

Fonksiyon şablonlarında geri dönüş türü ve `template<...>` başlığı da imzanın parçasıdır
(Kısım 9.2'deki tablo). Bu yüzden fonksiyon parametreleri ve geri dönüş türleri aynı olsa
da biri tür, öteki değer bekleyen iki fonksiyon şablonu birbirini *overload* eder;
aşağıdaki örnekte hangisinin kastedildiği, açıkça belirtilen şablon argümanının tür mü
değer mi olduğundan anlaşılır:

```cpp
template<typename T> int uret();   // 1
template<int N>      int uret();   // 2

uret<int>();   // 1
uret<3>();     // 2
```
