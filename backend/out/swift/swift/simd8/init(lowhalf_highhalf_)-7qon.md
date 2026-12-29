
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD4<Float>, highHalf: SIMD4<Float>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD8<Float>()
for i in 0..<4 {
  result[i] = lowHalf[i]
  result[4+i] = highHalf[i]
}
```