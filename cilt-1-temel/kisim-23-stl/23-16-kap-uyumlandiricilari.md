---
cilt: "I — Temel"
kisim: "23 — STL"
baslik: "23.16 Kap uyumlandırıcıları"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 23.16 Kap uyumlandırıcıları

**`std::stack`, `std::queue` ve `std::priority_queue`, bir kabı veri elemanı olarak tutan
ve onun arayüzünü bir soyut veri yapısının arayüzüne indirgeyen sınıf şablonlarıdır
(Kısım 23.4).** `std::stack` `<stack>`, diğer ikisi `<queue>` başlık dosyasındadır.
Birinci şablon argümanı eleman türü, ikincisi altta kullanılan kabın türüdür. İkinci
argüman verilmezse `std::stack<T>` ve `std::queue<T>` bir `std::deque<T>`,
`std::priority_queue<T>` bir `std::vector<T>` kullanır. Bu uyumlandırıcıların
iteratörleri, `begin` ve `end` üye fonksiyonları yoktur; aralık tabanlı `for` ile
dolaşılamazlar, elemanları algoritmalara bir aralık olarak verilemez. Yalnızca arayüzün
izin verdiği elemanlara erişilir. Bu üç uyumlandırıcıda da `pop` sildiği elemanı
döndürmez. Boş bir uyumlandırıcıda `top`, `front`, `back` ya da `pop` çağırmak tanımsız
davranıştır.

**`std::stack`'te son eklenen eleman ilk çıkarılır: son giren ilk çıkar *(last in, first
out, LIFO)*.** Bu yüzden `std::stack` bir **yığın** *(stack)* olarak da adlandırılır.
`push` yığının tepesine eleman ekler, `emplace` elemanı tepede doğrudan oluşturur
(Kısım 23.5), `top` ile tepedeki elemana erişilir (`const` olmayan bir
`std::stack<int>`'te `int&` döndürür), `pop` tepedeki elemanı siler. Değere ihtiyaç varsa
önce `top` ile okunur. `empty` ve `size` de vardır.

```cpp
std::stack<int> s;
for (int i = 0; i < 3; ++i)
    s.push(i);

while (!s.empty()) {
    std::cout << s.top() << ' ';   // 2 1 0
    s.pop();
}
```

`top`, `push` ve `pop`, altta kullanılan kabın `back`, `push_back` ve `pop_back` üye
fonksiyonlarını çağırır; bu üç fonksiyona sahip her sıralı kap kullanılabilir.
`std::vector`, `std::list` ve `std::deque` bunlardandır. `std::stack` ve `std::queue`'nun
kurucu işlevine altta kullanılan türden bir kap verilebilir; kap, uyumlandırıcının içine
kopyalanır ya da taşınır (Kısım 13.7). Bu kurucu işlevler `explicit`'tir (Kısım 12.13);
parametreleri ikinci şablon argümanı türünden bir referanstır. Şablon argümanları
yazılmazsa ikisi de verilen kabın türünden çıkarılır (CTAD, Kısım 22.4):

```cpp
std::deque<int> d{1, 2, 3};
std::vector<int> v{1, 2, 3};

std::stack<int> s1(d);                     // geçerli: altta std::deque<int> var
std::stack<int> s2(v);                     // sentaks hatası
std::stack<int, std::vector<int>> s3(v);   // geçerli
std::stack s4(v);                          // CTAD: std::stack<int, std::vector<int>>
std::stack<int> s5 = d;                    // sentaks hatası: kurucu işlev explicit
```

**`std::queue`'da ilk eklenen eleman ilk çıkarılır: ilk giren ilk çıkar *(first in, first
out, FIFO)*.** `push` ve `emplace` sona ekler, `pop` baştaki elemanı siler; `front` ile
baştaki, `back` ile sondaki elemana erişilir. `empty` ve `size` de vardır. `front`,
`back`, `push_back` ve `pop_front` üye fonksiyonlarına sahip her sıralı kap
kullanılabilir; `std::deque` ve `std::list` bunlardandır. `std::vector`'ün `pop_front` üye
fonksiyonu olmadığı için `std::queue<int, std::vector<int>>`'te `pop` çağrısı sentaks
hatasıdır.

