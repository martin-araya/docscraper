
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD4<Int64>, highHalf: SIMD4<Int64>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD8<Int64>()
for i in 0..<4 {
  result[i] = lowHalf[i]
  result[4+i] = highHalf[i]
}
```