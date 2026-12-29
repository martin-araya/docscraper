
# span

A span over the UTF-8 code units that make up this substring.
```swift
var span: Span<UTF8.CodeUnit> { get }
```

## Return Value

A `Span` over the UTF-8 code units of this `Substring`.
## Discussion

On Apple platforms, this property must transcode the code units of bridged UTF-16 `String` instances on every access.
For example, if `string` has the bridged UTF-16 representation,
```swift
  for word in string.split(separator: " ") {
      useSpan(word.span)
  }
```

is accidentally quadratic because of this issue. A workaround is to explicitly convert the string into its native UTF-8 representation:
```swift
  var nativeString = consume string
  nativeString.makeContiguousUTF8()
  for word in nativeString.split(separator: " ") {
      useSpan(word.span)
  }
```

This second option has linear time complexity, as expected.
O(1) for native UTF-8 strings, O(*n*) for bridged UTF-16 strings.