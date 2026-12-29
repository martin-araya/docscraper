
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD4<Float16>, highHalf: SIMD4<Float16>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD8<Float16>()
for i in 0..<4 {
  result[i] = lowHalf[i]
  result[4+i] = highHalf[i]
}
```