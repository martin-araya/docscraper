
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD4<Int8>, highHalf: SIMD4<Int8>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD8<Int8>()
for i in 0..<4 {
  result[i] = lowHalf[i]
  result[4+i] = highHalf[i]
}
```