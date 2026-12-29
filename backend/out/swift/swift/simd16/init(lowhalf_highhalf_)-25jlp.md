
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD8<UInt16>, highHalf: SIMD8<UInt16>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD16<UInt16>()
for i in 0..<8 {
  result[i] = lowHalf[i]
  result[8+i] = highHalf[i]
}
```