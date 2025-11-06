# GoMDSlides

====

# الكتابة

- اكتب بصيغة markdown في ملف contents.md
- استخدم wasmserve
- افتح http://localhost:5000

====

# مثال على النشر

- make deploy
- cd dist && python3 -m http.server
- افتح http://localhost:8000

====

# الاستخدام

- `<-` الصفحة السابقة
- `->` الصفحة التالية
- `s` الضوء الكاشف
- `f` ملء الشاشة
- `r` إعادة تحميل contents.md

====

# الكود

```go
package main
import "fmt"
func main() {
  fmt.Println("مرحباً!")
}
```

====

# الأجزاء

```markdown
## العنصر الأول {.fragment}

## العنصر الثاني {.fragment}
```

## العنصر الأول {.fragment}

## العنصر الثاني {.fragment}

====

# النهاية
