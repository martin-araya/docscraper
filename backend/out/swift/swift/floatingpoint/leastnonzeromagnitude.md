
# leastNonzeroMagnitude

The least positive number.
```swift
static var leastNonzeroMagnitude: Self { get }
```

## Discussion

This value compares less than or equal to all positive numbers, but greater than zero. If the type supports subnormal values, `leastNonzeroMagnitude` is smaller than `leastNormalMagnitude`; otherwise they are equal.
## Accessing magnitude limits

- [greatestFiniteMagnitude](https://docs.swift.org/latest/documentation/swift/floatingpoint/greatestfinitemagnitude)
- [leastNormalMagnitude](https://docs.swift.org/latest/documentation/swift/floatingpoint/leastnormalmagnitude)