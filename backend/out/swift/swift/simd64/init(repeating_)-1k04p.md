
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: UInt16)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<UInt16>()
for i in result.indices {
  result[i] = scalar
}
```