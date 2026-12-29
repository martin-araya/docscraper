
# nanoseconds(\_:)

Construct a `Duration` given a number of nanoseconds represented as a `BinaryInteger`.
```swift
static func nanoseconds<T>(_ nanoseconds: T) -> Duration where T : BinaryInteger
```

## Return Value

A `Duration` representing a given number of nanoseconds.
## Discussion

```swift
  let d: Duration = .nanoseconds(1929)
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
- [init(attoseconds:)](https://docs.swift.org/latest/documentation/swift/duration/init(attoseconds:))