# Karar ve başvuru tabloları — doğrulama (Aralık 2026)

Aşama 4'te eklenen dört tablonun kaynakları ve test kodları. Metin hakem panelinden geçti
(`2026-12-24_karar-tablolari`, 5 tur). Bölüm adları C++20 (N4861)
metnindendir; geçersizleşme kuralları C++23 (N4950) metniyle karşılaştırıldı, fark yok.

## Cilt I 23.6 — iteratör geçersizleşmesi

| Satır | Kaynak |
|---|---|
| `std::vector` | [vector.capacity]/7, [vector.modifiers]/1 (ekleme) ve /3 (silme) |
| `std::deque` | [deque.modifiers]/1 (ekleme) ve /4 (silme) |
| `std::list` | [list.modifiers]/1 (ekleme) ve /3 (silme) |
| `std::forward_list` | [forwardlist.modifiers]/1 |
| `std::set`, `std::map` ve `multi` sürümleri | [associative.reqmts]/9 |
| Sırasız birleşik kaplar | [unord.req]/9 (kovaların yeniden düzenlenmesi), /14 ve /15 |
| `std::string` | [string.require]/4 |

Geçersizleşen bir iteratörü kullanmak tanımsız davranış olduğu için test yalnızca geçerli
kalması gerekenleri sınar; "geçersiz kılar" hücrelerinin dayanağı standart metnidir.

```cpp
#include <deque>
#include <forward_list>
#include <iterator>
#include <list>
#include <map>
#include <unordered_map>
#include <vector>

int main()
{
    bool ok = true;

    std::vector<int> v;
    v.reserve(10);
    v = {1, 2, 3, 4};
    auto vi = v.begin();
    int& vr = v[0];
    v.insert(v.begin() + 2, 9);              // yeniden yer ayrılmaz
    v.erase(v.begin() + 1);
    ok = ok && *vi == 1 && &vr == &v[0];     // işlem yapılan konumdan öncekiler geçerli

    std::deque<int> d{1, 2, 3, 4};
    int& dr = d[1];
    d.push_front(0);
    d.push_back(5);
    ok = ok && dr == 2 && &dr == &d[2];      // uçlara ekleme: referans geçerli
    auto di = d.begin() + 2;
    d.pop_front();                           // ilk eleman silindi, son eleman silinmedi
    auto ds = d.end();
    d.pop_front();
    ok = ok && *di == 2 && di == d.begin() && ds == d.end();
    d.pop_back();
    ok = ok && *di == 2 && &dr == &*di;      // son eleman silindi: ötekiler geçerli

    std::list<int> l{1, 2, 3};
    auto li = std::next(l.begin());
    auto ls = l.end();
    l.insert(li, 9);
    l.erase(l.begin());
    ok = ok && *li == 2 && ls == l.end();

    std::forward_list<int> f{1, 2, 3};
    auto fi = std::next(f.begin());
    f.insert_after(f.begin(), 9);
    f.erase_after(fi);
    ok = ok && *fi == 2 && std::next(fi) == f.end();

    std::map<int, int> m{{1, 10}, {2, 20}, {3, 30}};
    auto mi = m.find(2);
    auto ms = m.end();
    m.insert({0, 0});
    m.erase(1);
    ok = ok && mi->second == 20 && ms == m.end();

    std::unordered_map<int, int> u{{1, 10}, {2, 20}};
    int& ur = u.at(1);
    for (int i = 3; i < 1000; ++i)
        u[i] = i;                            // kovalar yeniden düzenlenir
    ok = ok && &ur == &u.at(1) && ur == 10;  // referans geçerli
    auto ui = u.find(1);
    u.erase(2);
    ok = ok && ui->second == 10;

    return ok ? 0 : 1;
}
```

## Cilt I 23.8 — `assign` ve `=` sonrasında iteratörler

