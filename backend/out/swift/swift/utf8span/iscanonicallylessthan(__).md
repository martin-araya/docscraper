
# isCanonicallyLessThan(\_:)

Whether `self` orders less than `other` under Unicode Canonical Equivalence using normalized code-unit order (in NFC).
```swift
func isCanonicallyLessThan(_ other: UTF8Span) -> Bool
```

## Discussion

O(n)