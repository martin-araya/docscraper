
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Double)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<Double>()
for i in result.indices {
  result[i] = scalar
}
```