
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD4<Int32>, highHalf: SIMD4<Int32>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD8<Int32>()
for i in 0..<4 {
  result[i] = lowHalf[i]
  result[4+i] = highHalf[i]
}
```