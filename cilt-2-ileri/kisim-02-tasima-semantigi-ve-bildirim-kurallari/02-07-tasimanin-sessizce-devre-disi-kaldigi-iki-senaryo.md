---
cilt: "II — İleri"
kisim: "2 — Taşıma Semantiği ve Bildirim Kuralları"
baslik: "2.7 Taşımanın sessizce devre dışı kaldığı iki senaryo"
kaynak: "ders notları"
son_kontrol: "2026-10 (C++23)"
---

## 2.7 Taşımanın sessizce devre dışı kaldığı iki senaryo

Cilt I, Kısım 13.12'deki iki kuralın sebebi burada. İkisinde de daha ucuz bir yol kapanır:
ilkinde *overload resolution* taşıyan fonksiyonu **seçemez** ve kopyalayan fonksiyona
düşer; ikincisinde taşıyan kurucu çağrılır, ama eliminasyon yapılamaz. İlk durumda,
argümanı kabul eden, silinmemiş ve erişilebilir bir kopyalayan fonksiyon varsa kod
geçerlidir; aksi hâlde sentaks hatasıdır (Kısım 2.1). Kod geçerliyse, iki durumda da
standart, gerçeklemenin daha ucuz yolun kapandığını bildirmesini istemez.

**Geri dönüş türünün `const T` olması.**

```cpp
const Myclass foo(int x);

Myclass mx;
mx = foo(123);       // Move Assignment değil, Copy Assignment çağrılır
```

Taşıyan fonksiyonun parametresi `T&&`'dir ve `const T` bu türe bağlanamaz.
*Overload resolution* `const T&` parametreli kopyalayan fonksiyonu seçer. Sınıf türünden
geri dönüş değerlerini `const` yapmayın.

**`return` ifadesinde `std::move` çağırmak.**

```cpp
Myclass bar(int x)
{
    Myclass mx(x);
    return std::move(mx);     // yapmayın
}
```

İngilizcede *pessimistic move* denir. `std::move` olmasaydı derleyici kopyalamayı
tamamen eleyebilirdi; `std::move` yazdığınız için eleme yapılamaz ve taşıyan kurucu
işlev çağrılır. Taşıma kopyalamadan ucuzdur, ama **hiç işlem yapmamak** ikisinden de
ucuzdur.

Eliminasyonun neden mümkün olduğu ve hangi durumlarda garanti edildiği Kısım 3'te.
