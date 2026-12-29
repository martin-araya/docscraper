
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD16<Scalar>, highHalf: SIMD16<Scalar>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<Scalar>()
for i in 0..<16 {
  result[i] = lowHalf[i]
  result[16+i] = highHalf[i]
}
```