- `assign` elemanları gösteren bütün iteratörleri, göstericileri ve referansları geçersiz
  kılar; `std::vector` ve `std::deque`'te `end()` de geçersizleşir: [sequence.reqmts],
  Tablo 77 (`a.assign(i,j)`, `a.assign(n,t)`). `std::forward_list` için
  [forwardlist.overview]/2 aynı tabloya gönderir. `std::array`'in `assign`'ı yoktur.
- `=` için standart böyle bir hüküm vermez, ama taşıyarak ve listeden atamada eski
  elemanlar "either assigned to or destroyed" ([container.requirements.general], Tablo 73;
  [sequence.reqmts], Tablo 77); kopyalayarak atamada yeniden yer ayrılabilir. Bu yüzden
  kitapta kural değil, öğüt olarak yazılır.

## Cilt I 23.4 — hangi kabı seçmeli

| Satır | Kaynak |
|---|---|
| Varsayılan `std::vector`; `std::array`, `std::list`, `std::deque` | [sequence.reqmts]/2 (not) |
| Uçlarda sabit zaman | [deque.modifiers]/3, [deque.overview]/1 |
| `std::forward_list` yalnızca eldeki konumdan sonrasına ekler ve oradan siler | [forwardlist.modifiers]; kitapta 23.12 |
| Karma fonksiyonu koşulu | [unord.hash]/4: karma fonksiyonu tanımlı olmayan türde `std::hash` öndeğerle kurulamaz |
| Sıralı dolaşma, yinelenen anahtar | [associative.reqmts]/2, /4, /11 |
| Sırasız kaplar | [unord.req]/1, /6 |
| Uyumlandırıcılar | [stack.defn], [queue.defn], [priority.queue]/1 |

```cpp
#include <algorithm>
#include <functional>
#include <map>
#include <queue>
#include <set>
#include <stack>
#include <type_traits>
#include <unordered_set>

template <typename K>
concept Dolasilabilir = requires(K k) { k.begin(); };

static_assert(Dolasilabilir<std::set<int>>);
static_assert(!Dolasilabilir<std::stack<int>>);
static_assert(!Dolasilabilir<std::queue<int>>);
static_assert(!Dolasilabilir<std::priority_queue<int>>);

struct Nokta {
    int x;
    bool operator<(const Nokta& diger) const { return x < diger.x; }
};
static_assert(!std::is_default_constructible_v<std::hash<Nokta>>);    // karma fonksiyonu yok

int main()
{
    std::stack<int> s;
    std::queue<int> q;
    std::priority_queue<int> p;
    std::multiset<int> ms;
    std::unordered_multiset<int> us;
    std::set<Nokta> noktalar{{2}, {1}};      // karma fonksiyonu gerekmez
    std::multimap<int, char> mm{{2, 'b'}, {1, 'a'}, {2, 'c'}};
    for (int i : {2, 3, 1, 2}) {
        s.push(i);
        q.push(i);
        p.push(i);
        ms.insert(i);
        us.insert(i);
    }
    s.pop();                                 // son eklenen 2 çıktı
    p.pop();                                 // en büyük 3 çıktı
    bool ok = s.top() == 1 && q.front() == 2 && p.top() == 2
           && ms.count(2) == 2 && us.count(2) == 2 && mm.count(2) == 2
           && std::is_sorted(ms.begin(), ms.end()) && mm.begin()->first == 1
           && noktalar.begin()->x == 1;
    return ok ? 0 : 1;
}
```

## Cilt I 8.7 — değer mi, referans mı, gösterici mi

| Satır | Kaynak |
|---|---|
| `const T&`, `T&`, `T&&` | [dcl.init.ref]/5; kitapta 2.4.5, 2.4.6 ve 8.5 |
| `T*`, `const T*` | [conv.ptr]/1 (boş gösterici); kitapta 8.7 |
| `std::unique_ptr<T>` | [unique.ptr]/1, /5 (sahiplik devri); kitapta 25.2, Cilt II 14.9 |
| `std::shared_ptr<T>` | [util.smartptr.shared]/1 (paylaşılan sahiplik); kitapta 25.3 |

