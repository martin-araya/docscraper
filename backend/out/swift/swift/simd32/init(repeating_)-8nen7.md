
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: UInt)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<UInt>()
for i in result.indices {
  result[i] = scalar
}
```