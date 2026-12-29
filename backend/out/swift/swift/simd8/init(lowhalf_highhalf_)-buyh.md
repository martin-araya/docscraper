
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD4<Scalar>, highHalf: SIMD4<Scalar>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD8<Scalar>()
for i in 0..<4 {
  result[i] = lowHalf[i]
  result[4+i] = highHalf[i]
}
```