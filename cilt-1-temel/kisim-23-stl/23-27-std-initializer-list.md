---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.27 `std::initializer_list`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.27 `std::initializer_list`

**`std::initializer_list` bir sınıf şablonudur: `std::initializer_list<T>` türünden bir
nesne, elemanları `const T` olan bir diziye erişim sağlar.** `<initializer_list>` başlık
dosyasındadır. Boş olmayan küme parantezli bir listeden bir `std::initializer_list<T>`
nesnesi kurulduğunda arka planda, listedeki değer sayısı kadar `const T` türünden elemanı
olan bir dizi oluşturulur; dizinin her elemanı listede karşılık gelen değerle kurulur ve
`std::initializer_list` nesnesi bu diziyi gösterir. Bir değerin eleman türüne dönüşümü
daraltıcıysa (Kısım 3.7) sentaks hatasıdır. Böyle bir nesne doğrudan tanımlanabilir;
`auto` ile eşittir ve küme parantezi birlikte yazıldığında da çıkarılan tür budur (Kısım
4.5). `auto` ile yazıldığında eleman türü listedeki değerlerden çıkarılır; değerlerden
aynı tür çıkarılamıyorsa (ör. `int` ile `double`) sentaks hatasıdır:

```cpp
std::initializer_list<int> a{2, 3, 4, 5};
auto b = {2.5, 3.5};       // std::initializer_list<double>
auto c = {1, 2.0};         // sentaks hatası: eleman türü çıkarılamıyor
```

**Elemanlara üç üye fonksiyonla erişilir:** `size` eleman sayısını, `begin` ilk elemanın
adresini, `end` son elemandan sonraki konumun adresini döndürür; adreslerin türü
`const T*`'dır. Bu yüzden bir `std::initializer_list` aralık tabanlı `for` döngüsüyle
(Kısım 23.3) dolaşılabilir. Nesne boşsa `size` 0 döndürür, `begin` ile `end` ise aynı
değeri döndürür. Küme parantezli bir liste aralık tabanlı `for` döngüsüne doğrudan da
verilebilir; liste bu durumda da `auto` ile olduğu gibi bir `std::initializer_list` olarak
çıkarılır, bu yüzden değerlerden aynı tür çıkarılabilmelidir; döngü değişkeninin türü bu
çıkarıma katılmaz:

```cpp
std::initializer_list<int> a{2, 3, 4, 5};
std::cout << a.size() << '\n';             // 4
for (auto p = a.begin(); p != a.end(); ++p)
    std::cout << *p << ' ';                // 2 3 4 5
for (int x : a)
    std::cout << x << ' ';                 // 2 3 4 5
for (int x : {7, 8, 9})
    std::cout << x << ' ';                 // 7 8 9
```

**Elemanlar `const`'tur: okunabilir ama değiştirilemez.** Listedeki değerlerin sabit ifade
(Kısım 6.5) olması gerekmez; değişkenler ve ifadeler de kullanılabilir:

```cpp
void f(int x, int y)
{
    std::initializer_list<int> lst{x, y, x + y};   // geçerli
    std::cout << *lst.begin();                      // x'in değeri
    *lst.begin() = 10;                              // sentaks hatası: eleman const
}
```

**Bir `std::initializer_list` nesnesini kopyalamak elemanları kopyalamaz; kopya aynı
diziyi gösterir.** Bu yüzden var olan bir `std::initializer_list` nesnesi değerle alınan
bir parametreye verildiğinde elemanlar kopyalanmaz. Böyle bir parametreye küme parantezli
bir liste argüman olarak verilebilir; fonksiyon böylece istenen sayıda değer alır:

```cpp
int topla(std::initializer_list<int> lst)
{
    int toplam = 0;
    for (int x : lst)
        toplam += x;
    return toplam;
}

void g()
{
    std::initializer_list<int> a{1, 2, 3, 4};
    std::initializer_list<int> kopya = a;  // kopya.begin() == a.begin()
    std::cout << topla(a) << '\n';         // 10
    std::cout << topla({1, 2, 3, 4});      // 10
}
```

**Kopyalar dizinin ömrünü uzatmaz.** Dizinin ömrü, referansa bağlanan bir geçici
nesneninki gibidir (Kısım 8.3): küme parantezli bir listeyle ilk değer verilen yerel bir
`std::initializer_list` değişkeninin dizisi o değişken kadar, bir çağrıya argüman olarak
yazılan `{1, 2, 3, 4}` listesinin dizisi ise çağrının bulunduğu ifadenin sonuna kadar
yaşar. Değişkene sonradan atanan küme parantezli bir listenin (`a = {5, 6};`) dizisi,
atamanın bulunduğu ifadenin sonunda yok olur. Bu yüzden bir fonksiyondan
`std::initializer_list` döndürmeyin, parametre olarak aldığınızı da bir sınıfta
saklamayın; dizi yok olduktan sonra elemanlara erişmek tanımsız davranıştır. Elemanlar
gerekiyorsa onları `std::vector` gibi bir kaba kopyalayın.

**Bir sınıfa `std::initializer_list` parametreli bir kurucu işlev yazılabilir.**
`std::vector` gibi kapların küme parantezli bir listeyle kurulabilmesi bu sayededir. Küme
parantezli ilk değer vermede küme parantezi boş değilse aşağıdaki (3) gibi tek
parametresi `std::initializer_list` olan bir kurucu işlev, değerler listenin eleman
türüne dönüştürülebiliyorsa öteki kurucu işlevlere tercih edilir (boş küme parantezi
dahil kuralın tamamı Kısım 3.9'da). Normal parantezle ya da küme parantezi olmadan
`=` ile yapılan ilk değer vermede ise öteki kurucu işlevler seçilebilir:

```cpp
class Liste {
public:
    Liste(int) { }                             // (1)
    Liste(int, int) { }                        // (2)
    Liste(std::initializer_list<int>) { }      // (3)
};

Liste l1(12);           // (1)
Liste l2{12};           // (3)
Liste l3(12, 21);       // (2)
Liste l4{12, 21};       // (3)
Liste l5 = 12;          // (1)
Liste l6 = {12, 21};    // (3)
```

`std::string`'in de `std::initializer_list` parametreli bir kurucu işlevi vardır:
`std::string s1(49, 'A');` (Kısım 20.2) 49 tane `'A'`'dan oluşan bir yazıdır,
`std::string s2{49, 'A'};` ise iki karakterlidir: değeri 49 olan karakter ve `'A'` (`49`
sabit bir ifadedir ve `char` türünde tam gösterilebilir, bu yüzden dönüşüm daraltıcı
değildir; Kısım 3.7).
