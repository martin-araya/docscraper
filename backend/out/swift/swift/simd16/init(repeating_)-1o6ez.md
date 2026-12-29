
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Int32)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Int32>()
for i in result.indices {
  result[i] = scalar
}
```