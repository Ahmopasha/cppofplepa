---
cilt: "I — Temel"
kisim: "2 — Temel Kavramlar"
baslik: "2.6 Tamamlanmış ve tamamlanmamış türler"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 2.6 Tamamlanmış ve tamamlanmamış türler

Derleyici bir türün **boyutunu ve yapısını** biliyorsa o tür **tamamlanmış**
*(complete type)* bir türdür. Bir sınıfın yalnızca bildirimini gördüyse o sınıf
**tamamlanmamış** *(incomplete type)* bir türdür. (Temel türü belli olan bir `enum` ise
yalnızca bildirimiyle de tamamlanmıştır; Kısım 5.2.)

```cpp
class Myclass;         // Myclass artık tamamlanmamış bir türdür
```

Tamamlanmamış bir türle **yapabilecekleriniz**:

```cpp
Myclass* p;                    // gösterici tanımlama
Myclass& f(Myclass&);          // fonksiyon bildiriminde parametre ve geri dönüş türü
using Mc = Myclass;            // tür eş ismi
extern Myclass m;              // extern bildirim
```

Göstericiler çalışır, çünkü tamamlanmamış bir türü gösteren gösterici türünün kendisi
tamamlanmış bir türdür. Referanslar da çalışır, çünkü bir referans bildirmek, bağlanacağı
türün tanımını gerektirmez.

**Yapamayacaklarınız**:

```cpp
Myclass m;                     // nesne oluşturma
sizeof(Myclass);               // sizeof operandı yapma
class Der : public Myclass {}; // kalıtımda taban sınıf yapma
```

Tamamlanmamış tür, başlık dosyaları arasındaki bağımlılığı azaltmak için kullanılır. Kendi
yazdığınız bir sınıfın yalnızca göstericisini ya da referansını bildirecekseniz, o sınıfın
başlık dosyasını dahil etmek yerine **ileri bildirim** *(forward declaration)* yapmanız
yeterlidir; derleme süreniz kısalabilir ve bağımlılık zinciri kırılır.

İleri bildirimle çalışırken şu noktalara dikkat edin:

- **Gösterici ya da referans üzerinden bir üyeye erişen veya göstericiye `delete`
  uygulayan kod sınıfın tanımını görmelidir.** Tanım görülmeden bir üyeye erişmek sentaks
  hatasıdır. Göstericiye `delete` uygulamak ise derlenir, ama pek çok sınıfta davranış
  tanımsızdır; sınıf için yazılmış, gövdesi boş bir sonlandırıcı işlev (Kısım 12.9) bile
  buna yeter. Tanımını görmediğiniz bir sınıfın göstericisine `delete` uygulamayın.
- **Standart kütüphanenin sınıflarını kendiniz ileri bildirmeyin.** `std` isim alanına
  bildirim eklemek, standardın izin verdiği birkaç durum dışında, tanımsız davranıştır;
  ilgili başlığı dahil edin.

> Gereksiz başlık dosyası eklemekten kaçının. İleri bildirimle çözülebilecek bir
> bağımlılığı `#include` ile çözmek, projenin derleme süresini gereksiz yere uzatabilir.

`void` türü de tamamlanmamış bir türdür ve tamamlanması mümkün değildir.
