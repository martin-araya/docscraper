
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Float)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<Float>()
for i in result.indices {
  result[i] = scalar
}
```