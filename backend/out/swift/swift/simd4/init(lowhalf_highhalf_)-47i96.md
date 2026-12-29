
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD2<UInt16>, highHalf: SIMD2<UInt16>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD4<UInt16>()
for i in 0..<2 {
  result[i] = lowHalf[i]
  result[2+i] = highHalf[i]
}
```