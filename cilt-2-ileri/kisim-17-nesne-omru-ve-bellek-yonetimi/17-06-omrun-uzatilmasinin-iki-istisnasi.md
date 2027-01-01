---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.6 Ömrün uzatılmasının iki istisnası"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.6 Ömrün uzatılmasının iki istisnası

Cilt I Kısım 8.3'te, bir referansa (`const T&` ya da `T&&`) bağlanan geçici nesnenin
ömrünün referans kadar uzadığı söylenmiş, en sık karşılaşılan iki istisnası kural olarak
verilmişti. Bu iki durumda geçici nesnenin ne zaman yok edildiği aşağıdadır.

**Fonksiyondan döndürülen referans için geçerli değildir.**

```cpp
const std::string& bozuk()
{
    return std::string{"gecici"};      // ömür uzamaz
}
```

Geçici nesne `return` deyimindeki tam ifadenin sonunda, fonksiyonun yerel değişkenlerinden
de önce yok edilir; çağırana bir *dangling reference* döner.

**Kurucu işlevle ilk değer alan referans veri elemanı için geçerli değildir.** Küme
parantezli bileşik tür ilk değer vermesinde ise, `new` ifadesi dışında, ömür uzar
(bkz. Kısım 16.6); aynı değerler küme parantezi yerine parantezle verilirse (C++20)
uzamaz.

```cpp
class Sarmal {
    const std::string& r;
public:
    Sarmal(const std::string& s) : r{s} { }
};

Sarmal x{std::string{"gecici"}};      // geçici nesne bu bildirimin sonunda yok olur
```

Geçici nesne, kurucu işlevin `s` parametresine bağlanır. Bir fonksiyon çağrısında referans
parametreye bağlanan geçici nesne, çağrıyı içeren tam ifadenin sonuna kadar yaşar
(C++23'te aralık tabanlı `for`'un aralık ifadesi bunun dışındadır; Cilt I Kısım 8.3);
burada bu, `x`'in bildiriminin sonudur. `r{s}` ile `r` de aynı geçici nesneye bağlanır,
ama geçici nesneyi oluşturan ifadeyle değil, `s` referansı üzerinden. **Var olan bir
referans üzerinden yapılan bağlama ömrü uzatmaz.** Bildirim bittiğinde geçici nesne yok
olur ve `x.r` bir *dangling reference* olur; onu (ör. bir üye fonksiyonda) kullanmak
tanımsız davranıştır.

Geçici nesneyi doğrudan ilk değer verme listesinde bağlamak ise sentaks hatasıdır:

```cpp
class Bozuk {
    const std::string& r;
public:
    Bozuk() : r{std::string{"gecici"}} { }    // sentaks hatası
};
```

C++14 dahil önceki standart metinleri bu bağlamaya izin veriyor ve geçici nesneyi kurucu
işlevin sonuna kadar yaşatıyordu. CWG 1696 sorununun C++17 metnine giren çözümüyle bağlama
sentaks hatası oldu; çözüm bir **kusur raporu** *(defect report)* olduğundan eski dil
kiplerine de uygulanır.

Baştaki iki istisnanın ortak yanı şudur: geçici nesne ya bir fonksiyon çağrısında referans
parametreye ya da referans döndüren bir fonksiyonun `return` deyiminde döndürülen
referansa bağlanır. Standart bu bağlamaların ömrü uzatmadığını açıkça söyler; bu iki
örnekte geçici nesne, oluşturulduğu tam ifadenin sonunda yok edilir.

> **Referans türünden veri elemanı tutmaktan kaçının.** Kaçınamıyorsanız, bağlanan
> nesnenin sınıf nesnesinden uzun yaşadığını belgeleyin. Aynı uyarı `std::string_view` ve
> `std::span` için de geçerlidir (bkz. Kısım 11.2 ve 11.3).
