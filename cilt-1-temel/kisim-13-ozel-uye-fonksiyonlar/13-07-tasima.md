---
cilt: "I — Temel"
kisim: "13 — Özel Üye Fonksiyonlar"
baslik: "13.7 Taşıma"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 13.7 Taşıma

Kaynağı artık kullanılmayacak bir nesneden (örneğin geçici bir nesneden) kopyalamak yerine
kaynağını **devralmak** daha ucuzdur. Buna **taşıma** *(move)* denir.

```cpp
class Yazi {
    char* p;
public:
    Yazi(Yazi&& other) noexcept : p{ other.p }      // kaynağı devral
    {
        other.p = nullptr;                          // other artık kaynağı göstermez
    }
    ~Yazi() { delete[] p; }
};
```

`noexcept`, fonksiyonun hata göndermeyeceğini (Kısım 18) bildirir; taşımadaki önemi
Cilt II, Kısım 2.6'dadır.

Taşıyan fonksiyonun iki görevi vardır ve ikisi de zorunludur (taşıyan atama fonksiyonu
ayrıca hedef nesnenin eski kaynağını sızdırmaz: ya serbest bırakır ya da kaynağı
devralınmış nesneye verir): kaynağı almak, ve kaynağı devralınmış nesneyi geçerli bir
durumda, en azından **sonlandırıcı işlevi güvenle çalışabilecek** ve yeniden atanabilecek
biçimde bırakmak (Kısım 2.4.7). İkincisini ihmal ederseniz aynı belleği iki kez serbest
bırakırsınız; bu tanımsız davranıştır. İki adımı tek ifadede birleştiren `std::exchange`
Cilt II, Kısım 2.9'da anlatılır. Sınıfın öteki fonksiyonları da kaynağı devralınmış
nesneyi hesaba katmalıdır: Kısım 13.5'teki kopyalayan kurucu işlev bu sınıfa eklenecekse
`other.p`'nin boş olup olmadığına `p`'ye ilk değer verirken, yani `std::strlen`
çağrılmadan önce bakmalı, boşsa `p`'ye `nullptr` vermeli ve gövdedeki `std::strcpy`'yi
çağırmamalıdır; çünkü bu fonksiyonlara boş gösterici geçirmek tanımsız davranıştır.

Kopyalama ya da taşıma fonksiyonlarından biri çağrılacaksa (aynı türden bir PR-Value'dan
ilk değer verilirken hiçbiri çağrılmaz, Kısım 13.3), taşıyan fonksiyonlar, argüman `const`
olmayan bir R-Value olduğunda seçilir (`const` bir R-Value'da kopyalayan fonksiyon
seçilir, Kısım 13.12). Bir L-Value'yu taşıtmak istiyorsanız `std::move` ile işaretlersiniz
(Kısım 2.4.7).

**Taşıyan fonksiyon hiç bildirilmemişse kopyalayan fonksiyon çağrılır** (Kısım 13.8; tam
tablo Cilt II, Kısım 2.2). Taşıma bir iyileştirmedir; yokluğunda, doğru yazılmış bir
kopyalayan fonksiyon varsa program yanlış çalışmaz, en fazla daha yavaş çalışır
(kopyalayan fonksiyon silinmişse çağrı sentaks hatasıdır; Kısım 13.5'teki gibi sığ
kopyalıyorsa taşıma isteği de sığ kopyalar). Taşıyan fonksiyon silinmiş (`= delete`,
Kısım 13.10) olarak bildirilmişse ise çağrı sentaks hatasıdır.
