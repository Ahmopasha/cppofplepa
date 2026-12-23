---
cilt: "II — İleri"
kisim: "16 — Sınıfların ve Operatörlerin İleri Araçları"
baslik: "16.8 Birden çok parametreli `operator[]`"
kaynak: "derleyen (ders notlarında yok)"
kutular: ["Standart Notu — C++23"]
son_kontrol: "2026-12 (C++23)"
---

## 16.8 Birden çok parametreli `operator[]`

C++23'ten itibaren `operator[]` istenen sayıda parametre alabilir. Çok boyutlu bir yapının
elemanına tek bir köşeli parantezle erişilir:

```cpp
class Matris {
public:
    Matris(std::size_t satir, std::size_t sutun)
        : sutun_{sutun}, veri_(satir * sutun) { }

    double& operator[](std::size_t i, std::size_t j)
    {
        return veri_[i * sutun_ + j];
    }

    const double& operator[](std::size_t i, std::size_t j) const
    {
        return veri_[i * sutun_ + j];
    }

private:
    std::size_t sutun_;
    std::vector<double> veri_;     // satırlar art arda
};

Matris m(3, 4);

m[1, 2] = 7.5;                     // m.operator[](1, 2) = 7.5
```

Parametre sayısı çağrı operatöründeki gibi serbesttir: sıfır da olabilir, parametreler
varsayılan argüman alabilir, paket de yazılabilir. Aynı sınıfta parametre sayısı farklı
birden çok `operator[]` *overload* edilebilir. Değişmeyen kural, `operator[]`'nin üye
fonksiyon olmak zorunda olmasıdır (Cilt I, Kısım 14.3).

Yerleşik `[]` birden çok argüman alma olanağını kazanmaz, tek argüman almayı sürdürür;
parantezsiz virgül C++23'ten itibaren yerleşik `[]` içinde sentaks hatasıdır
(Cilt I, Kısım 14.5). İki boyutlu bir dizinin elemanına `[]` art arda yazılarak erişilir:

```cpp
int a[3][4]{};

a[1][2] = 5;
a[1, 2] = 5;                       // sentaks hatası
```

> **Standart Notu — C++23**
> **C++23 öncesi:** `operator[]` tam olarak bir parametre alır. Çok boyutlu erişim için
> çağrı operatörü *overload* edilir (`m(1, 2)`) ya da `operator[]` satırı temsil eden bir
> vekil nesne (Kısım 1.2.7) döndürür ve `m[1][2]` yazılır. `m[1, 2]` içindeki virgül,
> virgül operatörüdür (Cilt I, Kısım 14.5).
> **C++23 ile:** `operator[]` sıfır da dahil istenen sayıda parametreyle *overload*
> edilebilir, `m[1, 2]` iki argüman geçirir.
> **Neden değişti:** `[]` dizi erişiminin alışılmış yazımıdır; tek parametre sınırı
> yüzünden kütüphaneler birbirinden farklı yazımlara başvuruyordu (P2128R6).
