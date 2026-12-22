---
cilt: "I — Temel"
kisim: "8 — Referanslar"
baslik: "8.8 Diziye ve fonksiyona referans"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 8.8 Diziye ve fonksiyona referans

Referans yalnızca sıradan nesnelere bağlanmaz.

```cpp
int a[5]{};
int (&ra)[5] = a;        // diziye referans — boyut türün parçası

void foo(int);
void (&rf)(int) = foo;   // fonksiyona referans
rf(10);                  // foo(10) çağrılır
```

Diziye referans, dizinin boyutunu tür bilgisi olarak koruduğu için göstericiye
dönüşmenin bilgi kaybını önler. İkisi de günlük kodda sık kullanılmaz; şablon yazarken
karşınıza çıkar.

**Diziye gösterici** *(pointer to array)*, dizinin ilk elemanını değil bütününü gösterir.
Dizinin adresi alındığında elde edilen budur; boyut burada da türün parçasıdır:

```cpp
int b[10]{};

int* p = b;              // b'nin ilk elemanını gösterir
int (*pb)[10] = &b;      // b'nin bütününü gösterir
int (*pc)[11] = &b;      // sentaks hatası: boyut farklı

(*pb)[2] = 7;            // b[2] artık 7
```

Parantez iki yerde de zorunludur: bildirimde parantezsiz `int* pd[10]` on göstericiden
oluşan bir dizidir, erişimde parantezsiz `*pb[2]` ise `*(pb[2])` anlamına gelir;
derlenir ama `b`'nin dışına erişir, bu da tanımsız davranıştır. `p` ile `pb` aynı
adresi tutar ama türleri farklıdır: `p + 1` bir eleman, `pb + 1` ise on elemanlık
dizinin tamamı kadar ilerler.

Fonksiyon dizi döndüremez, diziye referans döndürebilir. Bu türlerin yazımını bir tür eş
ismi (Kısım 16.1) kısaltır:

```cpp
using Uclu = int[3];

Uclu& tablo()
{
    static int t[]{10, 20, 30};
    return t;
}

int (&tablo2())[3];             // aynı geri dönüş türü, eş isimsiz
auto tablo3() -> int (&)[3];    // aynı tür, sondan yazılmış (Kısım 4.6)
```
