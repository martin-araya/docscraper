
# next()

Default implementation of `next()` in terms of `next(isolation:)`, which is required to maintain backward compatibility with existing async iterators.
```swift
@abi(func next_exported() async throws(Failure) -> Element?) @export(implementation) mutating func next() async throws(Failure) -> Element?
```