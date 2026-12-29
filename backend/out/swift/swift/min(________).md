
# min(\_:\_:\_:\_:)

Returns the least argument passed.
```swift
func min<T>(_ x: T, _ y: T, _ z: T, _ rest: T...) -> T where T : Comparable
```

## Parameters

A value to compare.
Another value to compare.
A third value to compare.
Zero or more additional values.
## Return Value

The least of all the arguments. If there are multiple equal least arguments, the result is the first one.
## Choosing the Smallest and Largest Value

- [min(\_:\_:)](https://docs.swift.org/latest/documentation/swift/min(_:_:))
- [max(\_:\_:)](https://docs.swift.org/latest/documentation/swift/max(_:_:))
- [max(\_:\_:\_:\_:)](https://docs.swift.org/latest/documentation/swift/max(_:_:_:_:))