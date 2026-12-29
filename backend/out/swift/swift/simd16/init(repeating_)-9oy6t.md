
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Int16)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Int16>()
for i in result.indices {
  result[i] = scalar
}
```