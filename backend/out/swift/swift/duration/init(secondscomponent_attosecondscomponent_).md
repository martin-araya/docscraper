
# init(secondsComponent:attosecondsComponent:)

Construct a `Duration` by adding attoseconds to a seconds value.
```swift
init(secondsComponent: Int64, attosecondsComponent: Int64)
```

## Parameters

The seconds component portion of the `Duration` value.
The attosecond component portion of the `Duration` value.
## Discussion

This is useful for when an external decomposed components of a `Duration` has been stored and needs to be reconstituted. Since the values are added no precondition is expressed for the attoseconds being limited to 1e18.
```swift
  let d1 = Duration(
    secondsComponent: 3,
    attosecondsComponent: 123000000000000000)
  print(d1) // 3.123 seconds

  let d2 = Duration(
    secondsComponent: 3,
    attosecondsComponent: -123000000000000000)
  print(d2) // 2.877 seconds

  let d3 = Duration(
    secondsComponent: -3,
    attosecondsComponent: -123000000000000000)
  print(d3) // -3.123 seconds
```

## Creating a duration

- [seconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/seconds(_:)-311cx)
- [seconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/seconds(_:)-5ifzr)
- [milliseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/milliseconds(_:)-1w328)
- [milliseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/milliseconds(_:)-7ledy)
- [microseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/microseconds(_:)-1zzcc)
- [microseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/microseconds(_:)-2majo)
- [nanoseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/nanoseconds(_:)-1cg32)
- [nanoseconds(\_:)](https://docs.swift.org/latest/documentation/swift/duration/nanoseconds(_:)-8nsaz)
- [init(attoseconds:)](https://docs.swift.org/latest/documentation/swift/duration/init(attoseconds:))