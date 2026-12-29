
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD16<Int64>, highHalf: SIMD16<Int64>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<Int64>()
for i in 0..<16 {
  result[i] = lowHalf[i]
  result[16+i] = highHalf[i]
}
```