```cpp
std::queue<std::string> q;
q.push("ali");
q.push("ece");
q.push("can");

std::cout << q.front() << ' ' << q.back() << '\n';  // ali can
q.pop();
std::cout << q.front() << '\n';                     // ece
```

**`std::priority_queue`'da `top` ölçüte göre en büyük elemanı verir, `pop` da o elemanı
siler.** `push` ve `emplace` eleman ekler; `empty` ve `size` de vardır. Elemanlar eklenme
sırasına göre değil önceliğe göre çıkar; eşdeğer elemanların çıkış sırası
belirtilmemiştir. Üçüncü şablon argümanı ölçütün türüdür; varsayılanı `std::less<T>`'dir.
Ölçüt, `std::set`'te olduğu gibi bir katı zayıf sıralama oluşturmalıdır (Kısım 23.13).
Örneğin `std::greater<int>` verilirse `top` en küçük sayıyı verir. Ölçüt türünü şablon
argümanı olarak yazmak için ikinci şablon argümanı olan kap türü de yazılmalıdır
(aşağıdaki `enk`). Rastgele erişimli iteratörleri ve `front`, `push_back`, `pop_back` üye
fonksiyonları olan her sıralı kap kullanılabilir; `std::vector` ve `std::deque`
bunlardandır. `std::priority_queue<int>`'te `top` `const int&` döndürdüğü için tepedeki
eleman onun üzerinden değiştirilemez. Mevcut bir kaptan kurarken `std::priority_queue`'nun
kurucu işlevine önce ölçüt nesnesi, sonra kap verilir. Kap burada da kopyalanır ya da
taşınır; elemanlarının önceden sıralı olması gerekmez. Kurucu işleve bir iteratör aralığı
da verilebilir:

```cpp
std::vector<int> v{3, 1, 4, 1, 5};

std::priority_queue<int> enb(v.begin(), v.end());
std::priority_queue<int, std::vector<int>, std::greater<int>> enk(v.begin(), v.end());
std::priority_queue<int> p(std::less<int>{}, v);   // önce ölçüt, sonra kap

std::cout << enb.top() << ' ' << enk.top() << '\n';  // 5 1
enb.push(2);
while (!enb.empty()) {
    std::cout << enb.top() << ' ';                   // 5 4 3 2 1 1
    enb.pop();
}
```

Aynı türden iki `std::stack` ya da iki `std::queue` nesnesi, altta kullanılan kap ilgili
operatörü destekliyorsa `==`, `!=`, `<`, `<=`, `>`, `>=` ve `<=>` (Kısım 14.5) ile
karşılaştırılabilir; karşılaştırmanın sonucu, altta kullanılan kapların aynı operatörle
karşılaştırılmasının sonucudur. `std::priority_queue` için karşılaştırma operatörleri
yoktur.

**Bu üç uyumlandırıcıda altta kullanılan kap, `c` adlı `protected` veri elemanıdır**
(`std::priority_queue`'da ölçüt de `comp` adlı `protected` veri elemanıdır). Bunlardan
`public` kalıtımla türetilen bir sınıf `c`'ye erişebilir ve arayüze yeni fonksiyonlar
ekleyebilir (Kısım 12.3, 17.2):

```cpp
class Yigin : public std::stack<int> {
public:
    void clear() { c.clear(); }   // c: altta kullanılan std::deque<int>
};
```

`std::priority_queue`'dan türemiş bir sınıf `c`'ye doğrudan eleman ekler, siler,
elemanları değiştirir ya da `comp`'u değiştirirse `push`, `emplace` ve `pop`'un koruduğu
düzen bozulabilir. Düzen bozulursa `top` en büyük elemanı vermeyebilir ve sonraki `push`,
`emplace` ya da `pop` çağrısı tanımsız davranıştır.
