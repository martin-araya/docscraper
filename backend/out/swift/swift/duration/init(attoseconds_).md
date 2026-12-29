
# init(attoseconds:)

Construct a `Duration` from the given number of attoseconds.
```swift
init(attoseconds: Int128)
```

## Parameters

The total duration expressed in attoseconds.
## Discussion

This directly constructs a `Duration` from the given number of attoseconds.
```swift
let d = Duration(attoseconds: 1_000_000_000_000_000_000)
print(d) // 1.0 seconds
```

## Creating a duration

- [init(secondsComponent:attosecondsComponent:)](https://docs.swift.org/latest/documentation/swift/duration/init(secondscomponent:attosecondscomponent:))
- [seconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/seconds(_:)-311cx)
- [seconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/seconds(_:)-5ifzr)
- [milliseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/milliseconds(_:)-1w328)
- [milliseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/milliseconds(_:)-7ledy)
- [microseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/microseconds(_:)-1zzcc)
- [microseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/microseconds(_:)-2majo)
- [nanoseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/nanoseconds(_:)-1cg32)
- [nanoseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/nanoseconds(_:)-8nsaz)