```cpp
#include <memory>
#include <string>
#include <utility>

void oku(const std::string&) { }
void degistir(std::string& s) { s += "!"; }
void devral(std::string&&) { }
bool belki_oku(const std::string* p) { return p != nullptr; }
bool kopyalanamayani_oku(const std::unique_ptr<std::string>& p) { return p != nullptr; }
void sahiplen(std::unique_ptr<std::string>) { }
long paylas(std::shared_ptr<std::string> p) { return p.use_count(); }

void hatalar()
{
    std::string s;
    auto u = std::make_unique<std::string>("a");
    degistir(std::string{"gecici"});    // sentaks hatası: T& R-Value'ya bağlanamaz
    devral(s);                          // sentaks hatası: T&& L-Value'ya bağlanamaz
    sahiplen(u);                        // sentaks hatası: std::unique_ptr kopyalanamaz
}

int main()
{
    std::string s{"a"};
    oku(s);
    oku("gecici");
    degistir(s);
    bool ok = s == "a!" && belki_oku(&s) && !belki_oku(nullptr);
    devral(std::move(s));

    auto u = std::make_unique<std::string>("b");
    oku(*u);                            // sahiplik değişmez
    degistir(*u);
    ok = ok && kopyalanamayani_oku(u) && *u == "b!";
    sahiplen(std::move(u));
    ok = ok && u == nullptr;            // sahiplik devredildi

    auto p = std::make_shared<std::string>("c");
    ok = ok && paylas(p) == 2;          // çağrı sırasında iki sahip
    ok = ok && p.use_count() == 1;
    return ok ? 0 : 1;
}
```

## Cilt I 4.2 — kalıpların özeti

Kaynak: [dcl.type.auto.deduct]/4, [temp.deduct.call]/2 ve /3.

```cpp
#include <type_traits>

void kaliplar()
{
    int a = 10;
    const int ca = 20;
    int d[5]{};

    auto a1 = a;    auto& a2 = a;    const auto& a3 = a;    auto&& a4 = a;
    auto c1 = ca;   auto& c2 = ca;   const auto& c3 = ca;   auto&& c4 = ca;
    auto r1 = 10;                    const auto& r3 = 10;   auto&& r4 = 10;
    auto d1 = d;    auto& d2 = d;    const auto& d3 = d;    auto&& d4 = d;
    int& r = a;
    auto f1 = r;    auto& f2 = r;    const auto& f3 = r;    auto&& f4 = r;
    auto& r2 = 10;                      // sentaks hatası: int& R-Value'ya bağlanamaz

    static_assert(std::is_same_v<decltype(a1), int>);
    static_assert(std::is_same_v<decltype(a2), int&>);
    static_assert(std::is_same_v<decltype(a3), const int&>);
    static_assert(std::is_same_v<decltype(a4), int&>);
    static_assert(std::is_same_v<decltype(c1), int>);
    static_assert(std::is_same_v<decltype(c2), const int&>);
    static_assert(std::is_same_v<decltype(c3), const int&>);
    static_assert(std::is_same_v<decltype(c4), const int&>);
    static_assert(std::is_same_v<decltype(r1), int>);
    static_assert(std::is_same_v<decltype(r3), const int&>);
    static_assert(std::is_same_v<decltype(r4), int&&>);
    static_assert(std::is_same_v<decltype(d1), int*>);
    static_assert(std::is_same_v<decltype(d2), int(&)[5]>);
    static_assert(std::is_same_v<decltype(d3), const int(&)[5]>);
    static_assert(std::is_same_v<decltype(d4), int(&)[5]>);
    static_assert(std::is_same_v<decltype(f1), int>);
    static_assert(std::is_same_v<decltype(f2), int&>);
    static_assert(std::is_same_v<decltype(f3), const int&>);
    static_assert(std::is_same_v<decltype(f4), int&>);
}
```
