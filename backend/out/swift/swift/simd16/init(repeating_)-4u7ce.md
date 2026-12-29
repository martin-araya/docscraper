
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating scalar: UInt32)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<UInt32>()
for i in result.indices {
  result[i] = scalar
}
```