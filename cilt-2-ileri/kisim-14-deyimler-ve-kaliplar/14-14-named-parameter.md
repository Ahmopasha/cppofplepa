---
cilt: "II — İleri"
kisim: "14 — Deyimler ve Kalıplar"
baslik: "14.14 Named parameter"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 14.14 *Named parameter*

C++'ta argümanlar parametrelerle adlarına göre değil, sıralarına göre eşleşir.
`pencere_ac("Ayarlar", 800, 600, true)` çağrısında `true`'nun ne anlama geldiği,
genişlikle yüksekliğin yer değiştirip değiştirmediği fonksiyonun bildirimine bakılmadan
anlaşılmaz. *Named parameter* deyimi, argümanları çağrıda adlarıyla yazdırır. İki yaygın
yolu vardır.

### Zincirleme çağrıyla

Parametreler bir sınıfta toplanır; her biri için `*this` döndüren bir üye fonksiyon
yazılır. Üye fonksiyonların bu yolla art arda çağrılmasına *fluent API* de denir:

```cpp
class PencereAyari {
public:
    explicit PencereAyari(std::string b) : baslik_{std::move(b)} { }
    PencereAyari& genislik(int g)  { genislik_ = g; return *this; }
    PencereAyari& yukseklik(int y) { yukseklik_ = y; return *this; }
    PencereAyari& tam_ekran()      { tam_ekran_ = true; return *this; }
private:
    friend class Pencere;
    std::string baslik_;
    int genislik_ = 640;
    int yukseklik_ = 480;
    bool tam_ekran_ = false;
};

class Pencere {
public:
    explicit Pencere(const PencereAyari& a)
        : baslik{a.baslik_}, en{a.genislik_}, boy{a.yukseklik_}, tam{a.tam_ekran_} { }
private:
    std::string baslik;
    int en, boy;
    bool tam;
};

Pencere p{PencereAyari{"Ayarlar"}.yukseklik(600).tam_ekran()};
```

Zorunlu parametre kurucu işlevde istenir, ötekiler istenen sırayla yazılır ya da
varsayılan değerinde bırakılır. Zincirin sonunda elde edilen referans geçici nesneyi
gösterir; ifade bitince geçici yok olduğundan bu referansı saklamayın.

### Belirteçli ilk değer vermeyle

C++20'den itibaren parametreleri bir bileşik türde toplamak yeter. **Belirteçli ilk değer
vermede** *(designated initialization)* küme parantezinin içine elemanların adları
başlarında noktayla yazılır (Kısım 16.6):

```cpp
struct PencereAyari {
    std::string baslik;
    int genislik = 640;
    int yukseklik = 480;
    bool tam_ekran = false;
};

void pencere_ac(const PencereAyari& a);

void ornek()
{
    pencere_ac({.baslik = "Ayarlar", .yukseklik = 600, .tam_ekran = true});
    pencere_ac({.tam_ekran = true, .yukseklik = 600});      // sentaks hatası: sıra ters
}
```

Yazılmayan eleman, varsa sınıf içindeki ilk değerini alır, yoksa boş `{}` ile ilk değer
alır; sınıf içinde ilk değeri olmayan referans türünden bir eleman ise yazılmak
zorundadır, yoksa kod derlenmez. Bu yol daha kısadır, ama adlar bildirim sırasıyla
yazılmalıdır ve `baslik` yazılmasa da kod derlenir, başlık boş kalır. Zorunlu parametre,
sıra serbestliği ya da değerlerin denetlenmesi gerekiyorsa ilk yol seçilir. Yalnızca aynı
türden argümanların karışması önlenmek isteniyorsa *strong type* kullanmak yeterli
olabilir (Kısım 14.10).
