
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: Int)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<Int>()
for i in result.indices {
  result[i] = scalar
}
```