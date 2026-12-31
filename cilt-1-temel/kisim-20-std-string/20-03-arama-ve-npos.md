---
cilt: "I — Temel"
kisim: "20 — `std::string`"
baslik: "20.3 Arama ve `npos`"
kaynak: "ders notları"
son_kontrol: "2026-12 (C++20)"
---

## 20.3 Arama ve `npos`

`find`, aranan yazının ya da karakterin ilk geçtiği yerin indisini döndürür. Bulamazsa
`std::string::npos` döndürür.

```cpp
auto i = s.find("abc");

if (i != std::string::npos) {
    // bulundu
}
```

`npos`, `std::string::size_type` türünden temsil edilebilen en büyük değerdir. Bu tür
**işaretsizdir**; değeri `-1` ile karşılaştırmayın, `int` değişkene atamayın.

<!-- kod: satir-satir -->
<!-- kod-baglam
void ornek(std::string s)
{
@kod@
}
-->
```cpp
int i = s.find("abc");     // yanlış — npos int'e sığmaz
auto i = s.find("abc");    // doğru
```

Öteki arama fonksiyonları da bulamadıklarında `npos` döndürür:

- `rfind`, aranan yazının ya da karakterin **son** geçtiği yeri bulur.
- `find_first_of` ve `find_last_of`, sırasıyla, verilen karakterlerden **herhangi
  birinin** ilk ve son geçtiği yeri bulur.
- `find_first_not_of` ve `find_last_not_of`, sırasıyla, verilen karakterlerin **dışında**
  kalan ilk ve son karakterin yerini bulur.

`"xxbyyabc"` yazısında `find("abc")` bu yüzden 5, `find_first_of("abc")` ise 2 döndürür.
