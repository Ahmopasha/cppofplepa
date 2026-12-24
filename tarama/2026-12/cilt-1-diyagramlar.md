# Diyagramlar, Cilt I — doğrulama (Aralık 2026)

Aşama 4'te Cilt I'e eklenen iki şeklin kaynakları ve test kodları. Bölüm adları C++20
(N4861) metnindendir.

| Şekil | Yer | Kaynak |
|---|---|---|
| `vector-buyumesi.svg` | 23.8 | [vector.capacity]/1 (`capacity()`'nin anlamı) ve /7 (yeniden yer ayırma iteratörleri geçersiz kılar); [vector.modifiers]/1 (yeni eleman sayısı eski kapasiteyi aşarsa yeniden yer ayrılır) |
| `shared-ptr-kontrol-blogu.svg` | 25.3 | [util.smartptr.shared.obs] (`use_count`); [util.smartptr.shared.create]/7 (en çok bir bellek ayırması önerilir) |

Kapasitenin kaça çıkacağını standart belirlemez; şekildeki 4 ve 8 varsayımdır ve metin bunu
söyler. Kontrol bloğunun düzeni için de aynısı geçerlidir. Test, sayılardan bağımsız olan
kuralları sınar.

```cpp
#include <cstdint>
#include <memory>
#include <vector>

struct Nesne { explicit Nesne(int) { } };

int main()
{
    std::vector<int> v{10, 20, 30, 40};
    const auto eski_kapasite = v.capacity();
    const auto eski_adres = reinterpret_cast<std::uintptr_t>(v.data());
    v.push_back(50);
    bool ok = eski_kapasite >= 4 && v.capacity() >= v.size() && v.size() == 5;
    if (v.size() <= eski_kapasite)      // yer yetti: elemanlar yerinde kalır
        ok = ok && reinterpret_cast<std::uintptr_t>(v.data()) == eski_adres;

    auto p = std::make_shared<Nesne>(10);
    auto q = p;
    ok = ok && p.use_count() == 2 && q.use_count() == 2 && p.get() == q.get();

    return ok ? 0 : 1;
}
```
