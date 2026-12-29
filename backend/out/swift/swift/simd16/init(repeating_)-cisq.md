
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Float16)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Float16>()
for i in result.indices {
  result[i] = scalar
}
```