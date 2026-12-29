
# AsyncThrowingStream.Iterator

The asynchronous iterator for iterating an asynchronous stream.
```swift
struct Iterator
```

## Overview

This type is not `Sendable`. Don’t use it from multiple concurrent contexts. It is a programmer error to invoke `next()` from a concurrent context that contends with another such call, which results in a call to `fatalError()`.
## Conforms To

[AsyncIteratorProtocol](https://docs.swift.org/latest/documentation/swift/asynciteratorprotocol)
## Creating an Iterator

- [makeAsyncIterator()](https://docs.swift.org/latest/documentation/swift/asyncthrowingstream/makeasynciterator())