---
cilt: "I — Temel"
kisim: "18 — Exception Handling"
baslik: "18.11 `assert`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 18.11 `assert`

Çalışma zamanında karşılaşılan sorunlar iki türlüdür. Açılacak dosyanın bulunamaması,
doğru yazılmış bir programın da başına gelir; hata göndermek öncelikle bu durum içindir.
Bir fonksiyonun, kabul etmediği bir argümanla çağrılması ise bir programlama hatasıdır;
çözümü hata gönderip yakalamak değil, kodu düzeltmektir. Programlama hatalarını
geliştirirken bulmak için `<cassert>` başlığındaki `assert` makrosu kullanılır. Ona,
doğru olması gereken koşul verilir:

```cpp
#include <cassert>

double ortalama(const std::vector<double>& v)
{
    assert(!v.empty());               // boş vector ile çağırmak programlama hatasıdır
    double toplam = 0.0;
    for (double x : v)
        toplam += x;
    return toplam / v.size();
}
```

Koşul `true` ise `assert` bir şey yapmaz. `false` ise standart hata akımına koşulun
metnini, dosyanın adını, satır numarasını ve fonksiyonun adını yazar, sonra `std::abort`'u
çağırır (Kısım 18.10); yazının biçimi gerçeklemeye bağlıdır. Hata gönderilmez: `assert`'in
durdurduğu program bir `catch` bloğunda sürdürülemez ve sonlandırıcı işlevler çalışmaz.

**`NDEBUG` makrosu `assert`'leri kapatır.** `<cassert>`'in dahil edildiği yerde `NDEBUG`
tanımlıysa `assert(kosul)` hiçbir iş yapmayan `((void)0)` ifadesine açılır; koşul
hesaplanmaz. Böylece kullanıcıya verilecek sürümde denetimin maliyeti kalmaz. Bunun iki
sonucu vardır. Koşulun yan etkisi olmamalıdır:

```cpp
int say(int& sayac)
{
    assert(++sayac < 100);            // yanlış: NDEBUG tanımlıysa sayac artmaz
    return sayac;
}
```

Ayrıca kullanıcıdan ya da dosyadan gelen verinin denetimi `assert`'e bırakılmaz; o denetim
her sürümde gerekir.

Yalnızca bir `assert` koşulunda kullanılan değişken, `NDEBUG` tanımlıyken hiç
kullanılmamış olur. Derleyicinin bunun için uyarı vermesi istenmiyorsa değişken
`[[maybe_unused]]` ile bildirilir (Kısım 31.1).

Koşul derleme zamanında biliniyorsa `assert` yerine `static_assert` kullanılır: koşul
sağlanmıyorsa program derlenmez (Cilt II, Kısım 5.6).
