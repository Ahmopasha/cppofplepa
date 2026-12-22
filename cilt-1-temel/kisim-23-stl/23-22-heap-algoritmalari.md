---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.22 Heap algoritmaları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.22 *Heap* algoritmaları

**Bir *heap*, elemanları belirli bir düzende dizilmiş, rastgele erişimli bir aralıktır:
`a` aralığın ilk elemanını gösteren iteratör, `N` de aralığın uzunluğuysa, `0 < i < N`
olan her `i` için `a[i]` ölçüte göre `a[(i - 1) / 2]`'den büyük değildir.** Ölçüte göre
büyük, ölçüte göre sonra gelen demektir; ölçüt verilmezse `<` kullanılır. Ölçüt, Kısım
23.20'deki gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13). Bu düzen, aralığı
ilk elemanı kök olan bir **ikili ağaç** *(binary tree)* gibi görmeye dayanır: `i`
konumundaki elemanın çocukları `2 * i + 1` ve `2 * i + 2` konumlarındaki elemanlardır (bu
konumlar aralığın içindeyse) ve hiçbir çocuk ölçüte göre üstündeki elemandan büyük
değildir. Aralıkta boşluk olmadığı için ağacın son düzeyi dışındaki bütün düzeyleri
doludur. Bu tanımdan, aralık boş değilse ilk elemanın ölçüte göre aralığın en büyük
elemanı olduğu çıkar. *Heap*'in sıralı olması gerekmez: yalnızca en büyük elemanın yeri
bellidir; ölçüte göre büyükten küçüğe sıralı bir aralık ise bir *heap*'tir. Bu alt
bölümdeki algoritmalar `<algorithm>` başlık dosyasındadır ve rastgele erişimli iteratör
ister (Kısım 23.2); bu yüzden `std::list` ile kullanılamaz.

**`std::make_heap` bir aralığı *heap*'e dönüştürür; `std::is_heap` bir aralığın *heap*
olup olmadığını döndürür.** `std::make_heap` en fazla aralığın uzunluğunun üç katı kadar
karşılaştırma yapar. Standart, hangi *heap* düzeninin oluşacağını belirtmez; kesin olan
sonucun bir *heap* olması, dolayısıyla aralık boş değilse ilk elemanın en büyük eleman
olmasıdır:

```cpp
std::vector<int> v{3, 8, 1, 9, 4, 7};
std::make_heap(v.begin(), v.end());                // v.front() == 9
bool heap_mi = std::is_heap(v.begin(), v.end());   // true
```

**`std::push_heap` aralığın son elemanını, ondan önceki elemanların oluşturduğu *heap*'e
yerleştirir; `std::pop_heap` ilk elemanı aralığın sonuna taşır ve kalan elemanları yeniden
*heap* yapar.** İkisi de eleman eklemez ya da silmez; kabın boyutu değişmez. Bu yüzden
`std::push_heap`'ten önce eleman kaba eklenir, `std::pop_heap`'ten sonra da kaptan
silinir. `std::push_heap` çağrılmadan önce aralık boş olmamalı ve son eleman dışındaki
elemanlar bir *heap* olmalıdır; `std::pop_heap` çağrılmadan önce aralık boş olmayan bir
*heap* olmalıdır. Bu koşullar sağlanmazsa davranış tanımsızdır. `std::pop_heap` ilk
elemanla son elemanı takas eder ve son eleman dışındakileri yeniden *heap* yapar; çağrıdan
sonra en büyük eleman aralığın sonundadır. İkisi de en fazla aralığın uzunluğunun
logaritmasıyla orantılı sayıda karşılaştırma yapar:

```cpp
v.push_back(10);
std::push_heap(v.begin(), v.end());   // v.front() == 10

std::pop_heap(v.begin(), v.end());    // v.back() == 10, v.front() == 9
v.pop_back();                         // v yeniden 6 elemanlı bir heap
```

`std::pop_heap` ile `pop_back` çağrıları sırayla yinelenirse elemanlar büyükten küçüğe
doğru alınır:

```cpp
std::vector<int> sonuc;
while (!v.empty()) {
    std::pop_heap(v.begin(), v.end());
    sonuc.push_back(v.back());
    v.pop_back();
}   // sonuc: 9 8 7 4 3 1, v boş
```

**`std::sort_heap` bir *heap*'i ölçüte göre sıralı bir aralığa dönüştürür.** Aralık
çağrıdan önce bir *heap* olmalıdır; değilse davranış tanımsızdır. Yukarıdaki döngünün
tersine elemanlar kaptan silinmez, aralığın içinde sıralanır; `<` ile sıra küçükten
büyüğedir. Sıralanan aralık genel olarak artık bir *heap* değildir; aynı aralık yeniden
bir *heap* olarak kullanılacaksa önce `std::make_heap` çağrılır.

```cpp
std::vector<int> w{3, 8, 1, 9, 4, 7};
std::make_heap(w.begin(), w.end());
std::sort_heap(w.begin(), w.end());   // w: 1 3 4 7 8 9
```

**Bütün *heap* algoritmaları son argüman olarak bir sıralama ölçütü alabilir;
`std::push_heap`, `std::pop_heap` ve `std::sort_heap` çağrılırken aralık (`std::push_heap`
için son eleman dışındaki elemanlar) o çağrıda kullanılan ölçüte göre bir *heap*
olmalıdır, aksi hâlde davranış tanımsızdır.** `std::is_heap`'in ise böyle bir ön koşulu
yoktur; aralığın kullanılan ölçüte göre *heap* olup olmadığını sınar. *Heap* olmak bir
ölçüte göre tanımlanır: bir ölçütle kurulmuş bir *heap*, başka bir ölçüte göre *heap*
olmayabilir. `std::greater` ölçütüyle ilk eleman en küçük eleman olur:

```cpp
std::vector<std::string> ad{"kaan", "emine", "tugra"};
std::greater<std::string> ters;
std::make_heap(ad.begin(), ad.end(), ters);    // ad.front() == "emine"
ad.push_back("ali");
std::push_heap(ad.begin(), ad.end(), ters);    // ad.front() == "ali"
std::pop_heap(ad.begin(), ad.end(), ters);    // ad.back() == "ali", ad.front() == "emine"
ad.pop_back();
```

Aynı döngüde `std::pop_heap`'e `ters` verilirse isimler alfabetik sırayla alınır:

```cpp
std::vector<std::string> isimler;
while (!ad.empty()) {
    std::pop_heap(ad.begin(), ad.end(), ters);
    isimler.push_back(ad.back());
    ad.pop_back();
}   // isimler: emine kaan tugra, ad boş
```

**`std::priority_queue`'nun (Kısım 23.16) davranışı standartta bu algoritmalarla
tanımlanır.** Standart, `std::priority_queue`'nun `push` fonksiyonunu altta kullanılan
kaba `push_back` ile ekleyip `std::push_heap` çağırmak, `pop` fonksiyonunu da
`std::pop_heap` çağırıp `pop_back` ile silmek olarak tanımlar; bir kap ya da iteratör
aralığı alan kurucu işlevleri de `std::make_heap` çağırır. `std::priority_queue` *heap*
düzenini korur ama elemanlara yalnızca `top` üzerinden erişim verir. Elemanları dolaşmak
ya da sonunda bütün elemanları sıralamak gerekiyorsa kap doğrudan *heap* algoritmalarıyla
yönetilir.
