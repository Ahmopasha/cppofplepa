---
cilt: "I — Temel"
kisim: "26 — Giriş–Çıkış Akımları"
baslik: "26.9 Biçimsiz giriş–çıkış"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 26.9 Biçimsiz giriş–çıkış

**Biçimsiz** *(unformatted)* **işlemler veriyi metne çevirmez, metinden çözmez;
karakterlerle doğrudan çalışır.** `>>` varsayılan olarak baştaki boşluk karakterlerini
atlar; biçimsiz okuma işlemleri bu atlamayı kendiliğinden yapmaz. Kısım 26.2'deki
`std::getline` ve `ignore` da biçimsiz işlemlerdir.

**Karakter karakter okumak için `get`, yazmak için `put` üye fonksiyonu kullanılır.**
`get(c)` sıradaki karakteri, boşluk karakteri ya da satır sonu da olsa, `c`'ye atar ve
akımı döndürür; okunacak karakter kalmamışsa `failbit` ve `eofbit` kurulur. Bu yüzden
okuma döngüsü `>>` ile okumadaki gibi kurulur (Kısım 26.3). `put(c)` bir karakter yazar ve
akımı döndürür:

```cpp
std::istringstream giris{"a b\nc"};
char c;

while (giris.get(c))
    std::cout.put(c);      // a b, alt satırda c: boşluk ve satır sonu korunur
```

Aynı döngü `giris >> c` ile kurulsaydı boşluk ve satır sonu atlanır, `abc` yazılırdı.

**Argümansız `get()` okuduğu karakteri `int` olarak döndürür; karakter kalmamışsa `EOF`
döndürür.** `EOF`, `<cstdio>` başlık dosyasında tanımlı bir makrodur; değeri, okunabilecek
hiçbir karakterin `get()` tarafından döndürülen değerine eşit değildir. `char` türünün her
değeri bir karakter olabileceği için dönüş değeri `char`'a alınırsa `EOF` bir karakterle
karışabilir ya da hiç yakalanamaz. Bu yüzden dönüş değeri `char` türünden bir değişkene
değil, `int` türünden bir değişkene alınıp `EOF` ile karşılaştırılır:

```cpp
std::istringstream giris{"xyz"};
int k;

while ((k = giris.get()) != EOF)
    std::cout.put(static_cast<char>(k));   // xyz
```

**`write` ve `read` belirli sayıda karakteri bir diziden akıma ya da akımdan bir diziye
aktarır.** `write(p, n)`, `p` adresinden başlayan `n` karakteri yazar (`char` bir bayttır;
bu yüzden `sizeof` ile bulunan bayt sayısı doğrudan karakter sayısı olarak verilir).
`read(p, n)`, `n` karakter okuyup `p` adresinden başlayarak saklar; girdi `n` karakter
okunmadan biterse `failbit` ve `eofbit`'i kurar. İkisi de akımı döndürür. Aynı akımda son
çağrılan biçimsiz okuma üye fonksiyonunun (`get`, `read`, `ignore` gibi) kaç karakter
okuduğunu `gcount()` verir; `std::getline` bu değeri değiştirmez. Parça parça okuyan bir
`while (giris.read(...))` döngüsü, son parça eksik kaldığında o parçayı işlemez; döngüden
sonra `gcount()` denetlenir.

**Bir nesnenin bellekteki baytlarını olduğu gibi yazıp geri okumak için `write` ve `read`
kullanılır; dosya bu iş için ikili kipte** *(binary mode)* **açılır (`std::ios::binary`,
Kısım 26.5).** Bu yol `int`, `double` gibi aritmetik türler ve bunların dizileri için
geçerlidir; `std::string`, `std::vector` gibi kaynak yöneten türlerde bu yol kullanılmaz:
bu nesnelerin baytlarının üzerine yazmanın sonucunu standart tanımlamaz (tanımsız
davranış). `std::ios::binary` verilmezse dosya **metin kipinde** *(text mode)* açılır; bu
kipte sistem, biçimsiz işlemlerde de, metni kendi kurallarına uydurmak için okuma ve yazma
sırasında karakter ekleyebilir, değiştirebilir ya da silebilir; ikili kipte aynı
gerçeklemede yazılan karakterler aynen geri okunur (standart, dosyanın sonuna gerçeklemeye
bağlı sayıda sıfır değerli karakter eklenmesine izin verir; aşağıdaki sonuçlar böyle bir
ekleme yapılmadığında geçerlidir). Nesnenin adresi yazarken `const char*`'a, okurken
`char*`'a `reinterpret_cast` ile dönüştürülür; bir nesneye `char` üzerinden erişmek Kısım
10.4'teki istisnalardandır. Böyle bir dosyanın biçimi (ör. `int`'in kaç bayt olduğu ve
baytların sırası; Cilt II, Kısım 11.8) gerçeklemeye bağlıdır; dosya başka bir
gerçeklemeyle derlenmiş bir programda aynı değerleri vermeyebilir:

```cpp
int asal[]{2, 3, 5, 7, 11};
{
    std::ofstream cikis{"asal.dat", std::ios::binary};
    for (int x : asal)
        cikis.write(reinterpret_cast<const char*>(&x), sizeof x);
}   // cikis burada kapanır (Kısım 26.5)

std::ifstream giris{"asal.dat", std::ios::binary};
int x;
while (giris.read(reinterpret_cast<char*>(&x), sizeof x))
    std::cout << x << ' ';     // 2 3 5 7 11
```

**Okuma konumu `seekg`, yazma konumu `seekp` ile değiştirilir.** `seekg(uzaklık, yön)`
biçiminde yön `std::ios::beg` (baştan), `std::ios::cur` (o anki konumdan) ya da
`std::ios::end` (sondan) olabilir; metin kipinde açılmış bir dosyada karakter sayarak (ör.
`sizeof` ile) hesaplanmış bir uzaklık kullanılmaz; bu iş için dosya ikili kipte açılır ve
uzaklık baştan ya da o anki konumdan verilir; `seekg(0, std::ios::beg)` akımı başa alır. O
anki konumu `tellg` ve `tellp` verir. `seekg` önce `eofbit`'i temizler, ama akım başarısız
durumdaysa (`failbit` ya da `badbit` kuruluysa) konumu değiştirmez; yukarıdaki döngü
`failbit`'i kurarak bittiği için önce `clear()` çağrılır. Aşağıda dosyanın tamamı,
dosyadakinden çok `int` alabilen bir diziye okunuyor; `read` dosya bitince durur ve
`gcount()` okunan karakter sayısını verir; son üç satır üçüncü öğeye (indis 2) konumlanıp
tek bir `int` okur:

```cpp
giris.clear();                  // durumu sıfırla (Kısım 26.3)
giris.seekg(0, std::ios::beg);  // dosyanın başına dön
int dizi[8]{};
giris.read(reinterpret_cast<char*>(dizi), sizeof dizi);  // failbit ve eofbit kurulur
auto adet = giris.gcount() / sizeof(int);                // 5
giris.clear();
giris.seekg(2 * sizeof(int), std::ios::beg);
giris.read(reinterpret_cast<char*>(&x), sizeof x);  // x == 5
```
