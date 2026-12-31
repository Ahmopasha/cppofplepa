---
cilt: "I — Temel"
kisim: "2 — Temel Kavramlar"
baslik: "2.4.6 Fonksiyon parametresini nasıl seçersiniz"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

### 2.4.6 Fonksiyon parametresini nasıl seçersiniz

Yukarıdaki tablonun doğrudan sonucu, günlük olarak vereceğiniz bir karardır.

**Okumak için alıyorsanız `const T&` kullanın.** L-Value'ları da R-Value'ları da bağlar;
çağıran kodu bir değişken vermeye zorlamaz. Argüman aynı ya da türemiş türdense kopyalama
maliyeti de yoktur; başka türdense genellikle dönüştürülmüş değeri tutan geçici bir nesne
oluşturulur (Kısım 2.4.5).

```cpp
void yazdir(const std::string& s);   // hem değişkenle hem geçici yazıyla çağrılabilir
```

`yazdir("merhaba")` çağrısında argüman bir `std::string` değildir; yeni bir `std::string`
nesnesi oluşturulur ve karakterler ona kopyalanır.

**Değiştirmek için alıyorsanız `T&` kullanın.** Çağıran kod bir değişken vermek
zorunda kalır, ki zaten istenen budur.

```cpp
void buyut(std::string& s);
```

**Kaynağını devralacaksanız `T&&` kullanın.** Bu, "bu nesneyi bana bırak, artık senin
değil" demenin dildeki karşılığıdır.

Kopyalanması pahalı bir sınıf türünü değerle geçmek, argüman bir L-Value ise kopyalama
maliyeti getirir. Yerleşik türlerde (`int`, `double`, gösterici) salt okunacak bir
parametreyi değerle geçmek doğru tercihtir; `const` referans kullanmanın genellikle bir
kazancı yoktur.
