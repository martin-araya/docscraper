
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD2<UInt32>, highHalf: SIMD2<UInt32>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD4<UInt32>()
for i in 0..<2 {
  result[i] = lowHalf[i]
  result[2+i] = highHalf[i]
}
```