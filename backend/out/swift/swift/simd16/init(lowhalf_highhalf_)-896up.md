
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD8<Int64>, highHalf: SIMD8<Int64>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Int64>()
for i in 0..<8 {
  result[i] = lowHalf[i]
  result[8+i] = highHalf[i]
}
```