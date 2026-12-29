
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD16<Int8>, highHalf: SIMD16<Int8>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<Int8>()
for i in 0..<16 {
  result[i] = lowHalf[i]
  result[16+i] = highHalf[i]
}
```