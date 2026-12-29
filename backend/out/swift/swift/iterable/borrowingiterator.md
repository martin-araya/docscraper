
# BorrowingIterator

A type that provides the sequence’s iteration interface and encapsulates its iteration state.
```swift
associatedtype BorrowingIterator : BorrowingIteratorProtocol, ~Copyable, ~Escapable
```