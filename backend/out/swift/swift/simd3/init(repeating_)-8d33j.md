
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Int8)
```

## Discussion

Equivalent to:
```swift
var result = SIMD3<Int8>()
for i in result.indices {
  result[i] = scalar
}
```