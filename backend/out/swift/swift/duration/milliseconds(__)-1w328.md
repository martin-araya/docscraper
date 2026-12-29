
# milliseconds(\_:)

Construct a `Duration` given a number of milliseconds represented as a `BinaryInteger`.
```swift
static func milliseconds<T>(_ milliseconds: T) -> Duration where T : BinaryInteger
```

## Return Value

A `Duration` representing a given number of milliseconds.
## Discussion

```swift
  let d: Duration = .milliseconds(645)
```

## Creating a duration

- [init(secondsComponent:attosecondsComponent:)](https://docs.swift.org/latest/documentation/swift/duration/init(secondscomponent:attosecondscomponent:))
- [seconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/seconds(_:)-311cx)
- [seconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/seconds(_:)-5ifzr)
- [milliseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/milliseconds(_:)-7ledy)
- [microseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/microseconds(_:)-1zzcc)
- [microseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/microseconds(_:)-2majo)
- [nanoseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/nanoseconds(_:)-1cg32)
- [nanoseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/nanoseconds(_:)-8nsaz)
- [init(attoseconds:)](https://docs.swift.org/latest/documentation/swift/duration/init(attoseconds:))