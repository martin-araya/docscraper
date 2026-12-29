
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD2<Int>, highHalf: SIMD2<Int>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD4<Int>()
for i in 0..<2 {
  result[i] = lowHalf[i]
  result[2+i] = highHalf[i]
}
```