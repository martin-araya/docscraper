
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD8<UInt8>, highHalf: SIMD8<UInt8>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<UInt8>()
for i in 0..<8 {
  result[i] = lowHalf[i]
  result[8+i] = highHalf[i]
}
```