
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD8<Int>, highHalf: SIMD8<Int>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Int>()
for i in 0..<8 {
  result[i] = lowHalf[i]
  result[8+i] = highHalf[i]
}
```