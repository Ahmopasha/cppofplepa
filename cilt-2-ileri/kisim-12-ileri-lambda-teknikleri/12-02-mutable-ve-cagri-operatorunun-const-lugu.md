---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.2 `mutable` ve çağrı operatörünün `const`luğu"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 12.2 `mutable` ve çağrı operatörünün `const`luğu

Cilt I Kısım 24.4'te verilen kuralın gerekçesi Kısım 12.1'deki anatomiden doğrudan okunur:
derleyicinin ürettiği `operator()` fonksiyonu **`const`'tur.**

```cpp
class Kapanis {
    int a;
public:
    int operator()() const { return ++a; }      // sentaks hatası: const üye fonksiyon
};
```

`mutable` yazmak, o `const`luğu kaldırır:

<!-- kod-baglam
void f()
{
    int a = 0;
@kod@
}
-->
```cpp
auto f = [a]() mutable { return ++a; };
```

```cpp
class Kapanis {
    int a;
public:
    int operator()() { return ++a; }            // artık const değil
};
```

Üç sonuç çıkar.

**Değişiklik kapanış nesnesinde kalıcıdır.** Aynı kapanış nesnesi ikinci kez
çağrıldığında, birinci çağrının bıraktığı değerden devam eder. Kapanış nesnesi durum
taşır. Aşağıdaki `[n = 0]` yazımı ilk değerli yakalamadır (Kısım 12.3).

```cpp
auto f = [n = 0]() mutable { return ++n; };
f();    // 1
f();    // 2
```

**Dışarıdaki değişken etkilenmez.** Yukarıdaki `[a]() mutable` örneğinde yakalama
kopyalama olduğu için değişen şey kapanış nesnesinin veri elemanıdır; dışarıdaki `a` aynı
kalır.

**Referansla yakalamada `mutable` gerekmez.** Gövdedeki ad bir veri elemanını değil,
dışarıdaki değişkenin kendisini gösterir (Kısım 12.1, Cilt I Kısım 24.4); çağrı
operatörünün `const` olması onu etkilemez.

```cpp
int a = 10;
auto f = [&a] { ++a; };      // mutable gerekmez
f();                         // a artık 11
```

Yakalama listesi boş olmayan `mutable` bir lambda, `const` bir kapanış nesnesi üzerinden
çağrılamaz; liste boş ve lambda genelleştirilmemişse çağrı, fonksiyon göstericisine
dönüşüm (Kısım 12.1) üzerinden yapılabilir. Genelleştirilmiş lambdada bu yola güvenmeyin:
orada tür dönüştürme operatör fonksiyonu bir şablondur ve standart, çağrı sırasında böyle
bir şablonun hesaba katılıp katılmadığını belirtmez. Durum taşıyan bir lambdayı
algoritmalara geçirirken de dikkat edin: standart algoritmalar, aksi belirtilmedikçe
fonksiyon nesnelerini serbestçe kopyalayabilir; kopyalanırsa her kopya kendi durumunu
taşır.
