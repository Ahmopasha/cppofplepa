---
cilt: "II — İleri"
kisim: "15 — Concurrency"
baslik: "15.13 `thread_local`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 15.13 `thread_local`

Cilt I, Kısım 15.1'deki dört ömür kategorisinden biri iş parçacığına özel olandır.
`thread_local` ile bildirilen bir değişkenin **her iş parçacığında ayrı bir nesnesi**
vardır; ismi yazıldığında, o kodu çalıştıran iş parçacığının nesnesi kullanılır. Üç ömür
kategorisi yan yana:

```cpp
std::mutex m;

void say()
{
    int x = 0;                       // her çağrıda yeni bir nesne
    static int y = 0;                // bütün iş parçacıkları için tek nesne
    thread_local int z = 0;          // her iş parçacığı için ayrı bir nesne

    ++x;
    ++z;                             // paylaşılmıyor, kilit gerekmez
    std::lock_guard kilit{m};        // y paylaşılıyor
    ++y;
    std::cout << x << ' ' << y << ' ' << z << '\n';
}

int main()
{
    std::jthread t1{[] { say(); say(); }};
    std::jthread t2{[] { say(); say(); }};
}
```

`x` her satırda 1'dir. `y` satırdan satıra 1'den 4'e çıkar. `z` ise her iş parçacığında
önce 1, sonra 2 olur.

### Hayatın başlangıcı ve sonu

`thread_local`, isim alanı kapsamındaki değişkenlere, yerel değişkenlere ve sınıfların
`static` veri elemanlarına uygulanabilir. Yerel değişkende `static` örtülüdür:
`thread_local int z` ile `static thread_local int z` aynı anlama gelir.

Dinamik ilk değer alan (Kısım 17.5) yerel bir `thread_local` değişken, her iş parçacığında
akış bildirime ilk geldiğinde hayata gelir; yalnızca statik ilk değer alan (ör.
`thread_local int z = 0;`) ise ilk değerini o iş parçacığı başlarken alır. Blok
dışındakiler iş parçacığı başlarken hayata gelir; gerçekleme bunu, o iş parçacığındaki ilk
kullanıma kadar erteleyebilir. Hayata gelen nesne, iş parçacığı biterken yok edilir:

```cpp
struct Izci {
    Izci()  { std::cout << "kuruldu\n"; }
    ~Izci() { std::cout << "yok edildi\n"; }
};

void foo()
{
    thread_local Izci izci;
    std::cout << "foo\n";
}

int main()
{
    std::jthread t{[] { foo(); foo(); }};
    t.join();
    std::cout << "main bitiyor\n";
}       // kuruldu, foo, foo, yok edildi, main bitiyor
```

### Ne işe yarar

Her iş parçacığı kendi nesnesini kullandığı için kilit gerekmez. Tipik örnek, her çağrıda
durumu değişen rastgele sayı motorudur (Cilt I, Kısım 29.1). Tek bir motoru birden çok iş
parçacığı senkronizasyonsuz kullanırsa *data race* oluşur; `thread_local` motorda oluşmaz:

```cpp
int zar()
{
    thread_local std::mt19937 motor{std::random_device{}()};
    std::uniform_int_distribution dagilim{1, 6};
    return dagilim(motor);
}
```

Tohum sabit olsaydı bütün iş parçacıkları aynı sayı dizisini üretirdi.

**Adresi paylaşılan `thread_local` nesne artık korumalı değildir.** İsim her iş
parçacığında o iş parçacığının nesnesini gösterir, ama bir gösterici ya da referans
başkasının nesnesine erişebilir:

```cpp
thread_local int deger = 0;

void degistir(int* p)
{
    *p = 777;
    std::cout << *p << ' ' << deger << '\n';     // 777 0
}

int main()
{
    deger = 333;
    std::jthread t{degistir, &deger};            // ana iş parçacığının nesnesi
    t.join();
    std::cout << deger << '\n';                  // 777
}
```

Burada iş parçacığının başlatılması ile `join` erişimleri birlikte sıraladığı için *data
race* yoktur. Böyle bir sıralama yoksa `thread_local` nesne de paylaşılan her veri gibi
korunmalıdır. Ayrıca sahibi olan iş parçacığı bittiğinde nesne yok edilir ve gösterici
*dangling pointer* olur.
