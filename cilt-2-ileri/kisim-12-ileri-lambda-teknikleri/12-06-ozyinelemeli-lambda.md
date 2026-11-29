---
cilt: "II — İleri"
kisim: "12 — İleri Lambda Teknikleri"
baslik: "12.6 Özyinelemeli lambda"
kaynak: "ders notları"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-11 (C++23)"
---

## 12.6 Özyinelemeli lambda

Lambda, `auto f = ...` bildiriminin ilk değer ifadesindeyse kendini `f` adıyla çağıramaz;
bu C++23'te de böyledir: `f`'nin adı ilk değer ifadesinde bilinir, ama türü henüz
çıkarılmamıştır; türü çıkarılmamış bir değişkeni adlandırmak sentaks hatasıdır.

Eski çözüm `std::function` kullanmaktır; ama `std::function` *type erasure*'a dayanır
(bkz. Kısım 14.3): çağrı bir sarmalayıcı üzerinden yapılır ve standart sarmalayıcının
dinamik bellek kullanıp kullanmayacağını zorunlu kılmaz; küçük çağrılabilir nesnelerde
dinamik bellekten kaçınılmasını yalnızca önerir.

```cpp
std::function<int(int)> fak = [&fak](int n) {
    return n <= 1 ? 1 : n * fak(n - 1);
};
```

C++23'te `this` ile bildirilen bir parametre (bkz. Kısım 16.3), lambdaya kendisine
doğrudan erişmenin yolunu verir:

```cpp
auto fak = [](this auto&& self, int n) -> int {
    return n <= 1 ? 1 : n * self(n - 1);
};
```

`self`, kapanış nesnesinin kendisidir. Dönüş türü burada yazılmalıdır: yazılmazsa
`self(n - 1)` çağrısı henüz çıkarılmamış dönüş türünü kullanır ve `fak(5)` çağrısı sentaks
hatası olur. Özyinelemesiz `return` deyimi önce gelirse (`if (n <= 1) return 1;`) dönüş
türü ondan çıkarılır ve yazmak gerekmez.

> **Standart Notu — C++23**
> **C++23 öncesi:** **Açık nesne parametresi** *(explicit object parameter)* yoktur; lambda
> kendisini doğrudan çağıramaz, yukarıdaki gibi dolaylı bir çözüm gerekir.
> **C++23 ile:** Lambda, `this` ile bildirilen açık nesne parametresi üzerinden kendisine
> erişebilir (Kısım 16.3).
