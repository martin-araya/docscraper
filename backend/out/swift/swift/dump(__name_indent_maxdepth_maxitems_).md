
# dump(\_:name:indent:maxDepth:maxItems:)

Dumps the given object’s contents using its mirror to standard output.
```swift
@discardableResult func dump<T>(_ value: T, name: String? = nil, indent: Int = 0, maxDepth: Int = .max, maxItems: Int = .max) -> T
```

## Parameters

The value to output to the `target` stream.
A label to use when writing the contents of `value`. When `nil` is passed, the label is omitted. The default is `nil`.
The number of spaces to use as an indent for each line of the output. The default is `0`.
The maximum depth to descend when writing the contents of a value that has nested components. The default is `Int.max`.
The maximum number of elements for which to write the full contents. The default is `Int.max`.
## Return Value

The instance passed as `value`.
## Printing and Dumping

- [print(\_:separator:terminator:)](https://docs.swift.org/latest/documentation/swift/print(_:separator:terminator:))
- [print(\_:separator:terminator:to:)](https://docs.swift.org/latest/documentation/swift/print(_:separator:terminator:to:))
- [debugPrint(\_:separator:terminator:)](https://docs.swift.org/latest/documentation/swift/debugprint(_:separator:terminator:))
- [debugPrint(\_:separator:terminator:to:)](https://docs.swift.org/latest/documentation/swift/debugprint(_:separator:terminator:to:))
- [dump(\_:to:name:indent:maxDepth:maxItems:)](https://docs.swift.org/latest/documentation/swift/dump(_:to:name:indent:maxdepth:maxitems:))