
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD16<Float>, highHalf: SIMD16<Float>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<Float>()
for i in 0..<16 {
  result[i] = lowHalf[i]
  result[16+i] = highHalf[i]
}
```