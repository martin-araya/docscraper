
# init(bufferClass:minimumCapacity:makingHeaderWith:)

Create with new storage containing an initial `Header` and space for at least `minimumCapacity` `element`s.
```swift
init(bufferClass: AnyClass, minimumCapacity: Int, makingHeaderWith factory: (_ buffer: AnyObject, _ capacity: (AnyObject) -> Int) throws -> Header) rethrows
```

## Parameters

The class of the object used for storage.
The minimum number of `Element`s that must be able to be stored in the new buffer.
A function that produces the initial `Header` instance stored in the buffer, given the `buffer` object and a function that can be called on it to get the actual number of allocated elements.
## Discussion

`` minimumCapacity >= 0 ``, and the type indicated by `bufferClass` is a non-`@objc` class with no declared stored properties.  The `deinit` of `bufferClass` must destroy its stored `Header` and any constructed `Element`s.
## Creating a Buffer

- [init(unsafeBufferObject:)](https://docs.swift.org/latest/documentation/swift/managedbufferpointer/init(unsafebufferobject:))