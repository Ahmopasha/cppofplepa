---
cilt: "II — İleri"
kisim: "7 — Concepts"
baslik: "7.1 Çözdüğü problem"
kaynak: "ders notları"
son_kontrol: "2027-01 (C++23)"
---

## 7.1 Çözdüğü problem

Kısım 4.8'de SFINAE anlatılmış, `std::enable_if` ile yazılan koşulların okunması zor
olduğu söylenmişti. Sorun ikiye ayrılır.

**Niyet gizlenir.** "Bu şablon yalnızca tamsayı türleriyle çalışır" demenin yolu şuydu:

```cpp
template<typename T, typename = std::enable_if_t<std::is_integral_v<T>>>
void func(T t);
```

Yazılan şey bir **kısıt** *(constraint)* değil, kısıt oluşturmak için kullanılan bir hile.
Fazladan, adı bile olmayan bir şablon parametresi, onun varsayılan argümanı ve dolaylı bir
tür ifadesi.

**Elenmenin nedeni adlandırılamaz.** `std::enable_if` ile yazılan koşul, şablon
argümanları yerleştirilirken oluşan bir hatanın yan etkisiyle adayı eler (Kısım 4.8).
Ortada adı konmuş bir kısıt değil, yalnızca geçersiz bir tür vardır.

C++20'nin **kavramları** *(concepts)*, kısıtı doğrudan yazılabilir ve derleyicinin
adlandırabileceği bir şey hâline getirdi.

```cpp
template<std::integral T>
void func(T t);
```

Kısıt sağlanmadığında aday, bildirimde yazılmış bir kısıt yüzünden elenir. Tanının
içeriğini standart belirtmez; ama kısıt artık bildirimin parçası olduğundan
gösterilebilir.
