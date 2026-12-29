
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: UInt8)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<UInt8>()
for i in result.indices {
  result[i] = scalar
}
```