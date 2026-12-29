
# Failure

The type of errors produced when iteration over the sequence fails.
```swift
associatedtype Failure = any Error where Self.Failure == Self.AsyncIterator.Failure
```