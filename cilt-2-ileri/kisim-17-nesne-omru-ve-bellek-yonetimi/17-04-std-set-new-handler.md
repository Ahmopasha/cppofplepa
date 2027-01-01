---
cilt: "II — İleri"
kisim: "17 — Nesne Ömrü ve Bellek Yönetimi"
baslik: "17.4 `std::set_new_handler`"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 17.4 `std::set_new_handler`

Standart kütüphanenin hata gönderen `operator new` biçimleri bellek ayıramadığında, hata
göndermeden önce, kuruluysa bir fonksiyonu çağırır. Bu fonksiyona **new handler** denir.
Başlangıçta kurulu bir *handler* yoktur; o durumda doğrudan `std::bad_alloc` gönderilir.
`std::nothrow` ile kullanılan kütüphane biçimleri de varsayılan olarak hata gönderen
biçimleri çağırır; kurulu *handler* onlarda da devreye girer.

```cpp
#include <new>

void bellek_yetmedi()
{
    std::cerr << "bellek yetersiz\n";
    std::abort();
}

int main()
{
    std::set_new_handler(bellek_yetmedi);
}
```

Mekanizma bir **döngüdür**: ayırma başarısız olursa *handler* çağrılır, sonra ayırma
tekrar denenir.

Bu yüzden bir *handler* şu üçünden birini yapmak zorundadır: kullanılabilir bellek
sağlayıp (önceden ayrılmış bir rezervi serbest bırakmak gibi) dönmek, `std::bad_alloc` ya
da ondan türemiş bir hata göndermek, ya da programı sonlandırmak. Bu üçünden birini
yapmayan bir *handler* tanımsız davranışa yol açar.

`std::set_new_handler`, önceki *handler*'ı döndürür; geçici olarak değiştirip geri koymak
bu sayede mümkündür. `std::get_new_handler` ise kurulu *handler*'ı değiştirmeden döndürür;
kurulu *handler* yoksa boş gösterici verir.
