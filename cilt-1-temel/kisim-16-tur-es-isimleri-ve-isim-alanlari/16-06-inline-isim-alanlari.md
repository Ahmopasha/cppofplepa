---
cilt: "I — Temel"
kisim: "16 — Tür Eş İsimleri ve İsim Alanları"
baslik: "16.6 `inline` isim alanları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 16.6 `inline` isim alanları

**`inline` isim alanı** *(inline namespace)* içindeki isimler, çoğu bakımdan dıştaki isim
alanına aitmiş gibi kullanılabilir.

```cpp
namespace kutuphane {
    inline namespace v2 {
        void islev();
    }
    namespace v1 {
        void islev();
    }
}

kutuphane::islev();        // v2::islev çağrılır
kutuphane::v1::islev();    // eski sürüm hâlâ erişilebilir
```

Kullanım amacı sürümlemedir: kütüphanenin güncel sürümü varsayılan olur, eski sürüm
niteleyerek erişilebilir kalır. Uygulama kodunda nadiren gerekir.

Hangi sürümün varsayılan olacağı koşullu derlemeyle (Kısım 0.6) de seçilebilir:

```cpp
namespace hesap {
#ifdef ESKI_SURUM
    inline namespace v1 { inline int sinir() { return 100; } }
    namespace v2 { inline int sinir() { return 1000; } }
#else
    namespace v1 { inline int sinir() { return 100; } }
    inline namespace v2 { inline int sinir() { return 1000; } }
#endif
}

int s = hesap::sinir();    // ESKI_SURUM tanımlıysa v1::sinir, değilse v2::sinir
```

`ESKI_SURUM` programın çeviri birimlerinin ya hepsinde tanımlı ya da hepsinde tanımsız
olmalıdır; yoksa aynı `hesap::sinir()` çağrısı farklı dosyalarda farklı fonksiyonlara
gider.

C++20'den itibaren `inline`, iç içe isim alanlarının kısa yazımında da (Kısım 16.2)
kullanılabilir. İlk isim dışındaki her ismin önüne yazılabilir; bildirimin başına
yazılamaz:

```cpp
namespace sirket::ag::inline v3 {      // namespace sirket::ag { inline namespace v3 {
    void baglan();
}

sirket::ag::baglan();                  // v3::baglan çağrılır
```
