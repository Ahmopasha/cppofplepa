---
cilt: "II — İleri"
kisim: "6 — Kalıtımın İç Yapısı ve İleri Kullanımları"
baslik: "6.2 Sanal gönderimin devreye girmediği yerler"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 6.2 Sanal gönderimin devreye girmediği yerler

Sanal fonksiyon bildirmek, her çağrının dinamik olacağı anlamına gelmez.

**Nesnenin kendisi üzerinden yapılan çağrılarda.** Gösterici ya da referans olmayan bir
nesne değişkeninde dinamik tür statik türle aynıdır; çağrılan fonksiyon zaten statik türün
son geçersiz kılanıdır; yaygın gerçeklemede dolaylılığa da gerek kalmaz.

**Nitelenmiş çağrılarda.** `p->Base::f()` yazdığınızda sanal gönderim baypas edilir.

**Kurucu ve sonlandırıcı işlevlerin içinde.** Cilt I Kısım 17.10'daki kuralın sebebi
budur. Kurulmakta ya da yıkılmakta olan nesne üzerinden yapılan sanal çağrıda, çalışmakta
olan kurucu ya da sonlandırıcı işlevin sınıfındaki son geçersiz kılan çağrılır: taban
sınıfın kurucu işlevi çalışırken türemiş kısım daha hayata gelmemiştir, sonlandırıcısı
çalışırken de türemiş kısım yıkılmıştır; türemiş sınıftaki geçersiz kılan çağrılsaydı ilk
değer almamış ya da yıkılmış elemanları kullanabilirdi. Seçilen son geçersiz kılan saf
sanalsa çağrı tanımsız davranıştır (Cilt I, Kısım 17.10). Kurucu işlevin ilk değer verme
listesinde, bütün taban sınıflara ilk değer verilmesi tamamlanmadan (ör. taban sınıf
kurucusuna geçilen argümanda) nesnenin statik olmayan bir üye fonksiyonunu çağırmak da
tanımsız davranıştır. Yaygın gerçeklemede `vptr` kurucuların çalışma sırasına göre
kademeli olarak kurulur ve yıkılırken geri alınır.

**Değerle geçildiğinde.** Dilimlenme olduğu için ortada zaten türemiş nesne kalmaz.
