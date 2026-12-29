
# init(repeating:)

A vector with the specified scalar in all lanes.
```swift
init(repeating value: Scalar)
```

## Discussion

Equivalent to:
```swift
var result = Self()
for i in result.indices {
  result[i] = scalar
}
```