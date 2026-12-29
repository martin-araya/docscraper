
# infinity

Positive infinity.
```swift
static var infinity: Self { get }
```

## Discussion

Infinity compares greater than all finite numbers and equal to other infinite values.
```swift
let x = Double.greatestFiniteMagnitude
let y = x * 2
// y == Double.infinity
// y > x
```

## Accessing numeric constants

- [nan](https://docs.swift.org/latest/documentation/swift/floatingpoint/nan)
- [pi](https://docs.swift.org/latest/documentation/swift/floatingpoint/pi)
- [radix](https://docs.swift.org/latest/documentation/swift/floatingpoint/radix)
- [signalingNaN](https://docs.swift.org/latest/documentation/swift/floatingpoint/signalingnan)
- [ulpOfOne](https://docs.swift.org/latest/documentation/swift/floatingpoint/ulpofone)