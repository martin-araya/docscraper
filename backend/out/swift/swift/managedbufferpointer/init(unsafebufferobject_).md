
# init(unsafeBufferObject:)

Manage the given `buffer`.
```swift
init(unsafeBufferObject buffer: AnyObject)
```

## Discussion

`buffer` is an instance of a non-`@objc` class whose `deinit` destroys its stored `Header` and any constructed `Element`s.
## Creating a Buffer

- [init(bufferClass:minimumCapacity:makingHeaderWith:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/init(bufferclass:minimumcapacity:makingheaderwith:))