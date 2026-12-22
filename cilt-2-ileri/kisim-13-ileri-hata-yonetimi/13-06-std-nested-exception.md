---
cilt: "II — İleri"
kisim: "13 — İleri Hata Yönetimi"
baslik: "13.6 `std::nested_exception`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++23)"
---

## 13.6 `std::nested_exception`

Alt katmandan gelen hatayı üst katmanın diline çevirmek (Cilt I, Kısım 18.7) asıl sebebi
kaybettirir: yeni hata nesnesi, eskisi hakkında bir şey bilmez. Mesajları birleştirmek
yazıyı korur, ama eski hatanın türü yine kaybolur. C++11'de gelen *nested exception*
araçları (`<exception>`), **yakalanan hatayı yeni hatanın içinde saklar.**

```cpp
void baglan()
{
    throw std::runtime_error{"sunucu yanıt vermiyor"};
}

void verileri_al()
{
    try {
        baglan();
    }
    catch (...) {
        std::throw_with_nested(std::runtime_error{"veriler alınamadı"});
    }
}

void rapor_hazirla()
{
    try {
        verileri_al();
    }
    catch (...) {
        std::throw_with_nested(std::logic_error{"rapor hazırlanamadı"});
    }
}

void yazdir(const std::exception& ex)
{
    std::cout << ex.what() << '\n';
    try {
        std::rethrow_if_nested(ex);       // içteki hata varsa onu gönderir
    }
    catch (const std::exception& icteki) {
        yazdir(icteki);
    }
    catch (...) {
        std::cout << "bilinmeyen hata\n";
    }
}

int main()
{
    try {
        rapor_hazirla();
    }
    catch (const std::exception& ex) {
        yazdir(ex);
    }
}
```

Program dıştan içe üç satır yazar: `rapor hazırlanamadı`, `veriler alınamadı`, `sunucu
yanıt vermiyor`.

**`std::throw_with_nested`**, türü belirtilmemiş bir hata nesnesi gönderir. Bu tür hem
verilen hatanın sınıfından hem `std::nested_exception`'dan `public` kalıtımla türer.
Birinci taban sayesinde hata, `catch (const std::logic_error&)` gibi bir blokla her
zamanki gibi yakalanır; ikincisi, kurulurken işlenmekte olan hatayı
`std::current_exception` ile saklar (Kısım 13.4).

**`std::rethrow_if_nested`**, argümanın statik türü çok biçimli bir sınıfsa ve dinamik
türü `std::nested_exception`'dan türüyorsa saklanan hatayı yeniden gönderir, öteki
durumlarda hiçbir şey yapmaz. `yazdir` fonksiyonunun kendini çağırması bu yüzden en
içteki hatada biter. Kaç hatanın iç içe olduğu önceden bilinmediği için iç içe `try`
blokları yazmak yerine fonksiyon kendini çağırır. Statik tür koşulunu
`std::exception`'dan türeyen hata sınıfları sağlar; sanal fonksiyonu olmayan bir hata
sınıfıyla yakalanan nesnede ise içteki hata gönderilmez.

İki noktaya dikkat edin:

- `std::throw_with_nested` bir hata işlenirken çağrılmalıdır. İşlenmekte olan bir hata
  yoksa saklanacak bir şey de yoktur; böyle bir nesneyle çağrılan
  `std::rethrow_if_nested`, `std::terminate`'i çağırır.
- Verilen hatanın türü bir sınıf değilse ya da `final` ise ondan türetilemez; hata
  olduğu gibi gönderilir ve içteki hata kaybolur.
