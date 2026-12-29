
# span

A span over the UTF-8 code units that make up this string.
```swift
var span: Span<UTF8.CodeUnit> { get }
```

## Return Value

A `Span` over the UTF-8 code units of this `String`.
## Discussion

On Apple platforms, this property transcodes the code units of bridged UTF-16 `String` instances on first access and caches the result. Subsequent calls can reuse the cached buffer.
O(1) for native UTF-8 strings, amortized O(1) for bridged UTF-16 strings.