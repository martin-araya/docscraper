
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD8<Scalar>, highHalf: SIMD8<Scalar>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<Scalar>()
for i in 0..<8 {
  result[i] = lowHalf[i]
  result[8+i] = highHalf[i]
}
```