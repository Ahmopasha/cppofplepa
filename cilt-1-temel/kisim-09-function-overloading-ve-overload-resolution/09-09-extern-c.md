---
cilt: "I — Temel"
kisim: "9 — Function Overloading ve Overload Resolution"
baslik: "9.9 `extern \"C\"`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 9.9 `extern "C"`

Standart, isimlerin bağlayıcıya nasıl aktarılacağını söylemez; bunun yerine dil
bağlantısını (Kısım 1.10) tanımlar. Gerçeklemeler, *overload* edilmiş fonksiyonları
bağlayıcıda ayırt edebilmek için C++ fonksiyon isimlerini genellikle imzayla birlikte
kodlar; buna *name mangling* denir. C'de *function overloading* olmadığı için böyle bir
kodlamaya gerek yoktur.

C ile yazılmış bir kütüphanenin fonksiyonları C++ tarafında C dil bağlantısıyla
bildirilmelidir (Kısım 1.10). Gerçeklemelerde bu, ismin C++ usulü kodlanmamasını, böylece
C tarafında derlenmiş fonksiyonun ismiyle eşleşmesini sağlar. Bunun için bildirimin önüne
`extern "C"` yazılır; `extern "C" { … }` biçimiyle birden fazla fonksiyon birlikte C dil
bağlantısıyla bildirilir:

<!-- kod: atla -->
```cpp
extern "C" void c_islevi(int);

extern "C" {
    void c_ac(int);
    void c_kapat();
}
```

Belli bir isimde C dil bağlantılı en fazla bir fonksiyon olabilir; bu yüzden iki
`extern "C"` fonksiyon birbirini *overload* edemez. Aynı isimde C++ dil bağlantılı
*overload*'lar ise bildirilebilir: `extern "C" void f(int);` ile `void f(double);` bir
arada bulunabilir.

Bir başlık dosyasını hem C hem C++ kaynak dosyaları dahil edecekse `extern "C"` satırları
koşullu derlemeyle (Kısım 0.6) yalnızca C++'a gösterilir, çünkü C'de böyle bir yazım
yoktur:

<!-- kod: c -->
```cpp
#ifdef __cplusplus
extern "C" {
#endif

int kare(int x);

#ifdef __cplusplus
}
#endif
```

C++ derlemesinde `kare`, `extern "C" { }` içinde bildirilmiş olur. C derlemesinde geriye
yalnızca `int kare(int x);` kalır.
