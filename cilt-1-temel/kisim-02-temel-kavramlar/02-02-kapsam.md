---
cilt: "I — Temel"
kisim: "2 — Temel Kavramlar"
baslik: "2.2 Kapsam"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
kutular: ["Standart Notu — C++17"]
---

## 2.2 Kapsam

**Kapsam** *(scope)*, bir ismin görünür olduğu program bölgesidir.

C dilinde dört kapsam vardır: dosya, blok, fonksiyon ve fonksiyon prototip kapsamı. C++
sınıflar, isim alanları, numaralandırmalar ve şablonlarla birlikte bunu genişletir.
Başlıca kapsamlar:

| Kapsam | Nerede |
|----------------------------|-----------------------------------------------------------|
| İsim alanı kapsamı | `namespace` bloğu içinde ve bütün blokların dışında, yani **global isim alanında** *(global namespace)* (Kısım 16) |
| Sınıf kapsamı | Sınıf bloğu içinde ve sınıf dışında yazılan üye tanımlarının, üyenin adından (`Myclass::f`) sonraki bölümünde (Kısım 12) |
| Numaralandırma kapsamı | `enum` bloğu içinde; `enum class` olmayan bir `enum`'un numaralandırıcıları dıştaki kapsamda da görünür (Kısım 5) |
| Blok kapsamı | Süslü parantezler arasında; `if`, `switch`, `while` ve `for` başlığında bildirilen isimler için deyimin sonuna kadar |
| Fonksiyon parametre kapsamı | Parametrenin bildirildiği yerden fonksiyon bildiriminin, tanımda ise gövdenin sonuna kadar |
| Şablon parametre kapsamı | Şablon parametre listesinde; şablon bildiriminin ya da tanımının sonuna kadar (Kısım 22) |

Etiketler (`goto` hedefleri) ise fonksiyonun bütün gövdesinde geçerlidir.

İç kapsamda dıştakiyle aynı isim bildirilirse, dıştaki isim **gölgelenir**
*(name hiding; shadowing da denir)*. **Ancak bir parametreyi fonksiyon gövdesinin en dış
bloğunda yeniden bildirmek gölgeleme değil, sentaks hatasıdır.** **`if`, `switch`, `while`
ya da `for` başlığında bildirilen bir ismi denetlenen deyimin en dış bloğunda, `catch`
parametresinin ismini `catch` bloğunun en dış bloğunda (Kısım 18.2) yeniden bildirmek de
sentaks hatasıdır.** Şablon parametreleri ise kendi kapsamlarındaki hiçbir iç kapsamda
yeniden bildirilemez (Kısım 22). Gölgelenen global bir isme `::x`, bir isim alanı üyesine
isim alanının adıyla (`N::x`) erişilebilir; gölgelenen yerel bir değişkene ise iç
kapsamda kendi adıyla erişilemez:

```cpp
int x = 10;          // global

int main()
{
    int x = 20;      // globali gölgeler
    std::cout << x;      // 20
    std::cout << ::x;    // 10
}
```

### İlk değer vermeli `if` ve `switch`

Bir değişken yalnızca bir `if` ya da `switch` deyiminde kullanılıyorsa, onu deyimden önce
bildirmek ismi deyimden sonraki kodda da görünür bırakır: isim, ihtiyaç duyulan kapsamın
dışına taşar. Koşul değişkenin kendisi değilse, C++17 öncesinde bunu önlemenin yaygın
yolu, bildirimi ve deyimi fazladan bir bloğa almaktı:

```cpp
std::string s{"merhaba dunya"};
{
    auto idx = s.find('a');   // bulunamazsa std::string::npos döndürür (Kısım 20.3)
    if (idx != std::string::npos)
        s[idx] = '@';
}
// idx burada görünmez
```

C++17 ile `if` ve `switch` başlığına, koşuldan önce noktalı virgülle biten bir
**başlangıç deyimi** *(init-statement)* yazılabilir:

```cpp
std::string s{"merhaba dunya"};
if (auto idx = s.find('a'); idx == std::string::npos)
    std::cout << "bulunamadi\n";
else
    s[idx] = '@';

switch (auto n = s.size(); n % 3) {
case 0:  std::cout << "uce bolunur\n"; break;
default: std::cout << n << '\n';
}
// idx ve n burada görünmez
```

Standart bu biçimi, başlangıç deyimini ve ardından gelen deyimi bir bloğa almakla tek
bir farkla eşdeğer tanımlar: `if (bildirim; koşul) ...` yazımı
`{ bildirim; if (koşul) ... }` gibi davranır; `switch` için de aynısı geçerlidir. Bu
yüzden başlangıç deyiminde bildirilen isim `else` dalında da görünür, deyim bitince
kapsamdan çıkar. Tek fark şu: fazladan blokta aynı ismi koşulda ya da iç blokta
yeniden bildirmek gölgeleme olurdu; başlangıç deyiminde bildirilen isim ise koşulda
ve, başlıkta bildirilen her isim gibi, denetlenen deyimin en dış bloğunda (`if` için
`else` dalının en dış bloğu da dahil) yeniden bildirilemez.

> **Standart Notu — C++17**
> **C++17 öncesi:** Yalnızca bir `if` ya da `switch` deyiminde kullanılan ve koşulda
> doğrudan sınanmayan değişken genellikle ya deyimden önce bildirilip dıştaki kapsamda
> bırakılır ya da deyimle birlikte fazladan bir bloğa alınırdı.
> **C++17 ile:** Değişken, deyimin başlığındaki başlangıç deyiminde bildirilebilir.
> **Neden değişti:** Sık yazılan kalıpları basitleştirmek ve isimlerin kapsamını dar
> tutmak için; fazladan blok kırılgandır, kod yeniden düzenlenirken kaybolabilir
> (P0305R1).

Başlangıç deyimini, C++17 öncesinde de geçerli olan koşulda bildirimle
karıştırmayın. `if (int x = foo())` yazımında koşulun kendisi bir bildirimdir ve sınanan,
`x`'in `bool`'a dönüştürülmüş değeridir; `switch`'te ise `x`'in kendi değeri kullanılır.
Başlangıç deyimi koşuldan ayrıdır: değişkeni bildirdikten sonra koşul olarak ayrı bir
ifade yazmanıza olanak verir (yukarıda `idx == std::string::npos`).
