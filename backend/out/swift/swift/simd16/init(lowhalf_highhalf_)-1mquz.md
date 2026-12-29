
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD8<Int8>, highHalf: SIMD8<Int8>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Int8>()
for i in 0..<8 {
  result[i] = lowHalf[i]
  result[8+i] = highHalf[i]
}
```