---
cilt: "I — Temel"
kisim: "18 — Exception Handling"
baslik: "18.10 `std::terminate` ve `std::set_terminate`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 18.10 `std::terminate` ve `std::set_terminate`

Bazı durumlarda dil `std::terminate`'i çağırır. Bunların bir kısmını önceki bölümlerde
gördünüz: gönderilen hata için uygun bir `catch` bloğu bulunamaması (Kısım 18.5), hata
nesnesini değerle yakalayan bir `catch` parametresine kopyalayan fonksiyonun dışına hata
çıkması (Kısım 18.3), işlenmekte olan bir hata yokken `throw;` ifadesinin çalıştırılması
(Kısım 18.7), yığın geri sarılırken yok edilen bir nesnenin sonlandırıcı işlevinin dışına
hata çıkması (Kısım 18.8), `noexcept` bir fonksiyonun dışına hata çıkması (Kısım 18.8).

`std::terminate` geri dönmez. Yaptığı iş, olağan durumda o anda geçerli olan **terminate
handler** fonksiyonunu çağırmaktır. Varsayılan *terminate handler*, sonlandırıcı işlevleri
çalıştırmadan programı sonlandıran `std::abort`'u çağırır.

`<exception>` başlığındaki `std::set_terminate`, parametresiz ve `void` döndüren bir
fonksiyonun adresini alır (Kısım 4.3), onu *terminate handler* yapar ve öncekini döndürür:

<!-- kod: cikis-sinyal -->
```cpp
#include <cstdlib>
#include <exception>
#include <iostream>
#include <stdexcept>

void son_islem()
{
    std::cerr << "yakalanmayan hata\n";
    std::abort();   // geri dönmemeli
}

int main()
{
    std::set_terminate(son_islem);
    throw std::runtime_error{"beklenmeyen durum"};   // yakalanmaz: son_islem çağrılır
}
```

Dönen değeri saklayıp daha sonra yeniden `std::set_terminate`'e verirseniz önceki
*terminate handler*'a dönersiniz; önceki varsayılan olansa bu, varsayılana dönmek
demektir. `std::set_terminate` bir hata gönderilmiş ve henüz işi bitmemişken çağrıldıysa
`std::terminate`'in hangi *terminate handler*'ı çağıracağını standart belirtmez.

Kendi *terminate handler*'ınız programı sonlandırmalıdır; geri dönerse davranış
tanımsızdır. **Uygun bir `catch` bloğu bulunamazsa yığının geri sarılıp sarılmayacağı
gerçeklemeye bağlıdır (Kısım 18.5); sarılmazsa yerel RAII nesnelerinin sonlandırıcı
işlevleri çalışmaz ve tuttukları kaynaklar bırakılmayabilir.**

> Kaynakların bırakılmasını güvenceye almak için hatayı yakalayın (örneğin `main` içinde;
> Kısım 18.7); yakalanan hatada yığın `catch` bloğuna kadar geri sarılır (Kısım 18.5).
