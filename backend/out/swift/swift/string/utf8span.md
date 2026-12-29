
# utf8Span

A UTF-8 span over the code units that make up this string.
```swift
var utf8Span: UTF8Span { get }
```

## Return Value

A `UTF8Span` over the code units of this `String`.
## Discussion

On Apple platforms, this property transcodes the code units of bridged UTF-16 `String` instances on first access and caches the result. Subsequent calls can reuse the cached buffer.
O(1) for native UTF-8 strings, amortized O(1) for bridged UTF-16 strings.
## Finding Characters

- [characters](https://docs.swift.org/latest/documentation/swift/string/characters)
- [contains(\_:)](https://docs.swift.org/latest/documentation/swift/string/contains(_:))
- [allSatisfy(\_:)](https://docs.swift.org/latest/documentation/swift/string/allsatisfy(_:))
- [contains(where:)](https://docs.swift.org/latest/documentation/swift/string/contains(where:))
- [first(where:)](https://docs.swift.org/latest/documentation/swift/string/first(where:))
- [firstIndex(of:)](https://docs.swift.org/latest/documentation/swift/string/firstindex(of:))
- [firstIndex(where:)](https://docs.swift.org/latest/documentation/swift/string/firstindex(where:))
- [last(where:)](https://docs.swift.org/latest/documentation/swift/string/last(where:))
- [lastIndex(of:)](https://docs.swift.org/latest/documentation/swift/string/lastindex(of:))
- [lastIndex(where:)](https://docs.swift.org/latest/documentation/swift/string/lastindex(where:))
- [max()](https://docs.swift.org/latest/documentation/swift/string/max())
- [max(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/max(_:_:))
- [max(by:)](https://docs.swift.org/latest/documentation/swift/string/max(by:))
- [min()](https://docs.swift.org/latest/documentation/swift/string/min())
- [min(\_:\_:)](https://docs.swift.org/latest/documentation/swift/string/min(_:_:))