
# max(\_:\_:\_:\_:)

Returns the greatest argument passed.
```swift
func max<T>(_ x: T, _ y: T, _ z: T, _ rest: T...) -> T where T : Comparable
```

## Parameters

A value to compare.
Another value to compare.
A third value to compare.
Zero or more additional values.
## Return Value

The greatest of all the arguments. If there are multiple equal greatest arguments, the result is the last one.
## Choosing the Smallest and Largest Value

- [min(\_:\_:)](https://docs.swift.org/latest/documentation/swift/min(_:_:))
- [min(\_:\_:\_:\_:)](https://docs.swift.org/latest/documentation/swift/min(_:_:_:_:))
- [max(\_:\_:)](https://docs.swift.org/latest/documentation/swift/max(_:_:))