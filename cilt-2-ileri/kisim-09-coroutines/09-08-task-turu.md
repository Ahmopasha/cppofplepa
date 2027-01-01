---
cilt: "II — İleri"
kisim: "9 — Coroutines"
baslik: "9.8 Coroutine tabanlı task türü ve cooperative multitasking"
kaynak: "derleyen (ders notlarında yok)"
son_kontrol: "2027-01 (C++23)"
---

## 9.8 *Coroutine* tabanlı *task* türü ve *cooperative multitasking*

### *Task* türü

Üreteç, `co_yield` ile birçok değer verir. ***Task***, sonucunu `co_return` ile bir kez
veren ve başka bir *coroutine*'den `co_await` ile beklenebilen dönüş türüdür. Böylece
*coroutine*'ler birbirini sıradan fonksiyonlar gibi çağırabilir:

```cpp
template<typename T>
class Task {
public:
    struct promise_type;
    using Tutamac = std::coroutine_handle<promise_type>;

    struct Devret {                                      // final_suspend'in döndürdüğü
        bool await_ready() noexcept { return false; }
        std::coroutine_handle<> await_suspend(Tutamac h) noexcept
        {
            return h.promise().bekleyen;                 // bekleyeni sürdür
        }
        void await_resume() noexcept { }
    };

    struct promise_type {
        std::optional<T> sonuc;
        std::exception_ptr hata;
        std::coroutine_handle<> bekleyen = std::noop_coroutine();

        Task get_return_object() { return Task{Tutamac::from_promise(*this)}; }
        std::suspend_always initial_suspend() { return {}; }
        Devret final_suspend() noexcept { return {}; }
        void return_value(T d) { sonuc = std::move(d); }
        void unhandled_exception() { hata = std::current_exception(); }
    };

    Task(const Task&) = delete;
    Task& operator=(const Task&) = delete;
    ~Task() { tutamac.destroy(); }

    bool await_ready() { return false; }
    std::coroutine_handle<> await_suspend(std::coroutine_handle<> h)
    {
        tutamac.promise().bekleyen = h;                  // bitince dönülecek yer
        return tutamac;                                  // şimdi bu task çalışsın
    }
    T await_resume()
    {
        if (tutamac.promise().hata)
            std::rethrow_exception(tutamac.promise().hata);
        return std::move(*tutamac.promise().sonuc);
    }

    T calistir()                                         // en dıştaki task için
    {
        tutamac.resume();
        return await_resume();
    }
private:
    explicit Task(Tutamac h) : tutamac{h} { }
    Tutamac tutamac;
};

Task<int> kare(int x) { co_return x * x; }

Task<int> kareler_toplami(int a, int b)
{
    int x = co_await kare(a);
    int y = co_await kare(b);
    co_return x + y;
}

int s = kareler_toplami(3, 4).calistir();                // 25
```

Akış şöyledir. `co_await kare(a)`, bekleyen *coroutine*'in tutamacını `kare`'nin
`promise_type` nesnesine yazar ve `kare`'yi başlatır. `kare` bitince `final_suspend`'in
döndürdüğü nesne o tutamacı verir; bekleyen *coroutine* kaldığı yerden sürer ve
`await_resume` sonucu döndürür. İki geçişte de `await_suspend` bir tutamaç döndürür
(Kısım 9.5). Tutamaç döndürmenin amacı, istenen sayıda *coroutine*'i iç içe çağrı yapmadan
art arda sürdürebilmektir. `await_suspend` içinde `resume()` çağrılsaydı iç içe çağrılar,
yaygın gerçeklemede çağrı yığınını büyütürdü; standart, tutamaç döndürüldüğünde de yığın
için bir güvence vermez. `kare`'den çıkan hata saklanır ve `co_await` ifadesinde yeniden
gönderilir (Kısım 13.4). En dıştaki *task*'ı bekleyen yoktur; `std::noop_coroutine()`
sürdürüldüğünde hiçbir şey yapmayan bir tutamaç verir, denetim `calistir`'daki `resume`'a
döner.

Bu sınıf mekanizmayı göstermek içindir. `calistir` yalnızca zincirdeki her `co_await`
yine bir `Task` bekliyorsa doğrudur: içlerinden biri dış bir olayı beklemek üzere askıya
alınırsa `resume`, sonuç hazır olmadan döner; bu durumda `calistir` boş `sonuc`'u okur,
bu da tanımsız davranıştır. Her *task* yalnızca bir kez beklenebilir ya da
çalıştırılabilir; bunu ikinci kez yapmak tanımsız davranıştır.

