
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD16<UInt8>, highHalf: SIMD16<UInt8>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD32<UInt8>()
for i in 0..<16 {
  result[i] = lowHalf[i]
  result[16+i] = highHalf[i]
}
```