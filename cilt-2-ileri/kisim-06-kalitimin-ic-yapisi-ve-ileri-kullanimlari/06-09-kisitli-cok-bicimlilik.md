---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.9 Kısıtlı çok biçimlilik"
kaynak: "ders notları"
son_kontrol: "2026-11 (C++23)"
---

## 6.9 Kısıtlı çok biçimlilik

Sanal fonksiyonların bir kısmının yalnızca hiyerarşi içinden çağrılabilmesini
isteyebilirsiniz. Erişim belirleyicisini `protected` yaparak arayüzü dışarıya kapatır,
hiyerarşiye açık bırakırsınız. Sınırı şudur: türemiş sınıf, taban sınıfın statik olmayan
`protected` üyesine bir nesne ifadesi üzerinden erişirken ifadenin statik türü kendi
sınıfı (ya da ondan türeyen bir sınıf) olmalıdır; ifadenin türü taban sınıfsa, ardındaki
nesne kendisi olsa bile erişim sentaks hatasıdır.
