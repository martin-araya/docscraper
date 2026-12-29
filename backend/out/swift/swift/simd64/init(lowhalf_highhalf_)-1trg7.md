
# init(lowHalf:highHalf:)

A vector formed by concatenating lowHalf and highHalf.
```swift
init(lowHalf: SIMD32<Int>, highHalf: SIMD32<Int>)
```

## Discussion

Equivalent to:
```swift
var result = SIMD64<Int>()
for i in 0..<32 {
  result[i] = lowHalf[i]
  result[32+i] = highHalf[i]
}
```