**Parametreyi referansla alırken dikkat edin.** *Task* tembeldir, gövdesi `co_await`
edilince ya da `calistir` çağrılınca çalışır. Parametre referanssa ve argüman geçici bir
nesneyse, *task* bir değişkende saklanıp sonra beklendiğinde ya da çalıştırıldığında
geçici çoktan yok olmuştur; gövdenin ona erişmesi tanımsız davranıştır. *Task* döndüren
*coroutine*'lerde parametreyi değerle ve verinin sahibi olan bir türle alın (ör.
`std::string`); `std::string_view` aynı tehlikeyi taşır. Aynı kural, çağrıldığı ifade
bittikten sonra sürdürülebilen bütün *coroutine*'ler için geçerlidir; aşağıdaki
`Zamanlayici::Is` türünü döndürenler de böyledir. Üye *coroutine*'de nesnenin, yakalama
yapan lambda *coroutine*'de lambda nesnesinin *coroutine* bitene kadar yaşaması gerekir;
nesne, C++23'ün açık nesne parametresiyle (Kısım 16.3) değerle alınırsa *coroutine* kendi
kopyasını kullanır ve bu koşul kalkar; referansla yakalanan değişkenlerin ve nesnenin
gösterdiği başka nesnelerin ise yine yaşaması gerekir.

### *Cooperative multitasking*

İş parçacıklarında bir işin ne zaman durdurulup ötekine geçileceğine program karar vermez.
*Coroutine*'in gövdesi ise çalışmaya başladıktan sonra yalnızca kendi yazdığı askıya alma
noktalarında durur. Birden çok işin, sırayı kendi istekleriyle birbirine bırakarak
ilerlemesine **cooperative multitasking** denir. Bunun için askıdaki *coroutine*'leri
bir kuyrukta tutup sırayla sürdüren bir zamanlayıcı *(scheduler)* yeter:

```cpp
class Zamanlayici {
public:
    struct Is {
        struct promise_type {
            Is get_return_object()
            {
                return {std::coroutine_handle<promise_type>::from_promise(*this)};
            }
            std::suspend_always initial_suspend() { return {}; }
            std::suspend_always final_suspend() noexcept { return {}; }
            void return_void() { }
            void unhandled_exception() { std::terminate(); }
        };
        std::coroutine_handle<> tutamac;
    };

    void ekle(Is i) { kuyruk.push(i.tutamac); }
    void calistir()
    {
        while (!kuyruk.empty()) {
            auto h = kuyruk.front();
            kuyruk.pop();
            h.resume();                                  // askıya alınana kadar çalışır
            if (h.done())
                h.destroy();
            else
                kuyruk.push(h);                          // sıranın sonuna
        }
    }
private:
    std::queue<std::coroutine_handle<>> kuyruk;
};

Zamanlayici::Is say(char ad, int n)
{
    for (int i = 1; i <= n; ++i) {
        std::cout << ad << i << ' ';
        co_await std::suspend_always{};                  // sırayı bırak
    }
}

int main()
{
    Zamanlayici z;
    z.ekle(say('a', 3));
    z.ekle(say('b', 2));
    z.calistir();                                        // a1 b1 a2 b2 a3
}
```

Örnek sade tutulmuştur, çerçeveleri yalnızca `calistir` yok eder; kuyruğa eklenmeyen ya da
`calistir` çağrılmadan kuyrukta kalan işlerin çerçevesi sızar. Aynı `Is` nesnesi kuyruğa
yalnızca bir kez eklenmelidir; ikinci kez eklenirse yok edilmiş bir çerçeve sürdürülür, bu
da tanımsız davranıştır. Gerçek bir uygulamada `Is` kopyalanamayan, yalnızca taşınabilen
bir türdür; çerçevenin sahibi önce `Is` nesnesi olur, `ekle` bu sahipliği zamanlayıcıya
devreder, zamanlayıcı da kuyrukta kalan çerçeveleri sonlandırıcı işlevinde yok eder
(Kısım 9.4). Kuyrukta yalnızca dıştaki işin tutamacı bulunduğundan, bu zamanlayıcıyla
çalışan bir işin beklediği `Task` sırayı bırakmamalıdır; bırakırsa dıştaki iş sonuç hazır
olmadan sürdürülür, bu da tanımsız davranıştır.

Bütün işler tek iş parçacığında çalışır; ikisi aynı anda çalışmaz ve iki askıya alma
noktası arasındaki kod öteki işlerce bölünmez. Bu yüzden işlerin yalnızca kendi
aralarında paylaştığı veri için `std::mutex` gerekmez. Bedeli şudur: sırayı uzun süre
bırakmayan ya da iş parçacığını bloklayan bir iş ötekilerin hepsini bekletir.
