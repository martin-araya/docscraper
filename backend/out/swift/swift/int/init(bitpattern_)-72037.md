
# init(bitPattern:)

Creates a new instance with the same memory representation as the given value.
```swift
init(bitPattern x: UInt)
```

## Parameters

A value to use as the source of the new instance’s binary representation.
## Discussion

This initializer does not perform any range or overflow checking. The resulting instance may not have the same numeric value as `bitPattern`—it is only guaranteed to use the same pattern of bits in its binary representation.
## Converting Integers

- [init(\_:)](https://docs.swift.org/latest/documentation/swift/int/init(_:)-4ekvl)
- [init(exactly:)](https://docs.swift.org/latest/documentation/swift/int/init(exactly:)-b1dy)
- [init(clamping:)](https://docs.swift.org/latest/documentation/swift/int/init(clamping:))
- [init(truncatingIfNeeded:)](https://docs.swift.org/latest/documentation/swift/int/init(truncatingifneeded:))